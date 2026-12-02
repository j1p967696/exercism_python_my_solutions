"""Program to convert a number of one base into the same number of another base."""


def calculate_number(input_base: int, digits: list[int]) -> int:
    """Derive number representation of the given digits to the given base.

    Helper function for calculating the remainder of the number under conversion.

    Args:
        input_base: Base of the number to convert from.
        digits: Digits of the number corresponding to the input base.

    Returns:
        Number to be converted.
    """
    input_number = 0
    for index, digit in enumerate(digits):
        input_exponent = len(digits) - 1 - index
        input_position_number = digit * input_base**input_exponent
        input_number += input_position_number
    return input_number


def calculate_output_start_exponent(output_base: int, input_number: int) -> int:
    """Derive highest exponent of the target base.

    Args:
        output_base: Target base of the number to be converted into.
        input_number: Number to be converted.

    Returns:
        Highest exponent of the target base.
    """
    output_start_exponent = 0
    while output_base ** (output_start_exponent + 1) <= input_number:
        output_start_exponent += 1
    return output_start_exponent


def calculate_output_digits(
    input_number: int, output_start_exponent: int, output_base: int
) -> list[int]:
    """Calculate each digit of the converted representation of the number.

    Args:
        input_number: Number to be converted.
        output_start_exponent: Highest exponent of the target base.
        output_base: Target base of the number to be converted into.

    Returns:
        Digits of the number of the target base.
    """
    rest = input_number
    output_digits = []
    for position in range(output_start_exponent, -1, -1):
        output_digit = 0
        while (output_digit + 1) * output_base**position <= rest:
            output_digit += 1
        output_digits.append(output_digit)
        rest -= output_digit * output_base**position
    return output_digits


def rebase(input_base: int, digits: list[int], output_base: int) -> list[int]:
    """Convert a list of digits of a number into the respective list of digits for the target base.

    Args:
        input_base: Base of the number to convert from.
        digits: Digits of the number corresponding to the input base.
        output_base: Target base of the number to be converted into.

    Returns:
        output_digits: Digits of the number after conversion.

    Raises:
        ValueError: If the input base is less than two,
                    if any digit is not in the range between zero and one less the input base
                    or if the output base is less than two.
    """
    if not input_base >= 2:
        raise ValueError("input base must be >= 2")
    for digit in digits:
        if not 0 <= digit < input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
    if not output_base >= 2:
        raise ValueError("output base must be >= 2")

    input_number = calculate_number(input_base, digits)
    output_start_exponent = calculate_output_start_exponent(output_base, input_number)

    return calculate_output_digits(input_number, output_start_exponent, output_base)


rebased_digits = rebase(10, [4, 2], 16)
print(f"List of rebased digits: {rebased_digits}")
