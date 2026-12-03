# Locale rules

This package contains one module per country for the large-diff review
scenario. Each module holds a `Locale` record with:

- ISO code, capital, region, currency, and languages
- date, number, and currency formatting rules
- postal-code pattern and example
- address field order and example
- weekend, workday, and fixed public holidays
- standard and reduced tax rates
- fiscal-year start

The shared `base.py` contains the `Locale` and `Holiday` types plus the
formatting and validation helpers. `__init__.py` loads every module and
exposes `get_locale` and `all_locales`.

## Run the smoke tests

```sh
PYTHONPATH=src python3 -m unittest discover -s src/playground/locales/tests
```

The dataset is illustrative test data. It is not a substitute for a tax or
postal-code service.
