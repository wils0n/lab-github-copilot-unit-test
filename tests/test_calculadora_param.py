import pytest

from Calculadora import add, subtract, multiply, divide, power, factorial


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (2, 3, 5),
        (10, -4, 6),
        (-3, -7, -10),
        (5, 0, 5),
        (1.1, 2.2, pytest.approx(3.3)),
    ],
)
def test_add_param(a, b, expected):
    """Casos parametrizados para `add`"""
    assert add(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (10, 4, 6),
        (3, 8, -5),
        (-5, -3, -2),
        (7, 0, 7),
        (5.5, 2.2, pytest.approx(3.3)),
    ],
)
def test_subtract_param(a, b, expected):
    """Casos parametrizados para `subtract`"""
    assert subtract(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (3, 4, 12),
        (7, 0, 0),
        (0, 9, 0),
        (-5, 6, -30),
        (-8, -2, 16),
        (2.5, 4.0, pytest.approx(10.0)),
    ],
)
def test_multiply_param(a, b, expected):
    """Casos parametrizados para `multiply`"""
    assert multiply(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (10, 2, 5.0),
        (7, 2, pytest.approx(3.5)),
        (-9, 3, -3.0),
        (-8, -4, 2.0),
    ],
)
def test_divide_param(a, b, expected):
    """Casos parametrizados para `divide`"""
    assert divide(a, b) == expected


def test_divide_by_zero_raises():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (2, 10, 1024),
        (5, 0, 1),
        (0, 5, 0),
        (2.0, 3, pytest.approx(8.0)),
    ],
)
def test_power_param(a, b, expected):
    """Casos parametrizados para `power`"""
    assert power(a, b) == expected


def test_power_negative_exponent():
    assert power(2, -1) == pytest.approx(0.5)


@pytest.mark.parametrize(
    "n,expected",
    [
        (0, 1),
        (1, 1),
        (5, 120),
        (10, 3628800),
    ],
)
def test_factorial_param(n, expected):
    """Casos parametrizados para `factorial`"""
    assert factorial(n) == expected


def test_factorial_negative_raises():
    with pytest.raises(ValueError, match="not defined for negative"):
        factorial(-1)
