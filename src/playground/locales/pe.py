"""Locale rules for Peru (PE).

Tax label: IGV; currency: PEN; timezone: America/Lima.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = '15001'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='PE',
    name='Peru',
    capital='Lima',
    region='Americas',
    subregion='South America',
    currency='PEN',
    currency_symbol='S/.',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator=',',
    thousands_separator='.',
    currency_position='before',
    week_start=0,
    weekend_days=(5, 6),
    phone_code='+51',
    postal_pattern='\\d{5}',
    postal_example='15001',
    address_fields=('street', 'district', 'city', 'postal_code'),
    address_example='Jr. de la Unión 1, Lima, Lima 15001',
    measurement='metric',
    languages=('aym', 'que', 'spa'),
    timezone='America/Lima',
    driving_side='right',
    tax_label='IGV',
    tax_rates=(
        ('standard', 18.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(7, 28, 'Independence Day'),
        Holiday(12, 25, 'Christmas Day'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
