"""Locale rules for Indonesia (ID).

Tax label: PPN; currency: IDR; timezone: Asia/Jakarta.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '10110'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='ID',
    name='Indonesia',
    capital='Jakarta',
    region='Asia',
    subregion='South-Eastern Asia',
    currency='IDR',
    currency_symbol='Rp',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+62',
    postal_pattern='\\d{5}',
    postal_example='10110',
    address_fields=('street', 'village', 'district', 'city', 'postal_code'),
    address_example='1 Jalan Medan Merdeka, Gambir, Gambir, Jakarta, 10110',
    measurement='metric',
    languages=('ind',),
    timezone='Asia/Jakarta',
    driving_side='right',
    tax_label='PPN',
    tax_rates=(
        ('standard', 11.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(8, 17, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
