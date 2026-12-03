"""Locale rules for Russia (RU).

Tax label: НДС; currency: RUB; timezone: Europe/Moscow.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '101000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='RU',
    name='Russia',
    capital='Moscow',
    region='Europe',
    subregion='Eastern Europe',
    currency='RUB',
    currency_symbol='₽',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator=' ',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+7',
    postal_pattern='\\d{6}',
    postal_example='101000',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Red Square 1, 101000 Moscow',
    measurement='metric',
    languages=('rus',),
    timezone='Europe/Moscow',
    driving_side='right',
    tax_label='НДС',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(5, 9, 'Victory Day'),
        Holiday(6, 12, 'Russia Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
