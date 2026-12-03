"""Locale rules for Nigeria (NG).

Tax label: VAT; currency: NGN; timezone: Africa/Lagos.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '900001'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='NG',
    name='Nigeria',
    capital='Abuja',
    region='Africa',
    subregion='Western Africa',
    currency='NGN',
    currency_symbol='₦',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+234',
    postal_pattern='\\d{6}',
    postal_example='900001',
    address_fields=('street', 'city', 'state', 'postal_code'),
    address_example='1 Aso Rock, Abuja, FCT 900001',
    measurement='metric',
    languages=('eng',),
    timezone='Africa/Lagos',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 7.5),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(10, 1, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
