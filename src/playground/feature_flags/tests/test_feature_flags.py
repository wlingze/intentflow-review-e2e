"""Unit tests for the feature flag package.

Run from the repository root with ``PYTHONPATH=src``.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from playground.feature_flags import (  # noqa: E402
    Flag,
    FlagAPI,
    FlagClient,
    FlagNotFound,
    FlagService,
    FlagStore,
    Rule,
    UserContext,
    evaluate,
)


class EvaluationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.flag = Flag(
            key="checkout-redesign",
            description="Show the new checkout",
            enabled=True,
            rules=(Rule("plan", ("pro", "enterprise")),),
        )
        self.context = UserContext("user-1", {"plan": "pro"})

    def test_matching_rule_enables_flag(self) -> None:
        result = evaluate(self.flag, self.context)
        self.assertTrue(result.enabled)
        self.assertEqual(result.variant, "on")
        self.assertIn("matched", result.reason)

    def test_missing_attribute_does_not_match(self) -> None:
        result = evaluate(self.flag, UserContext("user-2", {"plan": "free"}))
        self.assertFalse(result.enabled)
        self.assertEqual(result.reason, "no rule matched")

    def test_zero_percentage_excludes_user(self) -> None:
        flag = Flag(
            key="gradual-rollout",
            description="Roll out slowly",
            enabled=True,
            rules=(Rule("country", ("DE",), percentage=0),),
        )
        result = evaluate(flag, UserContext("user-3", {"country": "DE"}))
        self.assertFalse(result.enabled)
        self.assertIn("percentage", result.reason)

    def test_disabled_flag_short_circuits(self) -> None:
        flag = Flag(key="paused", description="Paused flag", enabled=False)
        result = evaluate(flag, UserContext("user-4"))
        self.assertFalse(result.enabled)
        self.assertEqual(result.reason, "flag disabled")


class StoreAndServiceTests(unittest.TestCase):
    def test_put_get_delete(self) -> None:
        store = FlagStore()
        flag = Flag(key="search-v2", description="New search", enabled=True)
        store.put(flag)
        self.assertEqual(store.get("search-v2"), flag)
        store.delete("search-v2")
        with self.assertRaises(FlagNotFound):
            store.get("search-v2")

    def test_set_enabled_preserves_rules(self) -> None:
        service = FlagService()
        service.upsert(Flag(
            key="alpha",
            description="Alpha",
            rules=(Rule("plan", ("pro",)),),
        ))
        updated = service.set_enabled("alpha", True)
        self.assertTrue(updated.enabled)
        self.assertEqual(updated.rules, (Rule("plan", ("pro",)),))

    def test_client_returns_off_for_disabled_flag(self) -> None:
        service = FlagService()
        service.upsert(Flag(key="beta", description="Beta"))
        client = FlagClient(service)
        self.assertFalse(client.is_enabled("beta", "user-5"))
        self.assertEqual(client.variant("beta", "user-5"), "off")


class APITests(unittest.TestCase):
    def setUp(self) -> None:
        self.api = FlagAPI(FlagService())

    def test_put_then_evaluate(self) -> None:
        put = self.api.handle("PUT", "/flags/checkout", {
            "description": "Checkout",
            "enabled": True,
            "rules": [{"attribute": "plan", "values": ["pro"]}],
        })
        self.assertEqual(put.status, 200)
        response = self.api.handle("POST", "/evaluate/checkout", {
            "user_id": "user-6",
            "attributes": {"plan": "pro"},
        })
        self.assertEqual(response.status, 200)
        self.assertTrue(response.body["enabled"])

    def test_unknown_flag_returns_404(self) -> None:
        response = self.api.handle("POST", "/evaluate/missing", {"user_id": "user-7"})
        self.assertEqual(response.status, 404)

    def test_invalid_rule_returns_400(self) -> None:
        response = self.api.handle("PUT", "/flags/bad", {
            "rules": [{"attribute": "plan", "values": []}],
        })
        self.assertEqual(response.status, 400)


if __name__ == "__main__":
    unittest.main()
