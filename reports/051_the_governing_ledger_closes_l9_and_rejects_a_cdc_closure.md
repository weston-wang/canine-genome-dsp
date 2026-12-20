# Report 051 — The governing ledger closes L9; the CDC closure of L4/L7 is tested and rejected

> **NARROWED by report 213.** This report stated the rule "An antigen-dependent arm cannot
> close a route whose escaping cell can simply drop the antigen", convicted L4 and L7 with it,
> and exempted L9 on the ground that its closure "does not depend on how the killing is
> apportioned between ADCC and CDC". That exemption answers a different objection than the
> rule raises -- apportionment is about HOW the antibody kills, the rule is about WHETHER the
> target is present -- and this same report states four paragraphs later that "a CD20-negative
> cell forfeits that arm's contribution". Report 213 names this an OBJECTION-CLASS transfer,
> performs the substitution the rule requires using the antigen-agnostic CD47/SIRPalpha arm
> (0.328941/day floor, +0.148941/day over the no-relief ceiling), and leaves L9's ledger status
> unchanged. The L4/L7 rejection in this report stands entirely.

**Status:** computationally_predicted (L9 closure); **negative result** (L4/L7 CDC closure)
**Modules:** `lymphoma_closure_program`, `antibody_pharmacodynamics`, `effector_transfer`
**Retracts:** part of report 050

---

## 1. What changed in the governing ledger

| | before | after |
|---|---|---|
| CLOSED | L1, L2 | **L1, L2, L9** |
| PARTIAL | L3, L5, L6, L8, L10 | L3, L5, L6, L8, L10 |
| OPEN | L4, L7, L9 | **L4, L7** |
| verdict | NOT DURABLE | NOT DURABLE |

`_decide_l9` carried `kmax = 0.099/day` sourced to PMID 38662527. Report 050 showed that is
the **response-rate** reading of a paper that also reports the **depletion curve**:
CD21+ at 0.04 of baseline by day 7 and 0.01 by day 21, inverting to **0.4598/day** and
**0.2193/day**. A response rate counts dogs that answered; a depletion curve measures how
fast cells die, and the latter is what this model's `kmax` *means*. Both exceed the
no-relief ceiling `g + bar = 0.180/day`, so required checkpoint relief falls from **0.818 to
zero** and the sweep over the measured envelope returns **ROBUSTLY_CLOSED**.

This is a **data-extraction correction**, not a new arm and not a lowered bar. The arm was
already in the program; the wrong number was read off the right paper.

## 2. The closure I tested and rejected

Report 050 also recorded L4 and L7 as moving OPEN → PARTIAL, on the ground that
complement-dependent cytotoxicity kills by membrane-attack-complex osmotic lysis and is
therefore MOMP-independent — exactly the mechanism report 047 showed those two routes need.
**That was wrong, and I am retracting it.** It fails twice over.

**First, it would have been report 032's error.** The CDC share of total killing is unmeasured
in dogs. A sweep whose parameter is unmeasured across its *entire* range is a magnitude sweep,
not a closure test. Grading PARTIAL on it is PARTIAL on evidence that meets the bar nowhere —
precisely the defect report 032 corrected in twelve cells.

**Second — and this one is decidable now — CDC is antigen-dependent.** The cell that escapes
L4 is TP53-null; the cell that escapes L7 is in the drug-cross-resistant tail. Either escapes
CDC as well *by also losing CD20*, and CD20 loss is measured in dogs (CD20-negative outgrowth
under antigen-directed pressure, PMID 41376156; exon 4-5 loss, PMID 32002286).
`antigen_loss_defeats_cdc_closure()` counts that coupled state with the repository's
Lea–Coulson machinery:

| N | μ(CD20 loss) | L4 coupled founders | L7 coupled founders |
|---|---|---|---|
| 1e10 | 1e-9 | 5.90 | 0.69 |
| 1e10 | 1e-6 | 2.36e4 | 2.76e3 |
| 1e12 | 1e-9 | 1.77e3 | 207 |
| 1e12 | 1e-6 | 3.54e6 | 4.15e5 |

**The escape compartment is populated at every corner.** This is not a sensitive-parameter
result — there is no corner of the swept space where the double-escape state is empty. An
antigen-dependent arm cannot close a route whose escaping cell can simply drop the antigen.

The CDC mechanism is **kept on the record** as `candidate_mechanism` on L4 and as a
`REJECTED closure` note on both routes. The arm is real and the mechanism is right; it still
does not close the route. Per AGENTS.md, that negative result is a first-class output.

**L9's closure is unaffected.** It rests on the measured *total* depletion rate, which is a
total: it does not depend on how the killing is apportioned between ADCC and CDC.

## 3. Two couplings the change exposed

**L2's wording was falsified by L9's closure.** The cell said a CD20-negative cell is killed
"at exactly the same rate" as a CD20-positive one. That stopped being true the moment the
program leaned on the anti-CD20 arm: a CD20-negative cell forfeits that arm's contribution.
The *irrelevance* claim was always about the **antigen-independent backbone**, which antigen
loss does not touch — so the closure stands — but the total-rate phrasing overstated it. It is
now corrected, with the overstatement recorded in the cell's own notes. Same coupling, same
root cause as §2.

**`effector_transfer` was silently downgrading L9.** It assigned `revised["L9"] = led["l9"].status`
— PARTIAL, capped by a ceiling transfer — over a base status that is now CLOSED. Before this
report the two happened to agree, so the overwrite was invisible. Adding an arm can improve a
route or leave it alone; it can never make one worse. `_not_a_downgrade` now enforces that, so
the augmented program can no longer report a weaker conjunction than the program it augments as
an artifact of assignment order.

## 4. Where lymphoma now stands

- **Governing (obtainable) ledger:** 3 CLOSED / 5 PARTIAL / **2 OPEN** → NOT DURABLE.
- **With the tandem-effector arm:** 3 CLOSED / 7 PARTIAL / 0 OPEN → NOT DURABLE.
- **Designed trivalent program** (reports 046–048): 10/10 CLOSED — on a construct that does
  not exist, and on modelled independence assumptions.

**What L4 and L7 still need, unchanged by report 050:** MOMP-independent,
drug-resistance-independent kill at ≥ 0.090/day from an **antigen-independent** arm. The
antibody raised the effector *ceiling*, which closed L9. It did not supply the *mechanism*
these two routes require. Those are different quantities, and conflating them is what the
retracted claim did.
