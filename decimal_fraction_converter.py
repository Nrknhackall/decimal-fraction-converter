"""Convert decimal text to an exact or bounded rational representation."""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation
from fractions import Fraction

MAX_DECIMAL_DIGITS = 10_000
MAX_ADJUSTED_EXPONENT = 10_000


def decimal_to_fraction(value: str, max_denominator: int | None = None) -> Fraction:
    """Parse decimal text without binary-float rounding and reduce it."""
    if max_denominator is not None and max_denominator < 1:
        raise ValueError("max denominator must be at least 1")
    try:
        decimal = Decimal(value)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"invalid decimal: {value!r}") from exc
    if not decimal.is_finite():
        raise ValueError("decimal must be finite")
    if len(decimal.as_tuple().digits) > MAX_DECIMAL_DIGITS or abs(decimal.adjusted()) > MAX_ADJUSTED_EXPONENT:
        raise ValueError("decimal exceeds the supported size (10,000 significant digits or decimal exponent)")
    result = Fraction(decimal)
    return result.limit_denominator(max_denominator) if max_denominator else result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Convert decimal text to a reduced fraction.")
    parser.add_argument("decimal", help="finite decimal text, for example 0.125")
    parser.add_argument("--max-denominator", type=int, help="approximate with a denominator no larger than this")
    args = parser.parse_args(argv)
    try:
        fraction = decimal_to_fraction(args.decimal, args.max_denominator)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"ok": True, "input": args.decimal, "numerator": fraction.numerator,
                      "denominator": fraction.denominator, "fraction": str(fraction),
                      "approximate": args.max_denominator is not None}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
