"""Locale rules for 60 countries used by the review playground."""
from __future__ import annotations

from importlib import import_module

from .base import Holiday, Locale, PostalCodeError, format_address, tax_for

CODES = ('US', 'CA', 'MX', 'BR', 'AR', 'CL', 'CO', 'PE', 'GB', 'IE', 'FR', 'DE', 'IT', 'ES', 'PT', 'NL', 'BE', 'CH', 'AT', 'SE', 'NO', 'DK', 'FI', 'IS', 'PL', 'CZ', 'SK', 'HU', 'RO', 'BG', 'GR', 'TR', 'RU', 'UA', 'ZA', 'NG', 'KE', 'EG', 'MA', 'GH', 'ET', 'SA', 'AE', 'QA', 'IL', 'IN', 'PK', 'BD', 'LK', 'CN', 'JP', 'KR', 'SG', 'MY', 'TH', 'VN', 'ID', 'PH', 'AU', 'NZ',)
_MODULES = {code: import_module(f".{code.lower()}", __name__) for code in CODES}
LOCALES: dict[str, Locale] = {code: module.LOCALE for code, module in _MODULES.items()}

def get_locale(code: str) -> Locale | None:
    """Return a locale by its ISO 3166-1 alpha-2 code."""
    return LOCALES.get(code.strip().upper())

def all_locales() -> tuple[Locale, ...]:
    """Return every locale in the stable display order."""
    return tuple(LOCALES[code] for code in CODES)

__all__ = ["CODES", "Holiday", "LOCALES", "Locale", "PostalCodeError", "all_locales", "format_address", "get_locale", "tax_for"]
