"""Locale rules for United Kingdom (GB).

Tax label: VAT; currency: GBP; timezone: Europe/London.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = 'SW1A 2AA'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='GB',
    name='United Kingdom',
    capital='London',
    region='Europe',
    subregion='Northern Europe',
    currency='GBP',
    currency_symbol='£',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+44',
    postal_pattern='[A-Z]{1,2}\\d[A-Z\\d]? \\d[A-Z]{2}',
    postal_example='SW1A 2AA',
    address_fields=('street', 'city', 'postal_code'),
    address_example='10 Downing Street, London, SW1A 2AA',
    measurement='metric',
    languages=('eng',),
    timezone='Europe/London',
    driving_side='left',
    tax_label='VAT',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 5.0),
    ),
    fiscal_year_start=(4, 6),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(12, 25, 'Christmas Day'),
        Holiday(12, 26, 'Boxing Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
