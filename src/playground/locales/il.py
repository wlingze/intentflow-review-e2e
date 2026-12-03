"""Locale rules for Israel (IL).

Tax label: VAT; currency: ILS; timezone: Asia/Jerusalem.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '9195000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='IL',
    name='Israel',
    capital='Jerusalem',
    region='Asia',
    subregion='Western Asia',
    currency='ILS',
    currency_symbol='₪',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=6,
    weekend_days=(4, 5),
    phone_code='+972',
    postal_pattern='\\d{5,7}',
    postal_example='9195000',
    address_fields=('street', 'city', 'postal_code'),
    address_example='1 Kaplan Street, Jerusalem, 9195000',
    measurement='metric',
    languages=('ara', 'heb'),
    timezone='Asia/Jerusalem',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 17.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 23, 'Independence Day'),
        Holiday(9, 15, 'Memorial Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
