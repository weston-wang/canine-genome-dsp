# Report 096 — Closing the hole report 066 called unfixable

**Status:** completed · **Ledger effect:** none · **Date:** 2026-12-18

## The hole

Report 066 probed this platform's guards by *executing* them rather than inspecting them, and found
two routes to a false CLOSED verdict still open. It recorded the second as unfixable:

> "Hole 2 has no code fix that preserves the method: requiring a machine-checkable source for every
> `TRANSFERRED` number would forbid the cross-species transfer the method depends on. It is
> documented, not closed."

`closure_guard_audit` had already built the demonstration — and, revealingly, built it out of the
exact closure this session has been circling. A claim that *"canine NK effectors persist ≥ 5.6 h
post-infusion"*, graded TRANSFERRED, with a real source and a plausible transfer direction, whose
own note says the number **"appears in no species"** and **"is the requirement restated as if it
were an observation."** The module calls this "the dangerous shape" and observes that "the note says
so explicitly, **which is the only reason a reader catches it**."

A prose note is not a guard. And this matters concretely: report 095 established that the entire
remaining lymphoma gap is one arm, that its only candidate is canine NK, and that its only blocker
is that persistence number. The platform's red team had pre-registered the exact move that would
"close" the remaining routes.

## The gap in the reasoning

Report 066's premise is that the check must apply to **every** transferred number. It need not. A
transfer has two distinguishable shapes, and the difference is structural rather than editorial:

- a **legitimate** transfer carries a number measured in some source system, and can name it;
- an **asserted** transfer carries a number measured nowhere, and cannot name one, because there is
  nothing to name.

So the check can be required only where a transfer is load-bearing for a CLOSED verdict.

## What changed

`Provenance` gains three fields, all defaulting so nothing written before this report is affected —
the additive pattern report 040 used for `scope`:

| field | meaning |
|---|---|
| `transferred_value` | the number as measured in the source system |
| `transferred_from` | what that system is |
| `stipulated_inputs` | magnitudes the closure *grants* rather than measures |

`RouteClosure.__post_init__` now refuses a CLOSED verdict resting on a TRANSFERRED claim that
supplies neither. **Cross-species transfer is untouched** — a real transfer has a source
measurement to point at, and a test builds exactly such a closure to prove it.

`closure_guard_audit`'s probe set moves from **6 refused / 2 accepted to 7 refused / 1 accepted**,
with no regression in the six guarantees that already held. The one remaining route to a false
CLOSED is the declarative `sweep_is_closure_test` flag, deliberately left alone: report 062 needed
exactly that expressiveness to refuse a sweep whose ROBUSTLY_CLOSED verdict was an artifact of its
own bounds.

## What the guard found in this platform's own ledger

Across the 22 registry diseases and 250 route cells there are 23 CLOSED verdicts, and **exactly one**
rests on TRANSFERRED evidence: lymphoma **L3** — the route report 091 promoted earlier in this same session.

Its magnitude, that one XPO1→IκB suppressor achieves ≥ 0.90 fractional NF-κB suppression, is
measured in no species. According to PubMed, Galinski et al. (*Transl Oncol* 2021, PMID 33975179,
[DOI](https://doi.org/10.1016/j.tranon.2021.101114)) corroborate the **mechanism** and validate its
IκB-dependency by siRNA knockdown — in neuroblastoma — and report no fractional suppression value.
The code comment that carried the number said it plainly: *"Per-agent fractional NF-kB suppression
L3's own closure test **already grants**."*

**L3 is not demoted**, and the reason is structural rather than a preference. The granted 0.90 is
*below* L3's own 0.95 requirement: a single suppressor at 0.90 does not close the route, and closure
came from composing two mechanistically independent suppressors to 0.99. So the number cannot have
been reverse-engineered from the requirement it satisfies — which is precisely the signature the
demonstration claim carries (requirement 5.6 h, claim "≥ 5.6 h"). What L3 lacked was not integrity
but visibility. Its two granted magnitudes are now declared in `stipulated_inputs` and counted by
`closures_resting_on_stipulated_inputs()` instead of living in a comment.

## A second closure the census did not see, and what it demonstrates

The census above walks `ESCAPE_REGISTRY`. The **designed** lymphoma ledger
(`designed_lymphoma_ledger`) sits outside it, and the guard caught a second TRANSFERRED closure
there on first run — its L4, resting on PMID 36600663, "MEASURED canine oncolytic activity,
high-grade glioma", transferred to lymphoma.

That one is exactly the case report 066 feared the fix would forbid, and it demonstrates the
opposite: the transfer is legitimate, the source reading exists, and it could simply be named —
`transferred_value=0.0255/day`, `transferred_from="canine high-grade glioma, 2/7 responders
(PMID 36600663)"`. A cross-species or cross-disease transfer with a real measurement behind it
passes the guard by stating what is already true of it. Backfilling it took one line.

So across both the registry and the designed ledger, **every TRANSFERRED closure in this repository
now either names its source measurement (designed L4) or declares the magnitude it grants
(lymphoma L3)** — and the distinction between those two is now visible in the data rather than
inferable from prose.

## An honest limit on this fix

A determined agent can still write a `stipulated_inputs` entry over an invented magnitude and obtain
a CLOSED verdict. **The guard does not make a false closure impossible; it makes one visible and
countable.** That is a smaller claim than "structurally refused", and it is the accurate one. The
barrier against an articulate false closure remains invariant 1 and a reader — but the reader is now
handed a count instead of having to find a note.

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.** Unchanged. Suite 680 passed /
2 skipped; all 22 disease ledgers still build.

## Limitations

- The fix is at the `RouteClosure` layer. `meets_bar` is unchanged and still returns True for a
  TRANSFERRED claim on the strength of its grade and a non-empty transfer direction. Report 066's
  hole 2 is therefore closed *where it produces a verdict*, not at its root; `the_guards_that_do_not_hold()`
  now says so precisely rather than describing the hole as fully live.
- `stipulated_inputs` is self-declared. It converts a prose note into a counted field; it does not
  verify the stipulation.
- The census covers CLOSED verdicts only. A PARTIAL resting on an asserted transferred magnitude is
  not caught, and lymphoma L3's history shows the same number was load-bearing for its PARTIAL too.
