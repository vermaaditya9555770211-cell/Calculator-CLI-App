

# Function for Addition
def add(a, b):
    return a + b

# Function for Subtraction
def subtract(a, b):
    return a - b

# Function for Multiplication
def multiply(a, b):
    return a * b

# Function for Division
def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


# Main Program
while True:
    print("\n==============================")
    print("      CALCULATOR MENU")
    print("==============================")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # Exit
    if choice == "5":
        print("\nThank you for using Calculator!")
        break

    # Check valid choice
    elif choice in ("1", "2", "3", "4"):
        try:
            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Second Number: "))

            if choice == "1":
                result = add(num1, num2)
                print("Result =", result)

            elif choice == "2":
                result = subtract(num1, num2)
                print("Result =", result)

            elif choice == "3":
                result = multiply(num1, num2)
                print("Result =", result)

            elif choice == "4":
                result = divide(num1, num2)
                print("Result =", result)

        except ValueError:
            print("Invalid Input! Please enter numeric values only.")

    else:
        print("Invalid Choice! Please select a number between 1 and 5.")