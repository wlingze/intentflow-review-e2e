"""Locale rules for Romania (RO).

Tax label: TVA; currency: RON; timezone: Europe/Bucharest.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '050011'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='RO',
    name='Romania',
    capital='Bucharest',
    region='Europe',
    subregion='Southeast Europe',
    currency='RON',
    currency_symbol='lei',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+40',
    postal_pattern='\\d{6}',
    postal_example='050011',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Palatul Cotroceni, 050011 București',
    measurement='metric',
    languages=('ron',),
    timezone='Europe/Bucharest',
    driving_side='right',
    tax_label='TVA',
    tax_rates=(
        ('standard', 19.0),
        ('reduced', 9.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(12, 1, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
