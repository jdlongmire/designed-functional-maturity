"""Evaluate the frozen v1 gates on a fresh run and check the committed record."""
import json
from fractions import Fraction
from pathlib import Path
import unittest

from isolated import run, profile, flow


class Isolated(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = run()

    def test_archive(self):
        path = Path(__file__).resolve().parents[1]/'results'/'isolated.json'
        saved = json.loads(path.read_text())
        self.assertEqual(self.rows, saved)

    def check_refinement(self, group, limit):
        errors = [x['error'] for x in sorted(group, key=lambda x: x['n'])]
        self.assertEqual(len(errors), 3)
        self.assertLess(errors[-1], limit)
        for coarse, fine in zip(errors, errors[1:]):
            self.assertGreater(coarse, 3*fine)

    def test_e01(self):
        rows = self.rows['E01']
        self.assertEqual(len(rows), 60)
        for x in rows:
            self.assertGreater(x['center'], 0)
            self.assertIn(dict(x, w=-x['w']), rows)
            if x['n'] == 400:
                self.assertLess(x['error'], .1)
        for w in (-8,-2,2,8):
            for t in (1,2):
                a = [x for x in rows if x['w']==w and x['t']==t and x['differential']]
                self.check_refinement(a,.1)

    def test_e02(self):
        rows = self.rows['E02']
        self.assertEqual(len(rows), 9)
        for x in rows:
            self.assertGreater(x['minimum'],0)
            if not x['g']:
                self.assertLess(abs(x['scale']-1.5),1e-12)
        for g in (.25,1):
            self.check_refinement([x for x in rows if x['g']==g],1e-4)

    def test_e03_e04(self):
        rows = self.rows['E03_E04']
        self.assertEqual(len(rows),48)
        for r in (0,.5):
            for cfl in (.25,.5):
                block = [x for x in rows if x['R']==r and x['cfl']==cfl]
                for n in (80,160,320):
                    e = [x['error'] for x in block if x['n']==n]
                    self.assertLess(max(e)-min(e),1e-8)
                for length in (3,4):
                    for end in (False,True):
                        self.check_refinement([x for x in block if x['length']==length
                                               and x['neumann']==end], .01)
        for x in rows:
            if x['n']==320:
                self.assertLess(x['gradient'],.03)
                if x['R']:
                    self.assertGreater(x['peak'],0)
                    self.assertLess(abs(x['peak']/x['exact_peak']-1),.02)

    def test_g0(self):
        g = self.rows['G0']
        self.assertEqual(g['samples'],601)
        self.assertEqual(g['outgoing_at_four'],2.)
        for key in ('core','matching','exterior','null','ingoing_at_four','clock_error'):
            self.assertLess(abs(g[key]),1e-12)

    def test_g0_midpoint_stress_followup(self):
        # Exploratory cross-check of section 17, not a predeclared gate.
        r0, h0 = Fraction(3, 2), Fraction(1, 4)
        s, ds, dds = profile(r0 - 1)
        exact = -h0**2*(4*r0*s*ds + r0**2*(ds**2 + s*dds))
        self.assertEqual(exact, Fraction(-3465, 4096))
        f, df, ddf = profile(.5)
        r, H = 1.5, .25
        rho8 = H**2*(3*f*f+2*r*f*df)
        pt8 = -H**2*(3*f*f+6*r*f*df+r*r*(df*df+f*ddf))
        self.assertLess(rho8+pt8,0)
        def mass(x):
            return x*flow(x)**2/2

        h = 1e-4
        dm = (mass(r+h)-mass(r-h))/(2*h)
        ddm = (mass(r+h)-2*mass(r)+mass(r-h))/h**2
        self.assertAlmostEqual(rho8+pt8, 2*dm/r**2-ddm/r, places=6)
