"""Locale rules for Saudi Arabia (SA).

Tax label: VAT; currency: SAR; timezone: Asia/Riyadh.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '11564'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='SA',
    name='Saudi Arabia',
    capital='Riyadh',
    region='Asia',
    subregion='Western Asia',
    currency='SAR',
    currency_symbol='ر.س',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=6,
    weekend_days=(4, 5),
    phone_code='+966',
    postal_pattern='\\d{5}',
    postal_example='11564',
    address_fields=('street', 'district', 'city', 'postal_code'),
    address_example='1 King Fahd Road, Al Olaya, Riyadh, 12211',
    measurement='metric',
    languages=('ara',),
    timezone='Asia/Riyadh',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 15.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(2, 22, 'Founding Day'),
        Holiday(9, 23, 'National Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
