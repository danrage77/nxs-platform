"""Cliente Gmail em modo mock.

Permite testar o fluxo sem depender de credenciais Google.
"""

from __future__ import annotations

from logging import Logger
from typing import Any

from integrations.gmail.base import BaseGmailClient
from shared.models.message import InboundMessage


class MockGmailClient(BaseGmailClient):
    """Simula leitura de e-mails."""

    def __init__(self, logger: Logger, settings: dict[str, Any]) -> None:
        self.logger = logger
        self.settings = settings

    def fetch_messages(self) -> list[InboundMessage]:
        self.logger.info("Gmail mock ativo: gerando mensagens simuladas.")
        return [
            InboundMessage(
                source="gmail_mock",
                message_id="mock-001",
                subject="Quero aula teste de inglês",
                body="Meu nome é Daniel. Meu e-mail é daniel@example.com e meu telefone é +81 90 1234 5678.",
                sender_email="daniel@example.com",
                sender_name="Daniel",
            ),
            InboundMessage(
                source="gmail_mock",
                message_id="mock-002",
                subject="Pedido de orçamento para 200 peças",
                body="Name: Paula\nEmail: paula@example.com\nGostaria de um orçamento.",
                sender_email="paula@example.com",
                sender_name="Paula",
            ),
            InboundMessage(
                source="gmail_mock",
                message_id="mock-003",
                subject="請求について",
                body="請求書を送ってください。名前: Sato Email: sato@example.jp",
                sender_email="sato@example.jp",
                sender_name="Sato",
            ),
        ]

    def get_diagnostics(self) -> dict[str, Any]:
        return {"mode": "mock", "query": self.settings.get("query")}
