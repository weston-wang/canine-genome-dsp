# Report 166 — σ is derived from engulfment stage structure, and the derivation refuses

**Status:** computationally_predicted (negative result; route not moved)
**Route:** L6 (sanctuary), canine lymphoma
**Module:** `canine_onc.escape.l6_engulfment_stage_model`
**Predecessor:** report 165 (`l6_opsonin_axis_transfer`)

## Why this report exists

Report 165 ended by naming an assay: *"one assay would settle σ"* — the fraction of a trained
phagocyte's enhancement that survives a change of opsonin axis. Naming an assay is the move this
programme's standing directive forbids. A finite mechanism is to be simulated, not deferred. This
report simulates it.

The simulation does not return the answer report 165 hoped for. That is the result.

## The mechanism that fixes σ

Engulfment is not one step. Tsai and Discher resolve it into two, in human phagocytes against
IgG-opsonised targets — **the axis this chain requires**, not a transfer from a microbial one:

- a **basal stage**: actin-driven pseudopod extension, which the authors show is "independent of
  myosin", proceeding at a low but nonzero rate (~0.2–0.3 RBC per phagocyte);
- an **execution stage**: non-muscle myosin IIA contractility, which multiplies that basal rate.

CD47 acts on the second stage only:

| synaptic quantity | fold change under functional CD47 | receptor-proximal? |
|---|---|---|
| SIRPα | 5.0 ↑ | no |
| phosphotyrosine | 3.2 ↓ | no |
| NMM IIA | 3.8 ↓ | no |
| phospho-paxillin | 3.0 ↓ | no |
| **F-actin** | **unchanged** | no |
| phospho-FcγR | 1.1 ↓ | **yes** |
| phospho-Cbl | 1.5 ↓ | **yes** |

A brake that spares the receptor (1.1–1.5×) and stops the motor (3.0–3.8×) is a brake on
**execution**. `distal_brake_audit()` verifies the separation mechanically: every non-null
measurement supports a distal brake, with a separation factor of 2.0 between the smallest distal
suppression and the largest proximal change.

That structure determines σ with no new assay. If a trained phagocyte's enhancement multiplies one
stage's contribution by (1 + ε), the fold enhancement measured on axis *a* is

```
f_a = 1 + ε · s_a
```

where `s_a` is that stage's share of axis *a*'s engulfment rate. Report 165 defines
σ = (f_required − 1)/(f_measured − 1), so ε cancels and

> **σ = s_required / s_measured** — a *ratio of stage shares*, not a free coefficient on (0, 1].

One of those shares is measured on the required axis.

## Which reading of the suppression governs

Three readings are arithmetically available. The **blebbistatin equivalence** decides between them:
CD47 and blebbistatin block synaptic NMM IIA localisation and phagocytosis "to the same extent", and
blebbistatin acts on the myosin **ATPase** (K_i ≈ 5 µM, matching K_i-ATPase) rather than on
localisation. CD47's functional output is therefore equivalent to inhibition of myosin *activity*.

| reading | suppression | disposition |
|---|---|---|
| zero-myosin intercept | ∞ | the paper's own statement; uncomposable with a finite fold, carried as the limit |
| localisation only | 3.8 | **refused** — abundance understates a functional suppression |
| localisation × activation | **12.16** | **governs** — the only finite reading consistent with the equivalence, and leakier than the paper states, which favours the arm under test |

## The numbers

With the brake intact and the blockade fold at 2–3×:

| quantity | value |
|---|---|
| myosin share, brake **intact** | **0.0896 – 0.1792** |
| myosin share, brake **relieved** | 0.5448 – 0.7264 |
| fold a relief arm would buy | 4.05 – 6.08× |
| governing-stratum requirement (report 165) | 0.6144 – 0.8308 |
| **shortfall at the governing stratum** | **3.43 – 6.86×** |
| permissive (MGMT-deficient) strata met at the favourable end | 3 of 5 |

**The index compartment has no relief arm.** `l6_brake_not_signal` prices CD47-axis CNS access at
**0.002**, and report 133's phagocytic bracket is an *antibody-directed* clearance rate measured with
the brake intact (PMID 29153611). The myosin share available to a trained enhancement here is the
brake-intact share.

## The residue is a sign, not a number

There is a second branch, and it points the other way. If the trained enhancement acts on the
**basal** actin stage, σ is a ratio of *basal* shares — and the basal share is large exactly where
the myosin share is small, so the same brake that refuses the myosin branch **licenses** the basal
branch:

