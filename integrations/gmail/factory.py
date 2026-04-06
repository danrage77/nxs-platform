"""Fábrica da integração Gmail."""

from __future__ import annotations

from logging import Logger

from integrations.gmail.mock_client import MockGmailClient
from integrations.gmail.real_client import RealGmailClient


def build_gmail_client(settings: dict, logger: Logger):
    gmail_settings = settings.get("integracoes", {}).get("gmail", {})
    mode = gmail_settings.get("mode", "mock")
    if mode == "real":
        return RealGmailClient(logger=logger, settings=gmail_settings)
    return MockGmailClient(logger=logger, settings=gmail_settings)
