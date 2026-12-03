"""Locale rules for Spain (ES).

Tax label: IVA; currency: EUR; timezone: Europe/Madrid.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '28014'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='ES',
    name='Spain',
    capital='Madrid',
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
    phone_code='+34',
    postal_pattern='\\d{5}',
    postal_example='28014',
    address_fields=('street', 'postal_code', 'city', 'province'),
    address_example='Calle de Alcalá 1, 28014 Madrid, Madrid',
    measurement='metric',
    languages=('spa',),
    timezone='Europe/Madrid',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 21.0),
        ('reduced', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(10, 12, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
