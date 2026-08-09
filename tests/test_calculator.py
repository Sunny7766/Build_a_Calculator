from unittest import TestCase
import math
from core.calculator import Calculator, CalculatorImpl
import io
import sys

class TestCalculator(TestCase):
    def test_add(self):
        calculator = Calculator()
        self.assertEqual(calculator.add(5, 3), 8)

    def test_subtract(self):
        calculator = CalculatorImpl()
        self.assertEqual(calculator.subtract(7, 2), 5)

    def test_multiply(self):
        calculator = Calculator()
        self.assertEqual(calculator.multiply(4, 6), 24)

    def test_divide(self):
        calculator = CalculatorImpl()
        self.assertEqual(calculator.divide(10, 2), 5)
        with self.assertRaises(ValueError):
            calculator.divide(10, 0)

    def test_calculate(self):
        old_stdout = sys.stdout
        try:
            sys.stdout = io.StringIO()
            calculator = CalculatorImpl()
            calculator.calculate(10, '+', 2)
            result = sys.stdout.getvalue().strip()
            self.assertEqual(result, '12')
        finally:
            sys.stdout = old_stdout