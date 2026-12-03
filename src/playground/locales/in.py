"""Locale rules for India (IN).

Tax label: GST; currency: INR; timezone: Asia/Kolkata.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '110001'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='IN',
    name='India',
    capital='New Delhi',
    region='Asia',
    subregion='Southern Asia',
    currency='INR',
    currency_symbol='₹',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(6,),
    phone_code='+91',
    postal_pattern='\\d{6}',
    postal_example='110001',
    address_fields=('street', 'city', 'state', 'postal_code'),
    address_example='1 Rajpath, New Delhi, Delhi 110001',
    measurement='metric',
    languages=('eng', 'hin', 'tam'),
    timezone='Asia/Kolkata',
    driving_side='right',
    tax_label='GST',
    tax_rates=(
        ('standard', 18.0),
        ('reduced', 5.0),
    ),
    fiscal_year_start=(4, 1),
    holidays=(
        Holiday(1, 26, 'Republic Day'),
        Holiday(8, 15, 'Independence Day'),
        Holiday(10, 2, 'Gandhi Jayanti'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
