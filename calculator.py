# ==============================================================
#                        CALCULATOR APP
# ==============================================================
# Project 2 :- Making Calculator app
# ==============================================================
# Features:-
# Performs different mathematical operations
# Stores your calculation history
# Confirms before exiting
# Clear and detailed output
# Easy to use
# ==============================================================

# Author: Abhay
# Language: Python 3
# ==============================================================


# Importing the math module for mathematical operations
import math


# Function that will take the inputs for calculation
def take_inputs():
    a = float(input("Enter first number:-"))
    b = float(input("Enter second number:-"))
    return a, b


history = []  # An empty list to store the calculation history


# Function to add two numbers
def add(a, b):
    result = a + b
    print(f"The sum of {a} and {b} is {result}")
    history.append(f"{a}+{b} = {result}")


# Function to subtract two numbers
def subtract(a, b):
    diff = a - b
    print(f"The difference of {a} and {b} is {diff}")
    history.append(f"{a}-{b} = {diff}")


# Function to multiply two numbers
def multiply(a, b):
    product = a * b
    print(f"The multiplication of {a} and {b} is {product}")
    history.append(f"{a}*{b} = {product}")


# Function to divide a number by another
def divide(a, b):
    if b != 0:
        quotient = a / b
        print(f"On dividing {a} by {b} we get {quotient}")
        history.append(f"{a}/{b} = {quotient}")
    else:
        print("The second number can't be 0")


# Function to find the modulus of a number
def modulus(a, b):
    if b != 0:
        remainder = a % b
        print(f"The modulus of {a} and {b} is {remainder}")
        history.append(f"{a}%{b} = {remainder}")
    else:
        print("The second number can't be 0")


# Function to find the power of a number
def power(a, b):
    power = a ** b
    print(f"The value of {a} to the power {b} is {power}")
    history.append(f"{a}**{b} = {power}")


# Function for floor division
def floor_div(a, b):
    if b != 0:
        floor_division = a // b
        print(f"The floor division of {a} by {b} is {floor_division}")
        history.append(f"{a}//{b} = {floor_division}")
    else:
        print("The second number can't be 0")


# Function to calculate the square root of a number
def square_root():
    num = float(input("Enter the number:-"))

    if num >= 0:
        sqrt = math.sqrt(num)
        print(f"The square root of {num} is {sqrt}")
        history.append(f"√{num} = {sqrt}")
    else:
        print("The number can't be negative")


# Function to calculate factorial
def factorial():
    num = int(input("Enter the number:- "))

    if num >= 0:
        result = math.factorial(num)
        print(f"The factorial of {num} is {result}")
        history.append(f"{num}! = {result}")
    else:
        print("Factorial is not defined for negative numbers")


# Function to calculate the percentage
def percentage(a, b):
    percent = (a / 100) * b
    print(f"{a}% of {b} is {percent}")
    history.append(f"{a}% of {b} = {percent}")


# Function to calculate absolute value of a number
def abs_value():
    num = float(input("Enter the number : "))
    value = abs(num)
    print(f"The absolute value of {num} is {value}")
    history.append(f"|{num}| = {value}")


# Function that calculates the log of a number
def logarithm():
    a = float(input("Enter the base : "))
    b = float(input("Enter the number : "))

    log_value = math.log(b, a)

    print(f"log of {b} to the base {a} is {log_value}")
    history.append(f"log of {b} base {a} = {log_value}")


# Trigonometric Functions
def trigonometry():

    select = int(input(
        "Choose the trigonometric operation:\n"
        "1. sin()     2. cos()     3. tan()\n"
        "4. cosec()   5. sec()     6. cot()\n"
        "Enter your choice: "
    ))

    angle_choice = int(input(
        "\nIs your angle in:\n"
        "1. Degree\n"
        "2. Radian\n"
        "Choose correct option: "
    ))

    angle = float(input("Enter the angle: "))

    # Convert degree to radians
    if angle_choice == 1:
        angle_rad = math.radians(angle)
        unit = "°"

    elif angle_choice == 2:
        angle_rad = angle
        unit = " rad"

    else:
        print("Invalid angle unit.")
        return

    # Select operation
    match select:

        case 1:
            value = math.sin(angle_rad)
            name = "sin"

        case 2:
            value = math.cos(angle_rad)
            name = "cos"

        case 3:
            value = math.tan(angle_rad)
            name = "tan"

        case 4:
            if math.isclose(math.sin(angle_rad), 0, abs_tol=1e-10):
                print("cosec is undefined for this angle.")
                return

            value = 1 / math.sin(angle_rad)
            name = "cosec"

        case 5:
            if math.isclose(math.cos(angle_rad), 0, abs_tol=1e-10):
                print("sec is undefined for this angle.")
                return

            value = 1 / math.cos(angle_rad)
            name = "sec"

        case 6:
            if math.isclose(math.tan(angle_rad), 0, abs_tol=1e-10):
                print("cot is undefined for this angle.")
                return

            value = 1 / math.tan(angle_rad)
            name = "cot"

        case _:
            print("Invalid trigonometric operation.")
            return

    print(f"The {name} of {angle}{unit} is {value}")
    history.append(f"{name}({angle}{unit}) = {value}")


