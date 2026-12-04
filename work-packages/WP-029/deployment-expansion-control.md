# Deployment-conditioned expansion sensitivity
Exploratory control under maintained-boundary-baseline.md and acoustic-diffusion-control.md. Actual container Python SciPy/NumPy execution this iteration independently reproduced PR75 ratios. No primary-source verification. Fixed fully ionized plasma, fixed last scattering, fixed reference H(a), untruncated mathematical integration domain for this diagnostic only (not proposed historical origin). Define F=H/H_ref. Uniform F=73/67.4=1.0830860534 gives acoustic ratio q=1/F and diffusion length sqrt(q), ratio increase 4.07142%. Uniform opacity multiplier F would restore ratio in toy model, not independently justified. Flat fixed geometry implies total density multiplier F²=1.1730754, not an inferred component.
Two-bin inverse diagnostic: u_j=1/F_j, S_j and D_j normalized acoustic and diffusion variance weights. Solve sum S_j u_j=q, sum D_j u_j=q². Split at Or/Om gives weights S=(.4293913376,.5706086624), D=(.0500560821,.9499439179), F=(.97103517,1.18607936). Split at a*/2 gives F=(1.01535691,1.21068058); split at .8a* gives F=(1.04526515,1.39426718). Target-matched accommodation only, not a joint BAO/CMB fit: target q applied to last-scattering acoustic length, not separately computed drag ruler. Piecewise discontinuous H not an admissible smooth ordinary GR history without matching; use only sensitivity. Fixed ionization and a* are not self-consistent under changed H. For flat GR, extra density =3(H²-H_ref²)/(8pi G), and conserved extra fluid p_X/c²=-rho_X-(a/3)d rho_X/da; no freely specified H without physical source. Negative early residual in equality split excludes a purely additive nonnegative density interpretation at fixed other contents. Homogeneous curvature alone scales a^-2 and cannot be freely adjusted in time. Need independent physical source, smooth evolution, recombination, perturbations, BAO and late geometry. No dark matter/energy solution claimed. No canonical change.
```python
from scipy.integrate import quad
import numpy as np
m=.315;r=.000092;A=3*.049/(4*.0000545);L=1-m-r;ast=1/1090;q=67.4/73
s=lambda a:299792.458/67.4/np.sqrt(3*(1+A*a)*(r+m*a+L*a**4))
d=lambda a:a*a/np.sqrt(r+m*a+L*a**4)*((A*a)**2+16/15*(1+A*a))/(1+A*a)**2
for split in [r/m,ast/2,ast*.8]:
    M=np.array([[quad(s,0,split)[0]/quad(s,0,ast)[0],quad(s,split,ast)[0]/quad(s,0,ast)[0]],[quad(d,0,split,epsabs=1e-20)[0]/quad(d,0,ast,epsabs=1e-20)[0],quad(d,split,ast,epsabs=1e-20)[0]/quad(d,0,ast,epsabs=1e-20)[0]]])
    u=np.linalg.solve(M,[q,q*q])
    print(split,M,1/u)
```
