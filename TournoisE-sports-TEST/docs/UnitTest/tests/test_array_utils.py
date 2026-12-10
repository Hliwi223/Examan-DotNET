import pytest
from src.array_utils import find_minimum

def test_find_minimum_with_positive_numbers():
    assert find_minimum([3, 1, 2, 4]) == 1

def test_find_minimum_with_negative_numbers():
    assert find_minimum([-3, -1, -2, -4]) == -4

def test_find_minimum_with_mixed_numbers():
    assert find_minimum([3, -1, 2, -4]) == -4

def test_find_minimum_single_element():
    assert find_minimum([42]) == 42