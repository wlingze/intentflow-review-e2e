"""Locale rules for Colombia (CO).

Tax label: IVA; currency: COP; timezone: America/Bogota.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '111511'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='CO',
    name='Colombia',
    capital='Bogotá',
    region='Americas',
    subregion='South America',
    currency='COP',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+57',
    postal_pattern='\\d{6}',
    postal_example='111511',
    address_fields=('street', 'city', 'department', 'postal_code'),
    address_example='Carrera 8 #10-65, Bogotá, Cundinamarca 111511',
    measurement='metric',
    languages=('spa',),
    timezone='America/Bogota',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 19.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 20, 'Independence Day'),
        Holiday(8, 7, 'Battle of Boyacá'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
