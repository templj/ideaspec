"""Functions for calculating photosynthetic parameters from measurements."""


def calculate_fv_fm(fo: float, fm: float) -> float:
    """Calculate the maximum quantum yield of PSII (Fv/Fm).

    Fv/Fm is calculated as ``(Fm - Fo) / Fm``.

    Args:
        fo: Minimum fluorescence in the dark-adapted state (Fo).
        fm: Maximum fluorescence in the dark-adapted state (Fm).

    Returns:
        The Fv/Fm value as a float.

    Raises:
        ZeroDivisionError: If ``fm`` is zero.
    """
    return (fm - fo) / fm


def calculate_npq(fm: float, fm_prime: float) -> float:
    """Calculate nonphotochemical quenching (NPQ).

    NPQ is calculated as ``(Fm - Fm_prime) / Fm_prime``.

    Args:
        fm: Maximum fluorescence in the dark-adapted state (Fm).
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).

    Returns:
        The NPQ value as a float.

    Raises:
        ZeroDivisionError: If ``fm_prime`` is zero.
    """
    return (fm - fm_prime) / fm_prime


def calculate_phi2(fs: float, fm_prime: float) -> float:
    """Calculate the effective quantum yield of PSII (Phi2).

    Phi2 is calculated as ``(Fm_prime - Fs) / Fm_prime``.

    Args:
        fs: Steady-state fluorescence under actinic light (Fs).
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).

    Returns:
        The Phi2 value as a float.

    Raises:
        ZeroDivisionError: If ``fm_prime`` is zero.
    """
    return (fm_prime - fs) / fm_prime


def calculate_qp(fs: float, fo_prime: float, fm_prime: float) -> float:
    """Calculate the puddle-model fraction of open PSII centers (qP).

    qP is calculated as ``(Fm_prime - Fs) / (Fm_prime - Fo_prime)``.

    Args:
        fs: Steady-state fluorescence under actinic light (Fs).
        fo_prime: Minimum fluorescence in the light-adapted state (Fo′).
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).

    Returns:
        The qP value as a float.

    Raises:
        ZeroDivisionError: If ``fm_prime`` equals ``fo_prime``.

    Source:
        Krause, G. H., Vernotte, C., and Briantais, J.-M. (1982).
        Photoinduced quenching of chlorophyll fluorescence in intact
        chloroplasts and algae. Resolution into two components. Biochimica et
        Biophysica Acta (BBA) - Bioenergetics 679, 116-124.
        doi:10.1016/0005-2728(82)90262-6
    """
    return (fm_prime - fs) / (fm_prime - fo_prime)


def calculate_ql(fs: float, fo_prime: float, fm_prime: float) -> float:
    """Calculate the lake-model fraction of open PSII centers (qL).

    qL is calculated as ``qP * (Fo_prime / Fs)``, where qP is the
    puddle-model fraction calculated from the same fluorescence values.

    Args:
        fs: Steady-state fluorescence under actinic light (Fs).
        fo_prime: Minimum fluorescence in the light-adapted state (Fo′).
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).

    Returns:
        The qL value as a float.

    Raises:
        ZeroDivisionError: If ``fm_prime`` equals ``fo_prime`` or ``fs`` is
            zero.

    Source:
        Kramer, D. M., Johnson, G., Kiirats, O., and Edwards, G. E. (2004).
        New fluorescence parameters for the determination of QA redox state
        and excitation energy fluxes. Photosynth. Res. 79: 209-218.
        doi:10.1023/B:PRES.0000015391.99477.0d
    """
    qp = calculate_qp(fs, fo_prime, fm_prime)
    return qp * (fo_prime / fs)
