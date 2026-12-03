"""Locale rules for Singapore (SG).

Tax label: GST; currency: SGD; timezone: Asia/Singapore.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '238823'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='SG',
    name='Singapore',
    capital='Singapore',
    region='Asia',
    subregion='South-Eastern Asia',
    currency='SGD',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+65',
    postal_pattern='\\d{6}',
    postal_example='238823',
    address_fields=('street', 'city', 'postal_code'),
    address_example='1 Orchard Road, Singapore, 238823',
    measurement='metric',
    languages=('eng', 'msa', 'tam', 'zho'),
    timezone='Asia/Singapore',
    driving_side='right',
    tax_label='GST',
    tax_rates=(
        ('standard', 9.0),
    ),
    fiscal_year_start=(4, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(8, 9, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
