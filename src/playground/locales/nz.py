"""Locale rules for New Zealand (NZ).

Tax label: GST; currency: NZD; timezone: Pacific/Auckland.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '6011'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='NZ',
    name='New Zealand',
    capital='Wellington',
    region='Oceania',
    subregion='Australia and New Zealand',
    currency='NZD',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+64',
    postal_pattern='\\d{4}',
    postal_example='6011',
    address_fields=('street', 'suburb', 'city', 'postal_code'),
    address_example='1 Lambton Quay, Wellington, Wellington, 6011',
    measurement='metric',
    languages=('eng', 'mri', 'nzs'),
    timezone='Pacific/Auckland',
    driving_side='left',
    tax_label='GST',
    tax_rates=(
        ('standard', 15.0),
    ),
    fiscal_year_start=(4, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(2, 6, 'Waitangi Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
