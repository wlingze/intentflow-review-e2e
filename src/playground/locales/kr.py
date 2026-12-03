"""Locale rules for South Korea (KR).

Tax label: VAT; currency: KRW; timezone: Asia/Seoul.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '03048'
CURRENCY_MINOR_UNIT = 0


LOCALE = Locale(
    code='KR',
    name='South Korea',
    capital='Seoul',
    region='Asia',
    subregion='Eastern Asia',
    currency='KRW',
    currency_symbol='₩',
    currency_minor_unit=0,
    date_format='YYYY.MM.DD',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+82',
    postal_pattern='\\d{5}',
    postal_example='03048',
    address_fields=('street', 'district', 'city', 'postal_code'),
    address_example='1 Sejong-daero, Jongno-gu, Seoul, 03048',
    measurement='metric',
    languages=('kor',),
    timezone='Asia/Seoul',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(3, 1, 'Independence Movement Day'),
        Holiday(10, 3, 'National Foundation Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
