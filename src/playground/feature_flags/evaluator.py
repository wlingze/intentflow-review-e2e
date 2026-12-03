"""Deterministic flag evaluation and percentage bucketing."""
from __future__ import annotations

import hashlib

from .models import Evaluation, Flag, UserContext


def bucket(key: str, user_id: str) -> int:
    """Map a flag and user to a stable number in ``0..99``."""
    digest = hashlib.sha256(f"{key}:{user_id}".encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big") % 100


def evaluate(flag: Flag, context: UserContext) -> Evaluation:
    """Evaluate rules in order; the first match wins."""
    if not flag.enabled:
        return Evaluation(flag.key, False, None, "flag disabled")
    for index, rule in enumerate(flag.rules):
        if not rule.matches(context):
            continue
        if rule.percentage is not None and bucket(flag.key, context.user_id) >= rule.percentage:
            return Evaluation(flag.key, False, None, f"rule {index} percentage excluded")
        return Evaluation(flag.key, True, flag.variants[0], f"rule {index} matched")
    return Evaluation(flag.key, False, None, "no rule matched")
