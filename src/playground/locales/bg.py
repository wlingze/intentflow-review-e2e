"""Locale rules for Bulgaria (BG).

Tax label: ДДС; currency: EUR; timezone: Europe/Sofia.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='BG',
    name='Bulgaria',
    capital='Sofia',
    region='Europe',
    subregion='Southeast Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+359',
    postal_pattern='\\d{4}',
    postal_example='1000',
    address_fields=('street', 'postal_code', 'city'),
    address_example='1 Knyaz Alexander I, 1000 Sofia',
    measurement='metric',
    languages=('bul',),
    timezone='Europe/Sofia',
    driving_side='right',
    tax_label='ДДС',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 9.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(3, 3, 'Liberation Day'),
        Holiday(5, 6, 'St George Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
