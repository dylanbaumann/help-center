"""Mathematical and statistical utility functions."""

from typing import Collection, Iterable


def mean(numbers: Collection[float]) -> float:
    """Return the arithmetic mean; raise ZeroDivisionError for empty input."""
    return sum(numbers) / len(numbers)


def maximum(numbers: Iterable[float]) -> float:
    """Return the largest value; raise ValueError for empty input."""
    return max(numbers)


def minimum(numbers: Iterable[float]) -> float:
    """Return the smallest value; raise ValueError for empty input."""
    return min(numbers)


def range_of(numbers: Iterable[float]) -> float:
    """Return the difference between the largest and smallest values.

    The input must be re-iterable because it is traversed twice. Empty input
    raises ValueError.
    """
    return max(numbers) - min(numbers)


def add(a: float, b: float) -> float:
    """Return the sum of two integers or floats.

    Incompatible operands raise TypeError.
    """
    return a + b


def multiply(a: float, b: float) -> float:
    """Return the product of two integers or floats.

    Incompatible operands raise TypeError.
    """
    return a * b


def is_even(n: int) -> bool:
    """Return whether an integer is divisible by two.

    Inputs that do not support modulo by two raise TypeError.
    """
    return n % 2 == 0


def factorial(n: int) -> int:
    """Return the product of the integers from 1 through n.

    Zero returns 1. A negative integer also returns 1 because the product
    is empty. For nonzero inputs, TypeError is raised if n + 1 is invalid
    or cannot be used as a range bound.
    """
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result