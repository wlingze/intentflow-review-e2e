"""Locale rules for Ghana (GH).

Tax label: VAT; currency: GHS; timezone: Africa/Accra.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '00233'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='GH',
    name='Ghana',
    capital='Accra',
    region='Africa',
    subregion='Western Africa',
    currency='GHS',
    currency_symbol='₵',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+233',
    postal_pattern='\\d{5}',
    postal_example='00233',
    address_fields=('street', 'city', 'region', 'postal_code'),
    address_example='1 Jubilee House, Accra, Greater Accra, 00233',
    measurement='metric',
    languages=('eng',),
    timezone='Africa/Accra',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 15.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(3, 6, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
