"""Functions and reference data for spectroscopic measurements."""

import numpy as np
import pandas as pd


_EFFECTIVE_EXTINCTION_COEFFICIENTS = {
    475: [-0.75, 0.00, 0.05, 1.00],
    488: [-0.38, -0.10, 0.15, 0.55],
    505: [0.31, -0.04, 1.00, 0.23],
    520: [1.00, 0.56, 0.40, 0.09],
    535: [0.37, 1.00, 0.11, 0.06],
    545: [-0.17, 0.62, 0.02, 0.05],
}
_COMPONENTS = ["ECS", "qE", "Zx", "Drift"]


def calculate_delta_absorbance(
    raw: list[float] | np.ndarray,
    reference: list[float] | np.ndarray,
) -> np.ndarray:
    """Calculate delta absorbance as ``-log10(raw / reference)``.

    Inputs are converted to NumPy arrays before calculation. Their shapes must
    be compatible for NumPy broadcasting. Non-positive ratios produce ``NaN``
    or infinity according to NumPy's ``log10`` behavior.

    Raises:
        TypeError: If either input is not a list or NumPy array.
    """
    if not isinstance(raw, (list, np.ndarray)):
        raise TypeError("raw must be a list or NumPy array")
    if not isinstance(reference, (list, np.ndarray)):
        raise TypeError("reference must be a list or NumPy array")

    raw_array = np.asarray(raw)
    reference_array = np.asarray(reference)
    return -np.log10(raw_array / reference_array)


def get_effective_extinction_coefficients() -> pd.DataFrame:
    """Return effective extinction coefficients by component and wavelength.

    The returned DataFrame has components as its index and wavelengths in
    nanometers as its integer columns. Each call returns a fresh DataFrame,
    so callers can modify it without changing the package's reference data.

    Source:
        Von Bismarck, Thekla, et al. "Light acclimation interacts with
        thylakoid ion transport to govern the dynamics of photosynthesis in
        Arabidopsis." New Phytologist 237.1 (2023): 160-176.
    """
    return pd.DataFrame(
        _EFFECTIVE_EXTINCTION_COEFFICIENTS,
        index=_COMPONENTS,
    )
