"""Minimal request router for the feature flag service.

The router is framework free so the tests can call ``handle`` directly.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import FlagNotFound, InvalidFlag
from .models import Flag, Rule, UserContext
from .service import FlagService


@dataclass(frozen=True)
class Response:
    status: int
    body: dict[str, Any]


class FlagAPI:
    def __init__(self, service: FlagService) -> None:
        self.service = service

    def handle(
        self,
        method: str,
        path: str,
        payload: dict[str, Any] | None = None,
    ) -> Response:
        parts = [part for part in path.strip("/").split("/") if part]
        if method == "GET" and parts == ["flags"]:
            return Response(200, {"flags": [self._flag_json(f) for f in self.service.list()]})
        if method == "PUT" and len(parts) == 2 and parts[0] == "flags":
            return self._upsert(parts[1], payload or {})
        if method == "POST" and len(parts) == 2 and parts[0] == "evaluate":
            return self._evaluate(parts[1], payload or {})
        return Response(404, {"error": "route not found"})

    def _upsert(self, key: str, payload: dict[str, Any]) -> Response:
        try:
            rules = tuple(
                Rule(
                    attribute=str(rule["attribute"]),
                    values=tuple(str(value) for value in rule["values"]),
                    percentage=rule.get("percentage"),
                )
                for rule in payload.get("rules", [])
            )
            flag = Flag(
                key=key,
                description=str(payload.get("description", "")),
                enabled=bool(payload.get("enabled", False)),
                rules=rules,
                variants=tuple(str(value) for value in payload.get("variants", ("on", "off"))),
            )
            self.service.upsert(flag)
        except (KeyError, TypeError, ValueError, InvalidFlag) as exc:
            return Response(400, {"error": str(exc)})
        return Response(200, {"flag": self._flag_json(flag)})

    def _evaluate(self, key: str, payload: dict[str, Any]) -> Response:
        try:
            context = UserContext(
                user_id=str(payload["user_id"]),
                attributes={str(k): str(v) for k, v in payload.get("attributes", {}).items()},
            )
            result = self.service.evaluate(key, context)
        except FlagNotFound as exc:
            return Response(404, {"error": str(exc)})
        except (KeyError, ValueError) as exc:
            return Response(400, {"error": str(exc)})
        return Response(200, {
            "key": result.key,
            "enabled": result.enabled,
            "variant": result.variant,
            "reason": result.reason,
        })

    @staticmethod
    def _flag_json(flag: Flag) -> dict[str, Any]:
        return {
            "key": flag.key,
            "description": flag.description,
            "enabled": flag.enabled,
            "variants": list(flag.variants),
            "rules": [
                {
                    "attribute": rule.attribute,
                    "values": list(rule.values),
                    "percentage": rule.percentage,
                }
                for rule in flag.rules
            ],
        }
