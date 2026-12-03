"""Locale rules for Philippines (PH).

Tax label: VAT; currency: PHP; timezone: Asia/Manila.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='PH',
    name='Philippines',
    capital='Manila',
    region='Asia',
    subregion='South-Eastern Asia',
    currency='PHP',
    currency_symbol='₱',
    currency_minor_unit=2,
    date_format='MM/DD/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+63',
    postal_pattern='\\d{4}',
    postal_example='1000',
    address_fields=('street', 'barangay', 'city', 'province', 'postal_code'),
    address_example='1 Roxas Boulevard, Ermita, Manila, Metro Manila, 1000',
    measurement='imperial',
    languages=('eng', 'fil'),
    timezone='Asia/Manila',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 12.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(6, 12, 'Independence Day'),
        Holiday(12, 30, 'Rizal Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
