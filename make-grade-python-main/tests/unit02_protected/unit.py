#!/usr/bin/python3
# -*- coding: utf-8 -*-

import os
import sys

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    + "/src/"
)
sys.path.append(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    + "/.admin_files/"
)

# Your code tests start here:
# To debug in pudb3
# Highlight the line of code below below
# Type 't' to jump 'to' it
# Type 's' to 'step' deeper
# Type 'n' to 'next' over
# Type 'f' or 'r' to finish/return a function call and go back to caller
from test_wrapper import test_wrapper
import random
from BinaryConversions import bin_to_int


def test() -> bool:
    for _ in range(100):
        num = random.randint(0, 200)
        if bin_to_int(bin(num)[2:]) != num:
            return False
    return True


test_wrapper(test)
