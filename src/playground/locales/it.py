"""Locale rules for Italy (IT).

Tax label: IVA; currency: EUR; timezone: Europe/Rome.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '00184'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='IT',
    name='Italy',
    capital='Rome',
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
    phone_code='+39',
    postal_pattern='\\d{5}',
    postal_example='00184',
    address_fields=('street', 'postal_code', 'city', 'province'),
    address_example='Piazza del Colosseo 1, 00184 Roma, RM',
    measurement='metric',
    languages=('ita',),
    timezone='Europe/Rome',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 22.0),
        ('reduced', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 25, 'Liberation Day'),
        Holiday(6, 2, 'Republic Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
