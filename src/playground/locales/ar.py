"""Locale rules for Argentina (AR).

Tax label: IVA; currency: ARS; timezone: America/Argentina/Buenos_Aires.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = 'C1000ABC'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='AR',
    name='Argentina',
    capital='Buenos Aires',
    region='Americas',
    subregion='South America',
    currency='ARS',
    currency_symbol='$',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+54',
    postal_pattern='[A-Z]\\d{4}[A-Z]{3}',
    postal_example='C1000ABC',
    address_fields=('street', 'city', 'province', 'postal_code'),
    address_example='Balcarce 50, Buenos Aires, C1000ABC',
    measurement='metric',
    languages=('grn', 'spa'),
    timezone='America/Argentina/Buenos_Aires',
    driving_side='right',
    tax_label='IVA',
    tax_rates=(
        ('standard', 21.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(5, 25, 'May Revolution'),
        Holiday(7, 9, 'Independence Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
