"""Simple Calculator using shared utilities."""

from calculator_utils import (
    OPERATIONS,
    display_result,
    get_menu_choice,
    get_number_input,
)


def show_menu():
    """Display the calculator menu options."""
    print("Select Operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")


def calculate():
    """Run one calculation cycle using the operations registry."""
    choice = get_menu_choice(OPERATIONS)
    if choice is None:
        print("Wrong choice!!!!")
        return

    num1 = get_number_input("Enter the first number: ")
    num2 = get_number_input("Enter the second number: ")

    operation, symbol = OPERATIONS[choice]
    try:
        result = operation(num1, num2)
        display_result(num1, num2, symbol, result)
    except ValueError as e:
        print(f"Error: {e}")


def main():
    """Main calculator loop."""
    show_menu()
    while True:
        calculate()
        next_calculation = input("Let's do another calculation. yes/no: ")
        if next_calculation.lower() == "no":
            break
        print("Calculate again!!!!")


if __name__ == "__main__":
    main()
