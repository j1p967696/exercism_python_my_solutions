"""Program to convert a number of one base into the same number of another base."""


def rebase(input_base: int, digits: list[int], output_base: int) -> list[int]:
    """Convert the list of digits of a number into the respective list of digits for the target base.

    Args:
        input_base: Base of the number to convert from.
        digits: Digits of the number corresponding to the input base.
        output_base: Target base of the number to be converted into.

    Returns:
        output_digits: Digits of the number after conversion.

    Raises:
        ValueError: If the input base is less than two,
                    if any number is not in the range between zero and one less the input base
                    or if the output base is less than two.
    """
    if not input_base >= 2:
        raise ValueError("input base must be >= 2")
    for digit in digits:
        if not 0 <= digit < input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
    if not output_base >= 2:
        raise ValueError("output base must be >= 2")
    input_number = 0
    for index, digit in enumerate(digits):
        input_exponent = len(digits) - 1 - index
        input_position_number = digit * input_base**input_exponent
        input_number += input_position_number
    output_digits = []
    rest = input_number
    output_start_exponent = 0
    while output_base ** (output_start_exponent + 1) <= rest:
        output_start_exponent += 1
    for position in range(output_start_exponent, -1, -1):
        output_digit = 0
        while (output_digit + 1) * output_base**position <= rest:
            output_digit += 1
        output_digits.append(output_digit)
        rest -= output_digit * output_base**position
        position -= 1
    return output_digits


rebased_digits = rebase(10, [4, 2], 2)
print(f"List of rebased digits: {rebased_digits}")
