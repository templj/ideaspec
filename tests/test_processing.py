"""Tests for processing utilities."""

import unittest

import numpy as np

import ideaspec as idea


class FlattenListTests(unittest.TestCase):
    def test_flattens_list_of_lists(self):
        self.assertEqual(idea.flatten_list([[1, 2], [3], [], [4, 5]]), [1, 2, 3, 4, 5])


class SubtractBurnInTests(unittest.TestCase):
    """Synthetic DIRK: light off at 100 ms, back on at 300 ms."""

    def setUp(self):
        self.time = np.arange(400.0)
        off = (self.time >= 100) & (self.time < 300)
        on = self.time >= 300
        self.signal = np.zeros(400)
        self.signal[off] = -0.005 * (1 - np.exp(-(self.time[off] - 100) / 40))
        self.signal[on] = -0.005 * np.exp(-(self.time[on] - 300) / 10)
        self.fast = 0.0083 * np.exp(-self.time / 4.8)
        self.slow = 0.0049 * np.exp(-self.time / 65)

    def test_recovers_signal_from_two_phase_burn_in(self):
        trace = self.signal + self.fast + self.slow - 0.0132
        result = idea.subtract_burn_in(self.time, trace, (0, 99))
        np.testing.assert_allclose(result, self.signal, atol=1e-6)

    def test_recovers_signal_from_single_phase_burn_in(self):
        trace = self.signal + self.fast - 0.0083
        result = idea.subtract_burn_in(self.time, trace, (0, 99), phases=1)
        np.testing.assert_allclose(result, self.signal, atol=1e-6)

    def test_recovers_signal_with_noise(self):
        noise = np.random.default_rng(0).normal(0, 5e-5, 400)
        trace = self.signal + self.fast + self.slow - 0.0132 + noise
        result = idea.subtract_burn_in(self.time, trace, (0, 99))
        np.testing.assert_allclose(result, self.signal, atol=5e-4)

    def test_result_does_not_depend_on_time_units(self):
        trace = self.signal + self.fast + self.slow
        in_ms = idea.subtract_burn_in(self.time, trace, (0, 99))
        in_s = idea.subtract_burn_in(self.time / 1000, trace, (0, 99))
        np.testing.assert_allclose(in_ms, in_s, atol=1e-8)

    def test_accepts_lists_and_leaves_input_unchanged(self):
        trace = (self.fast + self.slow).tolist()
        original = trace.copy()
        idea.subtract_burn_in(self.time.tolist(), trace, (0, 99))
        self.assertEqual(trace, original)

    def test_warns_when_drift_is_longer_than_fit_range(self):
        trace = self.fast + 0.05 * np.exp(-self.time / 500)
        with self.assertWarns(RuntimeWarning):
            idea.subtract_burn_in(self.time, trace, (0, 99))

    def test_rejects_invalid_input(self):
        trace = self.fast
        cases = [
            (TypeError, self.time, trace, [0, 99], 2),
            (ValueError, self.time, trace, (0, 400), 2),
            (ValueError, self.time, trace, (0, 8), 2),
            (ValueError, self.time, trace, (0, 99), 3),
            (ValueError, self.time[:-1], trace, (0, 99), 2),
            (ValueError, self.time[::-1], trace, (0, 99), 2),
            (ValueError, self.time, np.ones(400), (0, 99), 2),
        ]
        for error, time, values, fit_range, phases in cases:
            with (
                self.subTest(fit_range=fit_range, phases=phases),
                self.assertRaises(error),
            ):
                idea.subtract_burn_in(time, values, fit_range, phases=phases)


if __name__ == "__main__":
    unittest.main()
