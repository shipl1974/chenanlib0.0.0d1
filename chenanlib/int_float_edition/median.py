from collections.abc import Iterable
import statistics


def median(numbers: Iterable[int | float]) -> int | float:
    """Return the middle value or the mean of the two middle values."""
    return statistics.median(numbers)
