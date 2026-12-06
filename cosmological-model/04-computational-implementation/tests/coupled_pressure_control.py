"""Coupled radiation-fluid constraint and pressure-work control.
Predeclared short-time smooth compensated perturbation, not a deployment model.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid, simpson
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solvers"))
from radial import evolve

def initial(r):
    # M/r^3=.5+epsilon*f; rho derived analytically from M'.
    z=(r-.5)/.2
    f=np.where(abs(z)<1,(1-z*z)**4,0.)
    fp=np.where(abs(z)<1,-8*z*(1-z*z)**3/.2,0.)
    Q=.5+.001*f
    rho=(3*Q+.001*r*fp)/(4*np.pi)
    return np.array([np.ones_like(r),np.ones_like(r),Q,1/np.sqrt(1+r*r-2*r*r*Q),rho])

def run(n,outer=1.,closure="onesided"):
    r,s,fields,d=evolve(n,end=.1,outer=outer,initial=initial,closure=closure)
    mask=r<=.8
    em=eg=0.
    work=[]
    j=np.argmin(abs(r-.75))
    for y in s.y.T:
        A,V,Q,B,rho,Rp,N,G=fields(y)
        assert min(rho)>0 and min(Rp)>0
        em=max(em,np.max(abs(((3*Q+r*d(Q))/(4*np.pi*A*A*Rp)/rho-1)[mask])))
        eg=max(eg,np.max(abs((G**2-1-r*r*V*V+2*r*r*Q/A)[mask])))
        work.append(-4*np.pi*(rho[j]/3)*(r[j]*A[j])**2*N[j]*r[j]*V[j])
    delta=r[j]**3*(s.y[:,-1].reshape(5,-1)[2,j]-s.y[:,0].reshape(5,-1)[2,j])
    balance=abs(delta-simpson(work,x=s.t))
    print(n,outer,closure,em,eg,balance,flush=True)
    return em,eg,balance,s.y[:,-1].reshape(5,-1),r
if __name__=="__main__":
    rows=[run(n) for n in (100,200,400)]
    assert rows[-1][0]<1e-4 and rows[-1][1]<1e-5
    assert rows[-1][2]<1e-7
    assert rows[-1][0]<rows[0][0]/8 and rows[-1][1]<rows[0][1]/8
    a=rows[1]
    for b in (run(300,1.5),run(200,1.,'flat')):
        mask=a[4]<=.8
        diff=np.max(abs(a[3][:,mask]-b[3][:,:len(a[4])][:,mask]))
        print("interior boundary difference",diff)
        assert diff<1e-5
