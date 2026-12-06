"""Extended radiation evolution: homogeneous and compact perturbation."""
import numpy as np
from scipy.integrate import simpson
from coupled_pressure_control import initial
from radial import evolve

def homogeneous(r):
    return np.array([np.ones_like(r),np.ones_like(r),np.full_like(r,.5),np.ones_like(r),np.full_like(r,3/(8*np.pi))])

def run(n,profile,outer=2.,closure="onesided"):
    r,s,fields,d=evolve(n,end=1.,outer=outer,initial=profile,closure=closure)
    em=eg=eh=0.
    j=np.argmin(abs(r-1.))
    work=[]
    for t,y in zip(s.t,s.y.T):
        A,V,Q,B,rho,Rp,N,G=fields(y)
        assert np.all(np.isfinite(y)) and min(rho)>0 and min(Rp)>0
        mask=r<=1.5
        em=max(em,np.max(abs(((3*Q+r*d(Q))/(4*np.pi*A*A*Rp)/rho-1)[mask])))
        eg=max(eg,np.max(abs((G**2-1-r*r*V*V+2*r*r*Q/A)[mask])))
        a=np.sqrt(1+2*t)
        if profile is homogeneous:
            exact=np.array([a,1/a,.5/a,a,3/(8*np.pi)/a**4])
            eh=max(eh,np.max(abs(y.reshape(5,-1)/exact[:,None]-1)))
        work.append(-4*np.pi*rho[j]/3*(r[j]*A[j])**2*N[j]*r[j]*V[j])
    delta=r[j]**3*(s.y[:,-1].reshape(5,-1)[2,j]-s.y[:,0].reshape(5,-1)[2,j])
    balance=abs(delta-simpson(work,x=s.t))
    print(n,profile.__name__,em,eg,eh,balance,flush=True)
    return em,eg,eh,balance
if __name__=="__main__":
    h=run(200,homogeneous)
    assert h[2]<1e-7
    a,b,c=[run(n,initial) for n in (200,400,800)]
    assert c[0]<1e-3 and c[1]<1e-4 and c[3]<1e-6
    assert c[0]<a[0]/4 and c[1]<a[1]/4
