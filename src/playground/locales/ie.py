"""Locale rules for Ireland (IE).

Tax label: VAT; currency: EUR; timezone: Europe/Dublin.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = 'D02 X285'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='IE',
    name='Ireland',
    capital='Dublin',
    region='Europe',
    subregion='Northern Europe',
    currency='EUR',
    currency_symbol='€',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+353',
    postal_pattern='[A-Z]\\d{2} [A-Z0-9]{4}',
    postal_example='D02 X285',
    address_fields=('street', 'city', 'county', 'postal_code'),
    address_example='Leinster House, Dublin, Dublin, D02 X285',
    measurement='metric',
    languages=('eng', 'gle'),
    timezone='Europe/Dublin',
    driving_side='left',
    tax_label='VAT',
    tax_rates=(
        ('standard', 23.0),
        ('reduced', 13.5),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(3, 17, "St Patrick's Day"),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
