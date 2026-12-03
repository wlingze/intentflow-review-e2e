"""Locale rules for Norway (NO).

Tax label: MVA; currency: NOK; timezone: Europe/Oslo.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '0030'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='NO',
    name='Norway',
    capital='Oslo',
    region='Europe',
    subregion='Northern Europe',
    currency='NOK',
    currency_symbol='kr',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+47',
    postal_pattern='\\d{4}',
    postal_example='0030',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Slottsplassen 1, 0030 Oslo',
    measurement='metric',
    languages=('nno', 'nob', 'smi'),
    timezone='Europe/Oslo',
    driving_side='right',
    tax_label='MVA',
    tax_rates=(
        ('standard', 25.0),
        ('reduced', 15.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(5, 17, 'Constitution Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
