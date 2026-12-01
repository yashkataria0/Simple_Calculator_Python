import math

history = []


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def floor_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot floor divide by zero.")
    return a // b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot find modulus with zero.")
    return a % b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        raise ValueError("Square root of a negative number is not defined.")
    return math.sqrt(a)


def factorial(a):
    if a < 0 or a != int(a):
        raise ValueError("Factorial works only for whole numbers that are 0 or more.")
    return math.factorial(int(a))


def percentage(a, b):
    if b == 0:
        raise ZeroDivisionError("The total cannot be zero.")
    return (a / b) * 100


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a valid number, try again.")


def show_menu():
    print("\n" + "=" * 40)
    print("        SIMPLE PYTHON CALCULATOR")
    print("=" * 40)
    print(" 1. Addition            (+)")
    print(" 2. Subtraction         (-)")
    print(" 3. Multiplication      (*)")
    print(" 4. Division            (/)")
    print(" 5. Floor Division      (//)")
    print(" 6. Modulus             (%)")
    print(" 7. Power               (**)")
    print(" 8. Square Root")
    print(" 9. Factorial")
    print("10. Percentage")
    print("11. Show History")
    print("12. Clear History")
    print(" 0. Exit")
    print("=" * 40)


def format_result(value):
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return round(value, 6) if isinstance(value, float) else value


def save_history(expression, result):
    history.append(f"{expression} = {result}")


def show_history():
    if not history:
        print("No calculations yet.")
        return
    print("\n--- Calculation History ---")
    for i, item in enumerate(history, start=1):
        print(f"{i}. {item}")


def calculate(choice):
    binary_ops = {
        "1": (add, "+"),
        "2": (subtract, "-"),
        "3": (multiply, "*"),
        "4": (divide, "/"),
        "5": (floor_divide, "//"),
        "6": (modulus, "%"),
        "7": (power, "**"),
    }

    if choice in binary_ops:
        func, symbol = binary_ops[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        result = format_result(func(a, b))
        expression = f"{format_result(a)} {symbol} {format_result(b)}"
    elif choice == "8":
        a = get_number("Enter a number: ")
        result = format_result(square_root(a))
        expression = f"sqrt({format_result(a)})"
    elif choice == "9":
        a = get_number("Enter a number: ")
        result = factorial(a)
        expression = f"{format_result(a)}!"
    elif choice == "10":
        a = get_number("Enter the value: ")
        b = get_number("Enter the total: ")
        result = format_result(percentage(a, b))
        expression = f"({format_result(a)} / {format_result(b)}) * 100"
        result = f"{result}%"
    else:
        raise KeyError("Invalid option, please pick a number from 0 to 12.")

    print(f"Result: {expression} = {result}")
    save_history(expression, result)


def main():
    print("Welcome to the Calculator!")
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Closing the calculator. Goodbye!")
            break
        elif choice == "11":
            show_history()
        elif choice == "12":
            history.clear()
            print("History cleared.")
        else:
            try:
                calculate(choice)
            except ZeroDivisionError as e:
                print(f"Math error: {e}")
            except ValueError as e:
                print(f"Value error: {e}")
            except OverflowError:
                print("Error: the number is too large to handle.")
            except KeyError as e:
                print(f"Menu error: {e}")
            except Exception as e:
                print(f"Something went wrong: {e}")
            finally:
                print("-" * 40)


if __name__ == "__main__":
    main()
