import unittest
from abc import ABC, abstractmethod

class Calculator(ABC):
    @abstractmethod
    def calculate(self, operation, a, b):
        pass

class CalculatorImpl(Calculator):
    def calculate(self, operation, a, b):
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b != 0:
                return a / b
            else:
                raise ValueError("Cannot divide by zero")

class CalculatorRepository:
    def __init__(self):
        self.calculator = CalculatorImpl()

    def perform_calculation(self, operation, a, b):
        result = self.calculator.calculate(operation, a, b)
        return result

class TestCalculatorRepository(unittest.TestCase):
    def setUp(self):
        self.calc_repo = CalculatorRepository()

    def test_addition(self):
        result = self.calc_repo.perform_calculation("add", 10, 5)
        self.assertEqual(result, 15)

    def test_subtraction(self):
        result = self.calc_repo.perform_calculation("subtract", 10, 5)
        self.assertEqual(result, 5)

    def test_multiplication(self):
        result = self.calc_repo.perform_calculation("multiply", 10, 5)
        self.assertEqual(result, 50)

    def test_division(self):
        result = self.calc_repo.perform_calculation("divide", 10, 2)
        self.assertEqual(result, 5.0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc_repo.perform_calculation("divide", 10, 0)

if __name__ == "__main__":
    unittest.main()