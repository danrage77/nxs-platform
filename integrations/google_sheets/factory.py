"""Fábrica da integração Google Sheets."""

from __future__ import annotations

from logging import Logger

from integrations.google_sheets.mock_client import MockSheetsClient
from integrations.google_sheets.real_client import RealSheetsClient


def build_sheets_client(settings: dict, logger: Logger):
    sheet_settings = settings.get("integracoes", {}).get("google_sheets", {})
    mode = sheet_settings.get("mode", "mock")
    if mode == "real":
        return RealSheetsClient(logger=logger, settings=sheet_settings)
    return MockSheetsClient(logger=logger, settings=sheet_settings)
