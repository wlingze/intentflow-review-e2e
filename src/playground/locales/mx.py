"""Locale rules for Mexico (MX).

Tax label: IVA; currency: MXN; timezone: America/Mexico_City.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '06000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='MX',
    name='Mexico',
    capital='Mexico City',
    region='Americas',
    subregion='North America',
    currency='MXN',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+52',
    postal_pattern='\\d{5}',
    postal_example='06000',
    address_fields=('street', 'city', 'state', 'postal_code'),
    address_example='Plaza de la Constitución 1, Ciudad de México, CDMX 06000',
    measurement='metric',
    languages=('spa',),
    timezone='America/Mexico_City',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 16.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(9, 16, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
