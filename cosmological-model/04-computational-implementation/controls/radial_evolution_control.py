import numpy as np
from scipy.integrate import solve_ivp
for n in (64,128,256):
 r=np.linspace(0,1,n+1); h=r[1]; w=1/3; rho0=3/(8*np.pi)
 def d(x):
  z=np.gradient(x,h,edge_order=2); z[0]=0; return z
 def fields(y):
  A,V,Q,B=y.reshape(4,-1); Rp=A+r*d(A); rho=(3*Q+r*d(Q))/(4*np.pi*A*A*Rp); N=(rho/rho[0])**(-w/(1+w)); G=Rp/B
  return A,V,Q,B,Rp,rho,N,G
 def rhs(t,y):
  A,V,Q,B,Rp,rho,N,G=fields(y); p=w*rho; grad=d(np.log(N)); g=np.divide(grad,r,out=np.zeros_like(r),where=r>0); g[0]=g[1]
  return np.array([N*V,N*(G/B*g-Q/A**2-4*np.pi*p*A),-N*4*np.pi*p*A*A*V,N*B*(V+r*d(V))/Rp]).ravel()
 A=np.ones_like(r); V=A.copy(); Q=.5+.03*r*r; B=1/np.sqrt(1-.06*r**4); y=np.array([A,V,Q,B]).ravel()
 s=solve_ivp(rhs,(0,.05),y,rtol=1e-9,atol=1e-11,max_step=h*.2); assert s.success
 A,V,Q,B,Rp,rho,N,G=fields(s.y[:,-1]); residual=G**2-(1+r*r*V*V-2*r*r*Q/A); mask=r<=.7
 print(n, max(abs(residual[mask])),min(Rp),min(rho),np.interp(.5,r,V),np.interp(.5,r,A))
