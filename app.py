import sys
from calculator_service import CalculatorService
from config import Config

class App:
    def __init__(self):
        self.config = Config()
        self.calculator_service = CalculatorService()

    def run(self):
        while True:
            print("\n1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                result = self.calculator_service.add(num1, num2)
                print(f"Result: {result}")

            elif choice == "2":
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                result = self.calculator_service.subtract(num1, num2)
                print(f"Result: {result}")

            elif choice == "3":
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                result = self.calculator_service.multiply(num1, num2)
                print(f"Result: {result}")

            elif choice == "4":
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if num2 != 0:
                    result = self.calculator_service.divide(num1, num2)
                    print(f"Result: {result}")
                else:
                    print("Error: Division by zero")

            elif choice == "5":
                sys.exit(0)

if __name__ == "__main__":
    app = App()
    app.run()