# Report 208 — The deciding sweep prices a transport route the binding stratum refuses

**Claim level:** computationally_predicted. **Route verdict unchanged: L6 PARTIAL; program NOT
DURABLE** (`program_closure_summary()` read live: 9 closed, `partial = ('L6',)`, `open = ()`).
This report closes nothing. It performs an act that five reports named and none performed, and it
establishes that the other half of that act cannot be performed at all.

## The act that kept being deferred

Reports 120, 126, 133, 180 and 205 each found the same thing: `_decide_l6` decides L6 on a
**systemic-to-CNS penetration** sweep while the route's binding sub-compartment is **peripheral
nerve**. Report 205 named fixing it the next deliberate action. Reports 206 and 207 deferred it
again. This is the sixth report to reach it and the first to act.

## Finding 1 — the contradiction is between a structured field and a predicate

`l6_site_resolution.L6_SUBCOMPARTMENTS` carries two booleans per stratum. Read as a table:

| stratum | reached intraventricularly | reached systemically |
|---|---|---|
| CSF-suspended | True | False |
| leptomeningeal adherent | True | False |
| intravascular / intraparenchymal | False | **True** |
| **peripheral nerve (neurolymphomatosis)** | **False** | **False** |

The binding stratum is reached by **neither** transport route the platform models, and it is the
only one of the four of which that is true. `_decide_l6`'s deciding sweep prices the **systemic**
route — which serves the single stratum whose systemic flag is True, and report 126 showed the
intravascular part of *that* stratum is not a sanctuary at all, since a cell in a vessel lumen
sees plasma-level drug at φ = 1 by location (PMID 30286705).

**Why it survived five reports that each named it.** The contradiction does not live between two
docstrings. It lives between a structured boolean field and a deciding predicate, and no detector
in the package compared those two objects. Prose naming a defect does not fail a test.
`the_deciding_sweep_prices_a_route_the_binding_stratum_refuses()` now reads the comparison off the
dataclass, so it fails if either side moves.

## Finding 2 — report 180's prescription cannot be executed as stated

"Decide L6 on endoneurial reach rather than CNS penetration" presupposes a stratum-resolved
nitrosourea penetration for the endoneurium, expressed as a fraction of plasma concentration.
**No such figure exists** — not in this repository and not in its cited literature.

Worse for the prescription, the direction would not help either. The one same-experiment
cross-barrier comparison the repository owns is PMID 8627316 (report 159): polyamine-SOD raised
the blood-**nerve** barrier's permeability–surface area product **21.1-fold** against the
blood-**brain** barrier's **17.6-fold (thalamus) to 23.6-fold (caudate-putamen)**. The nerve
figure sits *strictly inside* the brain's regional range. So the nerve barrier is **not**
categorically tighter than the brain's, and substituting one penetration for the other licenses
neither a harder nor an easier requirement.

Transferring that figure to the nitrosourea anyway would be a **molecule-class transfer** — a
32 kDa polyamine-conjugated protein crossing by a modulated paracellular route, applied to a small
lipophilic molecule crossing transcellularly. **Fifth in this programme's transfer family**, after
endpoint-class (193), arm-class (197), regimen-class (205) and quantity-class (207). Report 208
names it and declines to make it.

So half of report 180's prescription is unexecutable, and saying so after five deferrals is
better than deferring it a sixth time.

## Finding 3 — L6's requirement is a disjunction over arms, which the ledger cannot express

L6's four live requirements are not one conjunction. They are two conjunctions, one per arm, and
the route closes if **either** arm closes:

| arm | requirements | owned |
|---|---|---|
| chemotherapeutic (nitrosourea + prednisolone) | barrier (penetration); magnitude (additional compartment kill) | neither |
| cellular effector (marking + MOMP-independent effector) | endoneurial engagement fraction 1.33%–17.60% per cycle (report 203); 3–109 days of sustained expansion (report 207) | neither |

`ClosureConjunct` has no arm field, so a route's conjunct set is read as a flat conjunction.
Declaring all four would demand that **both** arms work — which overstates the requirement and is
the mirror image of report 199's defect (a conjunction nothing enforced) rather than a fix for it.

**The vocabulary defect does not change the verdict, because every disjunct fails**: all four
requirements are unowned, so both arms fail and the disjunction fails. It would become live the
first time one arm's requirements were all owned, at which point a flat conjunction would hold the
route open on the *other* arm's unmet requirements. It is recorded now rather than then.

## What changed in the deciding predicate

One conjunct was **added** — the only one of the four that is arm-agnostic, and therefore the only
one that is genuinely conjunctive:

> **`binding_stratum_served`** — the route's binding sub-compartment must be served by *some* arm.

Its `met` is **computed from `l6_site_resolution`'s own booleans**, not asserted, so supplying an
arm that reaches the endoneurium is what meets it and nothing else is. It reads `False`.

The two existing conjuncts were **restated, not merged**:

- `barrier` now records that the penetration it names is systemic-to-CNS and serves the
  intravascular/intraparenchymal stratum, **not** the binding one — so meeting it would close this
  arm's barrier requirement for a stratum that is not the one that governs. The figure is
  unchanged and still correct for what it measures.
- `magnitude` now carries report 205's **regimen-class baseline defect**: its deficit is measured
  against PMID 30022475's 18-dog mixed-modality cohort, a baseline the barrier conjunct does not
  describe, making the two conjuncts two estimators of one quantity 31.9% apart. They are **not**
  merged, because report 205's finding is that their *pairing* is wrong, not that either is wrong
  for its own question.

**Status is unchanged at PARTIAL.** `_status_from_conjunction` is monotone downward, the deciding
sweep is PARAMETER_SENSITIVE, and a third unmet conjunct cannot move a route that two unmet
conjuncts already held. The change makes the route's requirement harder to misread; it is the
opposite of progress toward closure.

## The detector, and what it found about the other nine routes

`conjunct_staleness_scan()` extends `stale_claim_audit`'s idea from negative-existence *strings*
to the *conjuncts* themselves: a predicate citing a report older than the newest report naming its
route is stating a requirement later work may have relocated.

| route | newest report cited in the predicate | newest naming the route | behind |
|---|---|---|---|
| L2 | 050 | 202 | 152 |
| L3 | 091 | 202 | 111 |
| L4 | 102 | 203 | 101 |
| L5 | 104 | 202 | 98 |
| **L6** | **208** | **208** | **0** |
| L7 | 104 | 202 | 98 |
| L8 | 103 | 202 | 99 |
| L9 | 050 | 202 | 152 |
| L10 | 104 | 202 | 98 |

Before this report L6 read 202 and was 6 behind. Writing the correction into the predicate is what
cleared it. **L6 is now the only route whose deciding predicate is current.** The other nine each
cite a report between 98 and 152 behind — which turns report 199's per-route conjunct
adjudication from a standing recommendation into a measurement.

The scan **reports and does not decide**: citing an older report is not itself an error, its recall
is bounded by the report-number regex, and the "newest report naming the route" signal matches any
module docstring mentioning the route label, so the eight large figures are candidates for review
rather than confirmed defects. L6 is the one case verified by hand.

## The sweep

`sweep_the_binding_stratum_share()` sweeps the unserved stratum's burden share across four decades
(10⁻⁴ to 10⁻¹) and returns **ROBUSTLY_OPEN at 0.0000**. That is the intended outcome, and it is
honest about being constructed: the predicate ignores its own argument, deliberately, to make
report 120's rule machine-checked. **No burden share closes an unserved stratum** — the share
scales the residual `N_i·exp(-(φ_i·k − g)·t)`, it does not change its sign. L6's openness therefore
cannot be dismissed as an artefact of a small sub-population. It is evidence about the platform's
logic, not about a dog.

## What this does not establish

Eight limits in `what_the_predicate_audit_does_not_establish()`. The load-bearing ones: it does not
close L6 and does not move the route; the `reached_*` fields it reads are assertions about arm
classes rather than measured transport coefficients, and a measured endoneurial penetration would
override them; it does not repair the arm-disjunction defect in `ClosureConjunct`, which would
touch every route in every disease; the share sweep is open by construction, not by measurement;
and the molecule-class transfer is named with no detector built, as with the four before it.

**Nothing numeric here is new.** Every figure is imported from reports 159, 203, 205 and 207. The
contribution is structural: *which quantity the route is decided on.*

## Status

L6 remains PARTIAL on three unmet conjuncts (`barrier`, `magnitude`, `binding_stratum_served`).
Nine routes closed, none open. Program verdict **NOT DURABLE**.

## Next

Two acts, now both measured rather than merely named:

1. **The per-route conjunct adjudication for L2, L3, L4, L5, L7, L8, L9 and L10.** Report 199
   found seven closed routes declaring no conjunction; the staleness table above puts numbers on
   it — eight predicates between 98 and 152 reports behind. That is the largest outstanding act in
   the programme and it is no longer a matter of opinion.
2. **An arm field on `ClosureConjunct`**, so a route whose closure can be reached by either of two
   arms is not read as requiring both. L6 is the only route where this is currently known to
   matter, and only because every disjunct fails.
