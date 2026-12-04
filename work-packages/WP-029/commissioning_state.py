"""Conditional FLRW commissioning reconstruction."""
from dfm_friedmann import integrate, H0, OM, OR, OL, YEAR
from scipy.optimize import brentq
from math import sqrt, isclose

def commissioning(years):
    a=brentq(lambda a: integrate(a,1)[0]/YEAR-years,.999,1,xtol=1e-15)
    t,d=integrate(a,1)
    assert isclose(t/YEAR,years,rel_tol=1e-8)
    return a,1/a-1,sqrt(OM/a**3+OR/a**4+OL)-1,a**-3-1,a**-4-1,d

if __name__=="__main__":
    for years in (50000,55000,60000):
        print(years,commissioning(years))
