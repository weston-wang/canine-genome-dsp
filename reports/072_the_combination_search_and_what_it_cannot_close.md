# 072 — The exhaustive combination search, and the one thing it cannot close

> **CORRECTED by report 073.** Two errors. (1) The joint Monte Carlo below omitted
> `mu_antigen`, pinning it at the 3e-7 default; at that value the dual-antigen-loss
> founder frequency puts the double-escape state below one cell, so it was never
> instantiated. Sweeping it over (1e-7, 1e-6), as `program_simulation`'s own ensembles
> do, raises the worst residual from ~4.9e3 to ~1.0e6 cells. (2) The headline claim that
> the residual is a CNS delivery problem holds **only at the default mutation rate**;
> under the fuller sweep the dominant residual is systemic
> `chemo_resistant+antigen_negative`, not CNS. The delivered-rate pivot in §4 and the
> oncolytic retention pivot in §5 are unaffected — both are default-parameter results
> and are reproduced by tests — but they are not the program's binding constraint.

**Status:** computationally_predicted. No route status changes. The ledger stands at
3 CLOSED / 6 PARTIAL / 1 OPEN → **NOT DURABLE**.

**Module:** `canine_onc.escape.combination_closure_search`
**Simulator:** `canine_onc.escape.program_simulation` (64 states, Bliss-additive kills,
per-trait retention, exact matrix exponentials, ~0.9 ms a run)

---

## 0. Why this report exists

Reports 066–071 audited the route models. None of them asked the question the directive
asked: **is there a combination of arms that closes each open lymphoma route?** The
simulator capable of answering it had been in the repository since report 058 and
nothing had ever enumerated its arm subsets. This report does the enumeration, and then
pushes past it into the parameter space, because the enumeration's answer is *no*.

## 1. The baseline, and the shape of its failure

The designed seven-arm program takes 1 × 10¹¹ cells to **182.329 cells in 180 days**.
It does not eradicate, and the failure is not diffuse:

| state | residual cells |
|---|---|
| `CNS:chemo_resistant+adherent` | 95.6645 |
| `CNS:chemo_resistant+adherent+plastic` | 63.7763 |
| `CNS:chemo_resistant+quiescent+adherent` | 10.5013 |
| `CNS:chemo_resistant+quiescent+adherent+plastic` | 7.0009 |

