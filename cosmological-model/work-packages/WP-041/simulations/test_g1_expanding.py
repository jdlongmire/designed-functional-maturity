"""Exact algebra checks for WP-041 section 22. No dynamical solver."""
from fractions import Fraction as Q
import unittest


def shell(y, d):
    # y = beta_minus + v, so beta_minus - v = 1/y.
    if y <= 1 or d <= 0:
        raise ValueError("require expansion and positive rest mass")
    minus = (y + 1/y)/2
    v = (y - 1/y)/2
    e = minus - d/2
    if e < 1 or 2*e*d >= 1:
        raise ValueError("outside the unbound exterior branch")
    return minus, minus-d, v, e


class ExpandingShell(unittest.TestCase):
    def test_crossing_identities(self):
        # Independent local values, deliberately not a pair of traced worldlines.
        for y, d in [(Q(3, 2), Q(1, 6)), (Q(2), Q(1, 5)),
                     (Q(3), Q(1, 4)), (Q(199, 100), Q(99**2, 19900))]:
            minus, plus, v, e = shell(y, d)
            f = 1-2*e*d
            self.assertEqual(minus**2-v**2, 1)
            self.assertEqual(plus**2-v**2, f)
            self.assertEqual(minus-plus, d)
            self.assertGreaterEqual(v, 3*d/2)
            self.assertGreaterEqual(plus+v, 3*d)
            self.assertLess((minus+v)/(plus+v), Q(4, 3))
            for w in (Q(1, 10), Q(1, 3)):
                for sign in (1, -1):
                    # sign +1 labels a retarded ray and -1 an advanced ray.
                    local = (plus-sign*v)/f/(minus-sign*v)
                    boundary = (1-sign*w)/(1-w*w)
                    simplified = (1+sign*w)*(minus+sign*v)/(plus+sign*v)
                    self.assertEqual(local/boundary, simplified)
                    self.assertGreater(simplified, 0)
                    if sign == 1:
                        self.assertGreater(simplified, 1)
                        self.assertLess(simplified, Q(8, 3))

    def test_marginal_outgoing_example(self):
        minus, plus, v, e = shell(Q(3, 2), Q(1, 6))
        self.assertEqual(e, 1)
        self.assertEqual(v, Q(5, 12))
        self.assertEqual((1+Q(1, 2))*(minus+v)/(plus+v), Q(27, 16))

    def test_scope(self):
        for y, d in [(Q(3, 2), Q(1, 4)), (Q(2), Q(1, 2)), (Q(1), Q(1, 6))]:
            with self.assertRaises(ValueError):
                shell(y, d)

    def test_echo_distinct_crossings(self):
        # Same boundary speed, separately evaluated outgoing and incoming legs.
        w = Q(1, 4)
        mo, po, vo, eo = shell(Q(3, 2), Q(1, 6))
        mi, pi, vi, ei = shell(Q(4, 3), Q(1, 12))
        self.assertEqual(eo, ei)
        outgoing = (1+w)*(mo+vo)/(po+vo)
        incoming = (1-w)*(mi-vi)/(pi-vi)
        radar = 2/(1/outgoing+1/incoming)
        self.assertLess(radar, 2*outgoing)
        self.assertLess(radar, Q(16, 3))
        self.assertEqual(24*Q(8, 3), 64)
