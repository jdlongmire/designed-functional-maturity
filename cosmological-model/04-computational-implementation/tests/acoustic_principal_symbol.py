"""Local characteristic speed from the coupled RHS principal symbol.
Frozen coefficients, away from center; no claim of finite-wave measurement.
"""
import numpy as np
from coupled_pressure_control import initial
from radial import evolve
def main():
    r,s,fields,d=evolve(400,end=.2,initial=initial)
    for y in s.y.T[::10]:
        A,V,Q,B,rho,Rp,N,G=fields(y)
        for j in (100,200,300):
            # Variables U=rV and rho. Principal radial derivatives:
            # U_t=-N G/(B*(rho+p))*p_r; rho_t=-N*(rho+p)*U_r/Rp.
            p=rho[j]/3
            P=np.array([[0,N[j]*G[j]/(3*B[j]*(rho[j]+p))],[N[j]*(rho[j]+p)/Rp[j],0]])
            eig=np.linalg.eigvals(P)
            expected=N[j]/(np.sqrt(3)*B[j])
            np.testing.assert_allclose(np.sort(eig),[-expected,expected],rtol=1e-12)
    print("Frozen acoustic principal block consistent with metric speed")
if __name__=="__main__":
    main()
