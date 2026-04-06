"""Ponto de entrada da aplicação NXS."""

from __future__ import annotations

from app.bootstrap import build_application


def main() -> None:
    """Executa a demonstração principal da aplicação."""
    context = build_application()
    atendimento = context.module_manager.get_module("atendimento")
    gmail_client = context.get_service("gmail_client")

    mensagens = gmail_client.fetch_messages()
    context.logger.info("Total de mensagens recebidas pela integração Gmail: %s", len(mensagens))

    for mensagem in mensagens:
        atendimento.process_external_message(mensagem)

    context.logger.info("Leads gerados: %s", len(context.get_state("crm.leads", [])))
    context.logger.info("Arquivo mock do Sheets: %s", context.get_service("sheets_client").get_output_reference())


if __name__ == "__main__":
    main()
