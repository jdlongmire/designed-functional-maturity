# Work Package 012: Decay-Constant-Indexed Concordance and Identifiability

Status: Active, formal note version 0.1, 2026-12-28
Parent: Designed Functional Maturity (DFM) Research Programme
Activation: JD direction, 2026-12-28
Attribution: Human-Curated, AI-Enabled

## Executive result

Outcome classification: **B plus C, with a physical-interpretation limit.**

- Outcome C holds mathematically. Any generator that outputs exact multi-system concordance factors through one scalar coordinate mathematically equivalent to retrodictive duration.
- Outcome B holds observationally. Isotope ratios alone cannot identify whether that scalar was traversed clock time, integrated decay exposure, relativistic proper time, prior decay elsewhere, or an initialized specification coordinate.
- Outcome A remains open. No independently specified non-temporal generator has yet derived the scalar, its distribution across reservoirs, or the exponential coupling to each decay constant without using concordance as a target.
- Outcome D is too weak as a total verdict. Formalism is sufficient to settle factorization, reparameterization equivalence, overidentification counting, and mass-balance slope freedom. Formalism is insufficient to settle physical provenance from isotope ratios alone.

Programme consequence: orderly-marker language may state logical compatibility and theological permissibility. Orderly-marker language may not yet state empirical explanation of concordance. The auxiliary carries an acknowledged severe-test burden until an independent generator predicts held-out structure.

## 1. Model

For isotope system i, define:

```text
lambda_i > 0        measured decay constant
m_i >= 0            radiogenic slope or daughter-parent growth relation
T_i = ln(1 + m_i) / lambda_i
```

Examples of m_i include isochron slope for rubidium-strontium and samarium-neodymium, and radiogenic daughter-parent ratio for a closed uranium-lead domain after common-lead correction.

Exact concordance across n systems means:

```text
T_1 = T_2 = ... = T_n = T_R
```

equivalently:

```text
m_i = exp(lambda_i T_R) - 1    for every i
```

T_R is retrodictive duration. T_H is historical elapsed duration. Equality of T_R and T_H is a provenance claim, not a definition.

A candidate generator is:

```text
G(q, C) -> (m_1, ..., m_n)
```

q is a proposed common state variable or parameter vector. C is a set of independently motivated constraints. A successful non-temporal generator must define q independently, derive coupling to lambda_i, avoid target-age fitting, and predict structure not used in construction.

## 2. Proposition 1: concordance factorization

**Proposition.** Let G(q, C) output exact concordance for every admissible q, with at least two distinct positive decay constants. Then there exists a scalar function h(q) such that:

```text
m_i(G(q, C)) = exp(lambda_i h(q)) - 1    for every i
```

**Proof.** Exact concordance gives a common value T_1 = T_2 = ... = T_n for each q. Define h(q) as that common value, for example h(q) = ln(1 + m_1(G(q, C))) / lambda_1. Substitution gives the stated factorization for every system. End of proof.

**Interpretation.** The concordant set in m-space is a one-dimensional curve parameterized by T_R. Any exact-concordance generator, temporal or non-temporal, has image contained in that curve and therefore factors through its coordinate. Renaming h(q) does not remove the coordinate.

**Limit.** Factorization proves mathematical age-equivalence of the coordinate. Factorization does not prove h(q) was traversed clock time. Physical identity of h requires independent semantics, dynamics, measurement, and side-effect predictions.

## 3. Proposition 2: reparameterization non-identifiability

**Proposition.** Suppose observations consist only of exact concordant m_i values, and suppose two models generate the same m_i through scalar coordinates h_A(q_A) and h_B(q_B), with h_A and h_B related by an invertible reparameterization on the observed range. Then isotope ratios alone cannot distinguish model A from model B.

**Proof.** Both models assign the same point on the concordance curve to each observation. Every function of the observations therefore has the same value under both models. No statistic computed only from m_i can separate the models. End of proof.

**Consequence.** A non-temporal q with a stipulated function h(q) is observationally equivalent to elapsed time over concordant isotope data. Empirical separation requires at least one observable outside the fitted m_i set, such as heat release, radiation damage, clock comparison, reservoir covariance, extinct-nuclide structure, mineralogical dependence, or a bounded deviation from concordance predicted before measurement.

**Counterexample to stronger latent-time claims.** Define q in [0, 1] and stipulate h(q) = q * 4.5 billion years. The generator reproduces exact concordance. The construction refutes any claim that mathematics alone proves traversed time. The construction also fails as science because q has no independent measurement and h was inserted to match the target family. Logical possibility and explanatory generator are different statuses.

## 4. Proposition 3: overidentification and parameter counting

Exact concordance imposes n - 1 independent constraints on n values m_i. One system always defines a T_i. Two systems impose one equality test. Three systems impose two equality tests. Each added distinct decay constant adds one residual dimension.

