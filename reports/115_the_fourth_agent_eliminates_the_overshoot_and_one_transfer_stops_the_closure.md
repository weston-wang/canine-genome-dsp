# Report 115 — The fourth agent eliminates the overshoot, and one transfer stops the closure

**Status:** computationally_predicted. L6 remains **PARTIAL**; the programme remains **NOT DURABLE**.
This is the sixth consecutive failure to close L6 and the narrowest: what is left is **one transfer
with a 1.537× margin**.

## The question report 114 did not ask

Report 114 left a bounded schedule overshoot — in indolent disease the compartment arm runs up to
66 days past the reservoir window — and asked whether that was *tolerable*, which needs a toxicity
ceiling this repository does not have. The other question is what would **eliminate** it.

Report 114's identity, `k_cns − g = b·φ_L + S`, answers it. At long Tpot the first term vanishes and
the **non-cycle-specific** term `S` carries the entire compartment decline. Scanning `S` upward
until the whole admissible (Tpot, φ_L) plane finishes inside the window gives

    S ≥ 0.16265/day

against report 113's single glucocorticoid arm at 0.1000/day. **The deficit is 0.06265/day — 0.70×
the growth bar.** That requirement was derived before any agent was considered.

## The agent

Cytarabine and methotrexate are both antimetabolites: both require S phase, which is why `ln2/Tpot`
caps them. An **alkylating agent** forms DNA adducts in any phase and is not bound by that ceiling
at all. According to PubMed, **thiotepa is one of only three or four agents in routine intrathecal
use**, named independently by four reviews:

- PMID 12057097 ([DOI](https://doi.org/10.1007/s11864-001-0073-x)) — "four therapeutic agents are
  available for intrathecal treatment: methotrexate, ara-C, sustained-release ara-C, and thiotepa".
- PMID 15813508 — "typically limited to the use of methotrexate, cytarabine or thiotepa".
- PMID 9696379 ([DOI](https://doi.org/10.1023/a:1005956925637)) — "the most common agents instilled
  into the subarachnoid space"; indexed under *Alkylating Agents*.
- PMID 26827696 ([DOI](https://doi.org/10.1016/j.ctrv.2015.12.004)) — "three substances for routine
  use for intrathecal chemotherapy: methotrexate, cytarabine, and thiotepa".

Two of the four add that intra-CSF chemotherapy is efficacious chiefly for **haematopoietic
neoplasms**, naming lymphoma among the best responders — so the histology is this programme's own,
not a transfer across tumour type.

## What it fixes

At this repository's existing alkylator-class rate (0.1500/day, the nitrosourea price) and
intrathecal access 1.0:

| | in scope | closes | overshoots |
|---|---|---|---|
| **with the alkylator** | 1552 | **1552** | **0** |
| glucocorticoid only | 1552 | 432 | 1120 |

The in-scope sets are **identical**, so the comparison is like for like — the alkylator is doing the
work, not the scoping. The result holds at every declared seeding decade, and is unchanged at
systemic caps of 365, 730, 1000 and 3650 days.

## The Tpot axis was never a compartment problem

Report 114's deciding sweep looked PARAMETER_SENSITIVE. Decomposed at the four-agent rate:

- **666 close**
- **0 compartment overshoots**
- 335 in which the systemic disease outgrows the backbone (`g > k_sys`), so the reservoir never
  clears whatever the compartment arm does
- 2 (in the finer 2002-sample run) at `g` within 0.0002/day of `k_sys`, where the reservoir barely
  declines and seeds the compartment to a quasi-steady floor of 1.7×10⁷ cells — **report 107's
  triangular result, not an artefact**

Backbone inadequacy is priced by `BACKBONE_KILL_SWEEP`, not inside this cell, and report 107 had
already recorded that L6 "is not an independent route: its closure is conditioned on the systemic
program's RATE". Report 114 was counting backbone failures as sanctuary failures.

## Why it still does not close

Everything above is structural and holds at every corner. What remains is the **site transfer**:
both non-cycle-specific arms are priced against *systemic* canine lymphoma and carried into the CSF
at access 1.0. Nothing in the canine record measures either agent's lymphoid kill in CSF.

Swept as a common discount on both arms, the 0.2500/day supply may fall to **0.16265/day — 65.1% —
before the plane stops closing. A 1.537× margin.** `sweep_site_transfer_discount` returns
**PARAMETER_SENSITIVE (297/2002, 14.84%)**.

**The marginal agent's margin is not the programme's.** The alkylator alone covers 2.39× the
0.06265/day deficit; quoting that as the closure's margin would overstate it by 56%. The total's
1.537× is what decides.

`_status_from_sweep` maps that sweep to PARTIAL, and `RouteDecision.__post_init__` raises if a
status contradicts its closure sweep — so a CLOSED status set against this evidence would be
refused by the repository itself. A regression test pins that mapping. The machinery and the
judgement agree, which is the point of having the machinery.

## Limitations

- **Four transfers now stack**: intrathecal thiotepa practice (human), intrathecal glucocorticoid
  practice (human), and both agents' rates carried from systemic canine pricing into the compartment.
  **Two of the four compartment agents have no canine CNS lymphoma precedent at all** — the
  seven-dog series used cytarabine and methotrexate alone.
- The alkylator rate is this repository's **nitrosourea** price. Thiotepa and a nitrosourea are both
  alkylators but not the same molecule, and no canine thiotepa rate exists here. The transfer is
  class-level and declared as such in `transfer_direction`.
- Intrathecal access 1.0 is by construction of the route of administration and says nothing about
  **distribution**. PMID 15813508 notes intra-CSF therapy "requires normal CSF flow dynamics";
  obstructed flow is not modelled.
- The systemic-completion cap is stated, not derived. It is shown insensitive across a tenfold range,
  which is why it is reported as scoping and declared in `stipulated_inputs` rather than swept.
- The cell-loss factor still has no canine measurement and is scanned, never adopted.

## The experiment that settles it

**A CSF lymphoid-kill rate for an intrathecal alkylator or glucocorticoid in the dog** — serial CSF
cytology through a quadruple intrathecal schedule, inverted the way report 107 inverted the 25-day
relapse interval. Everything else in this cell is either measured in dogs (the S-phase ceiling,
PMID 10598945, n=42) or structural (the cancellation identity, the triangular system, the reservoir
window). One rate stands between the route and a closure, and **1.537× is the margin to beat**.

## Negative result recorded

Six reports (109–115) have failed to close L6. The reason has changed every time, and the gap has
narrowed monotonically: from three parameters needing favourable choices at once (report 111), to a
confounded clearance rate (112), to an unmeasured distribution tail (113), to a self-consistency
defect (114), to a single site transfer with a 1.54× margin. The mechanism is now complete and every
structural axis is robust. What is missing is one number, and it is nameable in one sentence.
