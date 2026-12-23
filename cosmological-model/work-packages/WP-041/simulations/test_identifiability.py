"""Exact counterexamples for P9 and P14. No astronomical data."""
import unittest
from fractions import Fraction
from itertools import product


def viable_scores(accepted, universe):
    """Uniform finite product space. Empty projections have undefined deficit."""
    if not accepted or not accepted <= universe:
        raise ValueError("expected a nonempty subset")
    box = set(product(*map(set, zip(*accepted))))
    return Fraction(len(accepted), len(universe)), 1 - Fraction(len(accepted), len(box))


def sky_scores(points):
    """Each pair contains signed pole projection and image handedness."""
    q = sum(3 * mu**2 - 1 for mu, _ in points)
    d = sum(mu * sign for mu, sign in points)
    return Fraction(q, 2 * len(points)), Fraction(d, len(points))


class Identifiability(unittest.TestCase):
    def test_same_volume_different_dependence(self):
        grid = set(product(range(4), repeat=2))
        square = {(x, y) for x, y in grid if max(x, y) < 2}
        diagonal = {(x, y) for x, y in grid if x == y}
        self.assertEqual(viable_scores(square, grid), (Fraction(1, 4), 0))
        self.assertEqual(viable_scores(diagonal, grid), (Fraction(1, 4), Fraction(3, 4)))

    def test_no_viable_state(self):
        with self.assertRaises(ValueError):
            viable_scores(set(), {(0, 0)})

    def test_same_axis_opposite_handedness(self):
        sample = [(1, 1), (-1, -1), (0, 1), (0, -1)]
        mirrored = [(mu, -sign) for mu, sign in sample]
        self.assertEqual(sky_scores(sample), (Fraction(1, 4), Fraction(1, 2)))
        self.assertEqual(sky_scores(mirrored), (Fraction(1, 4), Fraction(-1, 2)))
