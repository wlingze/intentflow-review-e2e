"""Locale rules for Belgium (BE).

Tax label: BTW; currency: EUR; timezone: Europe/Brussels.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '1000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='BE',
    name='Belgium',
    capital='Brussels',
    region='Europe',
    subregion='Western Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+32',
    postal_pattern='\\d{4}',
    postal_example='1000',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Rue de la Loi 16, 1000 Bruxelles',
    measurement='metric',
    languages=('deu', 'fra', 'nld'),
    timezone='Europe/Brussels',
    driving_side='right',
    tax_label='BTW',
    tax_rates=(
        ('standard', 21.0),
        ('reduced', 6.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 21, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
