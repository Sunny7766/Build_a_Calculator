from core.calculator import Calculator
import json
import sys

def main():
    calculator = Calculator()
    print(json.dumps({
        "add": calculator.add(5, 3),
        "subtract": calculator.subtract(7, 2),
        "multiply": calculator.multiply(4, 6),
        "divide": calculator.divide(10, 2)
    }))

if __name__ == "__main__":
    main()

import math

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        else:
            return a / b