"""Locale rules for Sri Lanka (LK).

Tax label: VAT; currency: LKR; timezone: Asia/Colombo.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '00100'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='LK',
    name='Sri Lanka',
    capital='Colombo',
    region='Asia',
    subregion='Southern Asia',
    currency='LKR',
    currency_symbol='Rs රු',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+94',
    postal_pattern='\\d{5}',
    postal_example='00100',
    address_fields=('street', 'city', 'district', 'postal_code'),
    address_example='1 Galle Face, Colombo, Colombo, 00100',
    measurement='metric',
    languages=('sin', 'tam'),
    timezone='Asia/Colombo',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 18.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(2, 4, 'Independence Day'),
        Holiday(4, 14, 'Sinhala and Tamil New Year'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
