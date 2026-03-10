def garden_operations() -> None:
    print("Testing ValueError...")
    try:
        number: int = int("abc")
        print(number)
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
        print()
    print("Testing ZeroDivisionError...")
    try:
        result: int = 10 // 0
        print(result)
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
        print()
    print("Testing FileNotFoundError...")
    try:
        file = open("missing.txt", "r")
        file.close()
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")
        print()
    print("Testing KeyError...")
    try:
        plants: dict[str, str] = {"tomato": "healthy"}
        print(plants["missing_plant"])
    except KeyError:
        print("Caught KeyError: 'missing_plant'")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    print()
    garden_operations()
    print()
    print("Testing multiple errors together...")
    try:
        int("abc")
        10 // 0
    except (ValueError, ZeroDivisionError):
        print("Caught an error, but program continues!")
        print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
