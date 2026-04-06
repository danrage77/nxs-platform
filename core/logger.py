"""Configuração de logger central."""

from __future__ import annotations

import logging
import os


def build_logger() -> logging.Logger:
    """Cria um logger compartilhado para a aplicação."""
    logger = logging.getLogger("nxs")
    if logger.handlers:
        return logger

    level_name = os.getenv("NXS_LOG_LEVEL", "INFO").upper()
    logger.setLevel(getattr(logging, level_name, logging.INFO))

    handler = logging.StreamHandler()
    formatter = logging.Formatter("[%(levelname)s] %(name)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.propagate = False
    return logger
