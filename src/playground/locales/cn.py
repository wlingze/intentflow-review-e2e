"""Locale rules for China (CN).

Tax label: VAT; currency: CNY; timezone: Asia/Shanghai.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '100000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='CN',
    name='China',
    capital='Beijing',
    region='Asia',
    subregion='Eastern Asia',
    currency='CNY',
    currency_symbol='¥',
    currency_minor_unit=2,
    date_format='YYYY-MM-DD',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+86',
    postal_pattern='\\d{6}',
    postal_example='100000',
    address_fields=('province', 'city', 'district', 'street', 'postal_code'),
    address_example="Beijing, Beijing, Dongcheng, Chang'an Avenue 1, 100000",
    measurement='metric',
    languages=('zho',),
    timezone='Asia/Shanghai',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 13.0),
        ('reduced', 9.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(10, 1, 'National Day'),
        Holiday(10, 2, 'National Day Holiday'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
