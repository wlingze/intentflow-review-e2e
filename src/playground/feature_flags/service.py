"""Application service for creating, changing, and evaluating flags."""
from __future__ import annotations

from dataclasses import replace

from .evaluator import evaluate
from .models import Evaluation, Flag, UserContext
from .store import FlagStore


class FlagService:
    """Coordinates flag storage and evaluation for request handlers."""

    def __init__(self, store: FlagStore | None = None) -> None:
        self.store = store or FlagStore()

    def upsert(self, flag: Flag) -> Flag:
        self.store.put(flag)
        return flag

    def set_enabled(self, key: str, enabled: bool) -> Flag:
        updated = replace(self.store.get(key), enabled=enabled)
        self.store.put(updated)
        return updated

    def list(self) -> tuple[Flag, ...]:
        return self.store.snapshot()

    def evaluate(self, key: str, context: UserContext) -> Evaluation:
        return evaluate(self.store.get(key), context)
