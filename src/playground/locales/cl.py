"""Locale rules for Chile (CL).

Tax label: IVA; currency: CLP; timezone: America/Santiago.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '8320000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='CL',
    name='Chile',
    capital='Santiago',
    region='Americas',
    subregion='South America',
    currency='CLP',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD-MM-YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+56',
    postal_pattern='\\d{7}',
    postal_example='8320000',
    address_fields=('street', 'city', 'region', 'postal_code'),
    address_example='Moneda 1, Santiago, Región Metropolitana 8320000',
    measurement='metric',
    languages=('spa',),
    timezone='America/Santiago',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 19.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(9, 18, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
