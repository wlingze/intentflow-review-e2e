"""Locale rules for United Arab Emirates (AE).

Tax label: VAT; currency: AED; timezone: Asia/Dubai.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = 'P.O. Box 12345'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='AE',
    name='United Arab Emirates',
    capital='Abu Dhabi',
    region='Asia',
    subregion='Western Asia',
    currency='AED',
    currency_symbol='د.إ',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=6,
    weekend_days=(4, 5),
    phone_code='+971',
    postal_pattern='P\\.O\\. BOX \\d+',
    postal_example='P.O. Box 12345',
    address_fields=('street', 'district', 'emirate', 'po_box'),
    address_example='Sheikh Zayed Road, Dubai, Dubai, P.O. Box 12345',
    measurement='metric',
    languages=('ara',),
    timezone='Asia/Dubai',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 5.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(12, 2, 'National Day'),
        Holiday(12, 3, 'National Day Holiday'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
