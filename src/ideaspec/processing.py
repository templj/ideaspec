"""General-purpose data processing utilities."""

from collections.abc import Sequence
from numbers import Integral

import numpy as np


def flatten_list[T](items: list[list[T]]) -> list[T]:
    """Flatten a list of lists by one level.

    Args:
        items: A list containing lists of values.

    Returns:
        A new list containing the values in their original order.
    """
    return [item for sublist in items for item in sublist]


def subtract_linear_baseline(
    trace: Sequence[float] | np.ndarray,
    baseline_regions: Sequence[tuple[int, int]],
) -> np.ndarray:
    """Fit and subtract a linear baseline from a trace.

    Each ``(start, end)`` pair identifies an inclusive range of trace indices
    used to fit the baseline. The fitted line is subtracted from every point.

    Args:
        trace: One-dimensional trace values, such as delta absorbance.
        baseline_regions: Inclusive start and end indices for the baseline
            regions used in the fit.

    Returns:
        A NumPy array containing the baseline-corrected trace.

    Raises:
        TypeError: If the trace, region collection, or region indices have an
            unsupported type, or if trace values are not real numbers.
        ValueError: If the trace is not one-dimensional, no regions are given,
            a region is invalid or outside the trace, or fewer than two distinct
            baseline points are selected.
    """
    if isinstance(trace, (str, bytes)) or not isinstance(
        trace, (Sequence, np.ndarray)
    ):
        raise TypeError("trace must be a sequence of numbers or a NumPy array")
    raw_values = np.asarray(trace)
    if raw_values.dtype.kind not in "iuf":
        raise TypeError("trace values must be real numbers")
    values = raw_values.astype(float)
    if values.ndim != 1:
        raise ValueError("trace must be one-dimensional")

    if isinstance(baseline_regions, (str, bytes)) or not isinstance(
        baseline_regions, Sequence
    ):
        raise TypeError("baseline_regions must be a sequence of index pairs")
    if not baseline_regions:
        raise ValueError("at least one baseline region is required")

    baseline_indices: list[int] = []
    for region in baseline_regions:
        if not isinstance(region, tuple):
            raise TypeError("each baseline region must be a tuple of two indices")
        if len(region) != 2:
            raise ValueError("each baseline region must contain exactly two indices")
        start, end = region
        if (
            isinstance(start, bool)
            or isinstance(end, bool)
            or not isinstance(start, Integral)
            or not isinstance(end, Integral)
        ):
            raise TypeError("baseline region indices must be integers")
        if start < 0 or end < start or end >= len(values):
            raise ValueError(
                f"invalid baseline region ({start}, {end}) for trace length {len(values)}"
            )
        baseline_indices.extend(range(start, end + 1))

    fit_x = np.unique(baseline_indices)
    if len(fit_x) < 2:
        raise ValueError("at least two distinct baseline points are required")

    x = np.arange(len(values))
    slope, intercept = np.polyfit(fit_x, values[fit_x], deg=1)
    return values - (slope * x + intercept)
