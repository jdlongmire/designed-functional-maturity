# 11. Computational programme

| Stage | Experiment | Status or entry condition |
|---|---|---|
| S0 | ΛCDM synthetic catalogs with common survey response | Pending dataset and parameter freeze |
| S1 | Homologous expansion without rotation | Free-streaming reference executed |
| S2 | Maintained core and exterior | Requires interface data and WP-039 evaluation |
| S3 | Rigid initial rotation and expansion | Free-streaming comparison executed |
| S4 | Pressure, gravity, differential rotation and core coupling | Require converged flux accounting |
| S5 | Proper times and null or timelike ray tracing | Requires spacetime and endpoint prescription |
| S6 | Commissioning and constraint evolution | Requires admissible matching |
| S7 | Terrestrial orbital integration | Two-body algebra tested, full evolution pending |
| S8 | Joint sensitivity and blinded observations | Requires viable upstream solutions |

## Replicate from this directory

Python 3.10 or newer, standard library. The generator writes CSV to standard output. Keep the committed record intact.

```sh
python3 simulations/control.py > reproduced.csv
cmp results/sweep.csv reproduced.csv
python3 -m unittest discover -s simulations -v
```

The three symmetric grids test implementation consistency. Their symmetry makes the axis ratio exact up to rounding. They cannot demonstrate fluid convergence. For S4 separately vary time step, spatial resolution and outer closure. Track mass, angular momentum, peak density radius, evacuated volume and constraint errors. Freeze error limits and boundary conditions before inspecting S4 results. Archive nonconvergent cases. Use a comparable nonrotating run for every spinning run.

## Exact method checks, 23 December 2026

The discovery command above also runs [three identifiability tests](simulations/test_identifiability.py). [Worked results](results/identifiability.md) use rational arithmetic and synthetic sets. They add no simulations to the 72 symmetry rows (24 tuples on three grids). Before S8, resolve the [physical admissibility question](13-physical-admissibility.md) and specify the [test record](14-discriminating-tests.md).

## E-series · Independent mechanism controls

These experiments decompose the earlier S stages. They leave the coupled S4 gate open. The [protocol](15-control-protocol.md) was committed before execution. [Results and errors](results/isolated.md) identify what has been tested.

| ID | Isolated question or next step | Disposition |
|---|---|---|
| E01 | Does changing initial spin with radius empty the center? | Executed, folds at high spin |
| E02 | Can gravity reverse expansion before collapse? | Executed, uniform dust |
| E03 | Does the pressure gradient converge through a regular-center pulse experiment? | Executed, early gradient and post-reflection field checked |
| E04 | What load reaches an imposed rigid inner boundary? | Executed, linear pulse only |
| E05 | Couple gravity, pressure and rotation, test angular momentum and work | Original review disposition recorded. Separate [budget review](21-conservation-draft.md) and freeze pending |
| E06 | Evolve transient rotation and dissipation | Require transport law and angular momentum sink |
| E07 | Propagate radiation and massive messengers | Require paired events and admissible transition |
| E08 | Generate synthetic sky and joint likelihood | Require thermal and optical evolution |

Run from WP-041 using Python 3.12.16 for byte comparisons. Cross-platform roundoff differences require numerical review. The test suite includes exact archive comparison.

```sh
python3 simulations/isolated.py > isolated-reproduction.json
cmp results/isolated.json isolated-reproduction.json
python3 -m unittest discover -s simulations -v
```
