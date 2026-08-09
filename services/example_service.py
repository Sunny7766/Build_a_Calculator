import re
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

class CalculatorService:
    def __init__(self):
        self.calculator = CalculatorImpl()

    def calculate(self, operation, a, b):
        result = self.calculator.calculate(operation, a, b)
        return result

def main():
    calculator_service = CalculatorService()
    num1 = 10
    num2 = 5
    result_add = calculator_service.calculate("add", num1, num2)
    print(f"{num1} + {num2} = {result_add}")
    result_subtract = calculator_service.calculate("subtract", num1, num2)
    print(f"{num1} - {num2} = {result_subtract}")
    result_multiply = calculator_service.calculate("multiply", num1, num2)
    print(f"{num1} * {num2} = {result_multiply}")
    try:
        result_divide = calculator_service.calculate("divide", num1, num2)
        print(f"{num1} / {num2} = {result_divide}")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()