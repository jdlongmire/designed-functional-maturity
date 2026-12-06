import numpy as np
from scipy.integrate import solve_ivp
def evolve(n, end=.05, outer=1., initial=None, closure='onesided'):
 r=np.linspace(0,outer,n+1); h=r[1]; w=1/3; rho0=3/(8*np.pi)
 def d(x):
  z=np.gradient(x,h,edge_order=2); z[0]=0
  if closure=='flat': z[-1]=0
  return z
 def fields(y):
  A,V,Q,B,rho=y.reshape(5,-1); Rp=A+r*d(A); N=(rho/rho[0])**(-w/(1+w)); G=Rp/B
  return A,V,Q,B,rho,Rp,N,G
 def rhs(t,y):
  A,V,Q,B,rho,Rp,N,G=fields(y); p=w*rho; phi=np.log(N); grad=d(phi); g=np.divide(grad,r,out=np.zeros_like(r),where=r>0); g[0]=2*(phi[1]-phi[0])/h**2; expansion=(V+r*d(V))/Rp
  return np.array([N*V,N*(G/B*g-Q/A**2-4*np.pi*p*A),-N*4*np.pi*p*A*A*V,N*B*expansion,-N*(rho+p)*(expansion+2*V/A)]).ravel()
 A=np.ones_like(r); V=A.copy(); Q=.5+.03*r*r; B=1/np.sqrt(1-.06*r**4); rho=rho0*(1+.1*r*r); y=np.array([A,V,Q,B,rho]).ravel()
 if initial is not None: y=initial(r).ravel()
 s=solve_ivp(rhs,(0,end),y,rtol=1e-10,atol=1e-12,max_step=h*.2,t_eval=np.linspace(0,end,51)); assert s.success
 return r,s,fields,d
