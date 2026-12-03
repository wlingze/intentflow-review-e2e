"""Locale rules for Kenya (KE).

Tax label: VAT; currency: KES; timezone: Africa/Nairobi.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '00100'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='KE',
    name='Kenya',
    capital='Nairobi',
    region='Africa',
    subregion='Eastern Africa',
    currency='KES',
    currency_symbol='Sh',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+254',
    postal_pattern='\\d{5}',
    postal_example='00100',
    address_fields=('street', 'city', 'postal_code'),
    address_example='1 State House Road, Nairobi, 00100',
    measurement='metric',
    languages=('eng', 'swa'),
    timezone='Africa/Nairobi',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 16.0),
    ),
    fiscal_year_start=(7, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(6, 1, 'Madaraka Day'),
        Holiday(12, 12, 'Jamhuri Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
