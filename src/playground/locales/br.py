"""Locale rules for Brazil (BR).

Tax label: ICMS; currency: BRL; timezone: America/Sao_Paulo.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '70150-900'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='BR',
    name='Brazil',
    capital='Brasília',
    region='Americas',
    subregion='South America',
    currency='BRL',
    currency_symbol='R$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+55',
    postal_pattern='\\d{5}-\\d{3}',
    postal_example='70150-900',
    address_fields=('street', 'district', 'city', 'state', 'postal_code'),
    address_example='Praça dos Três Poderes 1, Brasília, DF 70150-900',
    measurement='metric',
    languages=('por',),
    timezone='America/Sao_Paulo',
    driving_side='right',
    tax_label='ICMS',
    tax_rates=(
        ('standard', 17.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(9, 7, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
