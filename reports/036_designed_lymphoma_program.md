# 036 — A designed canine B-cell lymphoma program, decided route by route

**Claim level:** computationally_predicted. **Program verdict: NOT DURABLE (2 CLOSED / 4 PARTIAL / 4 OPEN).**
Every one of the eight non-closed routes now carries the number that would close it.

## Why a new program

The three ledgers in `lymphoma_escapes` price what is *given to dogs today* — CHOP, a
smallest-anchored candidate set, licensed rabacfosadine monotherapy. Between them, 10 of 10
routes are OPEN somewhere. None was **designed** against the escape universe; they are what
clinical practice happens to offer. This report designs one and decides each route with the
higher-fidelity model already in the package, inverting every model to state the closing
parameter it requires, and sweeping that parameter where no dog has been measured.

**The rule adopted:** a route may be reported open, but never without a figure.
`RouteDecision.__post_init__` refuses an OPEN route with an empty `requirement` — *"an open
route without a number is a shrug, not a result."*

## The program

| Arm | Mechanism | Routes | Anchor |
|---|---|---|---|
| rabacfosadine | PMEG-DP trapped as a charged, membrane-impermeant moiety; not antigen-directed | L1, L2 | PMID 19417014 |
| verdinexor (XPO1) | nuclear retention of IκB and p53 | L3, L4 | PMID 40872651 × 30143046 |
| nitrosourea + prednisolone | lipophilic BBB-penetrant alkylator with a glucocorticoid (φ≈0.40) | L6 | PMID 37756055 |
| caninized anti-CD20 mAb | Fc-mediated ADCC/CDC | L9 | PMID 38662527 |
| L-asparaginase + CB-839 | two amino-acid dependencies, not one | L10 | PMID 40988645 |

## Result

| Route | Status | Model | The number |
|---|---|---|---|
| L1 efflux | **CLOSED** | irrelevance | no substrate in the program, at any magnitude |
| L2 CD20 loss | **CLOSED** | irrelevance | antigen loss confers no advantage, at any magnitude |
| L3 NF-κB | PARTIAL | bypass kinetics | suppression ≥ **0.50** at unit gain, **0.92** at 10× gain |
| L4 TP53-null | OPEN | apoptotic priming | MOMP neutralisation ≥ the buffer itself, up to **0.95** |
| L5 persister | OPEN | two-state | persister kill **≥ 0.0284/day** (3 logs / 180 d) |
| L6 CNS | PARTIAL | sanctuary reach | backbone **≥ 0.225/day** at φ = 0.40 |
| L7 subclone | OPEN | clonal coverage | subclone must retain **≥ 0.33** of backbone sensitivity |
| L8 niche | PARTIAL | CAM-DR | holds to an adherent fraction **≈ 0.63** at 0.27/day; fails at the bar |
| L9 immune | OPEN | saturating ceiling | relief ≥ **0.818** at the measured ceiling — or raise the ceiling to 0.30/day and need none |
| L10 metabolic | PARTIAL | plasticity floor | floor must fall below **0.0818/day**; it sits at **0.0895** |

Against CHOP (1 closed, 7 open) the designed program closes two routes outright and converts
four more from open to conditional. It is still **not durable**, and says so.

## The finding that outranks any single route

Running ten routes was supposed to give ten independent requirements. It did not.
**L6, L7 and L8 all resolve to a condition on the same quantity** — the systemic kill the
antigen-independent backbone delivers:

| Route | Threshold on backbone kill |
|---|---|
| L8 (any margin to shield) | 0.099/day |
| L6 (CNS at φ = 0.40) | 0.225/day |
| **L7 (subclone retaining 30%)** | **0.300/day — binding** |

The one published figure is verdinexor's derived **0.27/day**, which its own phase-II
durability (ORR 37%) contradicts, and which lands **just below** the binding threshold. So the
sweep spans 0.090–0.270/day and no point in it closes all three.

