import math
import sys
import os
import pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from app.math_ops import add, divide, fibonacci, parse_int

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1.5) == 0.5

def test_divide_basic():
    assert divide(10, 2) == 5
    assert math.isclose(divide(7, 3), 7 / 3)

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

@pytest.mark.parametrize("n,expected", [
    (0, 0), (1, 1), (2, 1), (3, 2), (10, 55),
])
def test_fibonacci(n, expected):
    assert fibonacci(n) == expected

def test_fibonacci_negative():
    with pytest.raises(ValueError):
        fibonacci(-5)

def test_parse_int_ok():
    assert parse_int(" 42 ") == 42
    assert parse_int("+7") == 7
    assert parse_int("not-a-number", default=0) == 0

def test_parse_int_raises():
    with pytest.raises(ValueError):
        parse_int("NaN")
