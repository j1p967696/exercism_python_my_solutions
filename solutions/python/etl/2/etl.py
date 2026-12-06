"""Transform data format of dictionaries that have lists as values."""


def transform(legacy_data):
    """Invert a dictionary of character lists into lowercase keys.

    Swaps keys and values, creates a separate key-value pair for each
    list item, and converts all resulting keys to lowercase.

    Args:
        legacy_data (dict[int, list[str]]): Dictionary that contains
        numbers as keys and lists of characters as values.

    Returns:
        dict[str, int]: Dictionary that contains the single characters
        as keys and the respective numbers as values.

    Examples:
        >>> legacy_data = {1: ["A", "E"], 2: ["D", "G"]}
        >>> transform(legacy_data)
        {'a': 1, 'e': 1, 'd': 2, 'g': 2}
    """
    return {
        value.lower(): key for key, values in legacy_data.items() for value in values
    }
