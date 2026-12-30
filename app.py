def calculate_average(numbers: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list."""
    if not numbers:
        raise ValueError("The list cannot be empty")
    return sum(numbers) / len(numbers)


def main() -> None:
    values = [10.0, 20.0, 30.0]
    print(f"Average: {calculate_average(values):.2f}")


if __name__ == "__main__":
    main()
