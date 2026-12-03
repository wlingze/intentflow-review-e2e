"""Locale rules for Hungary (HU).

Tax label: ÁFA; currency: HUF; timezone: Europe/Budapest.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1014'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='HU',
    name='Hungary',
    capital='Budapest',
    region='Europe',
    subregion='Central Europe',
    currency='HUF',
    currency_symbol='Ft',
    currency_minor_unit=2,
    date_format='YYYY.MM.DD.',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+36',
    postal_pattern='\\d{4}',
    postal_example='1014',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Szent György tér 1, 1014 Budapest',
    measurement='metric',
    languages=('hun',),
    timezone='Europe/Budapest',
    driving_side='right',
    tax_label='ÁFA',
    tax_rates=(
        ('standard', 27.0),
        ('reduced', 18.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(8, 20, 'State Foundation Day'),
        Holiday(10, 23, 'National Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
