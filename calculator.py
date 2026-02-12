# calculator.py
# A simple command-line calculator supporting basic arithmetic operations: addition, subtraction, multiplication, and division.

def add(x, y):
    """Adds two numbers."""
    return x + y

def subtract(x, y):
    """Subtracts the second number from the first."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers."""
    return x * y

def divide(x, y):
    """Divides the first number by the second. Handles division by zero."""
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def main():
    print("Welcome to the Command-Line Calculator!")
    print("Supported operations: + (addition), - (subtraction), * (multiplication), / (division)")
    print("Enter 'exit' at any prompt to quit.\n")

    while True:
        # Get first number
        num1_input = input("Enter the first number: ").strip()
        if num1_input.lower() == 'exit':
            break
        try:
            num1 = float(num1_input)
        except ValueError:
            print("Invalid input. Please enter a number or 'exit'.\n")
            continue

        # Get operation
        operation = input("Enter the operation (+, -, *, /): ").strip()
        if operation.lower() == 'exit':
            break
        if operation not in ['+', '-', '*', '/']:
            print("Invalid operation. Please enter one of: +, -, *, /\n")
            continue

        # Get second number
        num2_input = input("Enter the second number: ").strip()
        if num2_input.lower() == 'exit':
            break
        try:
            num2 = float(num2_input)
        except ValueError:
            print("Invalid input. Please enter a number or 'exit'.\n")
            continue

        # Perform calculation
        try:
            if operation == '+':
                result = add(num1, num2)
            elif operation == '-':
                result = subtract(num1, num2)
            elif operation == '*':
                result = multiply(num1, num2)
            elif operation == '/':
                result = divide(num1, num2)
            print(f"Result: {result}\n")
        except ValueError as e:
            print(f"Error: {e}\n")

    print("Thank you for using the calculator. Goodbye!")

if __name__ == "__main__":
    main()