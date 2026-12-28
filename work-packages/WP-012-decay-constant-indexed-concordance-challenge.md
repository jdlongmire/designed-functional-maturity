# WP-012: Decay-Constant-Indexed Concordance Challenge

**Status:** Active - formal identifiability note version 0.1 filed 2026-12-28  
**Parent:** DFM Research Programme  
**Depends on:** WP-008 through WP-011

## Purpose

Formalize the central mathematical problem exposed by the U-Pb and Rb-Sr severe tests:

> Can a genuinely non-temporal common initialization generator produce concordant radiogenic relationships across isotope systems with distinct measured decay constants without containing a latent parameter mathematically equivalent to elapsed time?

JD activated WP-012 on 2026-12-28. Activation does not presume that such a generator exists. Formal note: [WP-012/formal-identifiability-note.md](WP-012/formal-identifiability-note.md).

## 1. Problem statement

For isotope system `i` with decay constant `lambda_i`, conventional closed-system radiogenic growth yields a slope or daughter-parent relation of the form:

```text
m_i = exp(lambda_i T) - 1
```

Here `i` indexes an isotope system, `m_i` is its radiogenic slope or daughter-parent growth relation, `lambda_i` is its measured decay constant, and `T` is elapsed/retrodictive time.

Cross-system concordance occurs when distinct isotope systems recover approximately the same `T`:

```text
T_i = ln(1 + m_i) / lambda_i ~= T
```

Here `T_i` is the duration inferred from isotope system `i`; `ln` is the natural logarithm. Approximate equality across `T_i` values is the cross-system concordance condition.

WP-008 through WP-011 established that DFM physical initialization constraints can motivate:

- parent radionuclide inventory;
- source-reservoir mass balance;
- common initial daughter/reference baselines;
- elemental parent/daughter differentiation;
- mineral partitioning;
- population structure.

They have not yet derived the family of decay-constant-indexed daughter relations represented by `m_i`.

## 2. Formal challenge

Let a proposed non-temporal initialization generator be:

```text
G(q, C) -> {m_1, m_2, ..., m_n}
```

where:

- `q` is a common initialization parameter or state variable;
- `C` is a set of independently motivated physical constraints;
- `m_i` is the generated radiogenic relation for isotope system `i`.

The generator succeeds only if:

1. `q` is independently defined and measurable or derivable;
2. `q` is not fitted from conventional radiometric ages;
3. `C` is independently motivated;
4. the generator predicts multiple `m_i` values for distinct `lambda_i`;
5. the resulting inferred values
   ```text
   ln(1 + m_i) / lambda_i
   ```
   converge without having that convergence inserted as a target.

## 3. Age-equivalence criterion

Define:

```text
T_i(G) = ln(1 + m_i(G)) / lambda_i
```

Here `G` is the proposed initialization generator and `m_i(G)` is the relation it generates for isotope system `i`.

If for all modeled systems:

```text
T_i(G) = h(q)
```

and `q` has no independent physical content apart from setting `h(q)`, then `q` is an age surrogate.

Renaming elapsed time does not constitute an alternative generator.

## 4. Candidate theorem direction

A possible formal result to investigate:

### Decay-Constant-Indexed Concordance Proposition

Given at least two independent isotope systems with distinct positive decay constants `lambda_1 != lambda_2`, exact common-age concordance requires generated relations satisfying:

```text
ln(1 + m_1)/lambda_1
  =
ln(1 + m_2)/lambda_2
```

or equivalently:

```text
1 + m_2
  =
(1 + m_1)^(lambda_2/lambda_1)
```

Any initialization generator reproducing exact concordance must therefore impose a cross-system relation isomorphic to the common-time relation.

The open question is whether such an isomorphic relation can arise from a physically independent non-temporal state variable rather than elapsed time.

## 5. Research questions

1. Is the common-time parameter mathematically identifiable from exact multi-system concordance?
2. Under what conditions is a non-temporal generator observationally equivalent to elapsed time?
3. Can a non-temporal state variable possess independent physical content while inducing the same exponential family?
4. Does adding three or more distinct decay constants overdetermine candidate non-temporal generators?
5. How do uncertainty, open-system behavior, mixing, inheritance, and resetting alter identifiability?
6. Can reservoir mass balance impose any portion of the cross-system exponential relation?
7. What novel prediction would distinguish an orderly-marker generator from traversed decay time?

