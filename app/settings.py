"""Application settings loader for the review-playground service.

The loader moved out of ``legacy/`` as part of the import cleanup. It keeps
environment-variable names stable so existing deployments do not need a
configuration change.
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
    feature_flags_enabled: bool


def load_settings() -> Settings:
    """Read settings from environment variables with local defaults."""
    return Settings(
        service_name=os.getenv("PLAYGROUND_SERVICE", "review-playground"),
        listen_port=int(os.getenv("PLAYGROUND_PORT", "8080")),
        debug=os.getenv("PLAYGROUND_DEBUG", "0") == "1",
        database_url=os.getenv("PLAYGROUND_DATABASE_URL", "sqlite:///playground.db"),
        feature_flags_enabled=os.getenv("PLAYGROUND_FEATURE_FLAGS", "1") == "1",
    )
