"""Módulo funcional de CRM.

Escuta eventos do atendimento e cria leads.
"""

from __future__ import annotations

from typing import Any

from core.app_context import AppContext


class ModuloCRM:
    """Módulo simples de CRM para demonstração funcional."""

    def __init__(self, context: AppContext, manifest: dict[str, Any]) -> None:
        self.context = context
        self.manifest = manifest

    def bootstrap(self) -> None:
        self.context.set_state("crm.leads", [])
        self.context.event_bus.subscribe("mensagem_processada", self._handle_processed_message)
        self.context.logger.info("CRM pronto e escutando o evento 'mensagem_processada'.")

    def _handle_processed_message(self, payload: dict[str, Any]) -> None:
        category = payload.get("categoria")
        next_action = payload.get("proxima_acao")
        if next_action != "criar_lead":
            self.context.logger.info("CRM ignorou a mensagem porque a ação é: %s", next_action)
            return

        lead = {
            "origem": payload.get("origem"),
            "categoria": category,
            "assunto": payload.get("assunto"),
            "nome": payload.get("entidades", {}).get("nome"),
            "email": payload.get("entidades", {}).get("email"),
            "telefone": payload.get("entidades", {}).get("telefone"),
            "mensagem_id": payload.get("message_id"),
        }

        leads = self.context.get_state("crm.leads", [])
        leads.append(lead)
        self.context.set_state("crm.leads", leads)
        self.context.logger.info("Lead criado no CRM: %s", lead)