## 6. Severe-test standard

A candidate DFM generator must not merely fit existing concordant systems.

It must predict at least one of:

- a previously unused isotope-system relation;
- a bounded deviation from conventional concordance;
- a reservoir-specific covariance;
- a mineralogical dependency;
- a discordance pattern;
- another observable not used to construct the generator.

Without such novelty, observational equivalence to elapsed time leaves the DFM auxiliary empirically underdetermined.

## 7. Potential outcomes

### Outcome A: independent non-temporal generator found

DFM gains a quantitative mechanism for orderly radiometric markers and must derive novel discriminators.

### Outcome B: mathematical observational equivalence

A non-temporal generator can reproduce concordance but is observationally equivalent to elapsed time over existing isotope data.

DFM retains logical possibility but gains little empirical preference.

### Outcome C: latent-time necessity

Any sufficiently general generator reproducing multi-system concordance is shown to contain a scalar parameter mathematically equivalent to elapsed time.

This would substantially weaken the present orderly-marker auxiliary and require DFM to reconsider the role of radiometric concordance in its initialization model.

### Outcome D: current formalism insufficient

The question cannot be resolved without a more complete physical model of reservoir initialization.

The programme records the dependency rather than adding unconstrained auxiliaries.

## 8. Guardrails

- Do not dispute measured decay constants merely to avoid the challenge.
- Do not use target ages as initialization inputs.
- Do not invoke design as a substitute for a physical generator.
- Do not classify all discordance as disturbance without independent evidence.
- Do not require DFM to preserve a radiogenic auxiliary if severe testing defeats it.
- Distinguish failure of an auxiliary from failure of the broader DFM research programme.

## 9. Deliverables when activated

1. Formal mathematical note on parameter identifiability.
2. Multi-system symbolic model for at least U-Pb, Rb-Sr, and Sm-Nd.
3. Numerical sensitivity analysis under measurement uncertainty.
4. Age-surrogate detection criteria.
5. Comparison of temporal and candidate non-temporal generators.
6. Explicit theorem/proposition status with proof, counterexample, or unresolved conditions.
7. Programme recommendation for the orderly-marker hypothesis.

## 10. Current disposition

**Active.** JD direction, 2026-12-28, following the radiometric concordance assumption decomposition.

Formal identifiability note version 0.1 is filed at [WP-012/formal-identifiability-note.md](WP-012/formal-identifiability-note.md). Outcome classification is B plus C with a physical-interpretation limit:

1. Exact concordance factors through a scalar coordinate mathematically equivalent to retrodictive duration.
2. Isotope ratios alone cannot identify provenance of that coordinate.
3. No independent non-temporal generator has yet passed age-surrogate screening.
4. Orderly-marker language retains logical compatibility and theological permissibility, without empirical explanation status for concordance.

Remaining work: advisor verification, extinct-nuclide and non-heat-system severe tests, full-covariance dataset treatment, and primary-source objection register.

Initialized Earth-system research note filed at [WP-012/initialized-earth-system.md](WP-012/initialized-earth-system.md): finely tuned initial watery Earth, Genesis 1:9 geo-thermal initialization, Pangea production, Day 4 heliosphere initialization, and Flood reorganization. Evidence of a locally hydrated transition zone is compatible with the model; the amount is not yet derived.

Extinct-nuclide severe test version 0.1 filed at [WP-012/extinct-nuclide-severe-test.md](WP-012/extinct-nuclide-severe-test.md). Verdict: extinct nuclides support traversed decay in cosmic or precursor history, burden pure terrestrial functional initialization, and make Day 4 asynchronous deployment load-bearing for cosmic isotope history.

Day 4 synchronization model specification version 0.1 filed at [WP-012/day-4-synchronization-model-specification.md](WP-012/day-4-synchronization-model-specification.md). Cosmic retrodictive duration and terrestrial historical duration are distinct variables joined at a synchronization boundary; extraterrestrial evidence assignment, material transfer, Earth-Moon tungsten account, discriminators, and claim discipline are specified.