This changes what to measure first. A defensible canine backbone kill at or above 0.300/day
**settles three routes at once**; the three cheapest-looking single experiments (L4's EC₅₀
distribution, L5's persister kill, L8's adherent fraction) each settle one. The threshold is
set by the growth bar and the routes' own structure — penetration, retained sensitivity,
shielded fraction — and **never by any agent's potency**, so it is a floor to beat rather than
a target fitted to a candidate.

## What the literature moved: L6

According to PubMed, two dogs with CSF-confirmed CNS lymphoma treated with **nimustine
25–30 mg/m² IV q3–4wk × 4 plus prednisolone** reached complete or near-complete neurological
remission with survival of **>2583 d and 1218 d** ([DOI](https://doi.org/10.3390/vetsci10090533),
PMID 37756055); nimustine is a nitrosourea used in human intracranial neoplasia for its high
blood–brain-barrier permeability, so the reach mechanism is **named, not assumed**. Both
figures are **censored long-tail** outcomes — by report 034's result 3, the only survival shape
compatible with closure, since a finite median would have refuted it.

The ledgers had recorded CNS as closable only by "trial-stage CD20 CAR-T + craniospinal RT on
assumed potencies". A BBB-penetrant nitrosourea with a canine censored outcome is strictly
better evidence than that.

**It is PARTIAL, not CLOSED**, and the countervailing canine data travels with it in the same
claim: lomustine added *at* CNS progression did not rescue
([DOI](https://doi.org/10.1002/vms3.70783), PMID 41495378, n=1), and systemic lomustine in
resistant lymphoma gave durable responses in only 11/43 dogs at a median of 86 d
([DOI](https://doi.org/10.1892/0891-6640(1999)013%3C0395:lfttor%3E2.3.co;2), PMID 10499719).
The closure is specific to a nitrosourea given **with** a glucocorticoid **before** CNS
progression — not to nitrosoureas in general.

## Two methodological guards this build added

**1. `MARGIN_GUARD = 0.10`.** The first run closed L10 on a plasticity floor of 0.0895/day
against a 0.090/day bar — a **0.6% margin on a dependency fraction nobody has measured in a
dog**. A closure inside the noise of its own assumptions is not a closure. Routes closing on a
measured *mechanism* rather than an assumed fraction (L1, L2) are exempt: there is no quantity
for them to be inside the noise of.

**2. Closure sweeps may not contradict their status.** The first run also graded L10 PARTIAL on
a `ROBUSTLY_OPEN` sweep — exactly the error report 032 corrected across twelve cells. Status is
now derived from the sweep verdict by function, and a `RouteDecision` whose closure sweep
disagrees with its status raises. Where the program carries **no arm at all** for a route
(L4, L5, L9), the sweep is flagged `sweep_is_closure_test=False`: it measures how large the
unmet requirement is, and is never read as a closure decision.

## Honest limits

- Two closures (L1, L2) are **by irrelevance**. They say those escapes are unavailable against
  this program; they say nothing about whether the program works.
- L8's standing rests entirely on two **unmeasured structural fractions**, and the program
  contains no niche-disrupting arm — a gap in the design, not only in the evidence.
- L10's model closure and the clinical record point **opposite ways** on the one pairing the
  program would actually give: adding L-asparaginase to rabacfosadine measurably worsened
  outcome (MPFS 63 d vs 108 d, PMID 32064697). That conflict is the result.
- L7 is the only `ROBUSTLY_OPEN` closure sweep, and it has measured canine corroboration:
  across 187 dogs, short PFI on first-line CHOP predicted worse rescue across CCNU,
  L-asparaginase/prednisone and rabacfosadine (PMID 38961691) — the tail is **cross-resistant**,
  so the program's mechanistic diversity is not sufficient.
- The nitrosourea CNS anchor is **n = 2 case reports**, the weakest-powered input in the
  program and the one most likely to be overturned.
- This program has never been given to a dog. Nothing here is a clinical recommendation.

## Artifacts

`src/canine_onc/escape/lymphoma_closure_program.py` (new), 7 tests
(277 passed / 2 skipped), exports wired.
