"""Módulo base administrativo."""

from __future__ import annotations

from typing import Any

from core.app_context import AppContext


class ModuloAdmin:
    """Cria estruturas administrativas básicas."""

    def __init__(self, context: AppContext, manifest: dict[str, Any]) -> None:
        self.context = context
        self.manifest = manifest

    def bootstrap(self) -> None:
        self.context.set_state("admin.bootstrapped", True)
        self.context.logger.info("Admin pronto.")
