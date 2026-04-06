"""Contrato base da integração Google Sheets."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BaseSheetsClient(ABC):
    """Interface comum para clientes de Google Sheets."""

    @abstractmethod
    def append_row(self, row: list[Any]) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_output_reference(self) -> str:
        raise NotImplementedError
