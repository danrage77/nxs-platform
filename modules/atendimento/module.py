"""Módulo funcional de atendimento.

Recebe mensagens, chama o motor de IA, publica evento e grava saída em planilha.
"""

from __future__ import annotations

from typing import Any

from core.app_context import AppContext
from shared.models.message import InboundMessage


class ModuloAtendimento:
    """Executa o fluxo de atendimento automatizado."""

    def __init__(self, context: AppContext, manifest: dict[str, Any]) -> None:
        self.context = context
        self.manifest = manifest

    def bootstrap(self) -> None:
        self.context.set_state("atendimento.historico", [])
        self.context.logger.info("Atendimento pronto para processar mensagens.")

    def process_external_message(self, message: InboundMessage) -> dict[str, Any]:
        """Processa uma mensagem externa vinda de integração."""
        classification = self.context.ai_runtime.classify_message(message.subject, message.body)
        entities = self.context.ai_runtime.extract_entities(message.subject, message.body)
        next_action = self.context.ai_runtime.suggest_next_action(
            category=classification.output["category"],
            confidence=classification.confidence,
        )

        payload = {
            "origem": message.source,
            "message_id": message.message_id,
            "assunto": message.subject,
            "corpo": message.body,
            "categoria": classification.output["category"],
            "confianca_classificacao": classification.confidence,
            "entidades": entities.output,
            "confianca_entidades": entities.confidence,
            "proxima_acao": next_action.output["action"],
        }

        historico = self.context.get_state("atendimento.historico", [])
        historico.append(payload)
        self.context.set_state("atendimento.historico", historico)

        self.context.event_bus.publish("mensagem_processada", payload)
        self._append_to_sheet(payload)
        self.context.logger.info("Mensagem processada no atendimento: %s", payload)
        return payload

    def _append_to_sheet(self, payload: dict[str, Any]) -> None:
        """Grava um resumo do atendimento na planilha de saída."""
        sheets_client = self.context.get_service("sheets_client")
        row = [
            payload.get("message_id"),
            payload.get("origem"),
            payload.get("assunto"),
            payload.get("categoria"),
            payload.get("entidades", {}).get("nome"),
            payload.get("entidades", {}).get("email"),
            payload.get("entidades", {}).get("telefone"),
            payload.get("proxima_acao"),
            payload.get("confianca_classificacao"),
        ]
        sheets_client.append_row(row)
