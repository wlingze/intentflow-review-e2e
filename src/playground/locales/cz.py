"""Locale rules for Czechia (CZ).

Tax label: DPH; currency: CZK; timezone: Europe/Prague.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '110 00'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='CZ',
    name='Czechia',
    capital='Prague',
    region='Europe',
    subregion='Central Europe',
    currency='CZK',
    currency_symbol='Kč',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+420',
    postal_pattern='\\d{3} \\d{2}',
    postal_example='110 00',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Hradčany 1, 110 00 Praha',
    measurement='metric',
    languages=('ces', 'slk'),
    timezone='Europe/Prague',
    driving_side='right',
    tax_label='DPH',
    tax_rates=(
        ('standard', 21.0),
        ('reduced', 12.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(5, 8, 'Victory Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
