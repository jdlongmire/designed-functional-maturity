# What can the proposed statistics distinguish?

23 December 2026 · Exact synthetic examples · [Source](../simulations/test_identifiability.py)

## P8 and P9

Give equal weight to all 16 pairs in {0,1,2,3}². Accept either the lower 2 × 2 square or the four points with equal coordinates.

| Rule | Viable fraction | Product of projected sets, in points | Deficit |
|---|---|---|---|
| Both coordinates below 2 | 4/16 | 4 | 0 |
| Coordinates equal | 4/16 | 16 | 3/4 |

Both rules accept one quarter of the space. The second requires matching coordinates. No acceptance fraction alone distinguishes these cases. An empty viable set has no defined projection deficit.

## P1 and P14

Take pole projections (1, −1, 0, 0) and handedness (+1, −1, +1, −1). Reverse all handedness labels with positions fixed. The mean quadrupole stays at 1/4. The signed mean changes from +1/2 to −1/2. This demonstrates information lost by an unsigned statistic. It does not measure a cosmic axis.

Run from the package root with `python3 -m unittest discover -s simulations -v`. These examples validate distinctions in the [test protocols](../14-discriminating-tests.md). They provide no empirical support for the model.
