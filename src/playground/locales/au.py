"""Locale rules for Australia (AU).

Tax label: GST; currency: AUD; timezone: Australia/Sydney.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '2600'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='AU',
    name='Australia',
    capital='Canberra',
    region='Oceania',
    subregion='Australia and New Zealand',
    currency='AUD',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+61',
    postal_pattern='\\d{4}',
    postal_example='2600',
    address_fields=('street', 'suburb', 'state', 'postal_code'),
    address_example='1 Parliament Drive, Canberra, ACT 2600',
    measurement='metric',
    languages=('eng',),
    timezone='Australia/Sydney',
    driving_side='left',
    tax_label='GST',
    tax_rates=(
        ('standard', 10.0),
    ),
    fiscal_year_start=(7, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(1, 26, 'Australia Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
