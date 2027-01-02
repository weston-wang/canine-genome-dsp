# 178 — The estimator is the wrong one

> **WIRED (report 200).** This correction is now live, together with report 180's arm match, which is required with it: the estimator alone would have closed the predicate report 180 refuted. `measured_phi_bracket()` returns 0.6134-0.9896 and the barrier sweep is ROBUSTLY_CLOSED. See `reports/200_two_corrections_close_the_barrier_conjunct_and_the_guard_decides_it.md`.

> **Unblocked (report 199).** The correction this report computed was unsafe to wire because it would have promoted L6 and flipped the programme verdict. With L6's stated conjunction now enforced, the corrected bracket yields PARTIAL rather than CLOSED, so the correction is safe to apply and is recommended as the next act. It is still not wired. See `reports/199_the_programme_was_one_parameter_from_a_false_durable_verdict.md`.

**Status:** computationally_predicted (CP-154). **Route L6 remains PARTIAL. The
programme verdict remains NOT DURABLE.** Nothing here is wired into the live
decision.

## Why this report exists

Route L6 is PARTIAL for exactly one reason, and it is narrower than sixty-seven
previous reports have treated it. `sweep_measured_penetration` sweeps
`measured_phi_bracket()` against `required_penetration(BACKBONE_KILL_SWEEP[1])`
= 0.3333 and the bracket **straddles** it: φ ∈ (0.2239, 0.9896). Everything else
on the barrier side clears. The low end, 0.2239, is produced by one number — a
CSF half-life of 12 minutes.

That 12 minutes is the **minimum** of a reported range of 0.2–1.1 h
(PMID 9754986, three patients under CSF perfusion chemotherapy). This report is
about the choice of that minimum.

## The finding

`l6_measured_population` states the correct semantics for the measurement and
then applies an estimator that contradicts it. Its own words, at
`l6_measured_population.py:216`, are that a disappearance half-life from
perfused CSF

> "is the sum of chemical decomposition and physical clearance — perfusion
> drainage, bulk CSF flow, transfer to plasma — so it bounds the chemical
> half-life **FROM BELOW and never from above**"

Five lines later, at line 221, the same function reports

> `"usable_inference": f"chemical t_half >= {lo:.0f} min"` — with `lo = 12.0`.

Grant the stated model and every observation is an independent *lower bound* on
one quantity:

```
k_obs,i = k_chem + k_clear,i ,   k_clear,i >= 0
=>  t_obs,i <= t_chem           for every i
=>  t_chem >= max_i(t_obs,i)
```

The intersection of a set of lower bounds is set by the **largest** of them, not
the smallest. Taking the minimum is not a conservative reading of uncertain
biology — it discards two thirds of the constraint the data carries. The licensed
inference is `t_chem >= 66 min`.

This is **deductive given the stated model**, not a new estimate. It therefore
carries no estimator bias; the only uncertainty it inherits is measurement error
on the single largest observation.

### The defect is the selection rule, not a unit slip

`MEASURED_CSF_HALF_LIFE_MINUTES = (12.0, 66.0)` already holds *both* endpoints,
in minutes. `the_chain_is_unit_consistent()` confirms
`observed_minutes == MEASURED_CSF_HALF_LIFE_MINUTES`. No number is missing and
nothing is mis-converted. Only the rule that picks the pessimistic end is wrong.

## Why the spread is clearance, not chemistry

The paper supplies its own internal control: CSF half-lives for three chemically
unrelated molecules given in the same perfusions.

| drug | reported CSF half-life (h) | fold-range |
|---|---|---|
| nimustine (ACNU) | 0.2–1.1 | 5.50× |
| methotrexate | 2.81–13.5 | 4.80× |
| cytarabine | 1.84–6.25 | 3.40× |

Drug-specific chemistry would not produce comparable fold-ranges across unrelated
chemotypes; a shared physical cause would. The paper further reports that CSF
half-lives "tended to decrease with repeated CSF perfusion chemotherapy" — and a
spontaneous intramolecular cyclisation at fixed pH and 37 °C cannot know how many
perfusions preceded it. Both observations place the variation in `k_clear`, which
is exactly the term the one-sided argument quotients out.

## What the correction would do, if it were wired

| estimator | t½ (min) | φ low end | clears 0.3333 | logically licensed |
|---|---|---|---|---|
| minimum of the observations (**live**) | 12.0 | 0.2239 | no | **no** |
| report 068 threshold | 20.794 | 0.3333 | at the edge | — |
| maximum of the observations (**licensed**) | 66.0 | **0.6134** | **yes** | **yes** |

Re-running the live sweep on each bracket:

| bracket | verdict | closed fraction |
|---|---|---|
| live (0.2239, 0.9896) | PARAMETER_SENSITIVE | 0.7388 |
| corrected (0.6134, 0.9896) | **ROBUSTLY_CLOSED** | **1.0000** |

