# Report 202 — The guard the route was refused by but not judged against

**Claim level:** computationally_predicted (a consistency correction; no biological quantity is
asserted or transferred here).

**Module:** `canine_onc.escape.l6_margin_guard_application`
**Decision-core change:** `_decide_l6` now computes the margin-guarded bar in its own code.

## The act

Report 197 recommended applying `MARGIN_GUARD` to L6 and deferred it, in its own words, "because
changing the guard set moves five other routes' published arithmetic and that belongs in its own
report". This is that report. The act is performed, and **the stated reason for deferring it was
false**.

## Why it had to be done

The repository declares exactly two margin standards:

1. **Unanimity on the deciding sweep.** `RobustVerdict.ROBUSTLY_CLOSED` requires every sample in the
   bracket to close; anything short maps below `CLOSED`.
2. **The margin guard.** `MARGIN_GUARD = 0.10`, applied in executable code by L4, L5, L7, L8 and
   L10, and detected by `guard_consistency_audit` from the *predicate*, never the prose.

Report 197 refused L6's resident-effector arm at a margin of **1.0110×** — "this programme does not
close on 1.1%". That is neither standard. **No constant holds 1.1%, no predicate tests it, and no
audit pins it.** Meanwhile L6's own deciding sweep ran against the **bare** bar, the weaker of the
two declared standards, and report 200 met L6's barrier conjunct on it while recording *inside the
conjunct* that the guarded requirement of 0.660 is failed at 0.9295×.

That is having it both ways: refusing one sub-requirement for thinness while crediting another at a
margin the same thinness would reject. Invariant 7 refuses sub-bar closure structurally; it cannot
do that if a route chooses its bar per sub-requirement.

## What changed

`_decide_l6` computes `LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)` in its own code and passes it to
`sweep_measured_penetration(bar=...)`, which gained the parameter. The audit detects the route
automatically, because it reads the predicate.

| quantity | before | after |
|---|---|---|
| routes applying the guard | 5 | **6** |
| routes testing against the bare bar | L1, L2, L3, L6, L9 | **L1, L2, L3, L9** |
| L6 deciding sweep | ROBUSTLY_CLOSED | **PARAMETER_SENSITIVE** |
| L6 closed fraction | 1.0000 | **0.8447** |
| barrier conjunct | MET (1.0224×) | **UNMET (0.9295×)** |
| magnitude conjunct | unmet, undeclared threshold | unmet, **declared** threshold |
| L6 unmet conjuncts | 1 | **2** |
| L6 status | PARTIAL | PARTIAL |
| programme verdict | NOT DURABLE | NOT DURABLE |

**Every consequence is downward.** L6 moves *away* from closure: the barrier conjunct report 200 met
is withdrawn, and the route now carries two unmet conjuncts where it carried one. That is the
direction a conservative act moves a route, and it is reported as such rather than softened.

## The deferral reason was false

Adding L6 to the guard set changed L6's predicate, L6's barrier conjunct, and the audit's pinned
expectation. It changed **nothing** in L4, L5, L7, L8 or L10 — those five already applied the guard
and their predicates were never touched. `the_deferral_reason_was_false()` checks this by
recomputing every route decision and asserting all five still report `CLOSED` on
`ROBUSTLY_CLOSED`. They do.

The act was deferred for **five reports** (197–201) on a cost that was not there.

## Which form of the guard

`what_the_guard_costs` records two forms in use: L8 multiplies the bar (0.0990/day) and L10 divides
it (0.0818/day) — appropriate to a kill that must *exceed* a bar versus a residual growth that must
fall *under* one. L6's barrier predicate tests φ against `bar / systemic`, a threshold to be
exceeded, so it takes the **multiplying** form. The requirement moves 0.600 → 0.660 and the
corrected bracket's pessimistic end of 0.613447 falls **7.05%** short.

## The grade bar was over-specified too

L6's magnitude conjunct demanded "a named arm carrying a **canine rate**". The arm that closes L4,
L5, L7, L8 and L10 is `Grade.TRANSFERRED`: PMID 27856424's own statement, in the repository's words,
is that the target is canine and the macrophages are canine *in vitro*, while "the in-vivo effector
compartment is murine". So L6 was being held to a grade **five of the nine closed routes do not
meet**.