# Function that prints your calculation history
def calc_history():

    if history:
        for number, item in enumerate(history, 1):
            print(f"{number}. {item}")
    else:
        print("No calculations yet")


# Function to clear your history
def clear_history():

    ask = input(
        "Are you sure you want to clear the history? (y/n): "
    ).lower()

    if ask == "y":
        history.clear()
        print("History cleared successfully.")

    else:
        print("History unchanged.")


# ==============================================================
# Main function
# ==============================================================

def main():

    while True:

        try:

            # --------------------------------------------------
            # Main Menu
            # --------------------------------------------------

            print("\n" + "=" * 28, " CALCULATOR ", "=" * 28)

            print("1. Basic Arithmetic")
            print("2. Scientific Functions")
            print("3. Trigonometry")
            print("4. Calculation History")
            print("5. Clear History")
            print("6. Exit")

            print("=" * 70)

            choice = int(input("Enter your choice : "))

            print("=" * 70)


            # ==================================================
            # Basic Arithmetic
            # ==================================================

            match choice:

                case 1:

                    print("\n" + "=" * 20, " BASIC ARITHMETIC ", "=" * 20)

                    print("1. Add (+)")
                    print("2. Subtract (-)")
                    print("3. Multiply (×)")
                    print("4. Divide (/)")
                    print("5. Modulus (%)")
                    print("6. Power (a**b)")
                    print("7. Floor Division (//)")
                    print("8. Percentage (a% of b)")

                    print("=" * 60)

                    operation = int(input("Enter your choice : "))

                    print("=" * 60)


                    match operation:

                        case 1:
                            a, b = take_inputs()
                            add(a, b)

                        case 2:
                            a, b = take_inputs()
                            subtract(a, b)

                        case 3:
                            a, b = take_inputs()
                            multiply(a, b)

                        case 4:
                            a, b = take_inputs()
                            divide(a, b)

                        case 5:
                            a, b = take_inputs()
                            modulus(a, b)

                        case 6:
                            a, b = take_inputs()
                            power(a, b)

                        case 7:
                            a, b = take_inputs()
                            floor_div(a, b)

                        case 8:
                            a, b = take_inputs()
                            percentage(a, b)

                        case _:
                            print("Invalid choice.")


                # ==================================================
                # Scientific Functions
                # ==================================================

                case 2:

                    print("\n" + "=" * 20, " SCIENTIFIC FUNCTIONS ", "=" * 20)

                    print("1. Square Root (√a)")
                    print("2. Factorial (n!)")
                    print("3. Absolute Value (|a|)")
                    print("4. Logarithm")

                    print("=" * 60)

                    operation = int(input("Enter your choice : "))

                    print("=" * 60)


                    match operation:

                        case 1:
                            square_root()

                        case 2:
                            factorial()

                        case 3:
                            abs_value()

                        case 4:
                            logarithm()

                        case _:
                            print("Invalid choice.")


                # ==================================================
                # Trigonometry
                # ==================================================

                case 3:

                    trigonometry()


                # ==================================================
                # Calculation History
                # ==================================================

                case 4:

                    calc_history()


                # ==================================================
                # Clear History
                # ==================================================

                case 5:

                    clear_history()


                # ==================================================
                # Exit
                # ==================================================

                case 6:

                    print("\nThank you for using the calculator! 👋")
                    break


                # ==================================================
                # Invalid Main Menu Choice
                # ==================================================

                case _:

                    print("Invalid choice, please select a valid number.")


            # --------------------------------------------------
            # Asking whether to continue
            # --------------------------------------------------

            if choice != 6:

                again = input(
                    "\nDo you want to perform another operation? (y/n): "
                ).lower()

                if again != "y":

                    print("\nThank you for using the calculator! 👋")
                    break


        except ValueError:

            print("Invalid input. Please enter numbers only 🔢.")


# ==============================================================
# Program starts here
# ==============================================================

if __name__ == "__main__":
    main()
