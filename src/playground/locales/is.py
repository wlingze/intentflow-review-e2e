"""Locale rules for Iceland (IS).

Tax label: VSK; currency: ISK; timezone: Atlantic/Reykjavik.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '101'
CURRENCY_MINOR_UNIT = 0


LOCALE = Locale(
    code='IS',
    name='Iceland',
    capital='Reykjavik',
    region='Europe',
    subregion='Northern Europe',
    currency='ISK',
    currency_symbol='kr',
    currency_minor_unit=0,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+354',
    postal_pattern='\\d{3}',
    postal_example='101',
    address_fields=('street', 'postal_code', 'city'),
    address_example='Austurvöllur 1, 101 Reykjavík',
    measurement='metric',
    languages=('isl',),
    timezone='Atlantic/Reykjavik',
    driving_side='right',
    tax_label='VSK',
    tax_rates=(
        ('standard', 24.0),
        ('reduced', 11.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(6, 17, 'National Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
