from abc import ABC, abstractmethod
import math

class Calculator(ABC):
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

class CalculatorImpl(Calculator):
    def subtract(self, a, b):
        return self.add(a, -b)

    def calculate(self, a, operator, b):
     if operator == '+':
        result = self.add(a, b)
     elif operator == '-':
        result = self.subtract(a, b)
     elif operator == '*':
        result = self.multiply(a, b)
     elif operator == '/':
        result = self.divide(a, b)
     else:
        raise ValueError("Invalid operator")

     print(result)