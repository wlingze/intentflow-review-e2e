"""Locale rules for Morocco (MA).

Tax label: TVA; currency: MAD; timezone: Africa/Casablanca.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '10000'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='MA',
    name='Morocco',
    capital='Rabat',
    region='Africa',
    subregion='Northern Africa',
    currency='MAD',
    currency_symbol='د.م.',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+212',
    postal_pattern='\\d{5}',
    postal_example='10000',
    address_fields=('street', 'city', 'postal_code'),
    address_example='1 Avenue Mohammed V, Rabat, 10000',
    measurement='metric',
    languages=('ara', 'ber'),
    timezone='Africa/Casablanca',
    driving_side='right',
    tax_label='TVA',
    tax_rates=(
        ('standard', 20.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 30, 'Throne Day'),
        Holiday(11, 18, 'Independence Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
