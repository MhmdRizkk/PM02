class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self) -> None:
        self.plants: dict[str, dict] = {}

    def add_plant(self, name: str) -> None:
        if not name:
            raise ValueError("Plant name cannot be empty!")
        self.plants[name] = {"water": 0, "sun": 0}
        print(f"Added {name} successfully")

    def water_plant(self, name: str) -> None:
        if name not in self.plants:
            raise PlantError(f"Plant '{name}' not found in garden!")
        print(f"Watering {name} - success")

    def check_health(
        self, name: str, water_level: int, sunlight_hours: int
    ) -> None:
        if water_level > 10:
            raise ValueError(
                f"Water level {water_level} is too high (max 10)"
            )
        if sunlight_hours < 2:
            raise ValueError(
                f"Sunlight hours {sunlight_hours} is too low (min 2)"
            )
        print(
            f"{name}: healthy (water: {water_level}, sun: {sunlight_hours})"
        )


def test_garden_management() -> None:
    print("=== Garden Management System ===")
    manager = GardenManager()
    print()
    print("Adding plants to garden...")
    for plant in ["tomato", "lettuce", ""]:
        try:
            manager.add_plant(plant)
        except ValueError as error:
            print(f"Error adding plant: {error}")
    print()
    print("Watering plants...")
    print("Opening watering system")
    try:
        for plant in ["tomato", "lettuce"]:
            manager.water_plant(plant)
    except PlantError as error:
        print(f"Error: {error}")
    finally:
        print("Closing watering system (cleanup)")
    print()
    print("Checking plant health...")
    health_data: list[tuple] = [("tomato", 5, 8), ("lettuce", 15, 8)]
    for name, water, sun in health_data:
        try:
            manager.check_health(name, water, sun)
        except ValueError as error:
            print(f"Error checking {name}: {error}")
    print()
    print("Testing error recovery...")
    try:
        raise WaterError("Not enough water in tank")
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    print("System recovered and continuing...")
    print()
    print("Garden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
