import unittest
from fractions import Fraction

from decimal_fraction_converter import decimal_to_fraction


class DecimalFractionTests(unittest.TestCase):
    def test_exact_decimal(self):
        self.assertEqual(decimal_to_fraction("0.125"), Fraction(1, 8))

    def test_reduces_integer(self):
        self.assertEqual(decimal_to_fraction("42.0"), Fraction(42, 1))

    def test_negative_decimal(self):
        self.assertEqual(decimal_to_fraction("-2.75"), Fraction(-11, 4))

    def test_scientific_notation(self):
        self.assertEqual(decimal_to_fraction("1.2e-3"), Fraction(3, 2500))

    def test_leading_plus(self):
        self.assertEqual(decimal_to_fraction("+0.5"), Fraction(1, 2))

    def test_rounding_is_not_binary_float_based(self):
        self.assertEqual(decimal_to_fraction("0.1"), Fraction(1, 10))

    def test_max_denominator_approximation(self):
        self.assertEqual(decimal_to_fraction("0.333333", 10), Fraction(1, 3))

    def test_exact_when_limit_not_needed(self):
        self.assertEqual(decimal_to_fraction("0.125", 100), Fraction(1, 8))

    def test_denominator_limit(self):
        self.assertLessEqual(decimal_to_fraction("0.123456", 7).denominator, 7)

    def test_rejects_zero_denominator_limit(self):
        with self.assertRaises(ValueError):
            decimal_to_fraction("0.5", 0)

    def test_rejects_invalid_decimal(self):
        with self.assertRaises(ValueError):
            decimal_to_fraction("one half")

    def test_rejects_non_finite(self):
        for value in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                decimal_to_fraction(value)

    def test_rejects_extreme_exponents_before_fraction_expansion(self):
        for value in ("1e1000000", "1e-1000000"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "supported size"):
                decimal_to_fraction(value)

    def test_rejects_excessive_significant_digits(self):
        value = "0." + "1" * 10_001
        with self.assertRaisesRegex(ValueError, "supported size"):
            decimal_to_fraction(value)


if __name__ == "__main__":
    unittest.main()
