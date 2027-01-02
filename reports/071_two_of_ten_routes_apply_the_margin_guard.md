# Report 071 — Two of ten routes apply the margin guard (and a correction to 070)

**Status:** completed (consistency audit; carries a correction)
**Module:** `canine_onc.escape.guard_consistency`
**Date:** 2026-12-18

## The correction first

Report 070 asserted that *"L6, L8 and L10 all test against `bar*(1+MARGIN_GUARD)` or
discount the bar by it."* **That was wrong about L6.**

`_decide_l6`'s closure test is `min_penetration(k, _bar()) <= phi_delivered`. `_bar()`
carries no guard, and `min_penetration` returns `bar/systemic`. L6 tests against the
bare bar.

The error was made the same way these audits keep finding: **by reading the requirement
text, which discusses margins, instead of the predicate, which applies none.** That is
the identical substitution of description for mechanism that reports 067–070 each
caught in the code they were auditing. It is corrected in `l5_burden_scale` (module and
ledger output), `_decide_l5`'s note, report 070, `LIMITATIONS.md`,
`docs/CANINE_ONC_ESCAPE_STATUS.md` and `RESEARCH_STATUS.json`.

To stop it recurring, this module does not *state* which routes apply the guard. It
**parses `lymphoma_closure_program` with string literals excluded**, so prose about the
guard can never again be counted as use of it, and a test pins the resulting list.

## The finding

| route | applies guard in code | mentions it in prose |
|---|---|---|
| L1 | — | — |
| L2 | — | 1 |
| L3 | — | — |
| L4 | — | — |
| L5 | — | 2 |
| L6 | — | — |
| L7 | — | — |
| **L8** | **yes** (`_clears_with_margin`) | — |
| L9 | — | — |
| **L10** | **yes** (`bar/(1+G)`) | 2 |

**Two of ten routes apply `MARGIN_GUARD` in executable code.** The conjunction is graded
against two different bars depending on the route, with no stated reason for the split.

And the part that makes this more than tidiness:

> **Every one of the CLOSED cells — L1, L2 and L9 — was decided against the bare bar,
> the weaker of the two standards.**

Those are exactly the three cells the conjunction treats as settled.

## The two bars, and two forms of the guard

| | per day |
|---|---|
| bare bar | 0.090000 |
| guarded (L8: `value > bar·(1+G)`) | 0.099000 |
| discounted (L10: `floor < bar/(1+G)`) | 0.081818 |

L8 multiplies the bar and L10 divides it. These are **not the same test** — they demand
0.099000/day and 0.081818/day respectively — but both are conservative relative to the
bare bar, in opposite directions appropriate to what each quantity measures: a kill rate
that must *exceed* something, versus a residual growth rate that must fall *under* it.
That part is coherent.

A route tested bare is held to a **weaker** standard, so the eight unguarded routes are
the permissive ones.

## What this report does not claim

**Not** that the eight unguarded routes are wrongly decided. Applying the guard
uniformly is a modelling decision with real content:

- `MARGIN_GUARD` is itself an assumed 10%, with no canine grounding.
- It is not obvious that an antigen-loss route and a metabolic route should carry the
  same margin — the sources of uncertainty differ.
- Some of the eight (L3, L4) are already PARTIAL or OPEN for reasons no margin affects.

The claim is narrower and, I think, undeniable: **the split is undocumented, and a
reader cannot tell from a route's status which bar it was judged against.** Two routes'
`CLOSED` verdicts currently mean different things.

## Recommendation

State the guard policy per route in the module docstring, whichever way it is settled. A
uniform guard is defensible and so is a per-route one. An undocumented mixture is not.

## Verdict

No route moves. **3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN
(L4)** → **NOT DURABLE**.

This closes the lymphoma route sweep: all ten routes have now been audited under the
collapse-and-stratification lens (057–065 for L3/L4, 067 L10, 068 L6, 069 L8, 070 L5,
071 cross-route). L7 was already repriced distributionally by report 056 and is the one
route the lens found nothing new in — its sweep varies the quantity that genuinely
varies between dogs, which is what the other four were failing to do.

## Limitations

- The audit detects the guard by name (`MARGIN_GUARD`, `_clears_with_margin`). A route
  that hard-coded `0.099` or `1.1 *` would read as unguarded. No route currently does,
  but the detector is syntactic, not semantic.
- It covers the ten lymphoma decision functions only. The other 21 diseases' ledgers are
  not audited for guard use here.
- Whether a guard *should* apply per route is left open, as above.
