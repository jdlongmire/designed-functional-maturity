# Acoustic diffusion control
Restricted fully ionized tight-coupling toy model, fixed background and last scattering a*=1/1090. Parent acoustic-boundary-control.md. In c=1 units k_D^-2= integral d eta [R²+16(1+R)/15]/[6 a n_e sigma_T (1+R)²]. For n_e proportional a^-3, d eta=da/(a²H), normalized diffusion variance integrand proportional a²/sqrt(Or+Om a+OL a^4) times bracket/(1+R)². Assume no inherited diffusion or acoustic phase; actual observed ruler requires perturbation solution. Executed locally with SciPy quad, using code below. At ai=4.40042708515949e-5 acoustic length ratio .9218731954058589, diffusion length ratio .999882497914698, diffusion/acoustic ratio 1.0846204259952423. At ai=.0001 ratios .8310163898517778,.9987325997209494,1.2018205800960025; at .0002 ratios .6871671970605625,.9910645758063423,1.4422466323272358. Baseline rd=147.1234858376718, rs=144.45983390175775 Mpc independently reproduced. Geometry rescaling cancels in angular scale ratio. For fixed ionization history with electron fraction nonincreasing toward last scattering, omitted diffusion fraction is no greater than fully ionized constant-fraction control (positive weight reweighted toward later epochs). This is conditional, not a recombination calculation. A roughly 8.46% ratio increase is an adverse cross-observable consequence of the target-selected boundary, not an empirical exclusion or novel prediction. Do not claim Hubble solution. Need independent ionization and perturbation prescriptions, verified TT/TE/EE data, full solver and joint likelihood. No primary source verification this iteration.
```python
from scipy.integrate import quad
from math import sqrt
m=.315;r=.000092;b=.049;g=.0000545;L=1-m-r;A=3*b/(4*g); ast=1/1090; ai=4.40042708515949e-5
s=lambda a:299792.458/67.4/sqrt(3*(1+A*a)*(r+m*a+L*a**4))
d=lambda a:a*a/sqrt(r+m*a+L*a**4)*((A*a)**2+16/15*(1+A*a))/(1+A*a)**2
for x in [0,ai,.0001,.0002]:
    S=quad(s,x,ast)[0]/quad(s,0,ast)[0]
    D=sqrt(quad(d,x,ast,epsabs=1e-20)[0]/quad(d,0,ast,epsabs=1e-20)[0])
    print(x,S,D,D/S)
```
