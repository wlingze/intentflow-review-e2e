"""Locale rules for Ukraine (UA).

Tax label: ПДВ; currency: UAH; timezone: Europe/Kyiv.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '01001'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='UA',
    name='Ukraine',
    capital='Kyiv',
    region='Europe',
    subregion='Eastern Europe',
    currency='UAH',
    currency_symbol='₴',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+380',
    postal_pattern='\\d{5}',
    postal_example='01001',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Bankova Street 1, 01001 Kyiv',
    measurement='metric',
    languages=('ukr',),
    timezone='Europe/Kyiv',
    driving_side='right',
    tax_label='ПДВ',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 7.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(8, 24, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
