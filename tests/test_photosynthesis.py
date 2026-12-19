"""Tests for photosynthesis parameter calculations."""

import unittest

import ideaspec as idea


class CalculateFvFmTests(unittest.TestCase):
    def test_returns_fv_fm(self):
        result = idea.calculate_fv_fm(fo=100, fm=500)
        self.assertAlmostEqual(result, 0.8)
        self.assertIsInstance(result, float)

    def test_zero_fm(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_fv_fm(fo=100, fm=0)


class CalculateNpqTests(unittest.TestCase):
    def test_returns_npq(self):
        self.assertAlmostEqual(idea.calculate_npq(fm=500, fm_prime=250), 1.0)

    def test_zero_fm_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_npq(fm=500, fm_prime=0)


class CalculatePhi2Tests(unittest.TestCase):
    def test_returns_phi2(self):
        self.assertAlmostEqual(idea.calculate_phi2(fs=100, fm_prime=500), 0.8)

    def test_zero_fm_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_phi2(fs=100, fm_prime=0)


class CalculateQpTests(unittest.TestCase):
    def test_returns_qp(self):
        self.assertAlmostEqual(
            idea.calculate_qp(fs=200, fo_prime=100, fm_prime=500),
            0.75,
        )

    def test_equal_fo_prime_and_fm_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_qp(fs=200, fo_prime=500, fm_prime=500)


class CalculateQlTests(unittest.TestCase):
    def test_returns_ql(self):
        self.assertAlmostEqual(
            idea.calculate_ql(fs=200, fo_prime=100, fm_prime=500),
            0.375,
        )

    def test_zero_fs(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_ql(fs=0, fo_prime=100, fm_prime=500)


if __name__ == "__main__":
    unittest.main()
