"""Convert a number from one base to another."""


def calculate_number(input_base: int, digits: list[int]) -> int:
    """Convert a sequence of digits in a given base to an integer.

    Args:
        input_base: Base of the number to convert from.
        digits: Digits of the number corresponding to the input base.

    Returns:
        Number to be converted.
    """
    return sum(
        digit * input_base**index for index, digit in enumerate(reversed(digits))
    )


def calculate_output_digits(number: int, output_base: int) -> list[int]:
    """Calculate each digit of the converted representation of the number.

    Args:
        number: Number to be converted.
        output_base: Target base of the number to be converted into.

    Returns:
        Digits of the number of the target base.
    """
    if number == 0:
        return [0]
    output_digits = []
    while number:
        output_digits.append(number % output_base)
        number //= output_base
    output_digits.reverse()
    return output_digits


def rebase(input_base: int, digits: list[int], output_base: int) -> list[int]:
    """Convert a list of digits of a number into the respective list of digits for the target base.

    Args:
        input_base: Base of the number to convert from.
        digits: Digits of the number corresponding to the input base.
        output_base: Target base of the number to be converted into.

    Returns:
        Digits of the number after conversion.

    Raises:
        ValueError: If input_base < 2, output_base < 2, or any digit is outside [0, input_base - 1].
    """
    if not input_base >= 2:
        raise ValueError("input base must be >= 2")
    if not all(0 <= digit < input_base for digit in digits):
        raise ValueError("all digits must satisfy 0 <= d < input base")
    if not output_base >= 2:
        raise ValueError("output base must be >= 2")

    number = calculate_number(input_base, digits)
    return calculate_output_digits(number, output_base)


rebased_digits = rebase(2, [1, 0, 1, 0, 1, 0], 3)
print(f"List of rebased digits: {rebased_digits}")
