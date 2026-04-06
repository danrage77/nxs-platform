"""Contexto principal da aplicação.

Guarda estado compartilhado, serviços e referências centrais.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from logging import Logger
from typing import Any

from core.ai_runtime import AIRuntime
from core.event_bus import EventBus


@dataclass(slots=True)
class AppContext:
    """Objeto central compartilhado entre módulos."""

    settings: dict[str, Any]
    logger: Logger
    event_bus: EventBus
    ai_runtime: AIRuntime
    state: dict[str, Any] = field(default_factory=dict)
    services: dict[str, Any] = field(default_factory=dict)
    module_manager: Any | None = None

    def set_state(self, key: str, value: Any) -> None:
        self.state[key] = value

    def get_state(self, key: str, default: Any = None) -> Any:
        return self.state.get(key, default)

    def register_service(self, key: str, service: Any) -> None:
        self.services[key] = service

    def get_service(self, key: str) -> Any:
        if key not in self.services:
            raise KeyError(f"Serviço não registrado: {key}")
        return self.services[key]
