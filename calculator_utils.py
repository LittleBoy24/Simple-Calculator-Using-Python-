"""Shared utilities for the Simple Calculator."""


# Arithmetic operations

def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y


# Operations registry: maps menu choice to (function, display symbol)
OPERATIONS = {
    "1": (add, "+"),
    "2": (subtract, "-"),
    "3": (multiply, "*"),
    "4": (divide, "/"),
}


def get_number_input(prompt):
    """Prompt the user for a number, retrying on invalid input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def display_result(num1, num2, symbol, result):
    """Format and display the result of a calculation."""
    print(f"{num1} {symbol} {num2} = {result}")


def get_menu_choice(valid_choices):
    """Prompt user for a menu choice, returning the validated selection."""
    choice = input("Enter the choice (1/2/3/4): ")
    if choice in valid_choices:
        return choice
    return None
