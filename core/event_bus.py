"""Barramento de eventos interno da aplicação.

Este barramento permite que módulos publiquem e recebam eventos sem
acoplamento direto.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, UTC
from logging import Logger
from typing import Any, Callable

EventHandler = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class EventRecord:
    """Registro simples de auditoria dos eventos emitidos."""

    event_name: str
    payload: dict[str, Any]
    created_at: str


class EventBus:
    """Gerencia assinaturas, publicação e histórico básico de eventos."""

    def __init__(self, logger: Logger) -> None:
        self.logger = logger
        self._handlers: dict[str, list[EventHandler]] = defaultdict(list)
        self._history: list[EventRecord] = []

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        """Inscreve um handler em um evento."""
        self._handlers[event_name].append(handler)
        self.logger.info("Handler inscrito no evento '%s': %s", event_name, handler.__name__)

    def publish(self, event_name: str, payload: dict[str, Any]) -> None:
        """Publica um evento para todos os handlers inscritos."""
        record = EventRecord(
            event_name=event_name,
            payload=payload,
            created_at=datetime.now(UTC).isoformat(),
        )
        self._history.append(record)
        self.logger.info("Evento publicado: %s", event_name)

        for handler in self._handlers.get(event_name, []):
            handler(payload)

    def get_history(self) -> list[EventRecord]:
        """Devolve o histórico de eventos emitidos."""
        return list(self._history)

    def list_subscribers(self) -> dict[str, int]:
        """Mostra quantidade de handlers por evento."""
        return {name: len(handlers) for name, handlers in self._handlers.items()}
