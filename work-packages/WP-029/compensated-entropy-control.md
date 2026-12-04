# Compensated entropy control
Exploratory same-scale-factor comparison of two flat homogeneous regions, not a matched radial spacetime or same-time comparison. No canonical change. Reference m=.315,r=.000092,L=1-m-r, ai=4.40042708515949e-5. Matter coefficient shift d, radiation coefficient shift -d*ai, Lambda fixed. Exact initial total density compensation; pressure differs. H²/Href²=1+d*(a-ai)/(r+m*a+L*a⁴). Target-selected d=((73/67.4)²-1)/(1-ai)=.17308301548847768, matter excess 54.946989%, radiation deficit 8.278687%. If radiation components all share fractional shift and thermal photons, initial temperature shift -2.137216%. Not predicted observed CMB anisotropy. Actual container Python executed:
a, total density contrast, H contrast
ai,0,0
1/1090,.39679529020144005,.18186094368222516
.01,.5315268730787585,.23754873563781653
.1,.5464439975439168,.24356101480543235
1,.17307539909658431,.08308605341246289
For independently illustrative 10% matter excess, present H excess .015627202208304602, at a*=1/1090 .035477764528750066. This control fails to avoid large density contrast at target H. No empirical exclusion without matched geometry and radiation transfer. Compensation between two pressureless components persists at background level and cannot generate H contrast by dilution alone. Need distinct equations of state or interactions; no free lunch. No primary verification. Prior PR82 light reach and crossing scale independently reproduced this turn; earlier execution provenance audit remains open.
Reproduction:
```python
import math
m=.315;r=.000092;L=1-m-r;i=4.40042708515949e-5
d=((73/67.4)**2-1)/(1-i)
print(d,d/m,-d*i/r,(1-d*i/r)**.25-1)
for a in [i,1/1090,.01,.1,1]:
    q=d*(a-i)/(r+m*a+L*a**4)
    print(a,q,math.sqrt(1+q)-1)
```
