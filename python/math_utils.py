# math_utils.py - Statistical utility functions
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
