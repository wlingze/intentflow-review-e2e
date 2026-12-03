"""Locale rules for Bangladesh (BD).

Tax label: VAT; currency: BDT; timezone: Asia/Dhaka.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='BD',
    name='Bangladesh',
    capital='Dhaka',
    region='Asia',
    subregion='Southern Asia',
    currency='BDT',
    currency_symbol='৳',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+880',
    postal_pattern='\\d{4}',
    postal_example='1000',
    address_fields=('street', 'city', 'district', 'postal_code'),
    address_example='1 Bangabandhu Avenue, Dhaka, Dhaka, 1000',
    measurement='metric',
    languages=('ben',),
    timezone='Asia/Dhaka',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 15.0),
    ),
    fiscal_year_start=(7, 1),
    holidays=(
        Holiday(2, 21, 'Language Martyrs Day'),
        Holiday(3, 26, 'Independence Day'),
        Holiday(12, 16, 'Victory Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