Let a smooth generator family have k effective free parameters after constraints C are imposed. Generic intersection with the one-dimensional concordance curve in n-dimensional m-space has expected dimension k + 1 - n, under transversality conditions.

- k = 1: a one-parameter curve can coincide with concordance only by special alignment. Alignment is the thing requiring derivation.
- k = 2, n = 2: two parameters can generically fit two systems. Pairwise agreement is weak discrimination against a two-parameter alternative.
- k = 2, n = 3: generic two-parameter families miss exact three-system concordance except at isolated points or by special construction.
- k >= n: fitting concordance is unsurprising and carries little explanatory weight without parameter penalties and held-out prediction.

**Interpretation.** Three or more systems overdetermine low-parameter alternatives such as simple two-endmember mixing, one thermal-exposure parameter with element-specific diffusivities, or one differentiation index with independently fixed fractionation factors. Overdetermination does not exclude a specially aligned generator. Overdetermination raises the derivation burden and supplies residual tests.

**Numerical mixing check.** Equal parent-normalized mixing of two concordant endmember states at 0.5 and 3.0 billion years gives inferred durations of 1.870, 2.379, 1.761, and 1.755 billion years for uranium-238, uranium-235, rubidium-87, and samarium-147 systems under simplified equal weighting. Mixing therefore does not generically preserve concordance, and uranium-235 is especially discriminating because lambda is large. Real mixing weights are denominator-specific and must be modeled from concentrations.

## 5. Proposition 4: mass balance leaves slope free

**Proposition.** Source-reservoir mass balance, common initial ratio, and parent-ratio spread do not by themselves determine isochron slope.

**Constructive proof sketch.** For a rubidium-strontium suite, fix sample parent ratios x_j and common intercept b. For any chosen slope m >= 0, define daughter ratios y_j = b + m x_j. A complementary reservoir with suitable rubidium and strontium inventories can be chosen to preserve stated bulk totals over a broad range of m, provided reservoir size and composition remain physically admissible. The same x_j spread, intercept, and bulk conservation statements are therefore compatible with many slopes. Additional structure linking y_j to x_j is required to select m. End of proof sketch.

**Interpretation.** WP-010 and WP-011 results are exactly the expected boundary. Reservoir architecture motivates intercept and horizontal spread. Slope remains the unexplained decay-constant-indexed relation. The same point applies to uranium-lead: parent inventory, heat budget, and common-lead correction do not select a point on concordia.

## 6. Proposition 5: lambda-blind generators require coincidence or tuning

Define a lambda-blind generator as a generator whose m_i values are determined by chemical, mineralogical, thermal, or functional state variables and elemental properties, with no functional dependence on decay constants lambda_i except through labels identifying each system.

**Proposition.** A lambda-blind generator cannot robustly produce exact concordance under counterfactual variation of lambda_i while holding chemical and functional state fixed.

**Proof.** Hold generated m_i fixed and vary one lambda_j. T_j = ln(1 + m_j) / lambda_j changes, while T_i for i different from j remains fixed. Exact concordance breaks except at the original lambda_j value or trivial m_j = 0. End of proof.

**Interpretation.** Chemistry acts mainly on element, charge, ionic radius, mineral site, temperature, and fluid state. Decay constant is a nuclear property. A chemical or functional generator that lands exactly on exp(lambda_i T_R) - 1 for several systems must either:

1. use lambda_i explicitly through nuclear law, with h(q) still requiring independent derivation;
2. contain a physical coupling that makes chemical fractionation coefficients depend on lambda_i in the required exponential way; or
3. accept coincidence or design specification tuned to actual lambda_i values.

Option 3 remains theologically available under Functional Isotopic Initialization Principle (FIIP). Option 3 does not satisfy Functional Isotopic Initialization Hypothesis (FIIH) as an empirical generator until specification rules predict held-out cases.

## 7. Common-exposure equivalence

Several physically different histories generate the same concordance family:

```text
m_i = exp(lambda_i Phi) - 1
```

Phi may represent:

- traversed closed-system time at ordinary rates;
- integrated accelerated-decay exposure, Phi = integral a(t) dt, if acceleration factor a(t) is common across systems;
- proper time along a worldline under relativistic clock difference;
- decay time traversed in a precursor reservoir before incorporation;
- initialized specification coordinate with no traversed interval.

Differential acceleration breaks common-exposure form unless acceleration factors satisfy system-specific integrals that coincidentally return one Phi. RATE-style claims that alpha systems accelerated more than beta systems therefore predict patterned discordance, not exact concordance, and must be tested against residual ordering by decay mode and half-life.

Side effects separate the Phi interpretations:

