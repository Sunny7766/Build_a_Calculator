import math
from calculator_service import CalculatorService

class CalculatorRepository:
    def __init__(self):
        self.calculator_service = CalculatorService()

    def get_result(self, operation, num1, num2):
        if operation == "add":
            return self.calculator_service.add(num1, num2)
        elif operation == "subtract":
            return self.calculator_service.subtract(num1, num2)
        elif operation == "multiply":
            return self.calculator_service.multiply(num1, num2)
        elif operation == "divide":
            try:
                return self.calculator_service.divide(num1, num2)
            except ValueError as e:
                print(e)
                return None