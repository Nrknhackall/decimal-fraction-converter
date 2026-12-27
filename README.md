# Decimal Fraction Converter

Convert decimal text to a reduced fraction using exact decimal parsing. Optional denominator limits produce a rational approximation without converting through binary floating point.

## Requirements

- Python 3.11 or later
- No third-party packages or network access

## Usage

```powershell
py decimal_fraction_converter.py 0.125
py decimal_fraction_converter.py 0.333333 --max-denominator 10
```

The JSON result includes numerator, denominator, and a fraction string. Without `--max-denominator`, the decimal value is represented exactly. The limit must be a positive integer. Invalid or non-finite values return exit code `2`.

To keep exact fraction construction and JSON output bounded, values may contain at most 10,000 significant digits and their adjusted decimal exponent must be between `-10000` and `10000`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
