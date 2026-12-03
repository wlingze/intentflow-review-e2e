"""Locale rules for Qatar (QA).

Tax label: VAT; currency: QAR; timezone: Asia/Qatar.
"""
from __future__ import annotations

from .base import Holiday, Locale


POSTAL_CODE_EXAMPLE = 'P.O. Box 12345'
CURRENCY_MINOR_UNIT = 2


LOCALE = Locale(
    code='QA',
    name='Qatar',
    capital='Doha',
    region='Asia',
    subregion='Western Asia',
    currency='QAR',
    currency_symbol='ر.ق',
    currency_minor_unit=2,
    date_format='DD/MM/YYYY',
    decimal_separator='.',
    thousands_separator=',',
    currency_position='before',
    week_start=6,
    weekend_days=(4, 5),
    phone_code='+974',
    postal_pattern='P\\.O\\. BOX \\d+',
    postal_example='P.O. Box 12345',
    address_fields=('street', 'district', 'city', 'po_box'),
    address_example='Corniche Street, West Bay, Doha, P.O. Box 12345',
    measurement='metric',
    languages=('ara',),
    timezone='Asia/Qatar',
    driving_side='right',
    tax_label='VAT',
    tax_rates=(
        ('standard', 5.0),
    ),
    fiscal_year_start=(1, 1),
    holidays=(
        Holiday(1, 1, "New Year's Day"),
        Holiday(12, 18, 'National Day'),
        Holiday(12, 19, 'National Day Holiday'),
    ),
)

__all__ = ["CURRENCY_MINOR_UNIT", "LOCALE", "POSTAL_CODE_EXAMPLE"]
