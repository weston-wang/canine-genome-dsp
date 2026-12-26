# Report 402 — the last open row needs 0.0033/day of CNS-delivered kill

Reports 398–401 established *why* histiocytic sarcoma cannot be closed: its verdict turns on 0.4% of a bar
whose sampling error is 122× that margin, no admissible cohort can move it, and no feasible canine study could
resolve it. This report asks the remaining constructive question: **what, exactly, would close it?** A route
that cannot be closed can still have its closure condition stated to four decimal places, and stating it is the
difference between an *open* route and an *unfinished* one.

## Two routes to closure, both measured

**Route A — raise CNS delivery on the arms already in the set.** Scaling every arm's `cns_access` by 1.1,
capped at 1.0, takes the row from **six routes open to zero**. A **10% improvement in CNS delivery**, spread
across the existing set, is sufficient.

**Route B — add one arm that survives the state and reaches the parenchyma.** Bisecting the required kill of a
single specified arm (not defeated by chemo resistance, antigen loss or plasticity; full quiescent and adherent
retention; `cns_access` 1.0) puts the requirement at **0.0031–0.0035 per day**. The largest single arm in the
package delivers 0.200/day, so **the requirement is about 1.7% of one existing arm.**

## Why a small requirement is encouraging and not a closure

It is **genuinely encouraging for the forward path.** A target of 0.0033/day is not a demand for a
breakthrough; it is the kind of margin a modest improvement in delivery would supply, and it means the row is
**not held open by a large biological deficit.** Everything in this arc has been bad news for the programme's
confidence — **this is the one number that runs the other way.**

**It is still not met**, for the reason that has run through reports 395–397. The requirement is for kill
**delivered intraparenchymally** against a chemotherapy-resistant, adhesion-niched, lineage-plastic histiocytic
state. **No agent in this package has a measured intraparenchymal kill fraction at all:** the licensed arms'
values were assigned, the three forward molecules carrying most of the closure span **do not exist**, and the
only canine measurements available anywhere are CSF:serum *concentration* ratios, which report 397 recorded are
**not the same quantity** as a delivered kill fraction. Report 395 further showed `cns_access` is incoherent in
use, holding at least three distinct compartments — so **Route A's 10% is a change to a parameter whose meaning
is not settled, not an intervention anyone can perform.**

**So the row is open by a hair's breadth, its closure condition is now precisely specified, and meeting it
requires a measurement nobody has made. A small requirement is still an unmet one, and the size of a gap is not
evidence that it has been crossed.**

## What this finishes

The row is **decided** (open), **characterised** (reports 389–401), and now **specified**: a falsifiable
engineering target of ~0.0033/day of intraparenchymal kill, or a tenth more CNS delivery across the existing
arms. That is everything establishable without the measurement, and naming the target is what turns an open
route into a finished piece of analysis rather than an abandoned one.

## Limitations

The specified arm is **deliberately not a real agent** — its `source` field says so — and nothing here licenses
adding it to the arm set; doing that would be exactly the fabrication this arc has repeatedly refused. The
bracket is a **tail quantity** at 256 draws, like every route verdict here. Route A's uplift is applied
uniformly, which is not how any real delivery improvement would act, so the 10% is **an existence statement
about the margin's size, not a dosing claim**. Both routes assume the shipped bar of 0.1875, which report 400
showed is itself undetermined at n=10 — **if the bar is lower the row closes with no added kill at all, and if
higher the requirement grows.** No route was closed, no bar was changed, and no constant was touched.
