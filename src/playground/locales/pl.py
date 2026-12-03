"""Locale rules for Poland (PL).

Tax label: VAT; currency: PLN; timezone: Europe/Warsaw.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '00-001'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='PL',
    name='Poland',
    capital='Warsaw',
    region='Europe',
    subregion='Central Europe',
    currency='PLN',
    currency_symbol='zł',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+48',
    postal_pattern='\\d{2}-\\d{3}',
    postal_example='00-001',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Krakowskie Przedmieście 1, 00-001 Warszawa',
    measurement='metric',
    languages=('pol',),
    timezone='Europe/Warsaw',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 23.0),
        ('reduced', 8.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(5, 3, 'Constitution Day'),
        Holiday(11, 11, 'Independence Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
