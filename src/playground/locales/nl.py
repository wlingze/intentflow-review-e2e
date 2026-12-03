"""Locale rules for Netherlands (NL).

Tax label: BTW; currency: EUR; timezone: Europe/Amsterdam.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '2511 AA'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='NL',
    name='Netherlands',
    capital='Amsterdam',
    region='Europe',
    subregion='Western Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD-MM-YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+31',
    postal_pattern='\\d{4} [A-Z]{2}',
    postal_example='2511 AA',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Binnenhof 1, 2513 AA Den Haag',
    measurement='metric',
    languages=('nld',),
    timezone='Europe/Amsterdam',
    driving_side='right',
    tax_label='BTW',
    tax_rates=(
        ('standard', 21.0),
        ('reduced', 9.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 27, 'King Willem-Alexander Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