| Phi interpretation | Required side-effect account |
|---|---|
| Traversed ordinary time | Geological, thermal, astronomical, and stratigraphic coherence over the same duration. |
| Accelerated decay | Heat, radiation dose, mechanism, differential-rate pattern, preservation of low-temperature records. |
| Relativistic proper time | Valid metric, spatial clock gradient, light-travel and cosmological predictions, mineral coupling. |
| Precursor decay | Source reservoir history, inheritance pattern, mixing and resetting during incorporation. |
| Initialized specification | Independent specification rule, held-out covariance prediction, functional constraint derivation. |

## 8. Uncertainty and disturbance

Approximate concordance replaces a curve with a tube in m-space. Identifiability becomes set identification plus likelihood weighting. For small relative error r_i in m_i:

```text
sigma_Ti approximately r_i * (1 - exp(-lambda_i T_R)) / lambda_i
```

For a 1 percent relative error in m_i, propagated duration uncertainty is approximately:

| System | T_R = 0.1 billion years | T_R = 1.0 billion years | T_R = 4.5 billion years |
|---|---:|---:|---:|
| Uranium-238 to lead-206 | 0.99 million years | 9.26 million years | 32.39 million years |
| Uranium-235 to lead-207 | 0.95 million years | 6.36 million years | 10.03 million years |
| Rubidium-87 to strontium-87 | 1.00 million years | 9.93 million years | 43.59 million years |
| Samarium-147 to neodymium-143 | 1.00 million years | 9.97 million years | 44.34 million years |

A uniform 1 percent daughter loss shifts inferred duration downward by nearly the same magnitudes, with sign reversed. Equal fractional disturbance therefore does not preserve exact concordance at large lambda_i T_R, because saturation differs by system. Patterned residuals carry information about disturbance class.

Open-system behavior changes the estimand. Lead loss, uranium gain, argon loss, excess argon, inheritance, and mixing each move points in characteristic directions. Discordance is not automatically noise and not automatically rate change. A defensible model must state disturbance direction, magnitude ordering across minerals, and independent petrographic or geochemical evidence.

Shared systematics limit independence. Decay-constant uncertainty, standard calibration, tracer calibration, and common-lead model choice induce covariance among T_i. Concordance tests must use full covariance, not independent error bars multiplied as separate confirmations.

## 9. Candidate generator audit

| Candidate | Scalar coordinate | Independent content | Verdict |
|---|---|---|---|
| Radiogenic heat budget | Parent inventory required for heat flux | Strong for uranium, thorium, potassium inventory | Does not derive daughter ratios or rubidium-strontium slope. Insufficient. |
| Reservoir mass balance | Bulk composition and differentiation state | Strong for intercept, spread, covariance bounds | Slope-free by Proposition 4. Insufficient alone. |
| Mineral partitioning | Crystal-chemical partition coefficients | Strong for parent-daughter elemental separation | Lambda-blind. Zircon lead exclusion works against large initialized radiogenic lead in lattice. Insufficient alone. |
| Functional daughter necessity | Material function of calcium, argon, lead, helium, strontium, neodymium | Moderate for presence and broad inventory | Does not derive precise cross-system ratios. Sufficiency is not slope prediction. |
| Common mixing proportion | Endmember fraction f | Testable through concentration and inverse-ratio plots | Generic mixing breaks multi-system concordance. Case-specific only. |
| Thermal or diffusion exposure | Integrated temperature-time or diffusivity-time | Testable through closure ordering and grain size | Element and mineral dependent, lambda-blind in required sense. Explains discordance better than concordance. |
| Accelerated decay exposure | Integrated rate multiplier Phi | Physical side effects are definite | Observationally equivalent on concordance, heavily burdened by heat and radiation. Declined auxiliary A-002. |
| Relativistic proper time | Worldline proper duration | Cosmological side predictions required | No validated mineral-scale generator in corpus. Separate auxiliary. |
| Precursor decay inheritance | Prior reservoir decay duration | Inheritance and mixing predictions | Shifts provenance to earlier history. Does not supply non-temporal initialization. |
| Coherent design specification | Specification coordinate h(q) | Theological permissibility under FIIP | Empirical generator not yet supplied. Age-surrogate risk remains until held-out prediction. |
| Extinct-nuclide initialization | Initial parent-daughter correlation for extinct parents | High discrimination value | Heat and present function do little work. Priority severe test. |

## 10. Age-surrogate detection criteria

A candidate generator fails age-surrogate screening if any criterion returns a positive detection without independent repair:

