"""WP-041. Dimensionless free streaming, plus a separate two-body control."""
import csv
import math
import sys
from itertools import product


def flow(point, h, omega, time):
    x, y, z = point
    a, b = 1 + h*time, omega*time
    return a*x-b*y, b*x+a*y, a*z


def particles(n):
    # Symmetric cell centers in a uniform ball.
    for i,j,k in product(range(1-n,n,2), repeat=3):
        if i*i+j*j+k*k <= n*n:
            yield i/n,j/n,k/n


def measure(n, h, omega, time):
    count = 0
    equatorial = polar = 0.0
    for p in particles(n):
        x,y,z = flow(p,h,omega,time)
        equatorial += x*x+y*y
        polar += z*z
        count += 1
    a, b = 1+h*time, omega*time
    if a <= 0:
        raise ValueError('only the expanding branch is in scope')
    ratio = math.sqrt(2*polar/equatorial)
    return count, ratio, a/math.hypot(a,b), a*(a*a+b*b)


def orbit(radial, tangential):
    # At r = GM = 1. Specific energy, signed angular momentum and eccentricity.
    return ((radial**2+tangential**2)/2-1, tangential,
            math.hypot(tangential**2-1, radial*tangential))


def main():
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('n,particles,H,omega,t,q_particles,q_exact,determinant,density_ratio'.split(','))
    for n,h,w,t in product((12,24,48),(0,1),(-2,0,1,2),(0,1,3)):
        count,q,exact,det = measure(n,h,w,t)
        out.writerow([n,count,h,w,t]+[format(x,'.10g') for x in (q,exact,det,1/det)])


if __name__ == '__main__':
    main()
