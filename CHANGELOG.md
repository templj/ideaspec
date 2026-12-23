# Changelog

Notable changes to this project are documented here.

## [Unreleased]

### Fixed

- Correct the `calculate_npqt` formula to `4.88 / ((Fm′ / Fo′) - 1) - 1`
  (Tietz et al. 2017). A misplaced parenthesis in 0.1.1 gave incorrect values;
  NPQt values calculated with that version should be recalculated.

## [0.1.1] - 2026-12-18

### Added

- Add ECS analysis functions `calculate_initial_slope`, `exponential_decay`,
  `fit_exponential_decay`, and `calculate_vh_plus` (`gH+ * ECSt`); add
  `calculate_gh_plus` to calculate conductivity as the reciprocal of the decay
  time constant.
- Add `get_effective_extinction_coefficients` to provide a labeled DataFrame
  of photosynthetic effective extinction coefficients by component and wavelength.
- Add `flatten_list` to flatten a list of lists by one level.
- Add `subtract_linear_baseline` to fit and subtract a linear baseline from a trace.
- Add `calculate_delta_absorbance` to calculate `-log10(raw / reference)`
  for pandas Series or DataFrames.
- Add `calculate_lef` to calculate linear electron flow from Phi2, PPFD, and
  a correction factor (default 0.4).
- Add `calculate_fv_fm` to calculate the maximum quantum yield of PSII from
  Fo and Fm.
- Add `calculate_npq` to calculate nonphotochemical quenching from Fm and Fm′.
- Add `calculate_npqt` to calculate total nonphotochemical quenching from Fm′ and Fo′.
- Add `calculate_qe` to calculate qE-type nonphotochemical quenching from Fm″ and Fm′.
- Add `calculate_qe_sv` to calculate the qE Stern–Volmer coefficient.
- Add `calculate_qi` to calculate photo-inhibitory quenching from Fm and Fm″.
- Add `calculate_phi2` to calculate the effective quantum yield of PSII from
  Fs and Fm′.
- Add `calculate_phi_no` to calculate non-regulatory energy dissipation from
  Fs and Fm.
- Add `calculate_phi_npq` to calculate regulated energy dissipation from Phi2
  and PhiNO.
- Add `calculate_qp` and `calculate_ql` to calculate open PSII reaction centers
  using the puddle and lake models, respectively.
- Add tests in `tests/test_photosynthesis.py` and `tests/test_processing.py`.

## [0.1.0] - 2026-12-18

### Added

- Add `load_JSON_to_df` to recursively load JSON files into a normalized,
  sorted pandas DataFrame.
