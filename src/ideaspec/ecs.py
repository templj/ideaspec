"""Analysis functions for electrochromic shift (ECS) measurements."""

from numbers import Integral

import numpy as np
from scipy.optimize import curve_fit


def _select_fit_data(
    time: list[float] | np.ndarray,
    ecs: list[float] | np.ndarray,
    fit_range: tuple[int, int],
) -> tuple[np.ndarray, np.ndarray]:
    time_values = np.asarray(time, dtype=float)
    ecs_values = np.asarray(ecs, dtype=float)

    if time_values.ndim != 1 or ecs_values.ndim != 1:
        raise ValueError("time and ecs must be one-dimensional")
    if len(time_values) != len(ecs_values):
        raise ValueError("time and ecs must have the same number of points")
    if not np.all(np.isfinite(time_values)) or not np.all(np.isfinite(ecs_values)):
        raise ValueError("time and ecs values must be finite")
    if len(time_values) < 2 or np.any(np.diff(time_values) <= 0):
        raise ValueError("time must contain at least two strictly increasing points")
    if not isinstance(fit_range, tuple) or len(fit_range) != 2:
        raise TypeError("fit_range must be a tuple of two integer indices")
    start, end = fit_range
    if (
        isinstance(start, bool)
        or isinstance(end, bool)
        or not isinstance(start, Integral)
        or not isinstance(end, Integral)
    ):
        raise TypeError("fit_range indices must be integers")
    if start < 0 or end < start or end >= len(time_values):
        raise ValueError("fit_range indices must be valid and ordered")
    if end - start < 1:
        raise ValueError("fit_range must select at least two data points")
    return time_values[start : end + 1], ecs_values[start : end + 1]


def exponential_decay(
    time: float | list[float] | np.ndarray,
    offset: float,
    amplitude: float,
    time_constant: float,
) -> float | np.ndarray:
    """Evaluate an offset exponential decay at elapsed time values.

    The model is ``offset + amplitude * exp(-time / time_constant)``.
    ``time`` should be elapsed time from the start of the fitted range.
    """
    values = np.asarray(time, dtype=float)
    result = offset + amplitude * np.exp(-values / time_constant)
    return float(result) if result.ndim == 0 else result


def calculate_initial_slope(
    time: list[float] | np.ndarray,
    ecs: list[float] | np.ndarray,
    fit_range: tuple[int, int],
) -> float:
    """Calculate the initial ECS slope by linear regression over a time range.

    The fit range contains inclusive start and end indices. The returned slope
    is in ECS units per unit of time.

    Args:
        time: Measurement times in strictly increasing order.
        ecs: Baseline-corrected ECS measurements corresponding to ``time``.
        fit_range: Inclusive start and end indices for the initial linear fit.

    Returns:
        The fitted linear slope.

    Raises:
        ValueError: If the inputs are incompatible or the fit range selects
            fewer than two points.
    """
    fit_time, fit_ecs = _select_fit_data(time, ecs, fit_range)
    slope, _ = np.polyfit(fit_time, fit_ecs, deg=1)
    return float(slope)


def calculate_vh_plus(gh_plus: float, ecs_t: float) -> float:
    """Calculate proton flux as ``gH+ * ECSt``.

    Args:
        gh_plus: Proton conductivity, in inverse-time units.
        ecs_t: Magnitude of Electrochromic Shift.

    Returns:
        Proton flux in ECS units per unit of time.

    Source:
        Avenson, T. J., Kanazawa, A., Cruz, J. A., Takizawa, K., Ettinger,
        W. E., Kramer, D. K. (2005). Integrating the proton circuit into
        photosynthesis: progress and challenges. Plant Cell Environ. 28:
        97-109. doi:10.1111/j.1365-3040.2005.01294.x
    """
    return gh_plus * ecs_t


def calculate_gh_plus(time_constant: float) -> float:
    """Calculate proton conductivity as the inverse decay time constant.

    The result has inverse units of the input time constant. For example,
    a time constant in seconds produces a result in inverse seconds.

    Args:
        time_constant: Positive time constant from the ECS exponential fit,
            in any time unit.

    Returns:
        ``1 / time_constant``, in inverse units of the input time constant.

    Raises:
        ValueError: If ``time_constant`` is not positive.

    Source:
        Kanazawa, A., Kramer, D. K. (2002). In vivo modulation of
        nonphotochemical exciton quenching (NPQ) by regulation of the
        chloroplast ATP synthase. Proc. Natl. Acad. Sci. 99: 12789-12794.
        doi:10.1073/pnas.182427499
    """
    if time_constant <= 0:
        raise ValueError("time_constant must be positive")
    return 1 / time_constant


def fit_exponential_decay(
    time: list[float] | np.ndarray,
    ecs: list[float] | np.ndarray,
    fit_range: tuple[int, int],
) -> tuple[float, float, float]:
    """Fit an offset exponential decay to baseline-corrected ECS measurements.

    Fits ``ecs = offset + amplitude * exp(-(time - start_time) / time_constant)``
    using SciPy's ``curve_fit`` on the original ECS values. The fit range indices
    are inclusive. The amplitude and offset may be positive or negative, and
    measured values may cross zero due to noise.

    Args:
        time: Measurement times in strictly increasing order.
        ecs: Baseline-corrected ECS measurements corresponding to ``time``.
        fit_range: Inclusive start and end indices for the decay fit.

    Returns:
        A tuple containing the fitted offset, the signed amplitude at the first
        selected time, and the positive decay time constant, in the same units
        as ``time``.

    Raises:
        ValueError: If the inputs are incompatible or the fit range selects
            fewer than two points.
    """
    fit_time, fit_ecs = _select_fit_data(time, ecs, fit_range)
    if np.all(fit_ecs == 0):
        raise ValueError("cannot fit a decay to an all-zero ECS trace")

    relative_time = fit_time - fit_time[0]


    plateau_points = max(1, len(fit_ecs) // 5)
    offset_guess = float(np.mean(fit_ecs[-plateau_points:]))
    amplitude_guess = float(fit_ecs[0] - offset_guess)
    if amplitude_guess == 0:
        amplitude_guess = float(fit_ecs[np.argmax(np.abs(fit_ecs - offset_guess))] - offset_guess)

    parameters, _ = curve_fit(
        exponential_decay,
        relative_time,
        fit_ecs,
        p0=(offset_guess, amplitude_guess, relative_time[-1] / 2),
        bounds=([-np.inf, -np.inf, np.finfo(float).tiny], [np.inf, np.inf, np.inf]),
        maxfev=10_000,
    )
    offset, amplitude, time_constant = parameters
    return float(offset), float(amplitude), float(time_constant)
