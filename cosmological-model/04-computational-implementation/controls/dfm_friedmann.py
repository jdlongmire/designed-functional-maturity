"""Finite-boundary FLRW control; no physical asynchrony implied."""
import math
from scipy.integrate import quad
H0=67.4 # illustrative km/s/Mpc, not a fitted result
MPC_KM=3.0856775814913673e19
YEAR=365.25*86400
OM,OR=0.315,9.2e-5
OL=1-OM-OR

def integrate(ai,af,om=OM,orr=OR,ol=OL,tol=1e-10):
    if not 0<ai<=af: raise ValueError('require 0 < ai <= af')
    def e(a): return math.sqrt(orr/a**4+om/a**3+ol)
    t=quad(lambda a:1/(a*e(a)),ai,af,epsabs=tol,epsrel=tol)[0]*MPC_KM/H0
    d=quad(lambda a:1/(a*a*e(a)),ai,af,epsabs=tol,epsrel=tol)[0]*299792.458/H0
    return t,d

def tests():
    for ai in (.001,.1,.5,.99):
        t,d=integrate(ai,1,1,0,0)
        assert math.isclose(t,2*MPC_KM/(3*H0)*(1-ai**1.5),rel_tol=1e-10)
        assert math.isclose(d,2*299792.458/H0*(1-math.sqrt(ai)),rel_tol=1e-10)
        assert math.isclose(integrate(ai,1,tol=1e-8)[0],integrate(ai,1,tol=1e-12)[0],rel_tol=1e-8)
    assert integrate(1,1)==(0,0)
    assert math.isclose(integrate(.1,.5)[0]+integrate(.5,1)[0],integrate(.1,1)[0],rel_tol=1e-10)
    print('All analytic, convergence, zero-duration and additivity tests passed.')
if __name__=='__main__':
    tests()
    print('ai,z_label,T_Gyr,ratio,comoving_Mpc')
    for ai in (.001,.01,.1,.25,.5,.75,.9,.99,.999):
        t,d=integrate(ai,1)
        print(f'{ai},{1/ai-1:.6g},{t/YEAR/1e9:.8g},{t/86400:.8g},{d:.8g}')
