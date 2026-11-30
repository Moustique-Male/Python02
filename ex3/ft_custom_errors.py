#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def plant_error(plant: str) -> None:
    raise PlantError(f"The {plant} plant is wilting!")


def water_error() -> None:
    raise WaterError("Not enough water in the tank!")


def test_plant_error(plant: str) -> None:
    print("\nTesting PlantError...")
    try:
        plant_error(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")


def test_water_error() -> None:
    print("\nTesting WaterError...")
    try:
        water_error()
    except WaterError as e:
        print(f"Caught WaterError: {e}")


def test_garden_error(plant: str) -> None:
    print("\nTesting catching all garden errors...")
    try:
        plant_error(plant)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        water_error()
    except GardenError as e:
        print(f"Caught GardenError: {e}")


def main() -> None:
    plant: str = "tomato"
    print("=== Custom Garden Errors Demo ===")
    test_plant_error(plant)
    test_water_error()
    test_garden_error(plant)
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
