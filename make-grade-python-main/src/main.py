#!/usr/bin/python3
# -*- coding: utf-8 -*-

import sys
from BinaryConversions import int_to_bin


if __name__ == "__main__":
    # Execute doctests to protect main:
    import doctest

    doctest.testmod()

    # Run main:
    if len(sys.argv) == 3:
        with open(file=sys.argv[1]) as finput:
            num_to_convert = int(finput.read())
        with open(file=sys.argv[2], mode="w") as foutput:
            foutput.write(int_to_bin(num_to_convert) + "\n")
    else:
        num_to_convert = int(input())
        print(int_to_bin(num_to_convert))
