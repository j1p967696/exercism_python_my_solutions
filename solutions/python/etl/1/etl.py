"""Transform data format of dictionaries that have lists as values."""


def transform(legacy_data):
    """Swap keys and values, produce a key-value-pair for each list item and put list items in lower case.

    Args:
        legacy_data (dict[int, lists[str]]): Dictionary that contains numbers as keys and lists of characters as values.

    Returns:
        dict[str, int]: Dictionary that contains the single characters as keys and the respective numbers as values.
    """
    return {
        value.lower(): key for key, values in legacy_data.items() for value in values
    }
