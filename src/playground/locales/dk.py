"""Locale rules for Denmark (DK).

Tax label: Moms; currency: DKK; timezone: Europe/Copenhagen.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='DK',
    name='Denmark',
    capital='Copenhagen',
    region='Europe',
    subregion='Northern Europe',
    currency='DKK',
    currency_symbol='kr',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+45',
    postal_pattern='\\d{4}',
    postal_example='1000',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Christiansborg Slot 1, 1000 København',
    measurement='metric',
    languages=('dan',),
    timezone='Europe/Copenhagen',
    driving_side='right',
    tax_label='Moms',
    tax_rates=(
        ('standard', 25.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(6, 5, 'Constitution Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
