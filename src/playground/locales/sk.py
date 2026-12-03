"""Locale rules for Slovakia (SK).

Tax label: DPH; currency: EUR; timezone: Europe/Bratislava.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '811 01'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='SK',
    name='Slovakia',
    capital='Bratislava',
    region='Europe',
    subregion='Central Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+421',
    postal_pattern='\\d{3} \\d{2}',
    postal_example='811 01',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Grassalkovich Palace, 811 01 Bratislava',
    measurement='metric',
    languages=('slk',),
    timezone='Europe/Bratislava',
    driving_side='right',
    tax_label='DPH',
    tax_rates=(
        ('standard', 23.0),
        ('reduced', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(9, 1, 'Constitution Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
