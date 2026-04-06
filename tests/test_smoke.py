from app.bootstrap import build_application


def test_bootstrap_and_basic_flow():
    context = build_application()
    atendimento = context.module_manager.get_module("atendimento")
    gmail_client = context.get_service("gmail_client")

    messages = gmail_client.fetch_messages()
    assert messages

    atendimento.process_external_message(messages[0])

    historico = context.get_state("atendimento.historico", [])
    leads = context.get_state("crm.leads", [])

    assert len(historico) == 1
    assert len(context.event_bus.get_history()) == 1
    assert isinstance(leads, list)
