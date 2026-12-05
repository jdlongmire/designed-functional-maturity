import numpy as np
w=1/3;eps=.1;rho0=3/(8*np.pi)
for n in (32,64,128,256):
 r=np.linspace(0,1,n+1);rho=rho0*(1+eps*r*r);p=w*rho
 M=4*np.pi*rho0*(r**3/3+eps*r**5/5)
 G2=1+r*r-np.divide(2*M,r,out=np.zeros_like(r),where=r>0)
 N=(rho/rho0)**(-w/(1+w))
 dln=np.gradient(np.log(N),r,edge_order=2)
 exact=-w/(1+w)*2*eps*r/(1+eps*r*r)
 errors=[max(abs(dln[1:-1]-exact[1:-1])),min(G2),max(abs(G2[1:]*dln[1:]-G2[1:]*exact[1:]))]
 expected={32:[3.5008908977063324e-6,.94,6.603553208341106e-6],64:[8.810563561709173e-7,.94,1.659008258263206e-6],128:[2.2096243552927053e-7,.94,4.157301612683906e-7],256:[5.532598602864258e-8,.94,1.0405253295792116e-7]}
 np.testing.assert_allclose(errors,expected[n],rtol=1e-5,atol=1e-12)
 print(n,*errors)
