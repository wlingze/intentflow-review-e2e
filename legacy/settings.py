"""Legacy settings loader used by the review-playground demo service.

This module is intentionally small. It gives the rename scenario a real
file to move from ``legacy/`` to ``app/`` without touching unrelated code.
"""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    service_name: str
    listen_port: int
    debug: bool
    database_url: str


def load_settings() -> Settings:
    """Read settings from environment variables with local defaults."""
    return Settings(
        service_name=os.getenv("PLAYGROUND_SERVICE", "review-playground"),
        listen_port=int(os.getenv("PLAYGROUND_PORT", "8080")),
        debug=os.getenv("PLAYGROUND_DEBUG", "0") == "1",
        database_url=os.getenv("PLAYGROUND_DATABASE_URL", "sqlite:///playground.db"),
    )
