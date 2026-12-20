# Report 200 — Two corrections close the barrier conjunct, and the guard decides it

> **Extended by report 204.** Report 200's corrected nitrosourea access bracket had not reached
> `l6_glucocorticoid_access`, which still pins the superseded `0.600` point. Report 204 carries the
> pessimistic end of this report's bracket into that consumer, raising L6's induction tolerance at
> the governing horizon from 1.4885 to 1.7210. **L6 remains PARTIAL.**

> **Superseding note (report 202).** The caveat this report stated inside L6's barrier
> conjunct -- that the margin-guarded requirement of 0.660 is failed at 0.9295x -- is now the
> decision. Report 202 brought L6 into the margin-guard set, so the deciding sweep is
> PARAMETER_SENSITIVE at a closed fraction of 0.8447 and the barrier conjunct met here is
> **withdrawn**. L6 carries two unmet conjuncts. The counterfactual below is preserved and is
> now recomputed from the unguarded predicate; the gate it depended on was the only thing
> holding the headline for exactly two reports, 200 and 201.

> **Superseding note (report 201).** This report names three L6 conjuncts -- barrier (met),
> magnitude and shape (unmet). Report 201 found the shape conjunct mis-specified: it was report
> 034's refutation rule read backwards. It was withdrawn and re-stated as an untriggered
> `RefutationTest`, so L6 now carries two conjuncts, one of them unmet. The route did not move;
> the barrier arithmetic and the guard caveat below are unaffected.

**Status:** computationally_predicted (CP-174). Route L6 remains **PARTIAL**.
`program_closure_summary()` returns 9 closed / `('L6',)` partial / `()` open → **NOT DURABLE**.
**One conjunct of three is now met — the first in ninety reports.** The route did not move.

## Report 199 was a precaution against this exact commit

Report 199 enforced L6's stated conjunction and recommended wiring report 178's estimator
correction, which it had just made safe. This report performs that act — and finds that performing
it *alone* would have been wrong, because report 180 had already refuted the predicate it feeds.
**Both corrections are wired here, together, because neither is safe without the other.**

### Correction 1 — a set of lower bounds intersects at its largest member

`measured_phi_bracket()` took its low end from the **smallest** of three CSF half-life observations:
12 min, from 0.2–1.1 h in three patients (PMID 9754986). Report 178 showed that is a logical error,
not a conservative reading. A CSF *disappearance* half-life is decomposition plus physical clearance,
and clearance is non-negative:

```
k_obs,i = k_chem + k_clear,i,   k_clear,i >= 0
  =>  t_obs,i <= t_chem  for every i
  =>  t_chem >= max_i(t_obs,i) = 66 min
```

Taking the minimum discards two thirds of the constraint. The bracket moves from **0.2239–0.9896** to
**0.6134–0.9896**, and since both ends now rest on the same half-life, the bracket's remaining width
is the brain equilibration time alone — the only quantity in the chain still genuinely swept.

A consequence nobody had computed: report 068's threshold of 20.79 min, which
`bound_reaches_the_threshold` reported as **unreached**, is **reached** by the corrected bound of
66 min. That flag was reading the retired estimator.

### Correction 2 — the predicate compared two different drugs

Wiring correction 1 alone would have taken the barrier sweep to ROBUSTLY_CLOSED on a predicate report
180 had already refuted. `_phi_closes` tested `phi >= bar / BACKBONE_KILL_SWEEP[1]`, where `phi` is
the **nitrosourea's** penetration and `BACKBONE_KILL_SWEEP[1] = 0.270/day` is, by its own docstring
since report 108, **verdinexor alone** — a different drug, which the same arm table gives
`cns_access = 0.05`. The product is a rate no agent in the programme achieves.

The matched comparison — which `l6_schedule_closure` already performs — puts the nitrosourea's
penetration against the nitrosourea's own **0.150/day**. It raises the requirement from 0.333 to
**0.600**, making the predicate *harder*.

### Why neither alone

| | bracket | requirement | closes | why unsafe alone |
|---|---|---|---|---|
| estimator only | 0.6134–0.9896 | 0.333 | yes | closes the predicate report 180 refuted |
| arm match only | 0.2239–0.9454 | 0.600 | **no** | raises the bar on the retired estimator |
| **both** | **0.6134–0.9896** | **0.600** | **yes** | — |

## The result, and the caveat that decides it

Together the sweep is **ROBUSTLY_CLOSED across the whole bracket**, pessimistic end included. L6's
**barrier conjunct is MET**.

The caveat sits inside the conjunct because it decides it. The pessimistic-end margin is **1.0224×**.
Against the margin-guarded bar the requirement is 0.660 and the pessimistic end **fails at 0.9295×**.
L6 does not apply that guard; **L4, L5, L7, L8 and L10 do.**

### Both of L6's priced sub-requirements have the same shape

