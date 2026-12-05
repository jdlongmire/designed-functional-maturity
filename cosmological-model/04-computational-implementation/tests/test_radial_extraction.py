"""Verify extracted five-field solver against the frozen historical control."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solvers"))
from radial import evolve
for n,em0,eg0 in [(64,2.399958065613106e-8,1.2602389243276946e-8),(128,6.1118288208206195e-9,3.205361254199346e-9),(256,1.5419614474154741e-9,8.082703950584857e-10)]:
 r,s,fields,d=evolve(n)
 mask=r<=.7
 em=eg=0
 for y in s.y.T:
  A,V,Q,B,rho,Rp,N,G=fields(y)
  em=max(em,max(abs(((3*Q+r*d(Q))/(4*np.pi*A*A*Rp)/rho-1)[mask])))
  eg=max(eg,max(abs((G**2-1-r*r*V*V+2*r*r*Q/A)[mask])))
  assert min(rho)>0 and min(Rp)>0
 np.testing.assert_allclose([em,eg],[em0,eg0],rtol=1e-5,atol=1e-12)
 print(n,em,eg)
