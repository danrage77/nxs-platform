"""Cliente Google Sheets em modo mock.

Em vez de gravar em planilha remota, grava um arquivo JSON local.
"""

from __future__ import annotations

import json
from pathlib import Path
from logging import Logger
from typing import Any

from integrations.google_sheets.base import BaseSheetsClient


class MockSheetsClient(BaseSheetsClient):
    """Simula o comportamento de uma planilha de saída."""

    def __init__(self, logger: Logger, settings: dict[str, Any]) -> None:
        self.logger = logger
        self.settings = settings
        self.output_path = Path("artifacts/mock_sheets_output.json")
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.output_path.exists():
            self.output_path.write_text("[]", encoding="utf-8")

    def append_row(self, row: list[Any]) -> None:
        current = json.loads(self.output_path.read_text(encoding="utf-8"))
        current.append(row)
        self.output_path.write_text(json.dumps(current, ensure_ascii=False, indent=2), encoding="utf-8")
        self.logger.info("Linha adicionada ao Sheets mock.")

    def get_output_reference(self) -> str:
        return str(self.output_path)
