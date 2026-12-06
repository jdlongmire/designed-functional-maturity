"""Coupled characteristic-domain control, with homogeneous reference."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import RegularGridInterpolator
from coupled_pressure_control import initial
from radial import evolve

def run(n):
    r,s,fields,d=evolve(n,end=.2,outer=1.,initial=initial)
    metrics=np.array([fields(y)[5]/(np.sqrt(3)*fields(y)[3]) for y in s.y.T])
    speed=RegularGridInterpolator((s.t,r),metrics,bounds_error=True)
    edges=[]
    for sign,start in [(-1,.3),(1,.7)]:
        ray=solve_ivp(lambda t,x:[sign*float(speed((t,x[0])))],(0,.2),[start],rtol=1e-9,atol=1e-11,max_step=.002)
        assert ray.success
        edges.append(ray.y[0,-1])
    A,V,Q,B,rho,Rp,N,G=fields(s.y[:,-1])
    # Central proper time gauge; center outside causal support.
    background=3/(8*np.pi)/(1+2*.2)**2
    delta=rho/background-1
    outside=(r<edges[0]-.025)|(r>edges[1]+.025)
    leak=np.max(abs(delta[outside]))
    signal=np.max(abs(delta[~outside]))
    print(n,edges,leak,signal,flush=True)
    assert signal>1e-4
    return leak,signal,edges

if __name__=="__main__":
    a,b,c=[run(n) for n in (100,200,400)]
    assert c[0]<1e-5 and c[0]/c[1]<.01
    assert max(abs(np.array(c[2])-b[2]))<1e-4
