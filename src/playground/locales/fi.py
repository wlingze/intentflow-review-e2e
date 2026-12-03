"""Locale rules for Finland (FI).

Tax label: ALV; currency: EUR; timezone: Europe/Helsinki.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '00100'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='FI',
    name='Finland',
    capital='Helsinki',
    region='Europe',
    subregion='Northern Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+358',
    postal_pattern='\\d{5}',
    postal_example='00100',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Mariankatu 1, 00170 Helsinki',
    measurement='metric',
    languages=('fin', 'swe'),
    timezone='Europe/Helsinki',
    driving_side='right',
    tax_label='ALV',
    tax_rates=(
        ('standard', 25.5),
        ('reduced', 14.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(12, 6, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
