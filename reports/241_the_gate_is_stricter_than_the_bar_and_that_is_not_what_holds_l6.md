# Report 241 — The deciding gate is stricter than the bar, and that is not what holds L6

**Claim level:** completed *(platform work: an audit of this repository's own rules)*
**Route:** none moved. **L6: PARTIAL. Programme: NOT DURABLE.** Closed 9, partial `('L6',)`, open 0.
**Nothing was rewired.**

## Why this report exists

Forty-odd reports have attacked L6's last conjunct and none has closed it. Report 231 asked the
adjacent question — whether L6's requirements are the ones its siblings were held to — and found that
eight lymphoma routes rest on a magnitude argument while exactly one is additionally passed through
the conjunct gate. That was gate **parity**. Report 225 named a second audit, gate **semantics**, and
did not build it: whether the gate, as wired, asks for the same *kind* of thing invariant 7 asks for.

This builds it. The answer has two halves that point in opposite directions, and the second is the one
that matters.

## Half one — the gate is stricter than the bar

Invariant 7's bar is *real data OR a rigorous model*. It is implemented in `evidence.meets_bar`, and
`Grade.closes` is true for **MEASURED, TRANSFERRED and DERIVED**. Every closure decision in this
package runs a `Claim` through that bar — except one.

`binding_stratum_served` reads `SubCompartment.is_served`, which is
`bool(cleared_intraventricularly) or bool(cleared_systemically)`. Those two fields are bare
`bool | None`. **`SubCompartment` has eleven fields and not one of them can hold a grade.** The only
justification it carries is `clearance_evidence`, a prose string that nothing types and nothing
grades.

| | what it admits |
|---|---|
| invariant 7's bar | MEASURED, TRANSFERRED, DERIVED |
| the deciding gate | *(nothing — there is no field)* |

So the predicate that decides the entire programme verdict is the **one closure decision in the
package that is ungraded**. A DERIVED claim — a rigorous model, which invariant 7 says in terms is
sufficient to close a route — cannot reach this gate at any quality, because there is nowhere to put
it. In practice only a completed clearance observation sets the boolean True, and **a completed
clearance observation is an outcome, not a mechanism.**

That is a stricter demand than invariant 7 makes, and it is the structural reason a computational
programme has not moved this conjunct: **the conjunct does not accept computation as a kind of
evidence.** It is also report 235's "ungraded refutation" defect class, now found on the decisive gate
rather than a peripheral one.

## Half two — and loosening it would close nothing

The obvious next thought is that the gate is therefore what holds L6, and that a bar-conformant gate
would let a rigorous model close it. **It would not.**

Under the bar-conformant reading the conjunct is met by a named mechanism with bar-meeting evidence
for what its own `what_would_meet_it` asks — a demonstrated reach into the endoneurium. That reduces
to two quantities, and the package owns **neither**:

| quantity | value | left unowned by |
|---|---|---|
| endoneurial engagement fraction per cycle | 1.33%–17.60% | report 203 |
| sustained expansion of that effector | 3–109 days | report 207 |

And the routes to owning them have each been closed off by this programme's own later work:

- **Report 237** — the one canine blood-nerve-barrier flow assay that would own the first saturates
  its field at an extraction of 3.26% (activated) or 1.09% (basal) against an 11.34% requirement:
  short by **3.48×–10.43×**.
- **Report 238** — the deciding quantity moved to an endoneurial fibre areal fraction with a 28.76%
  threshold, which is measurable on archival tissue and **has not been measured**.
- **Report 240** — the systemic refusal got *stronger*, with a within-animal 38.0-fold CSF clearance
  beside a nerve compartment that progressed to euthanasia.

So there is no claim at any grade that meets the bar for the engagement fraction.

| reading | why unmet | L6 |
|---|---|---|
| strict (as wired, report 225) | the clearance booleans are False | **PARTIAL** |
| bar-conformant (invariant 7's own standard) | no bar-meeting claim exists for the endoneurium | **PARTIAL** |

**L6 is PARTIAL under either reading. The gate is not what holds it; the mechanism is.**

## What this retires, and what it leaves

It **retires** a reasonable suspicion — raised by report 231's parity finding and natural after forty
reports — that L6's PARTIAL is an artefact of how its gate is wired. It is not. Loosening the gate to
exactly what invariant 7 permits leaves the conjunct unmet.

It **leaves a field, not a flip.** `SubCompartment` and `ClosureConjunct` both need somewhere to put a
grade before any gate here can tell a rigorous model from an assertion. That is report 235's
named-and-unbuilt provenance field, and it is a *precondition* for a bar-conformant gate rather than a
route to one.

## Why this report rewires nothing

Three reasons, in order of force:

1. **It would change nothing.** The conjunct is unmet under both readings, so rewiring the gate is
   churn with no verdict consequence.
2. **The hazard is one edit away.** Report 225 verified that correcting the delivery boolean *alone*
   flipped this conjunct to met, L6 to CLOSED and the whole programme to DURABLE. Any loosening sits
   one edit from that, and the edit would be made by the same author who wants the route closed.
3. **The bar needs a field first.** A gate that accepts a DERIVED claim must be able to distinguish a
   rigorous model from an assertion, which requires a graded field — not something to improvise inside
   an audit.

What would make rewiring legitimate: the provenance field existing, a bar-meeting claim for the
engagement fraction existing, and the rewiring being done in a report that is **not also the one
claiming the closure** — the same separation report 239 observed for its own detector.

## What this does not establish

`what_the_semantics_audit_does_not_establish()` returns six limits. The governing ones: it **does not
show the gate is wrong** — stricter-than-necessary is conservative, and report 225 made it so
deliberately after watching the looser wiring manufacture a DURABLE verdict, so this audit describes
that choice rather than condemning it. The bar-conformant column is this report's **construction**, an
argument and not a running alternative. "Admits no grade" is read off the *absence* of a grade-typed
field, so a grade asserted inside the prose string would be invisible here — and would still not be
typed, which is the point. And it says nothing about the other twenty-one diseases or about report
231's seven ungated lymphoma routes, whose closures might **not** survive a gate — the direction that
would cost the programme rather than help it.

## Provenance

`gate_semantics_claim()`: `Grade.DERIVED`, scope `population` (every closure decision in
`canine_onc.escape`), `load_bearing=False`. Three stipulated inputs, including the declaration that
the loose reading is this report's own construction.

## Detector state

Every pin at baseline, none repinned: `duplicate_ownership` 15, `prose_only_values` 11,
`unowned_rate_literals` 1, `no_drift_detected` True, `numeric_bounds_declared` 24 / `unenforced` 0,
`kind_agreement_scan` 6, `constants_with_an_inferable_kind` 301, `the_converse_propagated` 16,
report 239's shape census 318 definitions / 301 names / 124 non-scalar / **0 defects**.
`escape.__all__` 3669, 0 duplicates, 0 unresolved.

## Credit

The gate and its deliberate rewiring are report 225's. The parity half of the question is report
231's. The unowned quantities are reports 203 and 207. The saturation, the fibre threshold and the
within-animal separation are reports 237, 238 and 240. The provenance field this report asks for is
report 235's.
