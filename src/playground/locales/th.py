"""Locale rules for Thailand (TH).

Tax label: VAT; currency: THB; timezone: Asia/Bangkok.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '10200'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='TH',
    name='Thailand',
    capital='Bangkok',
    region='Asia',
    subregion='South-Eastern Asia',
    currency='THB',
    currency_symbol='฿',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+66',
    postal_pattern='\\d{5}',
    postal_example='10200',
    address_fields=('street', 'subdistrict', 'district', 'province', 'postal_code'),
    address_example='1 Ratchadamnoen Avenue, Phra Nakhon, Phra Nakhon, Bangkok, 10200',
    measurement='metric',
    languages=('tha',),
    timezone='Asia/Bangkok',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 7.0),
    ),
    fiscal_year_start=(10, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 13, 'Songkran'),
        Holiday(12, 5, "Father's Day"),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
