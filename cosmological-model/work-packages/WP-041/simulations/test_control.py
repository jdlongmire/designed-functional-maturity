import csv
import math
import pathlib
import unittest
from control import flow, measure, orbit


class Controls(unittest.TestCase):
    def test_origin(self):
        self.assertEqual(flow((0,0,0),1,2,3),(0,0,0))

    def test_inverse(self):
        for p in [(1,0,0),(.25,-.5,.5),(0,0,1)]:
            x,y,z = flow(p,1,2,3)
            for a,b in zip(p,((4*x+6*y)/52,(4*y-6*x)/52,z/4)):
                self.assertAlmostEqual(a,b)

    def test_resolutions(self):
        for n in [12,24,48]:
            count,q,exact,det = measure(n,1,2,1)
            self.assertGreater(count,0)
            self.assertLess(abs(q-1/math.sqrt(2)),1e-10)
            self.assertEqual(det,16)
            self.assertAlmostEqual(measure(n,1,0,1)[1],1,places=10)

    def test_spin_reversal(self):
        self.assertAlmostEqual(measure(12,1,-2,3)[1],measure(12,1,2,3)[1])

    def test_orbits(self):
        self.assertEqual(orbit(0,1),(-.5,1,0))
        self.assertEqual(orbit(1,0),(-.5,0,1))
        self.assertGreater(orbit(0,1.5)[0],0)

    def test_table(self):
        with (pathlib.Path(__file__).resolve().parents[1]/'results'/'sweep.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),72)
        self.assertEqual(len({tuple(r[k] for k in ('n','H','omega','t')) for r in rows}),72)
        for r in rows:
            self.assertAlmostEqual(float(r['q_particles']),float(r['q_exact']),places=9)
            self.assertAlmostEqual(float(r['density_ratio'])*float(r['determinant']),1,places=8)
