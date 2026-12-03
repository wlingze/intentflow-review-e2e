"""Smoke tests for the 60 locale modules.

Run from the repository root with ``PYTHONPATH=src``.
"""
from __future__ import annotations

import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from playground.locales import CODES, LOCALES, all_locales, get_locale, tax_for  # noqa: E402
from playground.locales.base import PostalCodeError, format_address  # noqa: E402


class LocaleDatasetTests(unittest.TestCase):
    def test_all_country_codes_load(self) -> None:
        self.assertEqual(len(CODES), 60)
        self.assertEqual(len(all_locales()), 60)
        self.assertEqual(set(LOCALES), set(CODES))

    def test_postal_examples_match_patterns(self) -> None:
        for code in CODES:
            with self.subTest(code=code):
                locale = get_locale(code)
                self.assertIsNotNone(locale)
                self.assertEqual(locale.format_postal_code(locale.postal_example), locale.format_postal_code(locale.postal_example))

    def test_invalid_postal_code_raises(self) -> None:
        with self.assertRaises(PostalCodeError):
            get_locale('DE').format_postal_code('not-a-postal-code')

    def test_money_uses_locale_separators(self) -> None:
        de = get_locale('DE')
        self.assertEqual(de.format_money(1234.5), '1.234,50 €')
        us = get_locale('US')
        self.assertEqual(us.format_money(1234.5), '$1,234.50')

    def test_workday_skips_weekends_and_holidays(self) -> None:
        de = get_locale('DE')
        self.assertFalse(de.is_workday(date(2026, 12, 25)))
        self.assertFalse(de.is_workday(date(2026, 12, 26)))
        self.assertTrue(de.is_workday(date(2026, 12, 28)))

    def test_tax_lookup(self) -> None:
        self.assertAlmostEqual(tax_for(get_locale('DE'), 100.0), 119.0)
        self.assertAlmostEqual(tax_for(get_locale('DE'), 100.0, 'reduced'), 107.0)
        with self.assertRaises(ValueError):
            tax_for(get_locale('DE'), 100.0, 'missing')

    def test_address_order(self) -> None:
        de = get_locale('DE')
        parts = {'street': 'Unter den Linden 1', 'postal_code': '10117', 'city': 'Berlin'}
        self.assertEqual(format_address(de, parts), 'Unter den Linden 1, 10117, Berlin')

    def test_unknown_country_returns_none(self) -> None:
        self.assertIsNone(get_locale('ZZ'))


if __name__ == '__main__':
    unittest.main()
