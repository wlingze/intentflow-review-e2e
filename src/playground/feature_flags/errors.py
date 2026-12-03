"""Errors raised by the feature flag package."""
from __future__ import annotations


class FeatureFlagError(Exception):
    """Base class for feature flag failures."""


class FlagNotFound(FeatureFlagError):
    """Raised when a caller asks for a flag that is not stored."""

    def __init__(self, key: str) -> None:
        super().__init__(f"unknown feature flag: {key}")
        self.key = key


class InvalidFlag(FeatureFlagError):
    """Raised when a flag definition is malformed."""
