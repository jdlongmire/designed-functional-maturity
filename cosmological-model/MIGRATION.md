# Migration register

Original snapshot a15bf09fc398b4795b50086f21dba4f7f256b93e. 44 artifacts relocated; 40 are byte-for-byte identical to the original snapshot and 4 differ only by link retargeting (finite-boundary-revision.md, initialization-state-control.md, family-a-single-deployment-metric.md, family-b-preferred-creation-foliation.md); legacy pointers retained. Corrected 2026-12-05 by the independent cosmological migration assurance audit (see migration-assurance-audit.md in this directory). Relative links inside relocated documents and cross-corpus references require audit.

| Original | Destination | Original blob |
|---|---|---|
| maintained-boundary-baseline.md | [02-model-architecture/maintained-boundary-baseline.md](02-model-architecture/maintained-boundary-baseline.md) | dbde5e2744e7cd3bdc09e7f907d86d52a8ccca31 |
| finite-boundary-revision.md | [02-model-architecture/finite-boundary-revision.md](02-model-architecture/finite-boundary-revision.md) | e351425ca77b2ade6b07323eebb85322bcce57de |
| growing-mode-pressure-control.md | [03-mathematical-formalism/growing-mode-pressure-control.md](03-mathematical-formalism/growing-mode-pressure-control.md) | dbe321f4cd1f2a25317456e3060797853f5f2fb5 |
| radial-expansion-control.md | [03-mathematical-formalism/radial-expansion-control.md](03-mathematical-formalism/radial-expansion-control.md) | 198ff81eef9189ba9f07d40361232ab7a9ec55ac |
| continuous-radial-control.md | [03-mathematical-formalism/continuous-radial-control.md](03-mathematical-formalism/continuous-radial-control.md) | 0dc69cf6c07617567bd8146e12830e31b59e7ce3 |
| recovered-radial-state.md | [03-mathematical-formalism/recovered-radial-state.md](03-mathematical-formalism/recovered-radial-state.md) | 5098e82d27e09c81f4763f6272210ba198cd5426 |
| pressure-limit-control.md | [04-computational-implementation/controls/pressure-limit-control.md](04-computational-implementation/controls/pressure-limit-control.md) | 04686aa1dabb1b19754b7075c434c926c03d1daf |
| radial-pressure-initial-control.md | [04-computational-implementation/controls/radial-pressure-initial-control.md](04-computational-implementation/controls/radial-pressure-initial-control.md) | f59858931e9e56e0304a13b27027411a249fac3b |
| radial-evolution-control.md | [04-computational-implementation/controls/radial-evolution-control.md](04-computational-implementation/controls/radial-evolution-control.md) | 2c919a0656bb78bd87b70d725fffb62ecdb58463 |
| radial-energy-control.md | [04-computational-implementation/controls/radial-energy-control.md](04-computational-implementation/controls/radial-energy-control.md) | 97478d3ff34c1790eedc5c5bd854aa740e81aaff |
| acoustic_boundary_control.py | [04-computational-implementation/controls/acoustic_boundary_control.py](04-computational-implementation/controls/acoustic_boundary_control.py) | 0d67ed591d840501744234ebfff97cdb0365ba0e |
| commissioning_state.py | [04-computational-implementation/controls/commissioning_state.py](04-computational-implementation/controls/commissioning_state.py) | 268d34f3e6f56ae192c51eca3ade0faf5c5492e4 |
| dfm_friedmann.py | [04-computational-implementation/controls/dfm_friedmann.py](04-computational-implementation/controls/dfm_friedmann.py) | f9598bdeb2cf137d514d626035451ffa34e21a41 |
| pressure_limit_control.py | [04-computational-implementation/controls/pressure_limit_control.py](04-computational-implementation/controls/pressure_limit_control.py) | 336594363352700d0bf270a578803d49cc6804fd |
| radial_energy_control.py | [04-computational-implementation/controls/radial_energy_control.py](04-computational-implementation/controls/radial_energy_control.py) | 7fd497f5a04c7692720fcdb3afe3b5ccb7b25a6a |
| radial_evolution_control.py | [04-computational-implementation/controls/radial_evolution_control.py](04-computational-implementation/controls/radial_evolution_control.py) | 5f528145d316b1b3d8f7939b54a68225e5b6813e |
| initialization-state-control.md | [05-initialization/initialization-state-control.md](05-initialization/initialization-state-control.md) | 553da5f1c4818c98a7e24f2fd4343227a8a73f6d |
| deployment-expansion-control.md | [06-asynchronous-deployment/deployment-expansion-control.md](06-asynchronous-deployment/deployment-expansion-control.md) | f5d5f5aeb033117934102838607ec98f06fc1a16 |
| deployment-energy-control.md | [06-asynchronous-deployment/deployment-energy-control.md](06-asynchronous-deployment/deployment-energy-control.md) | 65247051e1ef68a00f8abd4554b23d8cab4eb2c8 |
| compensated-entropy-control.md | [06-asynchronous-deployment/compensated-entropy-control.md](06-asynchronous-deployment/compensated-entropy-control.md) | 45944d65ba562f9f533c2c2a24034b841e1b45b7 |
| pressure-horizon-control.md | [06-asynchronous-deployment/pressure-horizon-control.md](06-asynchronous-deployment/pressure-horizon-control.md) | f0f1cfc3f56783f1587d3e75c01ec2b0aab26bcd |
| commissioning-state-control.md | [07-commissioning/commissioning-state-control.md](07-commissioning/commissioning-state-control.md) | 5125eaf4300b8605ec2246efb98047223b4f2c21 |
| causal-depth-control.md | [09-observational-analysis/distant-starlight/causal-depth-control.md](09-observational-analysis/distant-starlight/causal-depth-control.md) | 8a301a9bab9a6b5c3218cabc1f7756847ab1ef31 |
| pre-emission-bound.md | [09-observational-analysis/distant-starlight/pre-emission-bound.md](09-observational-analysis/distant-starlight/pre-emission-bound.md) | e4837242e1bc255b2fc8b2d4bacd9e13b473f255 |
| high-redshift-commissioning-control.md | [09-observational-analysis/distant-starlight/high-redshift-commissioning-control.md](09-observational-analysis/distant-starlight/high-redshift-commissioning-control.md) | 11777853455af2d3e230581f3aef8458ade16856 |
| sn1987a-causal-ledger.md | [09-observational-analysis/sn1987a/sn1987a-causal-ledger.md](09-observational-analysis/sn1987a/sn1987a-causal-ledger.md) | ef2920722a5b4efb90b8dddd4d42b3979e981d8c |
| sn1987a-commissioning-control.md | [09-observational-analysis/sn1987a/sn1987a-commissioning-control.md](09-observational-analysis/sn1987a/sn1987a-commissioning-control.md) | c63d59e4a1fed0a463fb3b398bbaa2ac80c49d81 |
| acoustic-boundary-control.md | [09-observational-analysis/cmb-bao/acoustic-boundary-control.md](09-observational-analysis/cmb-bao/acoustic-boundary-control.md) | 5b5f7d01527fd1d4e72e014bd83e0282cce5804e |
| acoustic-diffusion-control.md | [09-observational-analysis/cmb-bao/acoustic-diffusion-control.md](09-observational-analysis/cmb-bao/acoustic-diffusion-control.md) | 7c4a3195182dc941eca36d9f62166ecef81757a5 |
| cosmological-anomaly-hypotheses.md | [09-observational-analysis/hubble-tension/cosmological-anomaly-hypotheses.md](09-observational-analysis/hubble-tension/cosmological-anomaly-hypotheses.md) | 216b44fa79dfd5b9041de0748615c968719ca26a |
| residual-energy-control.md | [09-observational-analysis/dark-energy/residual-energy-control.md](09-observational-analysis/dark-energy/residual-energy-control.md) | 0b477fb4c7ee62ba902c67a22da0d388382d41e1 |
| consolidated-mathematical-review.md | [10-verification-validation/consolidated-mathematical-review.md](10-verification-validation/consolidated-mathematical-review.md) | b2f280bc44e6f1f79e2d21c63fcd5ff532b7ebdc |
| day4-consolidated-audit.md | [11-independent-reviews/day4-consolidated-audit.md](11-independent-reviews/day4-consolidated-audit.md) | af7c37ee70c6b1e9a3b90cfd4abd42d73042f193 |
| deployment-constraint-screen.md | [10-verification-validation/historical-screens/deployment-constraint-screen.md](10-verification-validation/historical-screens/deployment-constraint-screen.md) | bce13fba6c4d529010f9d31e4e4921aefcf3184b |
| differentiated-boundary-control.md | [10-verification-validation/historical-screens/differentiated-boundary-control.md](10-verification-validation/historical-screens/differentiated-boundary-control.md) | d2ad81fa2f958c6738ba9b4a15aaffb7949a06b4 |
| family-a-single-deployment-metric.md | [10-verification-validation/historical-screens/family-a-single-deployment-metric.md](10-verification-validation/historical-screens/family-a-single-deployment-metric.md) | 21e1920bfda9e37f88111324344cccbd372f0f10 |
| family-b-preferred-creation-foliation.md | [10-verification-validation/historical-screens/family-b-preferred-creation-foliation.md](10-verification-validation/historical-screens/family-b-preferred-creation-foliation.md) | 585965edfc6777c17cc9967193332546d862bcc5 |
| family-b2-dynamical-khronon-aether.md | [10-verification-validation/historical-screens/family-b2-dynamical-khronon-aether.md](10-verification-validation/historical-screens/family-b2-dynamical-khronon-aether.md) | 557dc74abdec339f0051979b1162d34276fc0b8f |
| flrw-junction-screen.md | [10-verification-validation/historical-screens/flrw-junction-screen.md](10-verification-validation/historical-screens/flrw-junction-screen.md) | 1383344c0404f65888ef68275fb4da019976f146 |
| geometry-invariant-screen.md | [10-verification-validation/historical-screens/geometry-invariant-screen.md](10-verification-validation/historical-screens/geometry-invariant-screen.md) | af4d634780d0ba69e1ae8a4516ad85a6b543d2d8 |
| junction-control.md | [10-verification-validation/historical-screens/junction-control.md](10-verification-validation/historical-screens/junction-control.md) | aa27b46fb359547e37f7953bd4256c24a3040ce7 |
| shell-dynamics-control.md | [10-verification-validation/historical-screens/shell-dynamics-control.md](10-verification-validation/historical-screens/shell-dynamics-control.md) | 6e5681664f31e3f8b8a20eca7b16d9954227121f |
| shell-energy-screen.md | [10-verification-validation/historical-screens/shell-energy-screen.md](10-verification-validation/historical-screens/shell-energy-screen.md) | 137801b71006314a40ba9f2d11d2a19f7de898be |
| vacuum-deployment-screen.md | [10-verification-validation/historical-screens/vacuum-deployment-screen.md](10-verification-validation/historical-screens/vacuum-deployment-screen.md) | 7789c81fb62a6fee642be83a175fe9d4b11e8fb1 |
