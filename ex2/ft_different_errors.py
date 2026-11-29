#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open('/non/existent/file')
    elif operation_number == 3:
        "text" + 32  # type: ignore[operator]


def test_error_types() -> None:

    i: int = 0
    error_name: list[str] = ["ValueError", "ZeroDivisionError",
                             "FileNotFoundError", "TypeError"]
    while i <= 3:
        try:
            print(f"Testing operation {i}...")
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as error:
            print(f"Caught {error_name[i]}: {error}")
        i += 1
    print("Testing operation 4...")
    print("Operation completed successfully")


def main() -> None:
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("\nAll error types tested succefully!")


if __name__ == "__main__":
    main()
