"""Contrato base da integração Gmail."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from shared.models.message import InboundMessage


class BaseGmailClient(ABC):
    """Interface comum para clientes de Gmail."""

    @abstractmethod
    def fetch_messages(self) -> list[InboundMessage]:
        raise NotImplementedError

    @abstractmethod
    def get_diagnostics(self) -> dict[str, Any]:
        raise NotImplementedError
