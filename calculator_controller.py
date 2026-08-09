from calculator_service import CalculatorService
from calculator_repository import CalculatorRepository

class CalculatorController:
    def __init__(self):
        self.service = CalculatorService()
        self.repository = CalculatorRepository()

    def calculate(self, a, b):
        result = self.service.calculate(a, b)
        return self.repository.save_result(result)

    def run(self):
        result = self.calculate(10, 5)
        print(json.dumps(result))