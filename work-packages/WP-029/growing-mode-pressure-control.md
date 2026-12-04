# Growing-mode and pressure control
Exploratory, parent recovered-radial-state.md and radial-expansion-control.md. No canonical change. Actual container SciPy quad/brentq executed this turn. Equal extrapolated age two homogeneous limiting regions, not continuous radial solution. Units outer H0, m=.315 L=.685 h=73/67.4. x=.1795154136498602 k=.308559985446724 T=.9509854899517175. At same time exterior a, central a, density contrast, H contrast:
.01,.00831441302849,-.00849158160873,.00283511900799
.03,.0250843289816,-.0251282382635,.00841634390863
.1,.0852420146055,-.0799105000175,.0270249410628
.3,.269057320782,-.210011962963,.0708494657405
.5,.468049782181,-.305255590194,.095196085702
1,1,-.430109797937,.0830860534124
Reproduction:
```python
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np
m=.315; L=.685; h=73/67.4
T=quad(lambda a:1/np.sqrt(m/a+L*a*a),0,1)[0]
x=brentq(lambda x:quad(lambda a:1/np.sqrt(x/a+h*h-x-L+L*a*a),0,1)[0]-T,.001,1)
k=h*h-x-L
for ae in [.01,.03,.1,.3,.5,1]:
    t=quad(lambda a:1/np.sqrt(m/a+L*a*a),0,ae)[0]
    ac=brentq(lambda a:quad(lambda u:1/np.sqrt(x/u+k+L*u*u),0,a)[0]-t,1e-10,2)
    print(ae,ac,x/m*(ae/ac)**3-1,np.sqrt(x/ac**3+k/ac**2+L)/np.sqrt(m/ae**3+L)-1)
```
Equal-age condition is mathematical control only, no actual zero-radius history asserted. Small early contrast does not prove CMB compatibility; radiation omitted. Contrast with uniform-present-density inverse profile, which has unequal extrapolated origin times (decaying-mode contribution). Both target-selected, accommodation only.
Pressure-bearing Lemaître metric ds²=-N²dt²+B²dr²+R²dOmega². In G=c=1, Misner-Sharp matter mass excluding Lambda satisfies 1-2M/R-Lambda R²/3=-(dot R/N)²+(R'/B)²; M'=4pi rho R²R', dot M=-4pi p R² dot R, p'=-(rho+p)N'/N, dot rho=-(rho+p)(dot B/B+2dot R/R). Requires equation of state, constraints, regular center, causal stable sound speed and initial data. Pressure gradients may redistribute energy through work and alter acceleration; comoving perfect fluid has no heat flux. No pressure evolution solved. Radiation p=rho/3 has cs=1/sqrt(3); sound travel limited by actual conformal history. Do not assume pressure removes present deficit or produces desired H. Next specify finite initial profiles and solve pressure-bearing equations or controlled linear perturbations, compare density/velocity and radiation observables. Primary verification, independent audit, remote dipoles and commissioning interface pending. Prior execution claims require independent audit; only this turn's two-region calculation directly executed here.
