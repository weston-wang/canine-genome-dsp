# The two verdicts

This package computes two booleans about the same twenty-two cancers at the same commit, and
they are **opposite on all twenty-two rows**. Neither is wrong. They answer different questions,
and the record has called both of them "the verdict", which is the defect this document exists to
fix.

Quote neither number without the question attached.

## Verdict 1 — the registry conjunction. This is the published number.

    from canine_onc.escape.registry import available_cancers, ledgers_for
    all(ledger.is_closed() for c in available_cancers() for ledger in ledgers_for(c))
    # False, for every one of the 22

**Question:** *given the programme a veterinary oncologist would actually give today, and the
canine evidence that exists for it, is every enumerated escape route closed?*

**Answer at this commit:** no, for all 22. 271 routes across 22 cancers and 17 axes:
**43 CLOSED, 63 PARTIAL, 165 OPEN. No cancer is closed today.**

This is the number in the pull request description, in `docs/CANINE_ONC_ESCAPE_STATUS.md`, and in
the public report. **When a reader asks "has this platform cured anything", this is the number that
answers them**, and it is the one any summary of this work must lead with.

Each of the 271 route statuses is a `ClosureStatus` literal written in the disease module, graded
against a cited `Claim`. `ClosureLedger.is_closed()` computes the conjunction over them; it does
not compute the statuses themselves. A reader auditing whether a status is *right* must read the
claim, not run the code.

## Verdict 2 — the computed closure verdict. This is not a claim about today.

    from canine_onc.escape.the_verdict_path_now_carries_the_arm import closure_verdict
    closure_verdict("osteosarcoma")   # True, as for all 22

**Question:** *given a designed programme assembled from this package's arms, including forward
proposals that do not exist, does the simulation traverse any escape route at any seed?*

**Answer at this commit:** no route is traversed, for all 22.

This is **not** a statement that any cancer is closed. It is a statement about an arm set, and the
arm set contains seven FORWARD proposals that appear in **all twenty-two rows identically**
(`the_forward_block_is_identical_in_every_row`). Removing the one that carries the most, the
radiotherapy-primed autologous NK transfer, takes it from 22 to 10.

Report 469 introduced this path with the rule *"on disagreement the computation wins"*. That rule
is about **this path versus the constants that eleven earlier reports published for this path**. It
is not a rule for overriding the registry, which answers a different question and is pinned
separately by test.

## Verdict 3 — the same programme under the hard toxicity gate

Report 480 charges verdict 2's programme for what it costs. A row passes only if it is closed
**and** survivable, and an undetermined cost is not survivable.

**Answer at this commit:** **0 of 22 pass, at every mortality budget from 5% to one in three.** All
twenty-two are `CLOSED_BUT_COST_UNDETERMINED`, because no canine grade ≥ 3 toxicity series exists
for any of the seven forward arms every row depends on. That is a third category and it is not a
synonym for OPEN.

## The one-line form, for any summary

> 43 of 271 escape routes are closed and **no cancer is closed today** (registry, today's care).
> A designed programme closes all 22 in simulation, and 0 of 22 survive a hard toxicity gate,
> because the arms it closes on have never been given to a dog.

## Why this document exists

Report 466 found an arm that was built, graded, tested, and absent from every verdict. Report 469
found the same defect one layer up: reports quoting a constant instead of running the computation.
Report 480 found it a third time, in the toxicity model. The common cause is a package with more
than one thing called "the verdict" and no statement of which question each answers. This is that
statement.
