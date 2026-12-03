"""Locale rules for Türkiye (TR).

Tax label: KDV; currency: TRY; timezone: Europe/Istanbul.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '06050'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='TR',
    name='Türkiye',
    capital='Ankara',
    region='Asia',
    subregion='Western Asia',
    currency='TRY',
    currency_symbol='₺',
    currency_minor_unit=2,
    date_format='DD.MM.YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='after',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+90',
    postal_pattern='\\d{5}',
    postal_example='06050',
    address_fields=('street', 'postal_code', 'city', 'district'),
    address_example='1 Atatürk Bulvarı, 06050 Ankara, Çankaya',
    measurement='metric',
    languages=('tur',),
    timezone='Europe/Istanbul',
    driving_side='right',
    tax_label='KDV',
    tax_rates=(
        ('standard', 20.0),
        ('reduced', 10.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(4, 23, 'National Sovereignty Day'),
        Holiday(10, 29, 'Republic Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
