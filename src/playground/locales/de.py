"""Locale rules for Germany (DE).

Tax label: MwSt.; currency: EUR; timezone: Europe/Berlin.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '10117'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='DE',
    name='Germany',
    capital='Berlin',
    region='Europe',
    subregion='Western Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+49',
    postal_pattern='\\d{5}',
    postal_example='10117',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Unter den Linden 1, 10117 Berlin',
    measurement='metric',
    languages=('deu',),
    timezone='Europe/Berlin',
    driving_side='right',
    tax_label='MwSt.',
    tax_rates=(
        ('standard', 19.0),
        ('reduced', 7.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(10, 3, 'German Unity Day'),
        Holiday(12, 25, 'Christmas Day'),
        Holiday(12, 26, 'Second Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
