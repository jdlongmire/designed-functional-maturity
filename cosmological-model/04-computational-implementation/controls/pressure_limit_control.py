import numpy as np
from scipy.integrate import solve_ivp
# G=c=1, flat homogeneous, H_initial=1, Lambda=0, radius label=1
# M=4pi rho R^3/3; U=dR/dtau; p=w rho
for w in (0,1/3,1):
 for tol in (1e-6,1e-9,1e-12):
  def rhs(t,y):
   R,U,M=y; p=w*3*M/(4*np.pi*R**3)
   return U,-M/R**2-4*np.pi*p*R,-4*np.pi*p*R**2*U
  t=np.linspace(0,2,201); sol=solve_ivp(rhs,(0,2),(1,1,.5),t_eval=t,rtol=tol,atol=tol*.01)
  assert sol.success
  R,U,M=sol.y; exact=(1+1.5*(1+w)*t)**(2/(3*(1+w)))
  err=max(abs(R/exact-1)); constraint=max(abs(U**2-2*M/R)); mass=max(abs(2*M*R**(3*w)-1))
  print(w,tol,err,constraint,mass)
  if tol==1e-12: assert max(err,constraint,mass)<1e-9
