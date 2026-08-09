import unittest
from abc import ABC, abstractmethod
import re
from services.example_service import CalculatorService

class TestCalculatorService(unittest.TestCase):
    def setUp(self):
        self.calc_service = CalculatorService()

    def test_addition(self):
        result = self.calc_service.calculate("add", 10, 5)
        self.assertEqual(result, 15)

    def test_subtraction(self):
        result = self.calc_service.calculate("subtract", 10, 5)
        self.assertEqual(result, 5)

    def test_multiplication(self):
        result = self.calc_service.calculate("multiply", 10, 5)
        self.assertEqual(result, 50)

    def test_division(self):
        result = self.calc_service.calculate("divide", 10, 2)
        self.assertEqual(result, 5.0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc_service.calculate("divide", 10, 0)

def main():
    unittest.main(argv=["first-arg-is-ignored"])

if __name__ == "__main__":
    main()