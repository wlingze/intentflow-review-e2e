"""Locale rules for Malaysia (MY).

Tax label: SST; currency: MYR; timezone: Asia/Kuala_Lumpur.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '50050'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='MY',
    name='Malaysia',
    capital='Kuala Lumpur',
    region='Asia',
    subregion='South-Eastern Asia',
    currency='MYR',
    currency_symbol='RM',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+60',
    postal_pattern='\\d{5}',
    postal_example='50050',
    address_fields=('street', 'city', 'state', 'postal_code'),
    address_example='1 Jalan Raja, Kuala Lumpur, Wilayah Persekutuan, 50050',
    measurement='metric',
    languages=('eng', 'msa'),
    timezone='Asia/Kuala_Lumpur',
    driving_side='right',
    tax_label='SST',
    tax_rates=(
        ('standard', 8.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(8, 31, 'National Day'),
        Holiday(9, 16, 'Malaysia Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
