# Pressure horizon control
Exploratory parent growing-mode-pressure-control.md. One new artifact, no canonical change. Actual container SciPy quad/brentq executed 2026-12-04. Flat reference background H0=67.4, m=.315,r=.000092,L=1-m-r, baryon=.049, photon=.0000545. Comoving sound reach integral cs da/(a²H). Constant c/sqrt(3) is radiation-fluid diagnostic, not universal upper bound or realistic late baryonic sound speed; light reach is causal bound in this geometry. At ai=4.40042708515949e-5, photon-baryon reach to a*=1/1090 is 133.17364868681304 Mpc, vs full mathematical extension 144.45983390175775. Target radial scale 667 Mpc is 5.0085 times finite acoustic reach. Constant radiation sound speed through today yields 8154.977019559826 Mpc, crosses 667 Mpc at a=.00802889761032642 (z~123.55), after recombination; not evidence actual plasma remains coupled. Light reach 14124.834532434232 Mpc. Synchronized 60 kyr light reach .01839612166914352 Mpc, much smaller than target. A central pressure signal cannot traverse 667 Mpc before last scattering in this reference control; pre-established distributed gradients or later causal evolution remain distinct possibilities. No claim of universal exclusion, no solved pressure-bearing geometry. Entropy gradients alone do not determine pressure without composition and equation of state. For adiabatic radiation p=rho/3, uniform rho implies uniform p regardless of entropy labels. Need independently specified multi-component entropy perturbations and stress-energy evolution; test CMB and remote dipoles. Primary verification and independent review pending.
```python
from scipy.integrate import quad
from scipy.optimize import brentq
from math import sqrt
m=.315;r=.000092;L=1-m-r;A=3*.049/(4*.0000545);C=299792.458/67.4
ast=1/1090;ai=4.40042708515949e-5
f=lambda a:C/sqrt(r+m*a+L*a**4)
s=lambda a:f(a)/sqrt(3*(1+A*a))
print(quad(s,ai,ast)[0],quad(s,0,ast)[0],quad(f,ai,1)[0],quad(f,ai,1)[0]/sqrt(3))
print(brentq(lambda a:quad(f,ai,a)[0]/sqrt(3)-667,ai,1))
print(quad(f,.9999958641565144,1)[0])
```
