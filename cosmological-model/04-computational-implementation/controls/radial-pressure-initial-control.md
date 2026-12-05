# Radial pressure initial-slice control
Actual container Python execution 2026-12-04. Parent pressure-limit-control.md. No new cosmological auxiliary. Historical run reported exact agreement with PR88; independent reproduction confirms agreement within tolerance, not environment-independent bitwise identity. Initial slice only, not time evolution. G=c=1, Lambda=0, R=r, U=r, rho0=3/(8pi), rho=rho0(1+0.1r²), p=rho/3, 0<=r<=1. M=4pi rho0(r³/3+0.1r^5/5), Gamma²=1+U²-2M/R=1-0.06r^4, B=1/Gamma. N=(rho/rho0)^(-1/4), normalized at center. Mass and metric constraints satisfied analytically. Euler acceleration contribution Gamma² partial_r ln N is inward for this increasing pressure profile. Regular center; outer edge is a sampled slice, not a matched evolution boundary. No full constraint propagation or spatial evolution established.
Executed reproduction:
```python
import numpy as np
w=1/3;eps=.1;rho0=3/(8*np.pi)
for n in (32,64,128,256):
 r=np.linspace(0,1,n+1);rho=rho0*(1+eps*r*r);p=w*rho
 M=4*np.pi*rho0*(r**3/3+eps*r**5/5)
 G2=1+r*r-np.divide(2*M,r,out=np.zeros_like(r),where=r>0)
 N=(rho/rho0)**(-w/(1+w))
 dln=np.gradient(np.log(N),r,edge_order=2)
 exact=-w/(1+w)*2*eps*r/(1+eps*r*r)
 print(n,max(abs(dln[1:-1]-exact[1:-1])),min(G2),max(abs(G2[1:]*dln[1:]-G2[1:]*exact[1:])))
```
n, interior lapse derivative error, min Gamma², pressure acceleration error including outer edge:
32,3.5008908977063324e-6,.94,6.603553208341106e-6
64,8.810563561709173e-7,.94,1.659008258263206e-6
128,2.2096243552927053e-7,.94,4.157301612683906e-7
256,5.532598602864258e-8,.94,1.0405253295792116e-7
Approximately second-order derivative convergence. This verifies a spatial operator against analytic initial data, not PDE convergence. Next evolve R,U,M with rho=M'/(4pi R² R'), lapse from EOS, regular center and causal outer boundary; monitor independent constraints and acoustic propagation. No primary source validation, independent review, empirical fit or commissioning solution. Parameters chosen for numerical verification only.

Executable regression: [PR89 initial operator](../tests/radial_pressure_initial_regression.py).
