# Report 066 — The closure guards, executed rather than inspected

**Status:** completed (software verification + methodological negative result)
**Module:** `canine_onc.escape.closure_guard_audit`
**Date:** 2026-12-18

## Why this report exists

Reports 057–065 each ended with a sentence of the form *"L4 stays OPEN; a CLOSED
verdict here is structurally refused."* That sentence was a **self-assessment** —
the author read the code and asserted what it would do. A self-assessment is the
weakest grade in this repository's own vocabulary, and the whole escape method
exists because stated confidence is not evidence.

So this report does to the guards what `escape.robustness` does to a parameter: it
**executes** them. Eight deliberately false closures were constructed and the
outcome recorded.

## Result — 6 refused, 2 accepted

| Layer | Probe | Outcome |
|---|---|---|
| `RouteClosure` | CLOSED with `evidence=None` | **REFUSED** — `CLOSED requires a load-bearing evidence Claim` |
| `RouteClosure` | CLOSED on `ASSUMED` evidence | **REFUSED** — `cannot be CLOSED on evidence that fails the bar (grade ASSUMED)` |
| `RouteClosure` | CLOSED on `CONTRADICTED` evidence | **REFUSED** — same guard, grade `CONTRADICTED` |
| `RouteClosure` | PARTIAL naming no open site | **REFUSED** — `PARTIAL must name the sites/conditions still open` |
| `RouteClosure` | OPEN whose prose reads like a closure | **REFUSED** — `an OPEN cell's closing_mechanism must begin with 'none'` |
| `RouteDecision` | CLOSED contradicting its own closure sweep | **REFUSED** — `status CLOSED contradicts its closure sweep (PARAMETER_SENSITIVE)` |
| `RouteClosure` | CLOSED on an **asserted** `TRANSFERRED` claim | **ACCEPTED** |
| `RouteDecision` | CLOSED after `sweep_is_closure_test=False` | **ACCEPTED** |

All six named guarantees hold. Every refusal is a `ValueError` from
`__post_init__` — a test asserts this, because the first attempt at this audit
passed `name=` to `RouteClosure`, which takes no such field, and the resulting
`TypeError` *looked* like a refusal and was not one. That near-miss is the reason
`test_the_probes_actually_exercised_the_guards` exists.

## The two holes

**1. `RouteDecision.sweep_is_closure_test` is declarative.** Setting it `False`
disarms the status/sweep cross-check, after which `status="CLOSED"` is accepted
beside a `PARAMETER_SENSITIVE` sweep.

The flag is nonetheless **correct**, and report 062 is why: `sweep_nk_closes_l4()`
returned `ROBUSTLY_CLOSED` 2002/2002 while the requirement sat *below* the sweep's
own 1-day floor — a bound inherited from `PERSISTENCE_SWEEP_DAYS`, not measured in
a dog. That verdict was an artifact of the sweep bounds and had to be refused by
hand. A flag that can express *"this sweep does not decide the status"* is what
made that refusal expressible at all. The cost is that misuse is invisible.

**2. A grade is a declaration, not a check.** `meets_bar` returns `True` for a
`TRANSFERRED` claim on the strength of its grade and a non-empty
`transfer_direction`. The statement's *number* is never checked against any
source. The audit demonstrates this with a claim that is the dangerous shape:
correct grade, plausible transfer direction, a real PMID — and a figure that
appears in no species, because it is the requirement restated as if it were an
observation.

## The corrected claim

> *"A CLOSED verdict on L4 is structurally refused"* is true of the six structural
> guards and **false as a general statement**. The accurate form: the **lazy**
> false closure is refused by construction; the **articulate** false closure is
> refused only by invariant 1.

The operative barrier against a false CLOSED is `AGENTS.md` invariant 1 (no
fabrication), enforced by the author and by review — not by `__post_init__`.
Passing the guards says a closure is *well-formed*, not that it is *true*.

**Practical rule for any agent extending this repo:** before writing
`status=CLOSED`, name the source line that carries the number in the statement.
If no line carries it, the grade is `ASSUMED` whatever the `transfer_direction`
says, and the route is OPEN.

## Effect on the ledger

None, and that is checked (`test_the_audit_did_not_change_the_live_l4_verdict`).
Lymphoma remains **3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) /
1 OPEN (L4)** → **NOT DURABLE**.

L4 is open because the 0.0451/day depth-independent deficit (report 061) is
covered only by an NK arm whose required persistence — 0.2317 d = 5.56 h at the
trial's own 7-day infusion interval (report 063) — is reported nowhere in any
species. Report 064 classified that residual `DIRECT` and identifiable.
Identifiable and unreported is OPEN.

## Limitations

- The audit covers `RouteClosure`, `RouteDecision` and `meets_bar`. It does not
  probe `ClosureLedger.conjunction`, `forbid_odds`, or the per-disease ledger
  builders; those remain inspected rather than executed.
- Probes are constructed against one route (`L4`). The guards are route-agnostic
  by construction, but that genericity is argued, not swept.
- Hole 2 has no code fix that preserves the method: requiring a machine-checkable
  source for every `TRANSFERRED` number would forbid the cross-species transfer
  the method depends on. It is documented, not closed.
