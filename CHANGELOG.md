# Changelog

Notable changes to this project are documented here.

## [0.1.1] - unreleased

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
- Add `calculate_fv_fm` to calculate the maximum quantum yield of PSII from
  Fo and Fm.
- Add `calculate_npq` to calculate nonphotochemical quenching from Fm and Fm′.
- Add `calculate_phi2` to calculate the effective quantum yield of PSII from
  Fs and Fm′.
- Add `calculate_qp` and `calculate_ql` to calculate open PSII reaction centers
  using the puddle and lake models, respectively.
- Add tests for photosynthesis calculations in `tests/test_photosynthesis.py`
  and list flattening in `tests/test_processing.py`.

## [0.1.0] - 2026-12-18

### Added

- Add `load_JSON_to_df` to recursively load JSON files into a normalized,
  sorted pandas DataFrame.