Water-budget anomaly register version 0.1 filed at [WP-012/water-budget-anomaly-register.md](WP-012/water-budget-anomaly-register.md). Eleven entries cover delivery, isotope fingerprint, retention, surface-land balance, deep inventory, net flux, heterogeneity, basalt chemistry, functional coupling, Flood reservoir capacity, and escape to space.

## Re-entry criterion (adopted 2026-10-06)

Triggers. WP-012 moves from Deferred to Active when the first of these occurs:

1. **Calendar backstop.** 2027-10-06, twelve months after adoption, unless the programme has recorded a dated decision to extend the deferral with a stated reason.
2. **Deliverable gate.** Completion of the ROADMAP "Immediate next gate" (phased-deployment formalization, items 1 to 6), or of any later named phased-deployment deliverable JD designates, whichever comes first. The identifiability result is then the next open burden on the radiogenic auxiliary.
3. **Public-claim gate.** Any new radiogenic claim in a public artifact (paper, page, video, or OBJECTIONS-AND-RESPONSES entry), including any statement that an orderly-marker or common-initialization generator accounts for concordance. Such a claim may not be published while CCN-001 or CCN-002 stands at "Severe Challenge / active" unless WP-012 has first been activated or the claim is explicitly labeled as an undefended auxiliary.

Rationale. Under the severe-test rule, an auxiliary that has met an adverse test is not retired from scrutiny by being reprioritized. CCN-001 and CCN-002 remain at "Severe Challenge / active" and WP-008 and WP-009 found no age-independent generator, so the negative heuristic protects the hard core while the protective belt carries an acknowledged open burden. The symmetric evidential standard forbids granting DFM a deferral that a competing programme would not receive on its own adverse results. A deferral with no stated exit condition is indistinguishable, to a Lakatosian critic, from a degenerating problem shift: the belt is held fixed while attention moves to areas where the positive heuristic is producing results. Pre-registering the exit conditions converts the pivot into an openly scheduled sequence, keeps the programme's progressive-versus-degenerative accounting auditable, and leaves the theological hard core untouched by the fate of this one auxiliary.

## Comparative model ledger

[Comparative model ledger](WP-012/comparative-model-ledger.md) version 0.1 filed 2026-12-28 at JD direction: 18 rows comparing single-clock naturalism and Designed Functional Maturity under symmetric burden, no stacking, status vocabulary Earned / Plausible / Open / Strained / Declined, discriminator required per row. Balance reading: naturalism leads on historical isotope generation, Designed Functional Maturity states a watery start directly, with amounts not yet derived, neither model closes joint account.

## Primary-source objection register

[Primary-source objection register](WP-012/primary-source-objection-register.md) version 0.1 filed 2026-12-28 at JD direction: seven entries, helium retention, carbon-14 in coal and diamond, polonium radiohalos, Bass Rapids and Brahma discordant isochrons, Mount St. Helens excess argon. Observation separated from RATE accelerated-decay interpretation, declined auxiliary A-002. Feeds comparative ledger rows L-11, L-12, L-13.

## Flood quantitative accounting

[Flood quantitative accounting](WP-012/flood-quantitative-accounting.md) version 0.1 filed 2026-12-28 at JD direction: mechanism, heat burden, open gaps and mass accounting. Feeds comparative ledger rows L-06, L-09, L-17.

Dated open list 2026-12-28 (correction numbers from the Advisor verdict on this package, ai-bridge commit 6b86ea2): F1, F2, F3, F5, E3, X1, X6, X7, S2, S5, S7, W2, W3, W4, W6.

Sixth named burden, JD 2026-12-28: ledger L-01 may rely on daughter specification that specification line 132 names as failure or weakening condition, no functional or inherited source yet. Draft accepted with open burdens, Advisor PASS WITH FINDINGS tree 3c6d94271a0a6973646420f4d344bb54247b656d. Public deep water Flood heat wording held pending thinx-gpt read. Synchronization end Day 4 confirmed, window starts Earth assembly terrestrial-only Days 1 to 4.
