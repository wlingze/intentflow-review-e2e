"""Locale rules for Japan (JP).

Tax label: 消費税; currency: JPY; timezone: Asia/Tokyo.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '100-0001'
CURRENCY_MINOR_UNIT = 0


LOCALE = Locale(
    code='JP',
    name='Japan',
    capital='Tokyo',
    region='Asia',
    subregion='Eastern Asia',
    currency='JPY',
    currency_symbol='¥',
    currency_minor_unit=0,
    date_format='YYYY/MM/DD',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+81',
    postal_pattern='\\d{3}-\\d{4}',
    postal_example='100-0001',
    address_fields=('postal_code', 'prefecture', 'city', 'street'),
    address_example='100-0001 Tokyo, Chiyoda, 1-1 Chiyoda',
    measurement='metric',
    languages=('jpn',),
    timezone='Asia/Tokyo',
    driving_side='right',
    tax_label='消費税',
    tax_rates=(
        ('standard', 10.0),
        ('reduced', 8.0),
    ),
    fiscal_year_start=(4, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(2, 11, 'National Foundation Day'),
        Holiday(5, 3, 'Constitution Memorial Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
