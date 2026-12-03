"""Shared locale types and formatting helpers."""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal


class PostalCodeError(ValueError):
    """Raised when a value does not match a country's postal pattern."""


@dataclass(frozen=True)
class Holiday:
    """A fixed-date public holiday."""

    month: int
    day: int
    name: str


@dataclass(frozen=True)
class Locale:
    code: str
    name: str
    capital: str
    region: str
    subregion: str
    currency: str
    currency_symbol: str
    currency_minor_unit: int
    date_format: str
    decimal_separator: str
    thousands_separator: str
    currency_position: str
    week_start: int
    weekend_days: tuple[int, ...]
    phone_code: str
    postal_pattern: str
    postal_example: str
    address_fields: tuple[str, ...]
    address_example: str
    measurement: str
    languages: tuple[str, ...]
    timezone: str
    driving_side: str
    tax_label: str
    tax_rates: tuple[tuple[str, float], ...]
    fiscal_year_start: tuple[int, int]
    holidays: tuple[Holiday, ...]

    @property
    def weekend_name(self) -> str:
        names = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
        return "-".join(names[day] for day in self.weekend_days)

    @property
    def standard_tax_rate(self) -> float:
        return self.tax_rates[0][1]

    @property
    def reduced_tax_rate(self) -> float | None:
        return dict(self.tax_rates).get("reduced")

    def postal_code_regex(self) -> re.Pattern[str]:
        return re.compile(rf"^{self.postal_pattern}$")

    def format_postal_code(self, value: str) -> str:
        normalized = value.strip().upper()
        if not self.postal_code_regex().fullmatch(normalized):
            raise PostalCodeError(f"invalid postal code for {self.code}: {value!r}")
        return normalized

    def format_date(self, value: date) -> str:
        return (
            self.date_format.replace("YYYY", f"{value.year:04d}")
            .replace("MM", f"{value.month:02d}")
            .replace("DD", f"{value.day:02d}")
        )

    def format_money(self, amount: float | Decimal | int) -> str:
        value = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        text = f"{value:,.2f}"
        text = text.replace(",", "\x00").replace(".", "\x01")
        text = text.replace("\x00", self.thousands_separator).replace("\x01", self.decimal_separator)
        if self.currency_position == "after":
            return f"{text} {self.currency_symbol}"
        return f"{self.currency_symbol}{text}"

    def is_public_holiday(self, value: date) -> bool:
        return any(holiday.month == value.month and holiday.day == value.day for holiday in self.holidays)

    def is_workday(self, value: date) -> bool:
        return value.weekday() not in self.weekend_days and not self.is_public_holiday(value)


def format_address(locale: Locale, parts: dict[str, str]) -> str:
    missing = [field for field in locale.address_fields if not parts.get(field)]
    if missing:
        raise ValueError(f"missing address fields for {locale.code}: {', '.join(missing)}")
    return ", ".join(parts[field].strip() for field in locale.address_fields)


def tax_for(locale: Locale, amount: float, category: str = "standard") -> float:
    rates = dict(locale.tax_rates)
    if category not in rates:
        raise ValueError(f"unknown tax category for {locale.code}: {category}")
    return round(amount * (1 + rates[category] / 100), 2)
