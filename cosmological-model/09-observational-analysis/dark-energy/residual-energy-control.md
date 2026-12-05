# Residual deployment energy control
Exploratory homogeneous flat FLRW comparison, not matched radial geometry. Parent compensated-entropy-control.md. Actual container Python SciPy executed. No canonical change. Reference m=.315,r=.000092,L=1-m-r, ai=4.40042708515949e-5. Add separately conserved component X=dx*a^(-n), n=3(1+w), and shift matter dm=-dx*ai^(3-n), giving exact initial density compensation. dx=((73/67.4)^2-1)/(1-ai^(3-n)), target selected. All coefficients in outer present critical density units. Retain existing Lambda, so this is extra energy, not replacement. At equal scale factor H/Href=sqrt(1+(dm/a³+dx/a^n)/E), E=m/a³+r/a⁴+L. Results w, dm, dx, fractional H excess at last scattering, a=.5, today:
-1,-1.4747548367e-14,.173075399096599,1.608928546e-10,.02663452246,.08308605341
-.95,-6.6404208544e-14,.173075399096651,4.593283531e-10,.02951096748,.08308605341
-.9,-2.9900013227e-13,.173075399096883,1.311274200e-9,.03269320622,.08308605341
-.8,-6.0620977042e-12,.173075399102646,1.068425259e-8,.04010385050,.08308605341
Homogeneous luminosity distance ratios at z=.1,.5,1,2 respectively:
-1: .92650438,.93842162,.94950841,.96168617
-.95: .92603632,.93678754,.94737419,.95952091
-.9: .92556473,.93509881,.94511754,.95717183
-.8: .92461087,.93155079,.94020834,.95184937
Reproduction:
```python
import numpy as np
from scipy.integrate import quad
m=.315;r=.000092;L=1-m-r;d=(73/67.4)**2-1;i=4.40042708515949e-5
for w in [-1,-.95,-.9,-.8]:
 n=3*(1+w);dx=d/(1-i**(3-n));dm=-dx*i**(3-n)
 E=lambda a:m/a**3+r/a**4+L
 F=lambda a:np.sqrt(1+(dm/a**3+dx/a**n)/E(a))
 print(w,dm,dx,[(a,F(a)-1) for a in [i,1/1090,.1,.5,1]],[(z,quad(lambda z:1/np.sqrt(E(1/(1+z)))/F(1/(1+z)),0,z)[0]/quad(lambda z:1/np.sqrt(E(1/(1+z))),0,z)[0]) for z in [.1,.5,1,2]])
```
Tiny early background impact does not establish CMB compatibility: distance to last scattering changes. No local/global Hubble tension solution; homogeneous H differs everywhere. Spatially varying vacuum cannot be separately conserved with T=-rho g unless rho constant; scalar gradients or interactions required. Constant w negative barotropic fluid has negative adiabatic sound speed squared, not a stable microphysical realization; canonical scalar can have rest-frame sound speed c but needs potential and initial data. w=-1 equivalent to additional Lambda. No independent magnitude derivation, A5 if asserted as explanation. Next consolidate and audit controls, compare joint distances, growth, radiation, scalar dynamics and commissioning. Primary sources and empirical fit pending. Prior execution provenance audit outstanding; only current calculation verified by actual local run.
