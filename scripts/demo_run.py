"""Script auxiliar para demonstração manual."""

from __future__ import annotations

from app.bootstrap import build_application


if __name__ == "__main__":
    context = build_application()
    atendimento = context.module_manager.get_module("atendimento")
    gmail_client = context.get_service("gmail_client")

    for message in gmail_client.fetch_messages():
        atendimento.process_external_message(message)

    print("Módulos carregados:", context.module_manager.list_loaded_modules())
    print("Eventos emitidos:", len(context.event_bus.get_history()))
    print("Leads no CRM:", context.get_state("crm.leads", []))
    print("Saída Sheets:", context.get_service("sheets_client").get_output_reference())
