# Changelog

Notable changes to this project are documented here.

## [Unreleased]

### Added

- Add `subtract_burn_in` to fit and subtract an LED burn-in artifact from a trace
  using a one- or two-phase exponential decay.

## [0.1.2] - 2026-12-23

### Added

- Add a `filepath` column to `load_JSON_to_df` output, giving each file's path
  relative to the loaded folder.
- Add a `sample_name` column to `load_JSON_to_df` output, containing the part of
  the filename before the first `.`.
- Support `.JSON` extensions and files containing a list of JSON objects in
  `load_JSON_to_df`.
- Add tests for `load_JSON_to_df` in `tests/test_parsing.py`.

### Changed

- Number `load_JSON_to_df` rows from zero after sorting.
- Raise `FileNotFoundError` from `load_JSON_to_df` when the folder is missing or
  contains no JSON files, and name the file when its contents cannot be loaded.

### Fixed

- Keep the full filename in `load_JSON_to_df` when it contains dots. Previously,
  `2026.12.20_wt.json` was loaded as `2026`.
- Read JSON files as UTF-8 in `load_JSON_to_df`, so characters such as `µ` load
  correctly on Windows.
- Load files without a `start_time` in `load_JSON_to_df` instead of raising
  `KeyError`.
- Correct the `calculate_npqt` formula to `4.88 / ((Fm′ / Fo′) - 1) - 1`
  (Tietz et al. 2017). A misplaced parenthesis in 0.1.1 gave incorrect values;
  NPQt values calculated with that version should be recalculated.

## [0.1.1] - 2026-12-19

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
