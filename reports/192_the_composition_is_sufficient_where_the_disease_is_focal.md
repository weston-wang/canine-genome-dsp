# 192 — The composition is sufficient where the disease is focal

**Corrected by report 193: the structural claim that a marking field must be focal is
withdrawn. Total-body irradiation is a non-focal field, and the 4.5 Gy budget this report
relied on is a graft-rejection threshold, not a tolerance ceiling.**

**Route:** L6 (sanctuary), lymphoma. **Sub-compartment:** peripheral nerve (neurolymphomatosis).
**Module:** `canine_onc.escape.l6_marking_composition`
**Claim level:** computationally_predicted (CP-166).
**Status: SUFFICIENT IN THE FOCAL STRATUM, REFUTED IN THE STRATUM THAT BINDS.**
**Route status: PARTIAL. Programme: NOT DURABLE.**

## What had not been done

Reports 188 to 191 priced marking arms one at a time. The directive asks for **combinations**,
and the composition had never been computed. Computing it moves the answer from a number to a
stratum.

## The two nodes that pass the delivery test

Report 188 identified three mechanistically distinct routes to a surface eat-me signal. Two are
field-delivered and so pass horn 1's own reach test:

- **eIF2α / calreticulin**, driven by radiation. Report 137 established the published
  ecto-calreticulin statistic yields a **floor**, not a ceiling, and the floor *rises* with
  overlap: 0.5013 at clean separation → 0.7614 at a spread of 3.5. A censored estimator read
  correctly is informative in the closing direction — the opposite of how report 135 read it.
- **Ca²⁺ / TMEM16F**, driven by 33 kHz ultrasound. Report 190: measured, caps at **0.24** for
  any in-situ deliverable agent.

The third node, CD47 engagement, needs an antibody across a blood-nerve barrier
`l6_diseased_nerve_permeability` found **intact** on the canine evidence. Excluded.

## The composition

Report 188's finding is independence of the *pathways* — ultrasound bypasses eIF2α, radiation
requires it. That is not independence of which *cells* get marked, and `l6_target_marking_term`
already warns independence is an **upper bound on completeness**. So the composition is an
interval, not a point: worst correlation gives `max(p₁, p₂)`, where the second node adds nothing;
independence gives `1 − (1−p₁)(1−p₂)`.

| spread | radiation floor | worst correlation | independent |
|---|---|---|---|
| 1.0 | 0.5013 | 0.5013 | **0.6210** |
| 1.3 | 0.5291 | 0.5291 | 0.6421 |
| 1.8 | 0.6276 | 0.6276 | **0.7170** |
| 2.5 | 0.7065 | 0.7065 | 0.7769 |
| 3.5 | 0.7614 | 0.7614 | **0.8187** |

Against report 191's rescoped requirements (floor rate 0.7819 / 0.6603; ceiling rate 0.6004 /
0.4438):

Monte Carlo over the declared seeding range, log-uniform, 2002 samples per corner:

| Corner | achieved | closed | verdict |
|---|---|---|---|
| ceiling rate, enclosable, independent, clean sep. | 0.6210 | 1.0000 | **ROBUSTLY_CLOSED** |
| ceiling rate, enclosable, independent, spread 1.8 | 0.7170 | 1.0000 | **ROBUSTLY_CLOSED** |
| ceiling rate, enclosable, worst corr., spread 1.8 | 0.6276 | 1.0000 | **ROBUSTLY_CLOSED** |
| ceiling rate, enclosable, worst corr., clean sep. | 0.5013 | 0.3072 | PARAMETER_SENSITIVE |
| floor rate, enclosable, independent, spread 1.8 | 0.7170 | 0.3921 | PARAMETER_SENSITIVE |
| floor rate, enclosable, independent, clean sep. | 0.6210 | 0.0000 | ROBUSTLY_OPEN |
| floor rate, enclosable, worst corr., spread 1.8 | 0.6276 | 0.0000 | ROBUSTLY_OPEN |
| **floor rate, non-enclosable (binding)** | 0.2400 | **0.0000** | **ROBUSTLY_OPEN** |
| ceiling rate, non-enclosable | 0.2400 | 0.0000 | ROBUSTLY_OPEN |

**This is the first composition in this sequence to clear any corner robustly.** The single
ultrasound node alone clears nothing — that is report 190's refutation, reproduced.

## Why it still does not close the route

Radiation is field-delivered, and **a field is focal**. `l6_target_marking_term` already owns the
relevant canine inventory: `FIELD_ENCLOSABLE_CANINE_REPORTS = 1`. Of four canine
neurolymphomatosis reports exactly one describes involvement a single field could enclose
(PMID 21900543, femoral nerve alone). The other three do not — spinal nerve roots and ganglia
(PMID 40702997), radial nerves with caudal brachial plexus and C8 spinal nerve (PMID 24419974),
and "peripheral nerve bundles infiltrated in various organs" (PMID 30129396).

So the composition splits by stratum:

- **field-enclosable:** both nodes apply; the composition clears, robustly at the ceiling rate.
- **non-enclosable:** radiation contributes nothing, p₁ → 0, the composition collapses to the
  ultrasound node at 0.24, which report 190 refuted at every corner.

Report 120 decides between them: the least accessible sub-population sets the requirement, and
splitting a cell cannot close a route. **The non-enclosable stratum binds.** On a uniform prior
its share is Beta(4, 2) — mean 0.667, 95th percentile 0.924. The enclosable share is Beta(2, 4):
mean 0.333, 5th percentile 0.076, 95th 0.657.

Every robustly closed corner is conditional on **two** things at once: the effector rate at its
**ceiling** rather than its floor (against report 120), and the disease being **focal** (1 in 4).
Neither holds at the binding corner.

## What this establishes

A **named structural reason** for L6's standing PARTIAL status, and it is not a missing
measurement: *the one node that marks enough is focal, and the disease is characteristically
not.* Report 126's corollary `L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` predicted the residue is
extravascular and non-focal. The composition is where that prediction bites.

## What this does not establish

Eight limits. The substantive ones:

1. **Independence is an upper bound.** Cells both radioresistant and mechanically shielded push
   the composition toward `max(p₁, p₂)`, where the second node adds nothing. Both ends are
   reported; neither is measured.
2. **No canine ecto-calreticulin measurement exists in any lineage.** The floor is human
   carcinoma (PMID 31807524).
3. **The floor depends on a spread the source study does not report.** Whether the binding corner
   clears turns on it — report 137's finding restated, not resolved.
4. **No radiation dose to a nerve trunk is priced here.** Whether the enclosable stratum could
   receive a marking course within peripheral-nerve tolerance is a separate question this module
   assumes away.
5. **1 of 4 is case reports, not a cohort.** The Beta posterior quantifies that ignorance; it
   does not reduce it, and case reports are a biased sample of presentations.
6. **The 33 kHz field's reach to a nerve trunk is not demonstrated in any species.**

## Status

`program_closure_summary()` read, not asserted: 9 of 10 lymphoma routes closed,
`partial = ('L6',)`, `open = ()`, verdict **NOT DURABLE**. A composition sufficient in a minority
stratum is not a closure, and invariant 7 forbids promoting it to one.
