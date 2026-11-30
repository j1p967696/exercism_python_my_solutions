"""Program to calculate the exponential increase of the number of grains on a chessboard.

Based on The Legend of Sissa ibn Dahir.
"""


def square(number):
    """Calculate the number of grains on a specific field of the chessboard.

    Args:
        number (int): The number of the field of the chessboard.

    Returns:
        int: The number of grains on the field of the chessboard.

    Raises:
        ValueError: If the field number is not between 1 and 64.
    """
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)


def total():
    """Calculate the total number of grains on the chessboard.

    Returns:
        int: Accumulative sum of the number of grains on all fields of the chessboard.
    """
    return sum(square(number) for number in range(1, 65))
