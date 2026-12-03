"""Locale rules for Greece (GR).

Tax label: ΦΠΑ; currency: EUR; timezone: Europe/Athens.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '105 57'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='GR',
    name='Greece',
    capital='Athens',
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
    phone_code='+30',
    postal_pattern='\\d{3} \\d{2}',
    postal_example='105 57',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Syntagma Square 1, 105 57 Athina',
    measurement='metric',
    languages=('ell',),
    timezone='Europe/Athens',
    driving_side='right',
    tax_label='ΦΠΑ',
    tax_rates=(
        ('standard', 24.0),
        ('reduced', 13.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(3, 25, 'Independence Day'),
        Holiday(10, 28, 'Ochi Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
