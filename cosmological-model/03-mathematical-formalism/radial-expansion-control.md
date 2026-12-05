# Radial expansion control
Exploratory WP029, no canonical change. Maintained terrestrial boundary is supernatural; no clock separation requirement on LTB. In G=c=1, dust LTB Rdot²=2M/R+2E+Lambda R²/3, rho=M'/(4pi R² R'), Hparallel=Rdot'/R', Hperp=Rdot/R. Central past radial null dt/dr=-R'/sqrt(1+2E), dz/dr=(1+z)Rdot'/sqrt(1+2E), D_A=R, D_L=(1+z)²R. Require regular center M=O(r³), E=O(r²), R'>0, M'>=0, smooth exterior and no shell crossing over actual domain. Radial deployment does not entail present inhomogeneity.
Restricted equal-extrapolated-age central/exterior dust+Lambda benchmark, gauge R(today,r)=r. Outer H=67.4, Omega_m=.315, Omega_L=.685, inner H=73, same physical Lambda. Let h=73/67.4, x=inner physical density in outer critical units, k=h²-x-.685. Equal mathematical age integral from zero (not actual DFM history) fixes x by integral da/sqrt(x/a+k+.685a²)=outer integral. Actual local SciPy execution yields outer dimensionless age .9509854899517175, x=.17951541364985996, contrast -43.0109797937%, k=.30855998544672425, inner Omega_m=.15302973175305648. No radiation, no full radial interpolation or light cone fit. Equal extrapolated age is optional control, not PI condition. Finite boundary can change this relation, but must specify initial data independently. Illustrative low-z velocity difference Delta H times radius at 100,300,1000 Mpc gives 560,1680,5600 km/s; last is only dimensional extrapolation, not actual peculiar velocity or kSZ prediction. Need off-center CMB dipoles, kSZ, BAO, lensing, SN distances, redshift drift and growth. Smooth dust center with Lambda=0 has nonnegative local deceleration; radial light cone effects at finite redshift remain possible. No galaxy-scale missing mass mechanism follows from spherical background. No primary verification or empirical fit.
Reproduce:
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
L=.685;m=.315;h=73/67.4
T=quad(lambda a:1/np.sqrt(m/a+L*a*a),0,1)[0]
x=brentq(lambda x:quad(lambda a:1/np.sqrt(x/a+h*h-x-L+L*a*a),0,1)[0]-T,.001,1)
print(T,x,x/m-1,h*h-x-L,x/h**2)
```
Next construct smooth M,E profile with independent scale, solve null equations and screen shell crossing; compare finite boundary versus equal-age control. Prior numerical provenance requires independent audit.
