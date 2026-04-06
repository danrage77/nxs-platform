"""Bootstrap principal da aplicação.

Responsável por carregar configuração, preparar contexto, registrar integrações
base e carregar módulos ativos.
"""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv

from core.ai_runtime import AIRuntime
from core.app_context import AppContext
from core.event_bus import EventBus
from core.logger import build_logger
from core.module_manager import ModuleManager
from integrations.gmail.factory import build_gmail_client
from integrations.google_sheets.factory import build_sheets_client
from shared.utils.config_loader import load_yaml_file


def build_application(settings_path: str | Path = "app/settings.yaml") -> AppContext:
    """Cria o contexto principal da aplicação."""
    load_dotenv()
    settings = load_yaml_file(settings_path)
    logger = build_logger()
    event_bus = EventBus(logger=logger)
    ai_runtime = AIRuntime(
        enabled=settings.get("ai", {}).get("habilitado", True),
        confidence_threshold=settings.get("ai", {}).get("confidence_threshold", 0.80),
        logger=logger,
    )

    context = AppContext(
        settings=settings,
        logger=logger,
        event_bus=event_bus,
        ai_runtime=ai_runtime,
    )

    # Registra integrações base para que os módulos possam utilizá-las.
    context.register_service("gmail_client", build_gmail_client(settings, logger))
    context.register_service("sheets_client", build_sheets_client(settings, logger))

    manager = ModuleManager(context=context)
    manager.load_enabled_modules()
    context.module_manager = manager
    return context
