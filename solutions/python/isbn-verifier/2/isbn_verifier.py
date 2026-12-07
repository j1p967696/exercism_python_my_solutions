"""Check if a string has a valid ISBN structure.

Implementation is limited to formal and mathematical check of ISBN-10.
"""

import re

ISBN_10_PATTERN = re.compile(
    r"""
    # Either 10 characters
    [0-9]{9}    # First 9 positions must be digits
    [0-9X]      # 10th position may be a digit or an "X"
    # Or 13 characters in 4 groups each divided by a dash
    |
    (?=.{13}$)  # Positive lookahead for max. length of 13 characters
    [0-9]+-     # First group of one ore more digits followed by a dash
    [0-9]+-     # Second group same as first group
    [0-9]+-     # Third group same as first group
    [0-9X]      # Fourth group may be a digit or an "X"
    """,
    re.VERBOSE,
)


def is_valid(isbn: str) -> bool:
    """Check string pattern and calculate checksum.

    Args:
        isbn: String to check.

    Returns:
        True if string has a valid ISBN structure, False otherwise.
    """
    if not re.fullmatch(ISBN_10_PATTERN, isbn):
        return False

    chars = isbn.replace("-", "")
    checksum = 0
    for index, char in enumerate(chars):
        value = 10 if char == "X" else int(char)
        checksum += value * (10 - index)

    return checksum % 11 == 0
