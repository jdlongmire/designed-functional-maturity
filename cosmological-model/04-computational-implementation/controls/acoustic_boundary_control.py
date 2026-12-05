from scipy.integrate import quad
from scipy.optimize import brentq
from math import sqrt
H=67.4; m=.315; r=.000092; b=.049; g=.0000545
ad=1/1060; ast=1/1090
def f(a):
    return 299792.458/H/sqrt(3*(1+3*b*a/(4*g))*(r+m*a+(1-m-r)*a**4))
s=quad(f,0,ad)[0]
ai=brentq(lambda a:quad(f,0,a)[0]-s*(1-67.4/73),0,ad,xtol=1e-15)
print(s,ai,1/ai-1,quad(f,0,ast)[0],quad(f,ai,ast)[0],quad(f,ai,ad)[0])
print(2.7255/ai)
