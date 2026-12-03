"""Locale rules for Switzerland (CH).

Tax label: MWST; currency: CHF; timezone: Europe/Zurich.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '3003'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='CH',
    name='Switzerland',
    capital='Bern',
    region='Europe',
    subregion='Western Europe',
    currency='CHF',
    currency_symbol='Fr.',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator='.',
    thousands_separator="'",
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+41',
    postal_pattern='\\d{4}',
    postal_example='3003',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Bundesplatz 1, 3003 Bern',
    measurement='metric',
    languages=('fra', 'gsw', 'ita', 'roh'),
    timezone='Europe/Zurich',
    driving_side='right',
    tax_label='MWST',
    tax_rates=(
        ('standard', 8.1),
        ('reduced', 2.6),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(8, 1, 'Swiss National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
