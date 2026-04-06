"""Cliente inicial para Gmail real via API do Google.

Este cliente foi deixado em formato inicial para ser evoluído.
Se as dependências ou credenciais não estiverem disponíveis, ele falha
com mensagem clara.
"""

from __future__ import annotations

import base64
import os
from email import message_from_bytes
from logging import Logger
from typing import Any

from integrations.gmail.base import BaseGmailClient
from shared.models.message import InboundMessage


class RealGmailClient(BaseGmailClient):
    """Cliente real para leitura de Gmail com OAuth de usuário."""

    def __init__(self, logger: Logger, settings: dict[str, Any]) -> None:
        self.logger = logger
        self.settings = settings

    def _build_service(self):
        try:
            from google.oauth2.credentials import Credentials
            from google_auth_oauthlib.flow import InstalledAppFlow
            from google.auth.transport.requests import Request
            from googleapiclient.discovery import build
        except ImportError as exc:
            raise RuntimeError(
                "Dependências Google não instaladas. Use: pip install -e .[google]"
            ) from exc

        scopes = ["https://www.googleapis.com/auth/gmail.readonly"]
        client_secret_file = os.getenv("GOOGLE_CLIENT_SECRET_FILE")
        token_file = os.getenv("GOOGLE_TOKEN_FILE", ".secrets/google_token.json")

        if not client_secret_file:
            raise RuntimeError("Defina GOOGLE_CLIENT_SECRET_FILE no .env para usar Gmail real.")

        credentials = None
        if os.path.exists(token_file):
            credentials = Credentials.from_authorized_user_file(token_file, scopes)

        if not credentials or not credentials.valid:
            if credentials and credentials.expired and credentials.refresh_token:
                credentials.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, scopes)
                credentials = flow.run_local_server(port=0)
            os.makedirs(os.path.dirname(token_file), exist_ok=True)
            with open(token_file, "w", encoding="utf-8") as handle:
                handle.write(credentials.to_json())

        return build("gmail", "v1", credentials=credentials)

    def fetch_messages(self) -> list[InboundMessage]:
        service = self._build_service()
        query = os.getenv("GOOGLE_GMAIL_QUERY", self.settings.get("query", "newer_than:7d"))
        result = service.users().messages().list(userId="me", q=query, maxResults=10).execute()
        items = result.get("messages", [])
        messages: list[InboundMessage] = []

        for item in items:
            raw_message = service.users().messages().get(
                userId="me",
                id=item["id"],
                format="raw",
            ).execute()
            raw_bytes = base64.urlsafe_b64decode(raw_message["raw"])
            mime = message_from_bytes(raw_bytes)
            subject = mime.get("Subject", "")
            sender = mime.get("From", "")
            body = self._extract_body_from_mime(mime)
            messages.append(
                InboundMessage(
                    source="gmail",
                    message_id=item["id"],
                    subject=subject,
                    body=body,
                    sender_email=sender,
                    sender_name=sender,
                )
            )

        self.logger.info("Gmail real retornou %s mensagens.", len(messages))
        return messages

    def _extract_body_from_mime(self, mime_message) -> str:
        if mime_message.is_multipart():
            parts = []
            for part in mime_message.walk():
                content_type = part.get_content_type()
                if content_type == "text/plain":
                    payload = part.get_payload(decode=True) or b""
                    parts.append(payload.decode(errors="ignore"))
            return "\n".join(parts).strip()

        payload = mime_message.get_payload(decode=True) or b""
        return payload.decode(errors="ignore").strip()

    def get_diagnostics(self) -> dict[str, Any]:
        return {"mode": "real", "query": self.settings.get("query")}