| sub-requirement | unguarded | guarded | report |
|---|---|---|---|
| barrier penetration | **1.0224×** | 0.9295× | 200 |
| resident effector rate | **1.0110×** | 0.9002× | 197 |

Both clear the unguarded bar by under 2.3%. **Both fail the guarded one.** So whether either is met
is decided entirely by the margin-guard convention, not by any biology either report priced. That
makes applying the margin guard to L6 a **decisive act** — it would withdraw both sub-requirements at
once — rather than the tidy-up report 197 called it. The recommendation is escalated here and still
not performed, because it moves five other routes' published arithmetic.

## The correction is scoped, and that is a finding

Wiring the estimator correction into the **shared** `measured_phi_bracket()` was tried first and
reverted. The pessimistic end rises from 0.2239 to 0.6134 — a **2.74-fold** rise in the worst case —
and **nine modules read that bracket as a pessimistic corner**. Propagating it moved **96 test-pinned
conclusions**, clearing corners that reports 157 through 176 published as *failing*.

Re-blessing forty findings by moving one parameter is exactly the defect report 199 built its gate
against. One report after building that machinery, the first real use of it was to stop myself.

So the correction is wired into `corrected_phi_bracket()` and **L6's deciding sweep alone**.
`measured_phi_bracket()` deliberately still returns the retired reading, marked superseded, until
each consumer is adjudicated on its own. Report 105's one-sweep convention is satisfied: exactly one
sweep decides L6, and it uses the corrected bracket. Per-consumer adjudication is named and not
performed — and it is now the second most consequential unperformed act in the repository, after
applying the margin guard.

## The gate held

Without report 199's conjunctive gate, this commit would have read:

| | without the gate | with it |
|---|---|---|
| barrier sweep | ROBUSTLY_CLOSED (1.0000) | ROBUSTLY_CLOSED (1.0000) |
| L6 status | **CLOSED** | **PARTIAL** |
| programme verdict | **DURABLE** | **NOT DURABLE** |

Report 199 was written as a precaution against exactly this commit, one report before it was made.
The verdict it prevented would have rested on a conjunct whose own margin dies under a guard five
sibling routes apply.

## What the cascade revealed

Fixing the sweep exposed three facts nobody had stated, each found by a test failing loudly rather
than passing vacuously.

**L6's barrier sweep was the last non-unanimous closure sweep in the programme.** With it at
ROBUSTLY_CLOSED, `ROUTE_SWEEP_TRANSITIONS` is now **zero for every route** — no route's verdict sits
near a boundary in its swept parameter. Two guard probes that select "the first route whose sweep is
not robustly closed" had nothing left to aim at and raised rather than passing silently. **The
programme is now NOT DURABLE solely because of report 199's conjunctive gate.** Nothing else holds
it.

**The last structural route to a false CLOSED is closed.** Report 066 found two and judged one
unfixable by design: re-labelling a sweep as a magnitude probe bypasses the sweep cross-check, and
report 062 needed that expressiveness. Report 199's conjunct guard does not depend on that label, so
once the probe carries the live decision's declared conjunction, the relabel no longer evades it.
`audit_closure_guards()` now reports **8 refused, 0 accepted**, where it reported 7 and 1.
**Conditional:** this protects a route that *declares* a conjunction. The seven routes that declare
none would still accept the relabel — report 199's limit 6, unchanged.

**Two probes were testing the repository rather than the guard.** Both selected their target from
live state and failed loudly when that state changed, which is correct and is why the change was
visible at all. They now fall back to the contradiction that exists: a status held below its sweep by
an unmet conjunct. The test also checks *which* guard fired, so the two are not conflated.

## L6's conjunction, complete

| conjunct | state | why |
|---|---|---|
| **barrier** | **MET** | this report, unguarded, 1.0224× |
| magnitude | UNMET | 0.0203/day of additional compartment kill from a named arm with a canine rate. No arm in this repository supplies it; report 126's corollary forbids a delivery arm; the effector arm stands at 1.0110×/0.9002× |
| shape | UNMET | a censored canine survival distribution on the modelled regimen. The two censored dogs (PMID 37756055) are individuals; the only population anchor is a finite median, which report 034's rule refuses |

## What this is not

It is not progress toward closure by much. One conjunct of three is met, on a 2.24% margin, on a
convention five sibling routes do not share, in the **CNS** compartment — while reports 120, 126 and
133 established that L6's binding sub-compartment is **peripheral nerve**, extravascular and
non-focal, and report 126's corollary holds that no delivery arm can close the route at all. The
status machinery still decides L6 on a CNS sweep. That mismatch is report 180's remaining finding and
this report does not fix it.

## Limits

Nine, in `what_the_barrier_closure_does_not_establish()`. The first governs: **the conjunct is met by
2.24% and is not met under the guard five sibling routes apply.** The sixth is close behind: the
0.150/day it is met against is labelled "alkylator class pricing" in the arm table — a class figure,
not a measured canine rate for this agent.
