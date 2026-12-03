"""Token-bucket rate limiting for the review-playground API."""
from __future__ import annotations

import time
from dataclasses import dataclass, field


@dataclass
class TokenBucket:
    capacity: int
    refill_per_second: float
    tokens: float = field(init=False)
    updated_at: float = field(default_factory=time.monotonic)

    def __post_init__(self) -> None:
        if self.capacity <= 0 or self.refill_per_second <= 0:
            raise ValueError("capacity and refill_per_second must be positive")
        self.tokens = float(self.capacity)

    def _refill(self, now: float) -> None:
        elapsed = max(0.0, now - self.updated_at)
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_per_second)
        self.updated_at = now

    def allow(self, cost: int = 1, now: float | None = None) -> bool:
        """Consume ``cost`` tokens when the bucket has enough."""
        if cost <= 0:
            raise ValueError("cost must be positive")
        current = time.monotonic() if now is None else now
        self._refill(current)
        if self.tokens < cost:
            return False
        self.tokens -= cost
        return True

    def retry_after(self, cost: int = 1) -> float:
        """Return seconds until ``cost`` tokens are available."""
        return max(0.0, cost - self.tokens) / self.refill_per_second
