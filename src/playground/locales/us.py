"""Locale rules for United States (US).

Tax label: Sales tax; currency: USD; timezone: America/New_York.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '20500'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='US',
    name='United States',
    capital='Washington D.C.',
    region='Americas',
    subregion='North America',
    currency='USD',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='MM/DD/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=6,
    weekend_days=(5, 6),
    phone_code='+1',
    postal_pattern='\\d{5}(-\\d{4})?',
    postal_example='20500',
    address_fields=('street', 'city', 'state', 'postal_code'),
    address_example='1600 Pennsylvania Ave NW, Washington, DC 20500',
    measurement='imperial',
    languages=('eng',),
    timezone='America/New_York',
    driving_side='right',
    tax_label='Sales tax',
    tax_rates=(
        ('standard', 0.0),
    ),
    fiscal_year_start=(10, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 4, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
