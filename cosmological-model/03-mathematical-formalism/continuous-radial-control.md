# Continuous radial control
Exploratory present-slice inverse initial-value control, not Day Four initial state. Units c/H0 and H0^-1, m=.315 L=.685, H0=67.4. R(0,r)=r, M=m r³/2, 2E=k(r)r², k=[1+(73/67.4-1)exp(-(r/.15)^2)]²-1. Present density uniform by construction; target-selected central H and illustrative scale .15 c/H0 (~667 Mpc), no independent derivation. E regular and positive. R=r a, adot=sqrt(m/a+k+L a²). b=partial a/partial k, bdot=[(-m/a²+2La)b+1]/(2adot), b(0)=0. R'=a+r b k', Rdot'=adot+r k' bdot. Integrate past radial null t'=-R'/sqrt(1+k r²), z'=(1+z)Rdot'/sqrt(1+k r²). D_L=(1+z)² r a. Actual container SciPy solve_ivp and brentq executed, rtol 1e-9 shell, 1e-8 null. z, D_L/reference, R', density in present reference matter units:
.01,.9232010303,.9901047226,1.0302950704
.05,.9280980701,.9530099882,1.1568706677
.1,.9438145038,.9128205862,1.3257139370
.2,.9813022625,.8423221528,1.7112023590
.4,.9993932321,.7144476099,2.7491977065
.6,.9994790477,.6243285892,4.1093211975
Sampled min R'=.4985063674 on 21x41 grid t in [-.5,0], r in [0,.65]. No proof of shell-crossing absence beyond samples. Reference flat dust+Lambda. Density=1/(a²R') in present reference units. Same Lambda retained, no acceleration or missing mass explanation. Past cone conditional on ordinary external propagation and unspecified commissioning interface; no actual Day Four initialization established. No primary verification or empirical fit. Next recover finite past state, test density contrast versus same-time exterior and remote dipoles; independently constrain profile. 
Reproduction:
```python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
m=.315;L=.685;h=73/67.4;scale=.15
k=lambda r:(1+(h-1)*np.exp(-(r/scale)**2))**2-1
kp=lambda r:-4*r/scale**2*(h-1)*np.exp(-(r/scale)**2)*(1+(h-1)*np.exp(-(r/scale)**2))
def state(t,r):
    K=k(r)
    def f(t,y):
        a,b=y;v=np.sqrt(m/a+K+L*a*a)
        return [v,((-m/a**2+2*L*a)*b+1)/(2*v)]
    a,b=solve_ivp(f,[0,t],[1,0],rtol=1e-9,atol=1e-11).y[:,-1] if t else (1,0)
    v=np.sqrt(m/a+K+L*a*a)
    return a,a+r*b*kp(r),v+r*kp(r)*((-m/a**2+2*L*a)*b+1)/(2*v)
def f(r,y):
    t,z=y;a,rp,vp=state(t,r);den=np.sqrt(1+k(r)*r*r)
    return [-rp/den,(1+z)*vp/den]
sol=solve_ivp(f,[0,.65],[0,0],rtol=1e-8,atol=1e-10,dense_output=True)
for z in [.01,.05,.1,.2,.4,.6]:
    r=brentq(lambda r:sol.sol(r)[1]-z,0,.65)
    a,rp,vp=state(sol.sol(r)[0],r)
    ref=(1+z)*quad(lambda z:1/np.sqrt(m*(1+z)**3+L),0,z)[0]
    print(z,(1+z)**2*r*a/ref,rp,1/(a*a*rp))
print(min(state(t,r)[1] for t in np.linspace(-.5,0,21) for r in np.linspace(0,.65,41)))
```
