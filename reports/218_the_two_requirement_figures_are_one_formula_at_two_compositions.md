# 218 — The conjunct's two requirement figures are one formula at two compositions, and under a disjunction the minimum governs

> **CONTRADICTION DISSOLVED by report 219.** This report's fourth finding — `cns_access = 1.0`
> against `reached_systemically = False`, called the route's largest contradiction — is resolved
> by `l6_access_is_mode_resolved`: the 1.0 is true of the CSF-facing cells and the `False` of the
> nerve/from-blood/**solute** cell. Two true statements about different cells of one table. The
> contradiction was an artefact of collapsing sixteen cells to a scalar. **Neither number was
> ever about the cell that decides**, so nothing in this report's arithmetic changes and the
> governing figure (0.008315266882387626) stands as the requirement on that one cell.

**Status:** computationally_predicted (CP-192). **Verdict effect: none.**
`binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the lymphoma programme stays
**NOT DURABLE**. Read `program_closure_summary()`; do not assert it.

**Module:** `canine_onc.escape.l6_requirement_reconciliation` (21 exports, 11 limits).
**Grade: DERIVED.** Every input is read from an owner inside this package. No measurement, no
transfer, no new biology.

---

## The debt this pays

Report 216 recorded as limit 9 that `binding_stratum_served` carries **two requirement figures in
different units**. Report 217 made the consequence executable: the same sweep is ROBUSTLY_OPEN
against report 210's figure and PARAMETER_SENSITIVE against report 203's, so *the conjunct's
robustness depends on which of its own figures is used.* Neither report chose. Both said the
reconciliation was owed.

## They are not competing estimates

- **Report 210.** `REQUIRED_NERVE_ENGAGEMENT` is documented in its own comment as "endoneurial
  engagement the trafficking arm needs to clear the guarded bar **on its own**,
  `guarded_bar / kill_per_day`". Recomputed from its inputs here: **0.7021276595744682** — a
  continuous rate-scaling fraction, no cycle conversion, no cytotoxicity divisor.
- **Report 203.** `reach_required` is the **per-cycle** fraction a *second* effector must engage so
  that, composed with report 197's recruitment-competent phagocytic arm, the **residual** is
  covered: `(1 − exp(−q·Δt)) / cytotoxicity`.

Three differences, named and sized:

| | report 210 | report 203 |
|---|---|---|
| composition | the whole guarded bar | the residual after report 197's arm |
| currency | per-day rate × φ | per-cycle fraction ÷ in vitro cytotoxicity |
| arm | tandem CD19/CD20 effector (per-day rate) | NK / CIK (in vitro kill fraction) |

## The result that settles it

Report 203's **36 composition corners** give required reaches from **0.008315266882387626** (NK
40:1, daily, recruitment-competent) to **0.5438826274373161** (CIK 10:1, fortnightly, Ccr2-null).

**The whole composed bracket lies below report 210's figure.** 0.5439 < 0.7021. The two figures do
not overlap and are not in tension — they are **ordered**, exactly as composition predicts.

Decomposition of the 84.44× gap: a composition factor of **12.0992** on the rate, and a currency
factor — report 210's figure on report 203's basis (daily, CIK 10:1) is **0.15326388939260407**,
leaving a residual factor of **18.43**. The two do not multiply to the full ratio because
`1 − exp(−q·Δt)` is nonlinear; **the residual is reported rather than absorbed.**

## Which figure governs, and why

`binding_stratum_served`'s own statement says the stratum "must be served by SOME arm… which is why
it is a conjunct while the chemotherapeutic and cellular-effector requirements are two arms of a
**DISJUNCTION** that ClosureConjunct cannot express."

**A disjunction is satisfied by its easiest disjunct.** So the governing requirement is the
**minimum over arms and compositions — 0.8315% per cycle** — and deciding the conjunct against
report 210's figure prices the hardest available arm acting *alone* while an easier composed one is
on the table.

**Report 120's rule does not say otherwise, and conflating the two is its own defect.** Report 120
established that eradication is a conjunction over *sub-populations*, so the least accessible
sub-population sets the requirement. That is a rule about the **target**. Applying it across *arms*
would make every route's requirement the worst arm's — the opposite of what a therapeutic
disjunction means. *You may choose your arm; you may not choose your tumour.* Report 120's rule
still governs the choice of **stratum**: the sealed distal endoneurium still sets the requirement
and the CSF-facing proximal root is still not credited (report 216).

**Neither of the other two figures is withdrawn.** Report 210's is right for "what does a
trafficking arm need to clear the bar unaided". Report 203's pessimistic corner is right for "does
*this* composition close". Three figures, three questions, no contradiction once the questions are
separated.

## The declared cost of taking the minimum

The governing figure exists only because report 197's recruitment-competent phagocytic arm supplies
most of the rate — and report 202 recorded that arm at **0.9002× of the guarded requirement at its
worst measured E:T**. So **the smallest requirement in the package rests on an arm the package
refuses at that corner.**

That is not circular: the composition does not use the phagocytic arm to meet its own requirement,
it uses it to lower the residual. A composition of two sub-bar arms can clear a bar — that is what
composition is for. It is declared anyway, because a reader taking 0.83% without the contingency
would be reading a number out of its basis, which is the defect class this whole sequence is about.

## A fourth finding — the largest contradiction in the route

`program_simulation.ARM_TABLE` gives the tandem CD19/CD20 effector a `cns_access` of **1.0**, while
`l6_site_resolution.binding_subcompartment()` records the binding stratum as
`reached_systemically=False`. **One says all of it, the other says none of it, about the same arm
and the same compartment.** Report 208 found the predicate-versus-field contradiction in general;
this is its *maximum instance*, for the exact arm whose reach report 210 called inexpressible.

Which half is load-bearing: the site record. `binding_stratum_served.met` is computed from it, while
`cns_access` feeds `state_kill_per_day`, which no route decision reads for this conjunct. So the
contradiction changes no verdict today — it means the two halves of the package disagree about one
fact and only one is consulted. **Not repaired here:** repairing it is report 210's named-not-built
per-stratum `cns_access`, which report 216 showed needs a *direction* and report 217 a *transport
mode*. Setting the number by hand would invent the quantity this sequence refuses to invent.

## What it buys, and what it does not

The deciding sweep's closed fraction rises from **0.0534 to 0.7073** — a 13.2× improvement — and
**both remain PARAMETER_SENSITIVE**, on a quantity nobody has measured.

**It does not meet the conjunct.** `binding_stratum_served.met` is computed from
`l6_site_resolution`'s structured booleans — `reached_intraventricularly or reached_systemically`,
both `False` — and not from any requirement comparison. **Reconciling the requirement changes what
would meet the conjunct, never whether it is met.** Invariant 7 unchanged.

## What this does not establish (eleven limits)

In `what_the_requirement_reconciliation_does_not_establish()`. Besides the above: no engagement
fraction is supplied (reports 203, 207, 210, 215, 216 and 217 each left it unowned and so does
this); report 210's figure was not wrong, nor was report 203's pessimistic corner; the decomposition
is not exact; the conjunct still has **no native unit** — converting report 210's figure needs an
interval and a cytotoxicity it does not carry, both passed as arguments here; and an `arm` field on
`ClosureConjunct` remains named and not built, which is why this reconciliation lives in a module
rather than in the conjunct.

## Next

The debt report 216 named is paid. What remains for this conjunct is now exactly two things:

1. **A baseline per-cycle endoneurial engagement rate** for a circulating mononuclear effector
   (report 217's residue). At the governing figure, **0.83%** would do.
2. **Per-stratum, per-direction, per-transport-mode `cns_access`** — report 210's repair, which
   would also dissolve the 1.0-versus-`False` contradiction above, and which is what actually gates
   `binding_stratum_served.met`.
