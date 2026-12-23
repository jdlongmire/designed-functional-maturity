"""WP-041 v1 isolated controls. Run directly for a deterministic JSON record."""
import json
from itertools import product
from math import sqrt


def rotation(n, w, t, differential):
    a = 1 + 0.5*t
    k = 4 if differential else 0

    def squared(s):
        return s*s*(a*a + (t*w/(1+k*s*s))**2)

    def jac(s):
        u = k*s*s
        return a*(a*a + (t*w)**2*(1-u)/(1+u)**3)

    h = 1/n
    error = max(abs(a*(squared(s+h)-squared(s-h))/(4*h*s) - jac(s))
                for s in (i*h for i in range(1, n)))
    return dict(n=n, w=w, t=t, differential=differential, error=error,
                center=jac(0), minimum=min(jac(i*h) for i in range(n+1)))


def dust(n, g):
    a, v, dt = 1., 0.5, 1/n
    e0 = v*v/2-g
    low, err = a, 0.
    for _ in range(n):
        v -= dt*g/(2*a*a)
        a += dt*v
        if a <= 0:
            raise ValueError("shell collapse")
        v -= dt*g/(2*a*a)
        low = min(low, a)
        err = max(err, abs(v*v/2-g/a-e0))
    return dict(n=n, g=g, scale=a, speed=v, minimum=low, error=err)


def pulse(y):
    u = (y-1)/0.3
    z = max(0., 1-u*u)
    return z**8, -16*u*z**7/0.3, 16*z**6*(15*u*u-1)/0.09


def incoming(y):
    b, d, _ = pulse(y)
    return d+2*b


def wave_exact(x, t, R):
    b, d, _ = pulse(t-x)
    return incoming(t+x) + (d-2*b if R else -incoming(t-x))


def rel(pairs):
    pairs = list(pairs)
    return sqrt(sum((u-v)**2 for u,v in pairs)/sum(v*v for _,v in pairs))


def acoustics(n, R, cfl, length, neumann):
    h, dt, m = 1/n, cfl/n, n*length
    c2 = cfl*cfl
    def field(t):
        return [wave_exact(i*h,t,R) for i in range(m+1)]

    prev, now = field(-dt), field(0)
    peak = exact_peak = 0.
    steps = round(1.5/dt)
    for j in range(steps+1):
        t = j*dt
        nxt = [0.] + [2*now[i]-prev[i]+c2*(now[i-1]-2*now[i]+now[i+1])
                      for i in range(1,m)] + [0.]
        if R:
            nxt[0] = 2*now[0]-prev[0]+2*c2*(now[1]-(1+h/R)*now[0])
            peak = max(peak, abs(nxt[0]-prev[0])/(2*dt*R))
            exact_peak = max(exact_peak, abs(2*pulse(t)[2]/R))
        if neumann:
            nxt[m] = 2*now[m]-prev[m]+2*c2*(now[m-1]-now[m])
        if j == round(0.25/dt):
            def pressure(i):
                return -(nxt[i]-prev[i])/(2*dt*(R+i*h))

            def gradient(x):
                # At t=0.25 the reflected term vanishes.
                u = (t+x-1)/0.3
                z = max(0., 1-u*u)
                _, d, dd = pulse(t+x)
                ddd = 16*u*z**5*(42-210*u*u)/0.027
                return (dd+2*d)/(R+x)**2 - (ddd+2*dd)/(R+x)

            grad_error = rel(((pressure(i+1)-pressure(i-1))/(2*h),gradient(i*h))
                             for i in range(round(.3*n), round(1.2*n)+1))
        if j < steps:
            prev, now = now, nxt
    return dict(n=n,R=R,cfl=cfl,length=length,neumann=neumann,
                gradient=grad_error,error=rel(zip(now,field(1.5))),
                peak=peak,exact_peak=exact_peak)


def profile(u):
    """Polynomial and its first two derivatives inside the transition."""
    return u**3*(10-15*u+6*u*u), 30*u*u*(1-u)**2, 60*u*(1-u)*(1-2*u)


def flow(r):
    return 0.25*r*profile(min(1., max(0., r-1)))[0]


def norm2(r, speed):
    v = flow(r)
    return (v*v-1)-2*v*speed+speed*speed


def geometry():
    radii = [i/100 for i in range(601)]
    return dict(samples=len(radii), core=max(abs(flow(r)) for r in radii if r<=1),
                matching=max(map(abs, (*profile(0.),profile(1.)[0]-1,*profile(1.)[1:]))),
                exterior=max(abs(flow(r)-r/4) for r in radii if r>=2),
                null=max(abs(norm2(r,flow(r)+s)) for r in radii for s in (-1,1)),
                ingoing_at_four=flow(4)-1, outgoing_at_four=flow(4)+1,
                clock_error=max(abs(sqrt(-norm2(r,flow(r)))-1) for r in radii))


def run():
    return dict(E01=[rotation(*v) for v in product((100,200,400),(0,2,-2,8,-8),
                                                   (1,2),(False,True))],
                E02=[dust(n,g) for n,g in product((50,100,200),(0,.25,1))],
                E03_E04=[acoustics(*v) for v in product((80,160,320),(0,.5),
                                                        (.5,.25),(3,4),(False,True))],
                G0=geometry())


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, separators=(',',':')))
