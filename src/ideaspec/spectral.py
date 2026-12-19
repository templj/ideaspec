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
