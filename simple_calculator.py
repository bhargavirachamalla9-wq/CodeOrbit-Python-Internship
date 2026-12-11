# Simple Calculator - CodeOrbit Tech Python Internship Task 1

def calculator():
    print("===== SIMPLE CALCULATOR =====")
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        choice = input("Enter your choice (1/2/3/4): ")

        if choice == "1":
            print("Result:", num1 + num2)
        elif choice == "2":
            print("Result:", num1 - num2)
        elif choice == "3":
            print("Result:", num1 * num2)
        elif choice == "4":
            try:
                result = num1 / num2
                print("Result:", result)
            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.")
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

if __name__ == "__main__":
    calculator()
