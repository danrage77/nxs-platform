"""Cliente inicial para Google Sheets real.

Este adaptador foi deixado em formato inicial e seguro para ser evoluído.
"""

from __future__ import annotations

import os
from logging import Logger
from typing import Any

from integrations.google_sheets.base import BaseSheetsClient


class RealSheetsClient(BaseSheetsClient):
    """Cliente real para escrita em Google Sheets."""

    def __init__(self, logger: Logger, settings: dict[str, Any]) -> None:
        self.logger = logger
        self.settings = settings
        self.spreadsheet_id = os.getenv("GOOGLE_SHEETS_SPREADSHEET_ID", "")
        self.worksheet = os.getenv("GOOGLE_SHEETS_WORKSHEET", settings.get("worksheet", "Atendimento"))

    def _build_service(self):
        try:
            from google.oauth2.service_account import Credentials
            from googleapiclient.discovery import build
        except ImportError as exc:
            raise RuntimeError(
                "Dependências Google não instaladas. Use: pip install -e .[google]"
            ) from exc

        service_account_file = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
        if not service_account_file:
            raise RuntimeError("Defina GOOGLE_SERVICE_ACCOUNT_FILE no .env para usar Sheets real.")
        if not self.spreadsheet_id:
            raise RuntimeError("Defina GOOGLE_SHEETS_SPREADSHEET_ID no .env para usar Sheets real.")

        scopes = ["https://www.googleapis.com/auth/spreadsheets"]
        credentials = Credentials.from_service_account_file(service_account_file, scopes=scopes)
        return build("sheets", "v4", credentials=credentials)

    def append_row(self, row: list[Any]) -> None:
        service = self._build_service()
        range_name = f"{self.worksheet}!A:Z"
        body = {"values": [row]}
        service.spreadsheets().values().append(
            spreadsheetId=self.spreadsheet_id,
            range=range_name,
            valueInputOption="USER_ENTERED",
            insertDataOption="INSERT_ROWS",
            body=body,
        ).execute()
        self.logger.info("Linha adicionada ao Google Sheets real.")

    def get_output_reference(self) -> str:
        return f"spreadsheet:{self.spreadsheet_id}:{self.worksheet}"