The licensed bound clears report 068's 20.794-minute threshold with a **3.17×
margin**: the largest observation would have to be overstated 3.17-fold before
the conclusion changed. With three patients and no reported confidence interval,
that margin *is* the robustness statement.

## What is deliberately NOT done here

The correction is **not wired**. `measured_phi_bracket()` feeds five source
modules (`l6_penetration_threshold`, `l6_measured_population`,
`l6_space_time_composition`, `lymphoma_closure_program`, `escape/__init__`) and
sets the programme's headline verdict. Changing the deciding predicate of a
250-cell conjunction on one re-reading of a 1998 three-patient paper is a
structural act, and folding it silently into the report that discovered it would
be exactly the kind of move this repository's audit layer exists to catch.
`decide_one_sided_bound()` therefore returns `route_rewired: False` and
`route_moved: False`, and `test_one_sided_bound_route_l6_is_not_promoted` pins
L6 at PARTIAL.

It is also **not established** that correcting the barrier side closes L6. The
barrier sweep is one conjunct. Report 034's censored-survival requirement and the
0.0203/day compartment deficit are separate requirements and are untouched by this
report. Whether the route closes is a question about the whole conjunction, and
it is the next report's job, not this one's conclusion.

> **Corrected by report 179.** The sentence above originally called those two
> requirements "separate conjuncts". They are separate *requirements* but **not
> conjuncts of the status**: `_decide_l6` derives L6's status from the barrier
> sweep alone, and `RouteDecision` enforces that the two agree. Wired as the code
> stands, the correction computed here WOULD close the route and flip the
> programme verdict to DURABLE. See `reports/179_the_status_states_more_than_it_enforces.md`.
> The estimator finding itself is unaffected.

## Transfer basis

Graded **TRANSFERRED**, human CSF → canine CSF, `transferred_value = 66.0`. The
basis is **physicochemical, not physiological**: ACNU's decomposition is a
spontaneous intramolecular cyclisation whose rate is set by pH and temperature
(PMID 3863922), so it is a property of the molecule and its buffer rather than of
the species. That is a materially stronger licence than report 176 could grant
for a receptor–ligand interface quantity, and materially weaker than a canine
measurement. The stipulated input is that canine CSF pH and temperature match
human closely enough for a base-catalysed rate.

One qualification on that source, stated because it cuts against the licence: the
same paper also characterises **enzymatic** ACNU routes — denitrosation and
oxidative dechlorination by rat liver cytosolic and microsomal preparations,
NADPH- and O₂-dependent and inducible by phenobarbital. Those are species-variable
in a way the spontaneous cyclisation is not. The licence therefore rests on the
compartment: the quantity in question is a half-life in CSF, which is acellular
and low in mixed-function oxidase activity, so the spontaneous route is the one
that governs there. Hepatic metabolism is not what this bound is about. A canine
CSF stability assay would still be the thing that settles it.

## Limitations

`what_this_does_not_establish()` returns six items. In short: three patients, no
interval; a human matrix; the deduction is only as good as the additive
decomposition `k_obs = k_chem + k_clear`, which is a model rather than a
measurement; nothing here measures canine CSF; the other L6 conjuncts are
untouched; and the correction is computed, not applied.

## A detector blind spot, recorded

`kind_agreement_audit` types every duration as `TIME_DAYS`, documented in its own
vocabulary as "a duration, half-life or half-time". That is a **dimension** label.
The detector is therefore blind to unit mismatches *within* the time dimension:
it would call an `_HOURS` constant and a `_DAYS` constant kind-*agreeing* when a
direct comparison is a 1440-fold error. Six of the repository's 77 duration
constants carry a non-day suffix (four minutes, two hours). This report converts
across that blind spot and so states its conversion explicitly rather than relying
on a detector that cannot see it. The general detector is **not** built here; the
class is named and bounded at six constants.

## Sources

According to PubMed:

- Morikawa N, Mori T, Kawashima H, Fujiki M, Abe T, Kaku T, Konisi Y, Takeyama M,
  Hori S. *Pharmacokinetics of nimustine, methotrexate, and cytosine arabinoside
  during cerebrospinal fluid perfusion chemotherapy in patients with disseminated
  brain tumors.* Eur J Clin Pharmacol. 1998 Jul;54(5):415–20. PMID 9754986.
  DOI: [10.1007/s002280050485](https://doi.org/10.1007/s002280050485)
- Nishigaki T, Nakamura K, Tanaka M. *In vitro metabolism of ACNU,
  3-[(4-amino-2-methyl-5-pyrimidinyl)methyl]-1-(2-chloroethyl)-1-nitrosourea
  hydrochloride, a water-soluble antitumor nitrosourea.* J Pharmacobiodyn.
  1985 Jun;8(6):409–16. PMID 3863922.
  DOI: [10.1248/bpb1978.8.409](https://doi.org/10.1248/bpb1978.8.409)
