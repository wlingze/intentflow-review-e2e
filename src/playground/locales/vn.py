"""Locale rules for Vietnam (VN).

Tax label: VAT; currency: VND; timezone: Asia/Ho_Chi_Minh.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '100000'
CURRENCY_MINOR_UNIT = 0


LOCALE = Locale(
    code='VN',
    name='Vietnam',
    capital='Hanoi',
    region='Asia',
    subregion='South-Eastern Asia',
    currency='VND',
    currency_symbol='₫',
    currency_minor_unit=0,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+84',
    postal_pattern='\\d{5,6}',
    postal_example='100000',
    address_fields=('street', 'ward', 'district', 'province', 'postal_code'),
    address_example='1 Ba Dinh Square, Ba Dinh, Ba Dinh, Hanoi, 100000',
    measurement='metric',
    languages=('vie',),
    timezone='Asia/Ho_Chi_Minh',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 10.0),
        ('reduced', 5.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(9, 2, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
