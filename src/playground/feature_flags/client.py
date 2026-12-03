"""A narrow client for code that only needs flag decisions."""
from __future__ import annotations

from .models import Evaluation, UserContext
from .service import FlagService


class FlagClient:
    """Wrap a service so callers do not build contexts by hand."""

    def __init__(self, service: FlagService) -> None:
        self._service = service

    def evaluate(self, key: str, user_id: str, **attributes: str) -> Evaluation:
        context = UserContext(user_id=user_id, attributes=dict(attributes))
        return self._service.evaluate(key, context)

    def is_enabled(self, key: str, user_id: str, **attributes: str) -> bool:
        return self.evaluate(key, user_id, **attributes).enabled

    def variant(self, key: str, user_id: str, **attributes: str) -> str:
        result = self.evaluate(key, user_id, **attributes)
        return result.variant or "off"
