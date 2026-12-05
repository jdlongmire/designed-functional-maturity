# Independent density evolution control
Parent radial-evolution-control.md. Executed identical Python text in local container. No canonical change. Same initial profile and short time domain, independently evolve rho via dot rho=-N(rho+p)(U'/R'+2U/R). Mass constraint no longer imposed after initialization. 51 sampled times, interior r<=.7 residual maxima; global sampled minima rho and R'. n, relative mass constraint error, metric constraint error, min rho, min R':
64,2.399958065613106e-08,1.2602389243276946e-08,0.09867329567966956,1.0
128,6.1118288208206195e-09,3.205361254199346e-09,0.09867329644716172,1.0
256,1.5419614474154741e-09,8.082703950584857e-10,0.09867329659431236,1.0
Approximately second-order residual convergence. This tests compatibility of separately integrated density and mass equations, not independent global energy balance or long-time stability. Outer closure and center approximation inherited; no acoustic or causal boundary verification. No empirical fit or commissioning solution. Parameters verification only. Next acoustic propagation and boundary sensitivity; independent review required. Reproduction radial_energy_control.py.
