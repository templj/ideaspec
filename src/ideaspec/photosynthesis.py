"""Functions for calculating photosynthetic parameters from measurements."""

from numbers import Real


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


def calculate_npqt(fm_prime: float, fo_prime: float) -> float:
    """Calculate total nonphotochemical quenching (NPQt).

    NPQt is calculated as ``4.88 / ((Fm_prime / Fo_prime) - 1) - 1``.

    Args:
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).
        fo_prime: Minimum fluorescence in the light-adapted state (Fo′).

    Returns:
        The NPQt value as a float.

    Raises:
        ZeroDivisionError: If ``fo_prime`` is zero or ``fm_prime`` equals
            ``fo_prime``.

    Source:
        Tietz, S., Hall, C. C., Cruz, J. A., Kramer, D. M. (2017). NPQ(T): a
        chlorophyll fluorescence parameter for rapid estimation and imaging of
        non-photochemical quenching of excitons in photosystem-II-associated
        antenna complexes. Plant. Cell Environ. 40(8), 1243–1255.
        doi:10.1111/pce.12924
    """
    return 4.88 / ((fm_prime / fo_prime) - 1) - 1


def calculate_qi(fm: float, fm_double_prime: float) -> float:
    """Calculate photo-inhibitory quenching (qI).

    qI is calculated as ``(Fm / Fm_double_prime) - 1``.

    Args:
        fm: Maximum fluorescence in the dark-adapted state (Fm).
        fm_double_prime: Maximum fluorescence after relaxation (Fm″).

    Returns:
        The qI value as a float.

    Raises:
        ZeroDivisionError: If ``fm_double_prime`` is zero.

    Source:
        Quick, W. P., and Stitt, M. (1989). An examination of factors
        contributing to non-photochemical quenching of chlorophyll fluorescence
        in barley leaves. Biochimica et Biophysica Acta (BBA) - Bioenergetics
        977, 287–296. doi:10.1016/S0005-2728(89)80082-9
    """
    return (fm / fm_double_prime) - 1


def calculate_qe_sv(fm: float, fm_prime: float, fm_double_prime: float) -> float:
    """Calculate the qE Stern–Volmer coefficient.

    qEsv is calculated as ``(Fm / Fm_prime) - (Fm / Fm_double_prime)``.

    Args:
        fm: Maximum fluorescence in the dark-adapted state (Fm).
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).
        fm_double_prime: Maximum fluorescence after qE relaxation (Fm″).

    Returns:
        The qE Stern–Volmer coefficient as a float.

    Raises:
        ZeroDivisionError: If ``fm_prime`` or ``fm_double_prime`` is zero.

    Source:
        Doege, M., Ohmann, E. & Tschiersch, H. (2000). Chlorophyll fluorescence
        quenching in the alga Euglena gracilis. Photosynthesis Research 63,
        159–170. doi:10.1023/A:1006356421477
    """
    return (fm / fm_prime) - (fm / fm_double_prime)


def calculate_qe(fm_double_prime: float, fm_prime: float) -> float:
    """Calculate qE-type nonphotochemical quenching.

    qE is calculated as ``(Fm_double_prime - Fm_prime) / Fm_prime``.

    Args:
        fm_double_prime: Maximum fluorescence after relaxation of qE (Fm″).
        fm_prime: Maximum fluorescence in the light-adapted state (Fm′).

    Returns:
        The qE value as a float.

    Raises:
        ZeroDivisionError: If ``fm_prime`` is zero.

    Source:
        Weis, E., and Berry, J. A. (1987). Quantum efficiency of Photosystem II
        in relation to “energy”-dependent quenching of chlorophyll fluorescence.
        Biochimica et Biophysica Acta (BBA) - Bioenergetics 894, 198–208.
    """
    return (fm_double_prime - fm_prime) / fm_prime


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


def calculate_phi_no(fs: float, fm: float) -> float:
    """Calculate non-regulatory energy dissipation (PhiNO).

    PhiNO is calculated as ``Fs / Fm``.

    Args:
        fs: Steady-state fluorescence under actinic light (Fs).
        fm: Maximum fluorescence in the dark-adapted state (Fm).

    Returns:
        The PhiNO value as a float.

    Raises:
        ZeroDivisionError: If ``fm`` is zero.

    Source:
        Kuhlgert, S., Austic, G., Zegarac, R., Osei-Bonsu, I., Hoh, D.,
        Chilvers, M. I., et al. (2016). MultispeQ Beta: a tool for large-scale
        plant phenotyping connected to the open PhotosynQ network. R. Soc.
        Open Sci. 3, 160592. doi:10.1098/rsos.160592
    """
    return fs / fm


def calculate_phi_npq(phi2: float, phi_no: float) -> float:
    """Calculate the quantum yield of regulated energy dissipation (PhiNPQ).

    PhiNPQ is calculated as ``1 - Phi2 - PhiNO``.

    Args:
        phi2: Effective quantum yield of PSII.
        phi_no: Non-regulatory energy dissipation yield.

    Returns:
        The PhiNPQ value as a float.

    Source:
        Kuhlgert, S., Austic, G., Zegarac, R., Osei-Bonsu, I., Hoh, D.,
        Chilvers, M. I., et al. (2016). MultispeQ Beta: a tool for large-scale
        plant phenotyping connected to the open PhotosynQ network. R. Soc.
        Open Sci. 3, 160592. doi:10.1098/rsos.160592
    """
    return 1 - phi2 - phi_no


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

    Source:
        Genty, B., Briantais, J.-M., and Baker, N. R. (1989). The relationship
        between the quantum yield of photosynthetic electron transport and
        quenching of chlorophyll fluorescence. Biochimica et Biophysica Acta
        (BBA) - General Subjects 990(1), 87-92.
        doi:10.1016/S0304-4165(89)80016-9
    """
    return (fm_prime - fs) / fm_prime


def calculate_lef(
    phi2: float,
    ppfd: float,
    correction_factor: float = 0.4,
) -> float:
    """Calculate linear electron flow (LEF).

    LEF is calculated as ``Phi2 * PPFD * correction_factor``.

    Args:
        phi2: Effective quantum yield of PSII.
        ppfd: Nonnegative photosynthetic photon flux density in
            ``μmol photons m⁻² s⁻¹``.
        correction_factor: Factor accounting for light distribution between
            photosystems. Defaults to 0.4.

    Returns:
        Linear electron flow in ``μmol e⁻ m⁻² s⁻¹``.

    Raises:
        TypeError: If ``ppfd`` is not a real number.
        ValueError: If ``ppfd`` is negative or NaN.
    """
    if isinstance(ppfd, bool) or not isinstance(ppfd, Real):
        raise TypeError("ppfd must be an integer or float")
    if not ppfd >= 0:
        raise ValueError("ppfd must be greater than or equal to zero")
    return phi2 * ppfd * correction_factor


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
