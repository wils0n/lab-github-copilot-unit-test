import pytest

from math_utils import generate_fibonacci, factorial


def test_generate_fibonacci_zero():
    assert generate_fibonacci(0) == []


def test_generate_fibonacci_one():
    assert generate_fibonacci(1) == [0]


def test_generate_fibonacci_five():
    assert generate_fibonacci(5) == [0, 1, 1, 2, 3]


def test_generate_fibonacci_negative_raises():
    with pytest.raises(ValueError, match="non-negative"):
        generate_fibonacci(-3)


def test_factorial_zero():
    assert factorial(0) == 1


def test_factorial_positive():
    assert factorial(6) == 720


def test_factorial_large():
    assert factorial(10) == 3628800


def test_factorial_negative_raises():
    with pytest.raises(ValueError, match="negative"):
        factorial(-1)
