# Report 199 — The programme was one parameter from a false DURABLE verdict

> **Exercised (report 200).** The gate built here held against the very commit it was a precaution against: the barrier sweep went to ROBUSTLY_CLOSED at 1.0000 one report later, and L6 stayed PARTIAL on its magnitude and shape conjuncts. Without this wiring that commit would have reported DURABLE. See `reports/200_two_corrections_close_the_barrier_conjunct_and_the_guard_decides_it.md`.

**Status:** computationally_predicted (CP-173). Route L6 remains **PARTIAL**, unchanged.
`program_closure_summary()` returns 9 closed / `('L6',)` partial / `()` open → **NOT DURABLE**.
This report moves no route. It changes what the status machinery is allowed to conclude.

## The hole

Report 179 found that L6 states three requirements and its status machinery tests one.
`_decide_l6` set `status = _status_from_sweep(sweep_measured_penetration())` — a single swept
parameter, the blood–brain-barrier penetration of a nitrosourea — while the route's own `requirement`
string also demands a **magnitude** (0.0203/day of additional compartment kill) and a **shape**
(censored survival, because by the inversion's own form no finite median can reach the bar). Those
two were prose carried beside the decision. Nothing evaluated them.

Report 179 named this a **status under-determination** and deliberately declined to fix it, recording
that "building the enforcement is a change to the decision core and is left as its own reviewed act."

Here is why it was not a tidy-up. Report 178 found that `measured_phi_bracket()` applies the wrong
estimator to a set of one-sided bounds: the usable inference from a CSF *disappearance* half-life is a
**lower** bound, so the tightest of the three human measurements governs, not the loosest. Correcting
that moves the penetration bracket from 0.2239–0.9896 to **0.6134–0.9896** against a required 0.3333,
and takes the barrier sweep from PARAMETER_SENSITIVE at a closed fraction of 0.7388 to
**ROBUSTLY_CLOSED at 1.0000**.

Under the old wiring, `_status_from_sweep(ROBUSTLY_CLOSED)` returns `CLOSED`.

So this repository contained a **one-parameter path to a false DURABLE verdict**. Fixing a genuine
estimator defect — the conservative, obviously-correct act — would have promoted L6 and flipped the
programme's headline from NOT DURABLE to DURABLE, through a predicate that silently dropped two
thirds of the route's own stated requirement. Reports 178 and 179 each saw the edge of this and each
declined to pull the thread. That is why the estimator correction is *still* unwired twenty-one
reports later: it was not safe to apply.

## What was wired

Three changes to `lymphoma_closure_program`:

| unit | what it prevents |
|---|---|
| `ClosureConjunct` | a conjunct with whether it is met. A **met** conjunct must name its evidence; an **unmet** one must state what would meet it. A requirement cannot be dropped silently in either direction. |
| `_status_from_conjunction` | the gate, **monotone downward only**. Any unmet conjunct turns a ROBUSTLY_CLOSED sweep into PARTIAL; an OPEN sweep stays OPEN, because a bar met nowhere is not rescued by a requirement met elsewhere. |
| `RouteDecision.closure_conjuncts` | the declaration, plus two validations: the status must equal the sweep *gated by* the conjunction, and a CLOSED status with any unmet conjunct **raises**. |

The monotonicity is the safety property, and it is verified exhaustively in the suite over every
conjunct pattern and all three statuses: **the gated status is never higher in `STATUS_ORDER` than
the sweep's own**. Declaring a conjunct can only ever cost a route standing. Invariant 7's
prohibition on promoting a route is now structurally unrepresentable in this code rather than a rule
a future edit could forget.

With no conjuncts declared the gate is the identity, so the other nine routes' arithmetic is
untouched.

## What it does to L6

Nothing — and that is the result. L6 was PARTIAL and remains PARTIAL, on the same sweep with the same
closed fraction of 0.7388. What changed is that the status is now **earned**: it reports a route whose
barrier side is parameter-sensitive *and* whose magnitude and shape conjuncts are unmet, rather than
a route whose barrier side is parameter-sensitive and whose other two thirds nobody asked about.

The counterfactual is the point:

| | old wiring | with the conjunction wired |
|---|---|---|
| corrected estimator → barrier sweep | ROBUSTLY_CLOSED (1.0000) | ROBUSTLY_CLOSED (1.0000) |
| L6 status | **CLOSED** | **PARTIAL** |
| programme verdict | **DURABLE** | **NOT DURABLE** |

**Report 178's estimator correction is now safe to wire.** That is the practical gain: a real defect
can be fixed without buying a false verdict along with it. It is still not wired here — it touches
five modules and is its own act — but it is no longer dangerous, and it should be the next one.

## What it does to the other nine

It exposes them. `per_route_conjunct_exposure()` computes — rather than asserts — that **seven routes
are CLOSED on a single closure sweep each with zero declared conjuncts**, carrying requirement prose
of 224 to 1037 characters:

| route | status | sweep | conjuncts | requirement chars |
|---|---|---|---|---|
| L1 | CLOSED | none | 0 | 56 |
| L2 | CLOSED | none | 0 | 97 |
| L3 | CLOSED | ROBUSTLY_CLOSED | 0 | 224 |
| L4 | CLOSED | ROBUSTLY_CLOSED | 0 | 770 |
| L5 | CLOSED | ROBUSTLY_CLOSED | 0 | 999 |
| **L6** | **PARTIAL** | PARAMETER_SENSITIVE | **2** | 1491 |
| L7 | CLOSED | ROBUSTLY_CLOSED | 0 | 863 |
| L8 | CLOSED | ROBUSTLY_CLOSED | 0 | 942 |
| L9 | CLOSED | ROBUSTLY_CLOSED | 0 | 496 |
| L10 | CLOSED | ROBUSTLY_CLOSED | 0 | 1037 |

L1 and L2 close by irrelevance with no sweep at all, which report 179 already ruled out as an
instance of this defect: a structural argument has no parameter to sweep, so the absence of a sweep
is not an unenforced requirement.

**This report does not declare conjuncts for those seven.** Demoting seven routes without per-route
adjudication would be the mirror of the error it fixes — unearned in the other direction. The
exposure is recorded as a first-class negative result and each route's adjudication is left as its
own act.

The honest reading: **this repository's "9 of 10 closed" is weaker after report 199 than before it.**
Seven of those nine are closed on one swept parameter each, with requirement prose nobody has checked
against a predicate. The computed summary still says 9; this report says the 9 should be read with
that caveat until each is adjudicated. That inconsistency between the number and the prose is
deliberate, and it is named in LIMITATIONS.

## Why this is the answer to "close L6"

L6 has not closed in eighty-nine consecutive reports. Report 199 explains part of why that is the
right outcome rather than a failure of search: the route states three requirements, two of which no
arm in this repository supplies, and the one that *could* have been made to look met was the one a
single parameter controlled. The programme's remaining gap was never a missing combination. It was
that the closure test and the stated requirement were different objects.

## Limits

Seven, in `what_the_enforcement_does_not_establish()`. The first governs: **nothing here is biology.**
It is decision-core wiring. It moves no route, closes no mechanism and measures nothing in a dog. A
programme can be perfectly wired and still wrong about the animal.
