"""Locale rules for Canada (CA).

Tax label: GST; currency: CAD; timezone: America/Toronto.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = 'K1A 0A6'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='CA',
    name='Canada',
    capital='Ottawa',
    region='Americas',
    subregion='North America',
    currency='CAD',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='YYYY-MM-DD',
    decimal_separator='.',
    thousands_separator=' ',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+1',
    postal_pattern='[A-Z]\\d[A-Z] \\d[A-Z]\\d',
    postal_example='K1A 0A6',
    address_fields=('street', 'city', 'province', 'postal_code'),
    address_example='24 Sussex Drive, Ottawa, ON K1A 0A6',
    measurement='metric',
    languages=('eng', 'fra'),
    timezone='America/Toronto',
    driving_side='right',
    tax_label='GST',
    tax_rates=(
        ('standard', 5.0),
    ),
    fiscal_year_start=(4, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 1, 'Canada Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
