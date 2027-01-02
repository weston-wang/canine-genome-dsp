# Report 212 — Two transport coefficients pinned at 1.0/day, where a sweep was promised

**Claim level: computationally_predicted.** Derived by re-solving report 121's own bisection with
two pinned coefficients exposed as arguments. Nothing is measured. **L6 remains PARTIAL and the
programme verdict remains NOT DURABLE. Nothing is withdrawn.**

## The promise and the pin

`l6_migration_resolution`'s own limitations list says, verbatim:

> "`delta`, `sigma` and the attachment rate are not measured in dogs; **they are swept**."

Its `_measured_chain` pins `ingress_per_day=1.0` and `attachment_per_day=1.0` as points, and
`required_kill_at_detachment`'s docstring calls the result "everything else measured". **Neither
coefficient is swept anywhere in `canine_onc`** — there is no `sweep_attachment`, no attachment
bracket, and no module outside `l6_migration_resolution` mentions attachment at all.

Three reports' headline numbers descend from that pin: report 121's detachment threshold
(0.019554/day, a 35.4-day adherent half-life), report 209's substituting rate (0.016142/day,
"82.5% of report 121's standalone threshold") and report 210's relief table.

## Result 1 — the ingress pin sits outside the range its neutrality was shown over

Report 120's result 2, `egress_relieves_and_ingress_is_neutral`, is computed with
`two_compartment_abscissa` — a **two**-compartment system with no adherent compartment and
therefore no attachment term — sweeping ingress over `(0.001, 0.01, 0.05, 0.2)`.

The chain then pins ingress at **1.0/day — five-fold above the top of that range** — inside a
**three**-compartment generator the neutrality result was never evaluated in.

The range being exceeded five-fold is the smaller problem. The larger one is that
`two_compartment_abscissa` has no attachment term *because it has no adherent compartment*, and
the interaction found below is between ingress and attachment. **The model neutrality was shown in
is exactly the model that cannot exhibit it.** Report 120's result is correct where it was
computed; what is withdrawn is the licence to carry it to 1.0/day in a three-compartment chain.

## Result 2 — swept jointly, the threshold runs 0.716× to unmeetable

| ingress | attachment | threshold /day | × pinned |
|---|---|---|---|
| 0.01 | 0.01 | 0.014006 | 0.716 |
| 1.00 | 0.01 | 0.014056 | 0.719 |
| 100 | 0.01 | 0.015106 | 0.773 |
| 0.01 | 0.10 | 0.014058 | 0.719 |
| 1.00 | 0.10 | 0.014555 | 0.744 |
| 100 | 0.10 | 0.025058 | 1.282 |
| 0.01 | 1.00 | 0.014576 | 0.745 |
| **1.00** | **1.00** | **0.019554** | **1.000 (the pin)** |
| 100 | 1.00 | 0.124583 | 6.371 |
| 0.01 | 10.0 | 0.019759 | 1.011 |
| 1.00 | 10.0 | 0.069538 | 3.556 |
| **100** | **10.0** | **no rate suffices** | **—** |

The pinned value sits mid-range. At `(ingress 100, attachment 10)` **no detachment rate up to
1/day meets the requirement at all** — report 121's arm fails outright at a corner inside the
unswept space. `GridCorner` structurally refuses to report a fold against a threshold that does
not exist, so an unmeetable corner cannot be read as a large number instead of a failure.

## Result 3 — neither coefficient is neutral jointly, and neutrality fails hardest at the pin

| attachment /day | ingress fold over 4 decades |
|---|---|
| 0.01 | 1.0785× |
| 0.10 | 1.7825× |
| **1.00 (the pin)** | **8.5471×** |
| 10.0 | unbounded (top corner unmeetable) |

Monotone. Ingress is near-neutral at low attachment and emphatically not neutral at the pinned
attachment. **An interaction is invisible to any sweep that moves one coefficient at a time, and
every sweep in this package moves one coefficient at a time.**

And among the attachment values whose corners are all meetable, the pinned 1.0 is the one where
ingress matters most: the chain pins the coefficient at the value **least favourable to its own
neutrality result**.

## What changes and what does not

