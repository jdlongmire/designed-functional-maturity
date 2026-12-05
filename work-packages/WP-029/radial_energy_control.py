import numpy as np
from scipy.integrate import solve_ivp
for n in (64,128,256):
 r=np.linspace(0,1,n+1); h=r[1]; w=1/3; rho0=3/(8*np.pi)
 def d(x):
  z=np.gradient(x,h,edge_order=2); z[0]=0; return z
 def fields(y):
  A,V,Q,B,rho=y.reshape(5,-1); Rp=A+r*d(A); N=(rho/rho[0])**(-w/(1+w)); G=Rp/B
  return A,V,Q,B,rho,Rp,N,G
 def rhs(t,y):
  A,V,Q,B,rho,Rp,N,G=fields(y); p=w*rho; grad=d(np.log(N)); g=np.divide(grad,r,out=np.zeros_like(r),where=r>0); g[0]=g[1]; expansion=(V+r*d(V))/Rp
  return np.array([N*V,N*(G/B*g-Q/A**2-4*np.pi*p*A),-N*4*np.pi*p*A*A*V,N*B*expansion,-N*(rho+p)*(expansion+2*V/A)]).ravel()
 A=np.ones_like(r); V=A.copy(); Q=.5+.03*r*r; B=1/np.sqrt(1-.06*r**4); rho=rho0*(1+.1*r*r); y=np.array([A,V,Q,B,rho]).ravel()
 s=solve_ivp(rhs,(0,.05),y,rtol=1e-10,atol=1e-12,max_step=h*.2,t_eval=np.linspace(0,.05,51)); assert s.success
 mask=r<=.7; em=eg=0; mr=mp=1e9
 for y in s.y.T:
  A,V,Q,B,rho,Rp,N,G=fields(y); em=max(em,max(abs(((3*Q+r*d(Q))/(4*np.pi*A*A*Rp)/rho-1)[mask]))); eg=max(eg,max(abs((G**2-1-r*r*V*V+2*r*r*Q/A)[mask]))); mr=min(mr,min(rho)); mp=min(mp,min(Rp))
 print(n,em,eg,mr,mp)