| branch | σ at the conservative measured axis | the brake |
|---|---|---|
| myosin | 0.0896 – 0.1792 | suppresses it |
| basal | 0.8208 – 0.9104 | does not touch it |

The branches are exact complements at a fixed measured axis (pinned by test), and they disagree in
direction. **Nothing retrieved here attributes trained enhancement to a stage**: PMID 34740960's
sustained glycolytic and oxidative enhancement supplies ATP to actin polymerisation and to the myosin
ATPase alike, so metabolism does not discriminate. This report reports the bimodality and names the
discriminating quantity rather than averaging the branches into a number no measurement supports.

## What this does to report 165

Report 165 swept σ log-uniformly on (0.1, 1.0) and returned PARAMETER_SENSITIVE at 0.0869. That
verdict is **not withdrawn** — the sweep was honestly reported over the range it declared. What
changes is that the range is now known to be the wrong one:

- its **floor of 0.1 sits above the governing branch's value** in this compartment (0.0896), so the
  sweep could not see the governing branch at all;
- its **ceiling of 1.0 is wrong in principle**: σ is a ratio of shares, not a fraction, and reaches
  exactly **3.0** once the trained axis uses the motor as heavily as a relieved target does. Sweeping
  a transfer *fraction* on (0, 1] presumes transfer cannot amplify. It can.

This is report 150's rule turned on report 165.

## A point *for* the arm that does not rescue it

The execution stage is **not saturated** at the operating point: +50% NMM IIA gave ~50% more
phagocytosis, on a line of **R² = 0.99** spanning knockdown through overexpression. That **refuses**
the worry that CD47 blockade and a trained priming term, acting on the same stage, must be
sub-additive — within ±50% of wild-type motor abundance the response is linear, so extra execution
capacity is converted efficiently.

It does not rescue the arm. Headroom in the motor is useless where the brake keeps the motor off.

## Monte Carlo

`engulfment_stage_monte_carlo()` draws the blockade fold, the measured axis's share, and the stage
attribution (20 000 samples): governing fraction 0.7423, permissive 0.9841, myosin-branch fraction
0.4803, median σ 1.4954, **min σ 0.0933 — below the requirement, so the prior can refuse**
(report 150's rule satisfied). The fraction is nonetheless **declared prior-dominated**: the stage
attribution is a coin flip because no measurement attributes it, and it is the single largest
determinant of the result. The governing output of this report is the deterministic bracket, which
needs no prior.

## Verdict

L6 remains **PARTIAL**; the programme remains **NOT DURABLE** (9 closed, L6 partial, 0 open), read
from `program_closure_summary()` and not asserted. `route_moved` is `False`.

The contribution is that **σ stopped being a free parameter**. It is now derived from measured stage
structure, and on its governing branch the derivation **refuses** the governing stratum by 3.4–6.9×.
The missing mechanism is named precisely: *relief of a signalling brake inside the compartment* — not
a better-penetrating opsonin, which report 126's corollary already refuses. No SIRPα-axis or
SHP-phosphatase agent with compartment access is enumerated, dosed or priced anywhere in this package.

## What would change the answer

1. The stage attribution of trained enhancement — the fold enhancement of a trained phagocyte against
   a myosin-dependent target versus a myosin-independent one, in the same cells. This single binary
   flips the conclusion's sign.
2. A brake-relief mechanism with compartment access, which would buy a 4.05–6.08× larger myosin share.
3. A canine SIRPα–CD47 interaction strength. PMID 18332220 reports that species differ, with human
   RBCs binding human SIRPα most strongly of those tested; the canine pair may brake harder or more
   weakly than assumed here.

## Sources

According to PubMed:

- Tsai RK, Discher DE. *Inhibition of "self" engulfment through deactivation of myosin-II at the
  phagocytic synapse between human cells.* J Cell Biol 180(5):989–1003, 2008. PMID 18332220.
  [DOI](https://doi.org/10.1083/jcb.200708043) — all engulfment-stage numbers.
- Stothers CL, et al. J Immunol 207:2785–2798, 2021. PMID 34740960.
  [DOI](https://doi.org/10.4049/jimmunol.2100107) — trained metabolic enhancement; does not
  discriminate the stage.

All engulfment numbers are **transferred** from human cells to canine resident microglia. Nothing
here is a canine measurement. Nothing here is a clinical recommendation.
