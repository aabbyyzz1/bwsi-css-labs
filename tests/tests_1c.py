"""
tests_1c.py

This module contains unit tests for the max_subarray_sum function defined in lab_1c.py.
"""

import pytest
from labs.lab_1.lab_1c import max_subarray_sum

def test_example():
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

def test_all_positive():
    assert max_subarray_sum([1, 2, 3, 4, 5]) == 15

def test_all_negative():
    assert max_subarray_sum([-8, -3, -6, -2, -5, -4]) == -2

def test_single_element():
    assert max_subarray_sum([5]) == 5

def test_mixed():
    assert max_subarray_sum([5, -2, 3, -1]) == 6

if __name__ == "__main__":
    pytest.main()