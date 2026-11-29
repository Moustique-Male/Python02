#!/usr/bin/env python3

class TooCold(Exception):
    pass


class TooHot(Exception):
    pass


def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp < 0:
        raise TooCold(f"{temp_str}°C is too cold for plants (min 0°C)")
    elif temp > 40:
        raise TooHot(f"{temp_str}°C is too hot for plants (max 40°C)")
    return temp


def test_temperature(temp_str: str) -> None:
    print(f"\nInput data is '{temp_str}'")
    try:
        input_temperature(temp_str)
        print(f"Temperature is now {temp_str}°C")
    except ValueError:
        print(f"Caught input_temperature error: "
              f"invalid literal for int() with base 10: '{temp_str}'")
    except (TooCold, TooHot) as temp_error:
        print(f"Caught input_temperature error: {temp_error}")


def main() -> None:
    print("=== Garden Temperature Checker ===")
    test_temperature('25')
    test_temperature('abc')
    test_temperature('100')
    test_temperature('-50')
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
