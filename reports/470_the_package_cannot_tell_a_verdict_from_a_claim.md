# Report 470 — The detector that would have caught it, and what it finds about everything else

**Claim level:** completed (a source-structure audit of this package). Nothing here is about dogs.

## Why this exists

Report 469 repaired three reports that published closures as named constants whose tests checked
those constants, while the arithmetic ran outside the package. Repairing three instances is not the
same as being able to find the fourth, and `LIMITATIONS.md` said so plainly: this package pins
constant shape, name collision, duplicate ownership, bound declaration, prose literals and citation
fidelity, and **not one of those detectors asks whether a reported number was computed by the code
that ships.** This is that detector.

## The name test was tried and rejected, on measurement

The obvious detector reads key names and flags the ones that sound like verdicts. It does not
survive contact with this package:

| | count |
|---|---|
| boolean keys matching a closure vocabulary | **150** |
| of those, asserted **False** — refusals to claim closure | **58** |
| of those, asserted **True** | 92 |

The 58 are first-class negative results under AGENTS.md, not defects. Worse, among the 92 the names
include `cleared_is_not_closed`, `neither_qualification_closes_l6`,
`sub_bar_closure_is_structurally_refused` and `the_nine_closed_claim_is_weaker_after_this` — caveats,
method statements and negative findings phrased as affirmative sentences. This package's convention
is to **name a finding as a sentence, negations included**, so a name-based detector reads each of
those as a closure claim and is wrong every time. A detector that miscounts toward alarm is not
conservative; it is one nobody reads.

## What is tested instead

A structural question with no vocabulary in it: **does the module that reports a boolean ever call
any of this package's decision machinery** — `derived_route_status`, `simulate_program`,
`closure_verdict`, `state_kill_per_day`, `two_by_two_expm`, `growth_bar_for`, `bounded_bar_for`,
`decide`, or a `ClosureLedger` and its verdict readers `is_closed` / `conjunction`?

## The census

| | count |
|---|---|
| modules reporting booleans | **283** |
| that call the decision machinery | **48** |
| that call none of it | **235** |
| booleans from computing modules | 209 |
| **booleans from modules that compute nothing** | **1,764** |

**This does not say 1,764 statements are false.** Most are honest notes of limitation or method —
"the potencies are still modelled", "no canine series exists" — and belong in a returned dict. It
says something narrower and worse: **the repository offers no way to tell, by inspection, which of
its reported booleans were computed by the code that ships.**

Reports 466, 469 and 470 are one defect at three scales: an unwired **arm**, an unwired
**construction**, and now the finding that most reported booleans sit in modules that never reach
the decision path at all.

## The detector's own key set was wrong, and a test caught it

It first keyed on `ClosureLedger.decide`. That method does not exist — the ledger's verdict readers
are `is_closed` and `conjunction`, and `decide` is a module-level function in `derived_closure`. A
detector keyed on a method nobody calls would have counted every ledger-using module as computing
nothing. Correcting it moved the census from 40 computing modules to **48**, and from 1,791 flagged
booleans to **1,764** — so **the error ran toward alarm**, the direction this report warns about.
Recorded rather than quietly fixed.

## Limits

It reads imports and calls **syntactically**, so a decision reached through an alias, a stored
callable or a cross-module helper is invisible and counts as non-computing. It cannot see whether a
computation that *is* called actually determines the reported value. It says nothing about whether a
number is right. And **it flags itself**, correctly: this module audits source structure and decides
no disease.

## The pin is one-sided, and report 471 is why

The census was first pinned on its totals. Report 471 — the very next module written — broke that
pin by reporting three booleans, and the break was spurious: 471 calls `growth_bar_for`, so it
joined the **computing** side, and the numbers that matter did not move.

| | before 471 | after 471 |
|---|---|---|
| modules reporting booleans | 283 | 284 |
| that compute | 48 | **49** |
| that compute nothing | 235 | **235** |
| booleans from non-computing modules | 1,764 | **1,764** |

Pinning totals would make this test a maintenance chore that grows with every module and enforces
nothing. The pin is now **one-sided**: `modules_that_compute_nothing` and
`booleans_from_non_computing_modules` may not grow, while the totals are checked only for internal
consistency. A new module may report verdicts — but only if it reaches the decision path.

The detector caught the next module added, which is the point, and the first thing it taught was
that its own pin was built wrong.
