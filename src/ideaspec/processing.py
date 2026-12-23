"""General-purpose data processing utilities."""

import warnings
from collections.abc import Sequence
from numbers import Integral

import numpy as np
from scipy.optimize import curve_fit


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


def _burn_in_model(time: np.ndarray, offset: float, *phases: float) -> np.ndarray:
    """Evaluate an offset plus ``(amplitude, time_constant)`` decay phases."""
    result = np.full_like(time, offset)
    for amplitude, time_constant in zip(phases[::2], phases[1::2], strict=True):
        result += amplitude * np.exp(-time / time_constant)
    return result


def subtract_burn_in(
    time: Sequence[float] | np.ndarray,
    trace: Sequence[float] | np.ndarray,
    fit_range: tuple[int, int],
    phases: int = 2,
) -> np.ndarray:
    """Fit and subtract an LED burn-in artifact from a trace.

    Fits an exponential decay to the part of the trace before the actinic light
    changes, extends the fitted curve over the whole trace, and subtracts it.
    The fitted region is therefore centered on zero after correction.

    The model is ``offset + sum(amplitude * exp(-t / time_constant))``, where
    ``t`` is the time since the start of ``fit_range``. It assumes that the
    burn-in continues on the same course after the fitted region, and that the
    artifact is additive, as it is for delta absorbance. Any real signal change
    within ``fit_range`` is also treated as burn-in.

    Args:
        time: Measurement times in strictly increasing order.
        trace: One-dimensional trace values, such as delta absorbance.
        fit_range: Inclusive start and end indices of the burn-in region. End
            it before the light changes.
        phases: Number of exponential phases. Use 2 for a fast drop followed by
            a slower drift, or 1 for a single first-order decay.

    Returns:
        A NumPy array containing the corrected trace.

    Raises:
        TypeError: If ``fit_range`` is not a tuple of two integers.
        ValueError: If the inputs are incompatible, the range is invalid, has
            fewer than two points per fitted parameter, or is completely flat,
            or ``phases`` is not 1 or 2.
        RuntimeError: If the fit does not converge.

    Warns:
        RuntimeWarning: If a fitted time constant is longer than the fitted
            region, which makes the extended curve unreliable.
    """
    times = np.asarray(time, dtype=float)
    values = np.asarray(trace, dtype=float)
    if times.ndim != 1 or times.shape != values.shape:
        raise ValueError("time and trace must be one-dimensional and equal in length")
    if not np.all(np.isfinite(times)) or np.any(np.diff(times) <= 0):
        raise ValueError("time must be finite and strictly increasing")
    if phases not in (1, 2):
        raise ValueError("phases must be 1 or 2")

    if (
        not isinstance(fit_range, tuple)
        or len(fit_range) != 2
        or any(isinstance(i, bool) or not isinstance(i, Integral) for i in fit_range)
    ):
        raise TypeError("fit_range must be a tuple of two integer indices")
    start, end = fit_range
    if start < 0 or end < start or end >= len(values):
        raise ValueError(
            f"invalid fit_range ({start}, {end}) for trace length {len(values)}"
        )
    minimum_points = 2 * (1 + 2 * phases)
    if end - start + 1 < minimum_points:
        raise ValueError(f"fit_range must select at least {minimum_points} points")

    fit_values = values[start : end + 1]
    if not np.all(np.isfinite(fit_values)):
        raise ValueError("trace values in fit_range must be finite")
    scale = np.ptp(fit_values)
    if scale == 0:
        raise ValueError("cannot fit burn-in to a flat trace")

    # Scale time and signal to about 1 so the fit does not depend on units.
    relative_time = (times - times[start]) / (times[end] - times[start])
    offset_guess = fit_values[-1] / scale
    drop = fit_values[0] / scale - offset_guess
    if phases == 1:
        guess = [offset_guess, drop, 0.1]
    else:
        guess = [offset_guess, 0.7 * drop, 0.05, 0.3 * drop, 0.5]
    lower = [-np.inf] + [-np.inf, 1e-6] * phases
    parameters, _ = curve_fit(
        _burn_in_model,
        relative_time[start : end + 1],
        fit_values / scale,
        p0=guess,
        bounds=(lower, np.inf),
        maxfev=10_000,
    )
    if np.any(parameters[2::2] > 1):
        warnings.warn(
            "a burn-in time constant is longer than fit_range, so the correction "
            "after fit_range is unreliable; check the fit or try phases=1",
            RuntimeWarning,
            stacklevel=2,
        )
    return values - scale * _burn_in_model(relative_time, *parameters)
