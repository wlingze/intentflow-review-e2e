"""Locale rules for Portugal (PT).

Tax label: IVA; currency: EUR; timezone: Europe/Lisbon.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1100-148'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='PT',
    name='Portugal',
    capital='Lisbon',
    region='Europe',
    subregion='Southern Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+351',
    postal_pattern='\\d{4}-\\d{3}',
    postal_example='1100-148',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Praça do Comércio 1, 1100-148 Lisboa',
    measurement='metric',
    languages=('por',),
    timezone='Europe/Lisbon',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 23.0),
        ('reduced', 6.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 25, 'Freedom Day'),
        Holiday(6, 10, 'Portugal Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
