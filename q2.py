import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

def power(a, b):
    return a ** b

def sqrt(a):
    if a < 0:
        return "Error! Cannot take square root of a negative number."
    return math.sqrt(a)

def calculator():
    print("========== Python Calculator ==========")
    print("Select an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Square Root (√)")
    print("7. Exit")

    while True:
        choice = input("\nEnter your choice (1-7): ")

        if choice == '7':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4', '5' ,]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue

            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {num1} × {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"Result: {num1} ÷ {num2} = {divide(num1, num2)}")
            elif choice == '5':
                print(f"Result: {num1} ^ {num2} = {power(num1, num2)}")

        elif choice == '6':
            try:
                num = float(input("Enter number: "))
            except ValueError:
                print("Invalid input! Please enter a valid number.")
                continue

            print(f"Result: √{num} = {sqrt(num)}")

        else:
            print("Invalid choice! Please select a number between 1 and 7.")

if __name__ == "__main__":
    calculator()
