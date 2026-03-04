def garden_operations(n: int) -> None:
    if n == 0:
        print(int("abd"))
    elif n == 1:
        print(10 / 0)
    elif n == 2:
        open("non_existent_file.txt", "r")
    elif n == 3:
        d = {}
        print(d["missing_key"])


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===\n")

    try:
        garden_operations(0)
    except ValueError:
        print("Testing ValueError...")
        print("Caught ValueError: invalid literal for int()\n")

    try:
        garden_operations(1)
    except ZeroDivisionError:
        print("Testing ZeroDivisionError...")
        print("Caught ZeroDivisionError: division by zero\n")

    try:
        garden_operations(2)
    except FileNotFoundError:
        print("Testing FileNotFoundError...")
        print("Caught FileNotFoundError: No such file\n")

    try:
        garden_operations(3)
    except KeyError:
        print("Testing KeyError...")
        print("Caught KeyError: 'missing_key'\n")

    try:
        garden_operations(1)
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Testing multiple errors together...")
        print("Caught an error, but program continues!\n")

    print("All error types tested successfully!")


test_error_types()