**99.357% of the residual mass is behind the blood-brain barrier.** (Not every survivor
*state* is — 16 of 24 are — and the distinction is pinned by a test, because an earlier
draft of this module's prose said "every".) In `CNS:chemo_resistant+adherent` the
chemotherapy arms are nullified by the resistant trait and the antibody is excluded by
the barrier at `cns_access = 0.002`, so the only arm still delivering is the tandem
effector at `0.141 × 0.80 × 1.000 = 0.1128/day` against `0.090/day` of growth.

The residual is therefore not a potency deficit and not a breadth deficit. It demands a
specific conjunction: an arm that is **antigen-independent AND drug-resistance-
independent AND reaches the CNS**.

## 2. Three arms this platform priced and never put in the table

* **Oncolytic virus, 0.0255/day** — canine-MEASURED (PMID 36600663). The measurement was
  made in canine high-grade **glioma**, an intracranial tumour, so its CNS access is the
  compartment the rate came from, not a compartment it is transferred into. It is lytic
  (MOMP-independent), shares no mechanism with efflux or DNA repair
  (resistance-independent) and targets no surface antigen. Against the state that
  survives, it is the best-evidenced arm this platform owns. It was sitting unused.
* **Canine NK effector (reports 062–063)** — non-MHC-restricted, immune, cytolytic, and
  does not require target division. Its rate depends on an unmeasured persistence, so it
  enters parametrically rather than as a number.
* **Radiation, mitotic-catastrophe share only (report 045's bracket floor, 0.0096/day)** —
  report 060 established that radiation-induced apoptosis is p53-**dependent**, so against
  the TP53-null escapee only the LQ beta component survives: 16.67% at 2 Gy fractions.
  Encoded MOMP-dependent for that reason.

With all nine arms switched on, the residual falls from 182.329 to **8.0518 cells** —
and 99.35% of *that* is still in the CNS.

## 3. The exhaustive enumeration: the negative result

**0 of 511 non-empty subsets of the nine arms eradicate** at the simulator's default
parameters. Not the full set, not any subset. Arm count is not the deficit.

## 4. The search collapses to one scalar, and the scalar is invariant

Bisecting on an added arm gives a pivot, and the pivot does not depend on which arm
supplies it. For an antigen-independent, resistance-independent, MOMP-independent arm,
what matters is the product `kill × cns_access × adherent_retention`:

| nominal pivot (/day) | cns_access | adherent_retention | delivered (/day) |
|---|---|---|---|
| 0.00799478 | 1.00 | 1.00 | 0.00799478 |
| 0.00999347 | 1.00 | 0.80 | 0.00799478 |
| 0.01998694 | 0.50 | 0.80 | 0.00799478 |
| 0.01998694 | 1.00 | 0.40 | 0.00799478 |
| 0.02664926 | 0.30 | 1.00 | 0.00799478 |

Relative spread across the five profiles: **0.0** — invariant to all 80 bisection digits.

* **Quiescent retention barely enters.** Dropping it from 1.00 to 0.25 moves the
  delivered pivot from 0.00799478 to 0.00813173/day (+1.7%), because the quiescent CNS
  adherent states hold ~0.88 of the 8.05 residual cells.
* **MOMP-dependence is the one trait that matters, and it costs exactly a factor of 2** —
  the reciprocal of the default `momp_retention = 0.50`. At `momp_retention = 0.25` the
  penalty is exactly 4, which is what makes it a model consequence rather than an artefact
  of the default.

**The requirement in one line:** an added arm must deliver **0.00799478/day** into the
CNS adherent compartment — 8.88% of the 0.090/day growth bar, and 31.35% of the
oncolytic's canine-measured net rate.

## 5. The measured arm can supply it alone

The oncolytic's *rate* is canine-measured; its retention against niche-adherent cells is
an assumption the simulator sets to 0.50. Bisecting on that single assumption, with no
new agent added at all:

> **If the oncolytic retains ≥ 0.81850 of its 0.0255/day against niche-adherent lymphoma
> cells, the nine-arm program clears all 64 states in 180 days at default parameters.**

That is 1.6% above the generic probe's requirement, because the oncolytic is coded at
0.30 quiescent retention rather than 1.00. In the dish it is **one adhesion-versus-
suspension cytotoxicity ratio for the same virus on canine B-lymphoma cells** — a single
plate comparison.

## 6. Parameter uncertainty: why no combination closes a route

The pivots above are read at default parameters. Drawing the nine unmeasured quantities
jointly (`JOINT_DRAW_RANGES`; linear for retentions and population fractions, log-uniform
for `resistant_fraction` and `cns_seeding_fraction`), 20,000 draws:

| configuration | eradicating fraction | verdict |
|---|---|---|
| nine arms | 0.48595 | PARAMETER_SENSITIVE |
| + NK @ 0.010/day | 0.55495 | PARAMETER_SENSITIVE |
| + NK @ 0.025/day | 0.65405 | PARAMETER_SENSITIVE |
| + NK @ 0.050/day | 0.76920 | PARAMETER_SENSITIVE |
| + NK @ 0.141/day | 0.91920 | PARAMETER_SENSITIVE |

Monotone in the added rate, and **never unanimous**. Adding a full-strength
antigen-independent CNS-competent effector reaches 0.9192 and stops.

**What blocks the rest is not an arm.** Ranking the drawn quantities by how far their
median among failing draws departs from their median overall:

| parameter | median overall | median among failures | ratio |
|---|---|---|---|
| `cns_seeding_fraction` | 3.23 × 10⁻⁵ | 2.92 × 10⁻⁴ | **9.03** |
| `resistant_fraction` | 0.0307 | 0.0962 | 3.14 |
| `nk_cns_access` | 0.549 | 0.242 | 0.44 |
| `nk_adherent_retention` | 0.548 | 0.258 | 0.47 |
| `oncolytic_adherent_retention` | 0.550 | 0.362 | 0.66 |

`cns_seeding_fraction` is the share of the starting burden already behind the barrier
when treatment begins. **It is an initial condition set by stage at presentation, not by
anything in the arm table.** No combination of therapies can move it. Narrowing it:

| conditioning | eradicating fraction | verdict |
|---|---|---|
| seeding ≤ 1 × 10⁻⁴ | 0.97525 | PARAMETER_SENSITIVE |
| seeding ≤ 1 × 10⁻⁵ | 0.99500 | PARAMETER_SENSITIVE |
| resistant ≤ 0.03 | 0.96175 | PARAMETER_SENSITIVE |
| seeding ≤ 1 × 10⁻⁵ **and** resistant ≤ 0.03 | 0.99975 | PARAMETER_SENSITIVE |

Nothing reaches unanimity. Under the robustness convention this repository uses
everywhere else, that is PARTIAL, not CLOSED.

## 7. A finding about the repository's own convention

The tightest conditioned cell comes back **unanimous at 2000 draws** — exactly the `n`
that `escape.robustness.sweep` uses as its convention throughout this repository — and
that unanimity **dissolves at 20,000 draws** (0.99995; one failure in twenty thousand).

Unanimity at `n` draws does not establish closure; by the rule of three it only bounds
the failure rate at `3/n`. At 2000 draws that bound is 1.5 × 10⁻³, which is thirty times
looser than the failure rate the cell actually has. `the_obstruction_is_cns_seeding` now
re-draws any unanimous cell at `RESOLUTION_MULTIPLE = 10×` before letting the claim
stand, and reports both passes.

This is the same defect reports 066–071 kept finding: a stated criterion whose
*mechanism* is weaker than its *description*. It was not looked for here — it fell out of
the combination search.

## 8. What this changes in the ledger: nothing

No route status changes, and the reason matters. `ClosureLedger` grades routes on
evidence, not on simulator output. The pivots here are model-derived requirements, which
is what the PARTIAL verdicts already say. Report 066 established that an articulate false
closure passes the type guards, so the barrier is invariant 1 (no fabrication), not the
dataclass.

Specific gaps that keep this a hypothesis:

* the oncolytic's 0.0255/day is measured, but in canine high-grade glioma — a cross-
  **disease** transfer, even though it is not a cross-compartment one;
* its quiescent and adherent retentions are unknown and swept;
* several arms in any near-eradicating subset rest on ceilings (verdinexor, nitrosourea,
  the antibody, the tandem effector, radiation), so their true rates can only be lower.

## 9. What the program gains

> Superseded in part by report 073: the binding constraint is the antigen-loss
> conjunction, not the CNS compartment. The ratio below remains the right measurement for
> the CNS residual at default parameters, but it is no longer the most consequential
> number — see report 073 §3.


A falsifiable target one in-vitro ratio wide. **Measure the oncolytic's adhesion-versus-
suspension cytotoxicity ratio on canine B-lymphoma cells.** Above 0.8185 the designed
program eradicates in this model at default parameters; below it the CNS adherent state
persists. That is the single most consequential unmeasured number this platform has
identified for canine multicentric lymphoma.

And a result the directive did not anticipate: **the last of the durability question is
not a therapy problem.** Once the arms are right, what remains is how much disease was
already behind the barrier when treatment started — a staging and CNS-prophylaxis
question, not a combination one.

## 10. Side fix

Six names (`cam_dr_buffer`, `coupled_niche_apoptosis_closure`, `ImmuneSubclone`,
`clonal_immune_closure`, `antigen_loss_defeats_cdc_closure`,
`DRUG_RESISTANT_TAIL_FRACTION`) sat in `canine_onc.escape.__all__` without ever being
imported, so `from canine_onc.escape import *` raised `AttributeError`. Pre-existing at
HEAD, fixed here, pinned by `test_the_package_all_resolves`.

---

## Limitations

The simulator is Bliss-independent across arms, which assumes no antagonism and no
pharmacokinetic interaction; real combination pharmacology can be sub-additive. Trait
retentions are per-arm scalars, not functions of exposure. `cns_seeding_fraction` is
drawn over four decades because no canine measurement of occult CNS burden at
presentation exists. The eradication criterion is "fewer than one cell in every one of
the 64 states", which is a modelling convention, not a clinical endpoint. Nothing here is
a clinical recommendation.
