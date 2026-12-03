"""Locale rules for Pakistan (PK).

Tax label: GST; currency: PKR; timezone: Asia/Karachi.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '44000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='PK',
    name='Pakistan',
    capital='Islamabad',
    region='Asia',
    subregion='Southern Asia',
    currency='PKR',
    currency_symbol='₨',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(6,),
    phone_code='+92',
    postal_pattern='\\d{5}',
    postal_example='44000',
    address_fields=('street', 'city', 'province', 'postal_code'),
    address_example='1 Constitution Avenue, Islamabad, Islamabad, 44000',
    measurement='metric',
    languages=('eng', 'urd'),
    timezone='Asia/Karachi',
    driving_side='right',
    tax_label='GST',
    tax_rates=(
        ('standard', 18.0),
    ),
    fiscal_year_start=(7, 1),
    holidays=(
        Holiday(3, 23, 'Pakistan Day'),
        Holiday(8, 14, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
