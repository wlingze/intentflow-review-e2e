"""Locale rules for Sweden (SE).

Tax label: Moms; currency: SEK; timezone: Europe/Stockholm.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '103 33'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='SE',
    name='Sweden',
    capital='Stockholm',
    region='Europe',
    subregion='Northern Europe',
    currency='SEK',
    currency_symbol='kr',
    currency_minor_unit=2,
    date_format='YYYY-MM-DD',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+46',
    postal_pattern='\\d{3} \\d{2}',
    postal_example='103 33',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Rosenbad 1, 103 33 Stockholm',
    measurement='metric',
    languages=('swe',),
    timezone='Europe/Stockholm',
    driving_side='right',
    tax_label='Moms',
    tax_rates=(
        ('standard', 25.0),
        ('reduced', 12.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(6, 6, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
