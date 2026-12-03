"""Locale rules for France (FR).

Tax label: TVA; currency: EUR; timezone: Europe/Paris.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '75008'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='FR',
    name='France',
    capital='Paris',
    region='Europe',
    subregion='Western Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+33',
    postal_pattern='\\d{5}',
    postal_example='75008',
    address_fields=('street', 'postal_code', 'city'),
    address_example='55 Rue du Faubourg Saint-Honoré, 75008 Paris',
    measurement='metric',
    languages=('fra',),
    timezone='Europe/Paris',
    driving_side='right',
    tax_label='TVA',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 5.5),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 14, 'Bastille Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
