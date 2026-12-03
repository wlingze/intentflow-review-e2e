"""Flag, rule, context, and evaluation models."""
from __future__ import annotations

from dataclasses import dataclass, field

from .errors import InvalidFlag


@dataclass(frozen=True)
class Rule:
    """A targeting rule: match an attribute, then optionally roll out a percent."""

    attribute: str
    values: tuple[str, ...]
    percentage: int | None = None

    def matches(self, context: UserContext) -> bool:
        value = context.attributes.get(self.attribute)
        return value is not None and value in self.values


@dataclass(frozen=True)
class UserContext:
    """The caller identity and attributes used for targeting."""

    user_id: str
    attributes: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.user_id:
            raise ValueError("user_id must not be empty")


@dataclass(frozen=True)
class Flag:
    """A named switch with ordered targeting rules and variants."""

    key: str
    description: str
    enabled: bool = False
    rules: tuple[Rule, ...] = ()
    variants: tuple[str, ...] = ("on", "off")

    def validate(self) -> None:
        normalized = self.key.replace("-", "").replace("_", "")
        if not normalized or not normalized.isalnum():
            raise InvalidFlag(f"invalid flag key: {self.key!r}")
        if len(self.variants) < 2 or len(set(self.variants)) != len(self.variants):
            raise InvalidFlag("a flag needs at least two distinct variants")
        for rule in self.rules:
            if not rule.attribute or not rule.values:
                raise InvalidFlag("a rule needs an attribute and at least one value")
            if rule.percentage is not None and not 0 <= rule.percentage <= 100:
                raise InvalidFlag("percentage must be between 0 and 100")


@dataclass(frozen=True)
class Evaluation:
    """The result of evaluating one flag for one context."""

    key: str
    enabled: bool
    variant: str | None
    reason: str
