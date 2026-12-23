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


class CalculateNpqtTests(unittest.TestCase):
    def test_returns_npqt(self):
        # 4.88 / (400 / 100 - 1) - 1 = 4.88 / 3 - 1
        self.assertAlmostEqual(
            idea.calculate_npqt(fm_prime=400, fo_prime=100),
            0.6266667,
        )

    def test_unquenched_leaf_is_zero(self):
        self.assertAlmostEqual(idea.calculate_npqt(fm_prime=588, fo_prime=100), 0.0)

    def test_equal_fo_prime_and_fm_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_npqt(fm_prime=100, fo_prime=100)

    def test_zero_fo_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_npqt(fm_prime=400, fo_prime=0)


class CalculateQiTests(unittest.TestCase):
    def test_returns_qi(self):
        self.assertAlmostEqual(idea.calculate_qi(fm=600, fm_double_prime=400), 0.5)

    def test_zero_fm_double_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_qi(fm=600, fm_double_prime=0)


class CalculateQeSvTests(unittest.TestCase):
    def test_returns_qe_sv(self):
        self.assertAlmostEqual(
            idea.calculate_qe_sv(fm=600, fm_prime=300, fm_double_prime=400),
            0.5,
        )

    def test_zero_denominator(self):
        for fm_prime, fm_double_prime in ((0, 400), (300, 0)):
            with (
                self.subTest(fm_prime=fm_prime, fm_double_prime=fm_double_prime),
                self.assertRaises(ZeroDivisionError),
            ):
                idea.calculate_qe_sv(
                    fm=600,
                    fm_prime=fm_prime,
                    fm_double_prime=fm_double_prime,
                )


class CalculateQeTests(unittest.TestCase):
    def test_returns_qe(self):
        self.assertAlmostEqual(
            idea.calculate_qe(fm_double_prime=300, fm_prime=200),
            0.5,
        )

    def test_zero_fm_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_qe(fm_double_prime=300, fm_prime=0)


class CalculateNpqTests(unittest.TestCase):
    def test_returns_npq(self):
        self.assertAlmostEqual(idea.calculate_npq(fm=500, fm_prime=250), 1.0)

    def test_zero_fm_prime(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_npq(fm=500, fm_prime=0)


class CalculatePhiNoTests(unittest.TestCase):
    def test_returns_phi_no(self):
        self.assertAlmostEqual(idea.calculate_phi_no(fs=100, fm=500), 0.2)

    def test_zero_fm(self):
        with self.assertRaises(ZeroDivisionError):
            idea.calculate_phi_no(fs=100, fm=0)


class CalculatePhiNpqTests(unittest.TestCase):
    def test_returns_phi_npq(self):
        self.assertAlmostEqual(idea.calculate_phi_npq(phi2=0.6, phi_no=0.2), 0.2)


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
