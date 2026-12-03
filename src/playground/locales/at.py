"""Locale rules for Austria (AT).

Tax label: USt.; currency: EUR; timezone: Europe/Vienna.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1010'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='AT',
    name='Austria',
    capital='Vienna',
    region='Europe',
    subregion='Central Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+43',
    postal_pattern='\\d{4}',
    postal_example='1010',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Ballhausplatz 1, 1010 Wien',
    measurement='metric',
    languages=('bar',),
    timezone='Europe/Vienna',
    driving_side='right',
    tax_label='USt.',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(10, 26, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
