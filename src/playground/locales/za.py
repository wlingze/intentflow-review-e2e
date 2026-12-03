"""Locale rules for South Africa (ZA).

Tax label: VAT; currency: ZAR; timezone: Africa/Johannesburg.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '0001'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='ZA',
    name='South Africa',
    capital='Pretoria',
    region='Africa',
    subregion='Southern Africa',
    currency='ZAR',
    currency_symbol='R',
    currency_minor_unit=2,
    date_format='YYYY/MM/DD',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+27',
    postal_pattern='\\d{4}',
    postal_example='0001',
    address_fields=('street', 'suburb', 'city', 'postal_code'),
    address_example='1 Government Avenue, Pretoria, Pretoria, 0001',
    measurement='metric',
    languages=('afr', 'eng', 'nbl', 'nso', 'sot', 'ssw', 'tsn', 'tso', 'ven', 'xho', 'zul'),
    timezone='Africa/Johannesburg',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 15.0),
    ),
    fiscal_year_start=(4, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 27, 'Freedom Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
