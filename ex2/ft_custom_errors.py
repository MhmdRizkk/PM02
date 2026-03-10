class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_plant(plant_name: str) -> None:
    if plant_name.lower() == "tomato":
        raise PlantError("The tomato plant is wilting!")


def check_water(tank_level: int) -> None:
    if tank_level < 5:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        check_plant("tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print()
    print("Testing WaterError...")
    try:
        check_water(3)
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print()
    print("Testing catching all garden errors...")
    for func in [lambda: check_plant("tomato"), lambda: check_water(2)]:
        try:
            func()
        except GardenError as e:
            print(f"Caught a garden error: {e}")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
