# Report 246 — The molecule-class detector, built, settles report 245

**Status:** computationally_predicted. **Route moved:** none. **Clearance value set:** none.
**Closure:** refused. **Programme verdict:** unchanged — NOT DURABLE, L6 PARTIAL, nine closed, none
open.

## What this built

Report 208 named **molecule-class transfer** — applying a quantity measured on one kind of molecule
to a different kind — and the package never built its detector. Three modules say so in their own
words, report 245's included. This builds it. The first thing it does is correct the report that
motivated it.

## The correction to report 245

Report 245 named the chain's weakest link a transfer "across species **and** across barrier type,
from a blood-brain-barrier model to the blood-nerve barrier." **That was wrong**, and
`l6_molecular_penetration` already held the refutation:

| Quantity | Value | Source |
|---|---|---|
| Blood-nerve PS, IgG, normal adult rat | 0.079e-6 ml·g⁻¹·s⁻¹ | PMID 8202551 |
| Blood-nerve PS, albumin, same animals | 0.101e-6 | PMID 8202551 |
| Blood-brain PS, IgG and albumin, across regions | 0.028e-6 – 0.151e-6 | **same PMID 8202551** |
| Polyamine enhancement over native IgG | 111–349× | PMID 8627316, **nerve and brain** |

Both nerve figures sit **inside** the brain range, measured *in the same animals by the same
method*. The enhancement is measured at nerve, not transferred to it. So no barrier-class
extrapolation is required at all. That module's own docstring already said the tighter-barrier
assumption was "refuted, by a measurement of both barriers in the same animals by the same method" —
report 245 flagged a transfer the package had already retired.

The correction is attached to report 245's module and report rather than overwriting them, so the
history stays legible. Report 245's arithmetic is unaffected.

## And the sub-site question does not arise

Report 245's second deferred question was whether report 120's sub-site minimum permits treating the
sealed nerve trunk and the fenestrated ganglion as one compartment — the averaging report 129 was
retracted for. It needs no answer: PMID 8202551's PS is measured on **normal adult rat nerve**, which
*is* the sealed trunk. The delivery figure is already a sealed-site figure, no averaging is
performed, and report 120's minimum is satisfied rather than argued around.

## What the detector actually finds

Both of report 245's deferred questions come back **admissible**. The closure is still refused, on a
third thing the detector found:

| Transfer | measured on → applied to | barrier | verdict |
|---|---|---|---|
| Protein PS | whole immunoglobulin → whole immunoglobulin | nerve → nerve | **CLEAN** |
| Polyamine enhancement 111–349× | **whole immunoglobulin → functional blocking antibody** | nerve → nerve | **CLASS_CHANGED** |

`l6_molecular_penetration`'s own limits list — read, not restated — states the problem in five
parts. The load-bearing two:

> *"PMID 8627316 modified generic human IgG, not a blocking antibody."*
> *"Covalent amine modification can destroy what the molecule is for. Antigen binding was not
> assayed, and this route's whole value is a blockade."*

And report 211's evidence is explicitly two-sided: PMID 10537059 reports cationized Fab'2 retaining
affinity, PMID 11833458 that cationization *can* compromise it — "demonstrated and achievable, not
guaranteed."

So the 111× delivery the pessimistic corner spends was measured on a molecule whose **function was
never checked after the modification that produces the delivery**. That is report 208's class
exactly, and it is load-bearing.

## The pivot

The phagocytic term is linear in the permeability enhancement below the cap, so the requirement
converts into one measurable property of one molecule:

```
primed chain clears the guarded bar down to   103.7564×
measured floor                                111×
required retained blocking activity           ≥ 93.47 %
tolerable loss from modification                6.53 %
```

One binding or blockade assay on polyamine-modified CV1-hIgG4 settles it. This is a threshold
derived from a conjunction of measured quantities, not a sweep between invented bounds — report
197's named defect.

## The verdict

**Closure refused**, and refused on the molecule-class transfer rather than on the barrier or the
sub-site. A 6.53 % tolerance on a functional property that was never assayed is not evidence meeting
invariant 7's bar for the one decision that sets the programme verdict.

The species transfer — rat barrier measurements to the dog — is explicitly **not** the reason. That
is the ordinary transfer this package accepts under invariant 2, declared on the claim.

## What changed

Not L6's status. Its **residue**. It was "a chain resting on an unexamined transfer." It is now *one
retained-activity measurement on one modified antibody, with a 6.53 % tolerance* — a finite,
nameable, directly measurable quantity.

## Limits

Six, in `what_this_audit_does_not_establish()`. The honest ones: this does **not** show that
polyamine modification destroys CD47 blockade — only that the property was never assayed and the
margin for it is 6.53 %. The detector is applied to report 245's delivery step only; the package
holds other molecule-class transfers, the 1E4 arm's half-life among them, and this does not sweep
for them. No canine PS exists at either barrier for any molecule. And the 93.47 % figure is specific
to the pessimistic corner at the unfavourable priming end — at any other corner the tolerance is
wider, so it is the requirement, not a prediction.

## Bottom line

Report 246 builds a detector named and unbuilt since report 208, uses it to correct report 245's
misidentification of its own weak link, answers both of report 245's deferred questions in the
affirmative, and refuses the closure on a third ground. **It sets no clearance value and moves no
route.** L6 stays PARTIAL — now on one number, on one molecule.
