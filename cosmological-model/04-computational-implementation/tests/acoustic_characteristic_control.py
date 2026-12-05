"""Gate 2a: exact radiation-FLRW acoustic characteristics, test-field limit.
Not a coupled Einstein-fluid perturbation or a physical outer matching condition.
"""
import numpy as np
from scipy.integrate import solve_ivp

def run(n, outer=2., closure="outflow"):
    # a(t)=sqrt(1+2t), N=1, B=a, c_s=1/sqrt(3).
    # Evolve outgoing characteristic amplitude q on a fixed background.
    # This is a local principal-part transport control, not full spherical acoustics.
    h=outer/n
    r=(np.arange(n)+.5)*h
    center=.6
    width=.12
    end=.4
    def pulse(x):
        z=(x-center)/width
        return np.where(abs(z)<1,(1-z*z)**4,0.)
    def rhs(t,q):
        left=np.r_[0.,q[:-1]]
        right=np.r_[q[1:],q[-1] if closure=="outflow" else 0.]
        # Second-order centered transport, no artificial diffusion.
        return -(right-left)/(2*h*np.sqrt(3*(1+2*t)))
    q0=pulse(r)
    s=solve_ivp(rhs,(0,end),q0,rtol=1e-10,atol=1e-12,max_step=.2*h)
    assert s.success
    shift=(np.sqrt(1+2*end)-1)/np.sqrt(3)
    q=s.y[:,-1]
    exact=pulse(r-shift)
    err=np.sqrt(h*np.sum((q-exact)**2))
    centroid=np.sum(r*q*q)/np.sum(q*q)
    return err,abs(centroid-center-shift),r,q

if __name__=="__main__":
    errors=[]
    for n in (200,400,800):
        e,c,r,q=run(n)
        errors.append(e)
        print(n,e,c)
        assert c<.005
    assert min(np.log2(np.array(errors[:-1])/errors[1:]))>1.7
    # Same grid spacing, change domain and outer closure separately.
    _,_,r,q=run(400)
    _,_,rr,qq=run(600,3.)
    _,_,_,qz=run(400,2.,"zero")
    mask=r<1.2
    print("domain",np.max(abs(q[mask]-qq[:len(q)][mask])))
    print("closure",np.max(abs(q[mask]-qz[mask])))
    assert np.max(abs(q[mask]-qq[:len(q)][mask]))<1e-7
    assert np.max(abs(q[mask]-qz[mask]))<1e-7