This is report 201's finding in a second place: a route-level requirement written stricter than
invariant 7, which closes on *real data OR a rigorous model* and whose `Grade` ladder makes
MEASURED, TRANSFERRED and DERIVED all closing grades. The conjunct now states the bar as
`TRANSFERRED` or better.

**It is still unmet.** The resident-effector arm falls short on *magnitude* — 0.9002× of the guarded
requirement at its worst E:T corner — not on grade. Relaxing a grade bar does not supply a rate.

## A side effect worth recording

Report 070 claimed "L6, L8 and L10 all test against `bar*(1+MARGIN_GUARD)`". `guard_consistency`
exists partly as the correction to that claim. As of this report **the claim is true of L6** — made
true by a later act, having been false when made. Both facts are now in
`the_correction_to_report_070()`: what was true when report 070 was written, and what is true now,
with `made_true_by_report: 202`. A claim made right by a subsequent act is still a claim that was
wrong, and the correction stands as the record of how.

## What report 202 does to report 199's counterfactual

Report 199 wired the conjunction gate as a precaution against exactly the promotion report 200 would
have made. For two reports — 200 and 201 — that gate was **the only thing** holding the programme
headline: the deciding sweep said CLOSED and the conjunction said PARTIAL. After this report the
sweep itself says PARTIAL, so the gate is no longer load-bearing for this route.

`report_199_is_what_makes_this_safe()` now recomputes report 200's counterfactual from the
*unguarded* predicate rather than quoting it, and reports
`the_gate_is_still_the_only_thing_holding_the_headline: False` alongside it. The gate stays wired and
stays right; it is simply not the single point of failure any more.

## What this does not establish

`what_the_guard_application_does_not_establish()` lists eight limits. The load-bearing ones:

- It does not close L6, and it does not open it — an unmet conjunct is not a refuted route, and
  report 201's refutation test remains untriggered.
- It does not derive `MARGIN_GUARD`. The 10% is assumed; a different value moves both of L6's
  margins. This report justifies the guard's *uniform application*, not its value.
- It does not settle whether L1, L2, L3 and L9 should apply it. Two close by irrelevance and carry
  no sweep, one composes two suppressors, one closes on a canine-measured depletion rate with large
  headroom. None was examined.
- It does not supply the magnitude rate, now **0.0293/day** guarded (up from 0.0203/day). Report
  126's corollary still forbids a delivery arm from supplying it.
- The guarded closed fraction of 0.8447 is the fraction of a log-uniform bracket that clears, not a
  probability that the route is closed.

## Verification

- `guard_consistency_audit()`: `('L4','L5','L6','L7','L8','L10')`, pin matches.
- `_decide_l6()`: sweep PARAMETER_SENSITIVE at 0.8447; conjuncts `[('barrier', False),
  ('magnitude', False)]`; refutation untriggered; status PARTIAL.
- `program_closure_summary()`: 9 closed, `partial = ('L6',)`, `open = ()`, **NOT DURABLE**.
- Every other route unchanged: L1–L5 and L7–L10 all CLOSED, all rate-decided ones on
  ROBUSTLY_CLOSED.
- Governance unchanged: defect census 24/13/10/1 no-drift; bounds 21 declared / 0 unenforced, 6
  refinements; saturation 8 / triage 8; kind-agreement 6 with 260 typed constants; closure-guard
  probes 8 refused / 0 accepted. `ROUTE_SWEEP_TRANSITIONS["_decide_l6"]` moves 0 → 1, which is the
  guarded bar restoring an interior transition, and every other route stays at zero.

## Falsification

This correction is wrong if `MARGIN_GUARD` should not apply to a penetration-against-threshold
predicate — if, say, the guard belongs only to rate comparisons. The argument against that is in the
guard's own rationale: the guard exists because *the bar itself is uncertain*, and L6's requirement
is `bar / systemic`, so the bar's uncertainty propagates into it directly.

It is also wrong if adding L6 does move another route's arithmetic. That was checked by recomputing
all ten route decisions; the five previously guarded routes report the same status and the same
sweep verdict.
