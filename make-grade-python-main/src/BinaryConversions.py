def int_to_bin(num: int) -> str:
    """
    Purpose:        Converts a decimal number to a binary representation
    Parameters:     A decimal number, as an integer
    User Input:     No
    Prints:         Nothing
    Returns:        Result as a string of 1s and 0s
    Modifies:       Nothing
    Calls:          Basic python only
    Tests:          ./unit_tests/*
    Status:         Done!

    Usage illustrated via some simple doctests:
    >>> int_to_bin(1)
    '1'

    >>> int_to_bin(10)
    '1010'

    >>> import random
    >>> for _ in range(5):
    ...     num = random.randint(0, 200)
    ...     assert int_to_bin(num) == bin(num)[2:]

    >>> for _ in range(2):
    ...     num = random.randint(0, 200)
    ...     int_to_bin(num) == bin(num)[2:]
    True
    True

    >>> print("Unlike other frameworks, doctest does stdout easily")
    Unlike other frameworks, doctest does stdout easily
    """
    # To debug doctest test in pudb
    # Highlight the line of code below below
    # Type 't' to jump 'to' it
    # Type 's' to 'step' deeper
    # Type 'n' to 'next' over
    # Type 'f' or 'r' to finish/return a function call and go back to caller

    if num == 0:
        return "0"
    result = ""
    while num > 0:
        if num % 2 == 0:
            result += "0"
        else:
            result += "1"
        num //= 2
    return result[::-1]


def bin_to_int(bin_num: str) -> int:
    """
    This function depends on int_to_bin.
    Therefore, bin_to_int should only test after passing int_to_bin's test.

    >>> bin_to_int("1010")
    10

    >>> bin_to_int("1001")
    9
    """
    return int(bin_num, base=2)
