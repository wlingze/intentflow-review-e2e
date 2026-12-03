"""Locale rules for Ethiopia (ET).

Tax label: VAT; currency: ETB; timezone: Africa/Addis_Ababa.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='ET',
    name='Ethiopia',
    capital='Addis Ababa',
    region='Africa',
    subregion='Eastern Africa',
    currency='ETB',
    currency_symbol='Br',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+251',
    postal_pattern='\\d{4}',
    postal_example='1000',
    address_fields=('street', 'city', 'postal_code'),
    address_example='1 Menelik II Avenue, Addis Ababa, 1000',
    measurement='metric',
    languages=('amh',),
    timezone='Africa/Addis_Ababa',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 15.0),
    ),
    fiscal_year_start=(7, 8),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(5, 28, 'Derg Downfall Day'),
        Holiday(9, 11, 'Ethiopian New Year'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
