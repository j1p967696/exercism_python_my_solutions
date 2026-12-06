def is_valid(isbn: str):
    items = list(isbn)
    digits = list("0123456789-")
    check_digit = list("0123456789X")
    if (
        len(items) not in (10, 13)
        or items[-1] not in check_digit
        or any(item not in digits for item in items[:-1])
    ):
        return False
    if len(items) == 13 and items[1] == "-" and items[5] == "-" and items[11] == "-":
        items.pop(11)
        items.pop(5)
        items.pop(1)
    try:
        numbers = [int(item) if item != "X" else 10 for item in items]
        checksum = 0
        for index, number in enumerate(numbers):
            multiplicator = len(items) - index
            checksum += number * multiplicator
        return checksum % 11 == 0
    except ValueError:
        return False
