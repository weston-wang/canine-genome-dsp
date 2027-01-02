# Report 309 — the aggregate table hid its own buildability evidence

A reporting defect, found by being asked a direct question: are the forward paths real, or
vaporware?

## What was wrong

`forward_paths_for_disease` dispatched to three hand-built modules (`_hand_worked`) and, for the
other nineteen diseases, returned a hard-coded literal:

```python
"closable_now": [],  # taxonomy-level: arm exists with precedent, but not a deployable now
```

So an arm whose components are **licensed for canine use today** was reported as merely
buildable. Meanwhile **21 per-disease forward modules existed** — the upgrade pass built them —
each carrying real `exists_today=True` arms. The table read three of them.

The clean demonstration is agasaca: its own module grades L1–L9 `closable_now`, while the table
graded the **same routes** `real_path`.

| | closable_now | real_path |
|---|---:|---:|
| table, before | 6 | 171 |
| per-disease modules | **141** | **36** |

This is the defect report 296 repaired for `no_path` — "the bucket could never receive a member"
— sitting in the neighbouring literal, with report 296's own comment two lines above it. It erred
*conservatively*, which is why no detector caught it and why it survived the corner-picking audit:
it understated the programme's evidence rather than overstating it.

## The fix

`_per_disease_result` reads each disease's own module. `no_path` stays DERIVED per report 296 and
is never read from the module as a literal. Two downstream sites counted L6 as buildable only in
`real_path`, which was equivalent while `closable_now` was always empty and would now read the
upgrade as the loss of twelve forward paths; both now count either bucket.

## What this does and does not say

It does not promote any route to CLOSED, and the escape tally is untouched: **11 closed, 1
partial**. It changes how buildable the forward arms are *reported* to be, not whether any route
closes.

The arms are real. Spot-checked against PubMed: toceranib/Palladia from a 145-dog
placebo-controlled randomised trial (ORR 42.8%); the Oncept tyrosinase DNA vaccine from 111 dogs;
inhaled liposomal IL-2 with complete regressions stable past 12 and 20 months; losartan +
toceranib at 50% clinical benefit in 28 dogs with lung-metastatic osteosarcoma.

What remains modelled is the **combination's aggregate per-day kill**. Each component is licensed
and precedented; nobody has run toceranib + losartan + inhaled IL-2 + L-MTP-PE together and
measured a per-day kill. The code's own provenance note says exactly this, and the margins are
narrow — net 0.01–0.03/day for 16 of 19 diseases, with leukemia an appropriate outlier at 0.07.
That is the honest line between "buildable today" and "demonstrated".
