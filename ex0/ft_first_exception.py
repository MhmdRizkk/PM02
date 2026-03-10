def check_temperature(temp_str: str) -> int:
    try:
        temperature: int = int(temp_str)
    except ValueError:
        raise ValueError(f"'{temp_str}' is not a valid number")
    if temperature < 0:
        raise ValueError(f"{temperature}°C is too cold for plants (min 0°C)")
    if temperature > 40:
        raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")
    return temperature


def test_temperature_input() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    test_values: list[str] = ["25", "abc", "100", "-50"]
    for value in test_values:
        print(f"Testing temperature: {value}")
        try:
            temp: int = check_temperature(value)
            print(f"Temperature {temp}°C is perfect for plants!")
            print()
        except ValueError as error:
            print(f"Error: {error}")
            print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