Nothing is withdrawn. A pinned point in an unmeasured range is as defensible as any other point in
it. What is withdrawn is the **licence to read three downstream numbers as though the range behind
them were narrow**: it spans 0.716× to 6.371×, and one corner has no meetable threshold at all.
Report 121's 35.4-day half-life and report 209's 82.5% share should be read as corner values of a
two-coefficient family, not as the family. Any margin quoted against them inherits the same spread.

No closed route is affected: the chain is reached by `l6_migration_resolution`,
`l6_mobilisation_arm` and `l6_combination_space` only, and no non-L6 route decider names any of
them. The defect is confined to L6, which was already PARTIAL.

This is the sixth form in the defect family report 150 opened — **no bracket at all, where the
module's own prose promises one.**

## Two detector defects this report exposed, one of them in its own programme's fix

**A second false-positive mode in the duplicate detector.**
`INGRESS_NEUTRALITY_WAS_SHOWN_OVER = (0.001, 0.01, 0.05, 0.2)` is a faithful record of the range
report 120 swept, read off that module's own source. Its first element collides with
`identifiability._BETA_GRID`, and `audit_dependent_quantities` — which keys on **value** — reports
it as duplicate ownership. It is not: an element of a recorded range is not an owned quantity.
Found the way report 209 found report 208's first false-positive mode, and handled the same way:
**the constant is not changed.** Editing a record to dodge a detector would falsify the record.
The count is repinned 13 → 14 with the reason at the pin. Recorded, not repaired.

**The third bite of report 208's staleness mode — this time on its own fix.**
Report 209 documented that the "newest report naming the route" signal matches any module
docstring mentioning the route label, so writing *any* new L6 module re-stales every L6 predicate
by construction. Its fix repinned the test to `reports_behind <= 1` — **an absolute pin, sitting
directly beneath a comment stating that the absolute value is "NOT pinned"** — plus a `/ 50` ratio
pin that is no more stable, since both routes' counts grow and no ratio of them is invariant.
Adding reports 211 and 212 took L6 to 2 and broke both.

That is precisely the prose-versus-code defect this report is about, committed two reports ago in
the fix for a false positive, and exposed only by adding two more modules. Repinned to the
**ordinal** invariant, which no later report can erase: a predicate's cited report only moves
forward when someone edits it, so L6's stays the most current of the nine and every other route
stays stale, whatever gets added next. Recorded, not excused.

## Limits

Eight, in `what_the_pin_audit_does_not_establish()`. The load-bearing ones:

1. It does not close L6 and does not measure either coefficient.
2. It does not withdraw report 120's neutrality result, correct in its own model and range.
3. It does not withdraw reports 121, 209 or 210's numbers — it widens what they should be read as.
4. **The grid's decades are this module's choice, not a bracket** — exactly the defect form report
   150 opened, stated rather than hidden.
5. It does not check the egress rate, the third coefficient in the same chain. That one at least
   descends from a measurement.
6. Finding that one module's prose promises a sweep its code does not run says nothing about how
   many others do the same. **No detector for that was built here.**

`program_closure_summary()` reads **closed = 9, partial = ('L6',), open = (), verdict NOT
DURABLE**, unchanged. `route_moved` is `False`.

## Addendum — report 209's substituting rate clears the threshold at exactly half the grid

`the_substitution_is_complete_at_half_the_corners()` prices report 209's leptomeningeal
detachment rate, 0.016142/day, against the detachment threshold at each of the twelve grid
corners, as a share of the threshold there.

- At the **pinned corner** (ingress 1.0, attachment 1.0) the share is **0.825518** — it does
  **not** clear.
- Over the grid the share spans **0.129568 to 1.152506**, a 8.90× range.
- It clears at **6 of 12 corners (50%)** — every corner with attachment ≤ 0.1 except the fastest
  ingress at attachment 0.1, and no corner with attachment ≥ 1.0.

So the pin does not merely narrow a bracket the module's prose promised would be swept: **it sits
in the half of the grid where report 209's substitution does not cover the threshold at all.**
Whether that arm closes anything is decided by the choice of pin, and `the_dichotomy()["closes_l6"]`
is False either way — the arm did not close L6 at the pin and does not close it anywhere on the
grid. What the grid withdraws is the licence to read the 0.8255 share as a near miss: at a third
of the corners it is not near.

This is recorded as limits 9 and 10 of `what_the_pin_audit_does_not_establish()` and does not change
any route status.
