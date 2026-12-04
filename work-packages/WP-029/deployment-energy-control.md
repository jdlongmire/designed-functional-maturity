# Conserved deployment energy control
Exploratory only; parent deployment-expansion-control.md. Scope one new WP029 artifact, no hard core change. In c=1 units separately conserved rho_X=C/(1+(a/ac)^6), C>0, yields w=-1+2x/(1+x), x=(a/ac)^6. Early vacuum-like, late stiff, not late dark energy or cold dark matter. Adiabatic derivative c_a²=w-dw/dln(a)/(3(1+w))= -3+4x/(1+x), negative early; barotropic interpretation has gradient instability, scalar realization requires separate perturbation prescription. Flat reference E=r+m*a+L*a^4, F²=1+B*(a/ac)^4/(1+(a/ac)^6)*E(ac)/E(a). B is twice extra/reference density ratio at ac. Actual container SciPy quad/brentq execution: fit drag ratio q=67.4/73 on untruncated mathematical control, fixed ionization and epochs. ac,B,rs ratio,D ratio,D/rs ratio:
.0002,1.248045513,.922083610,.978406816,1.061082536
.0004,.897793176,.922678195,.952671277,1.032506548
.0008,1.191885015,.925551662,.917941270,.991777453
.0016,7.017069432,.927867489,.910683561,.981480191
Finite ai=4.40042708515949e-5 with B=1 (not fitted), same ac values: rs ratios .85686212,.83742737,.85703937,.90826156; D/rs ratios 1.14622324,1.13200144,1.08329848,1.08206056. Thus untruncated inverse result cannot be transferred to finite DFM boundary. No independent prediction or fit; no primary verification.
Reproduction:
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
m=.315;r=.000092;L=1-m-r;A=3*.049/(4*.0000545);ast=1/1090;ad=1/1060;ai=4.40042708515949e-5;q=67.4/73
E=lambda a:r+m*a+L*a**4
s=lambda a:1/np.sqrt(3*(1+A*a)*E(a))
d=lambda a:a*a/np.sqrt(E(a))*((A*a)**2+16/15*(1+A*a))/(1+A*a)**2
for ac in [.0002,.0004,.0008,.0016]:
    F=lambda a,B:np.sqrt(1+B*(a/ac)**4/(1+(a/ac)**6)*E(ac)/E(a))
    B=brentq(lambda B:quad(lambda a:s(a)/F(a,B),0,ad)[0]/quad(s,0,ad)[0]-q,0,100)
    for lo,b in [(0,B),(ai,1)]:
        S=quad(lambda a:s(a)/F(a,b),lo,ast)[0]/quad(s,0,ast)[0]
        D=np.sqrt(quad(lambda a:d(a)/F(a,b),lo,ast,epsabs=1e-20)[0]/quad(d,0,ast,epsabs=1e-20)[0])
        print(ac,b,lo,S,D,D/S)
```
Unified control rho= rho_m0 a^-3+rho_L, p=-rho_L, exactly background and perfect-fluid perturbation equivalence to dust+Lambda for common velocity and zero pressure perturbation; relabeling is not explanatory progress. A common field with transient, clustering and vacuum regimes needs specified action, stability, perturbations and independent parameter constraints. Next prioritize radial geometry rather than adding fitted components; retain genuine dark components as admissible. No empirical claim. 
