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

The discovery command above also runs [three identifiability tests](simulations/test_identifiability.py). [Worked results](results/identifiability.md) use rational arithmetic and synthetic sets. They add no simulations to the 72 physical-control rows. Before S8, resolve the [physical admissibility question](13-physical-admissibility.md) and specify the [test record](14-discriminating-tests.md).
