"""Exact consistency checks for the analytic review. No evolution or sky fit."""
from fractions import Fraction as Q
import unittest


class StaticIdentities(unittest.TestCase):
    def test_pressure_and_lapse_inequalities(self):
        for i in range(9):
            for j in range(8):
                u, z = Q(i, 24), Q(j, 24)
                f = 1 - 2*u - z
                self.assertGreater(f, 0)
                slope = (u-z)/f
                self.assertLessEqual(abs(slope), 1)
                self.assertEqual(1-slope, (1-3*u)/f)
                self.assertEqual(u/(1-2*u)-slope, z*(1-3*u)/((1-2*u)*f))
                self.assertLessEqual(slope, u/(1-2*u))

    def test_local_compactness_vs_theorem(self):
        # q = sqrt(1 + 3 lambda). 9 times the excess over 1/3 is q(2-q).
        for i in range(25):
            q = 1 + Q(i, 24)
            lam = (q*q-1)/3
            self.assertEqual(2-3*lam+2*q-3, q*(2-q))
            self.assertGreaterEqual(q*(2-q), 0)

    def test_reference_case(self):
        # M = a/6. Squared bounds avoid floating-point square roots.
        self.assertEqual(1/(1-2*Q(1,6)), Q(3,2))
        self.assertEqual(3*2**2, 12)
