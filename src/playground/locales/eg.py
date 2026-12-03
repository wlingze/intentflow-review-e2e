"""Locale rules for Egypt (EG).

Tax label: VAT; currency: EGP; timezone: Africa/Cairo.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '11511'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='EG',
    name='Egypt',
    capital='Cairo',
    region='Africa',
    subregion='Northern Africa',
    currency='EGP',
    currency_symbol='£',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=6,
    weekend_days=(4, 5),
    phone_code='+20',
    postal_pattern='\\d{5}',
    postal_example='11511',
    address_fields=('street', 'district', 'city', 'postal_code'),
    address_example='1 Al-Ahram Street, Giza, Giza, 12511',
    measurement='metric',
    languages=('ara',),
    timezone='Africa/Cairo',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 14.0),
    ),
    fiscal_year_start=(7, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 23, 'Revolution Day'),
        Holiday(10, 6, 'Armed Forces Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
