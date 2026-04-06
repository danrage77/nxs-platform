"""Modelo compartilhado de mensagem de entrada."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class InboundMessage:
    """Representa uma mensagem vinda de e-mail ou outro canal."""

    source: str
    message_id: str
    subject: str
    body: str
    sender_email: str | None = None
    sender_name: str | None = None
    received_at: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