1. **Input audit.** Target ages, fitted slopes, or daughter ratios from modeled systems enter q, C, or h(q) calibration.
2. **Coordinate audit.** Generator image lies on concordance curve only because h(q) was defined from one system and imposed on others.
3. **Lambda counterfactual.** Changing lambda_i in the generator changes output only through exp(lambda_i h(q)), while q has no independent measurement.
4. **Independent measurement.** q cannot be measured or derived without radiogenic daughter ratios.
5. **Parameter audit.** Effective free parameters equal or exceed independent concordance constraints, with no complexity penalty.
6. **Held-out audit.** Generator predicts no unused system, mineral, reservoir, extinct-nuclide relation, or bounded deviation.
7. **Variation audit.** q does not vary across reservoirs in step with an independently observed proxy that predicts T_R variation.
8. **Side-effect audit.** Physical interpretation of Phi carries no heat, radiation, clock, inheritance, or specification consequences outside fitted ratios.

Passing screening requires independent q, derived lambda coupling, parameter economy, and at least one successful held-out prediction.

## 11. Novel discriminators

Priority tests, ordered by discrimination value:

1. **Extinct nuclides.** Aluminum-26 to magnesium-26 and hafnium-182 to tungsten-182 correlations in meteorites. Present heat function and daughter material function do not obviously require the observed correlation slopes.
2. **Non-heat systems.** Rubidium-strontium, samarium-neodymium, and lutetium-hafnium slopes against uranium-lead T_R in the same suites, with full covariance and mixing tests.
3. **Reservoir variation.** T_R populations by stratigraphic position, cross-cutting relation, and reservoir class. A generator must predict variation, not only one concordant point.
4. **Discordance ordering.** Residual sign and magnitude by closure temperature, mineral chemistry, grain size, alteration index, and decay mode. Conventional disturbance, accelerated decay, flood redistribution, and initialization predict different orderings.
5. **Mineral hosting.** Zircon lead siting, common-lead correction, inherited cores, and radiation-damage state against initialized-daughter requirements.
6. **Oklo dependency graph.** Separate reactor-physics constraints from imported elapsed-time assumptions, following WP-026.
7. **Calibration genealogy.** Concordance after removing systems whose decay constants or standards were cross-calibrated against the comparison system.

## 12. Programme recommendation

1. Retain orderly marker as a candidate auxiliary, not as an established explanation.
2. State public concordance claims with the WP-012 limit attached: coherent initialization is compatible with concordance, and no age-independent generator has yet derived decay-constant-indexed slopes.
3. Direct next empirical work to extinct nuclides and non-heat systems, where functional heat arguments have least reach.
4. Require any proposed generator to pass age-surrogate screening before programme language upgrades from permissibility to explanation.
5. Keep accelerated decay declined unless JD explicitly reopens auxiliary A-002 with a heat and radiation budget.
6. Treat failure of the orderly-marker auxiliary as protective-belt failure, not hard-core failure, under existing DFM guardrails.

## 13. Open conditions

- A physical coupling between chemical fractionation and lambda_i, if one exists, remains unidentified.
- A specification rule with held-out predictive content remains unformulated.
- Full covariance treatment for real multi-system datasets remains to be executed.
- Primary-source objection register remains the evidence base for anomaly claims.
- Canonical repository filing of WP-012 activation and formal note remains a separate programme action.

## References to corpus

- WP-002, Retrodiction, Initialization, and Radiogenic Inference.
- WP-004, Radiogenic Coherent Initialization and Orderly-Marker Hypothesis.
- WP-008, Quantitative Uranium-Lead Severe Test.
- WP-009, Common Radiogenic Initialization Generator.
- WP-010, Source-Reservoir Isotopic Architecture.
- WP-011, Rubidium-Strontium Isochron Severe Test.
- WP-012, Decay-Constant-Indexed Concordance Challenge.
- WP-026, Oklo Natural Reactor Severe Test.
- WP-035, Latent Isotopic Functionality.
- Radiometric concordance Bayesian pilot, DFM and uniformitarian timescale model comparison.
- Longmire, What If Radiometric Daughter Products Are Part of the Design, oddXian, 2026-12-06.
- Longmire, Were the Rocks Born Old, oddXian.

## Advisor revision 2026-12-28

Correction F4 applied; F1, F2, F3 and F5 remain on the dated open list in the parent document. Held-out criterion tightened: prediction must exceed single-coordinate curve implication and must not be predicted equally well by elapsed time; renamed age fitted to one system predicting others no longer passes. Outcome C cost stated: latent-time necessity substantially weakens orderly-marker auxiliary and requires reconsideration of concordance role, per parent Work Package 012. Screening closes indirect age inputs, stratigraphic proxies with assigned ages and decay constants calibrated against another system; without independent repair defined as repair introducing parameter fitted from concordance data. Ordinary elapsed time control run through eight criteria required in next revision. Isotope ratios alone limited to daughter-parent ratio set; deviation structure and retrodictive duration spread across samples can separate models statistically; extinct nuclides fall outside formalism, parent absent. Parameter threshold unified, counted across all samples.
