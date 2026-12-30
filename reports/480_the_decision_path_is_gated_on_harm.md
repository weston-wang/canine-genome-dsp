# Report 480 — the toxicity budget becomes a gate, and nothing passes it

## The defect

`treatment_harm` is imported by two source modules, `modality_toxicity_catalogue` and
`the_cure_is_priced_for_every_open_route`, and by **zero decision modules**. `closure_verdict` takes
arms, a growth bar, draws and seeds, and no harm term. Its own module docstring says so:

> The transplant route also remains closed against relapse only, since this lattice charges no
> procedural mortality.

Report 471 enumerated *the programme killing the patient* as a route and decided it against one
intervention per row. Report 479 composed harm across modalities for every open route. Neither reaches a
verdict. So the package could report a closure bought with the dog's life, and for the allogeneic-graft
rows it did.

This is report 466's defect for the third time — **built, graded, tested, absent from the decision** — and
it is recorded as instance 3 rather than as a discovery. Instance 1 was the antigen-independent arm that
had one caller against its sibling's twenty-six. Instance 2 was eleven reports publishing a constant where
the computation lived in a scratchpad.

## The gate

A row passes iff **both** conjuncts hold:

1. `closure_verdict(disease)` is True: no escape route is traversed at any of five seeds.
2. The programme that produced that verdict is **survivable**: its composed treatment-caused mortality is
   determined from cited canine rates **and** falls below a stated budget.

Both are booleans, so the gate is a conjunction and invariant 7 is intact. `TREATMENT_MORTALITY_BUDGET`
is a **parameter**, not a measurement — no canine series establishes an acceptable treatment-caused
mortality and inventing one would be the fabrication invariant 1 forbids — so it is swept and the count is
reported at every value.

**An undetermined cost is a failure of conjunct 2, not an absence of evidence against it.** `compose_harm`
returns `mortality=None` when any modality has an unpriced organ. Report 479's convention was to report
that as undetermined, which is right for a table of costs. For a gate it is wrong: *"nobody has measured
what this costs"* is not a licence to give it.

## Result

| | |
|---|---|
| Rows closed before the gate | **22 of 22** |
| Rows passing the gate, budget 0.05 | **0** |
| Rows passing, budget 0.10 | **0** |
| Rows passing, budget 0.20 | **0** |
| Rows passing, budget 1/3 (the reference branches' figure) | **0** |
| Rows with a determined cost | **0** |
| Verdict for all 22 | `CLOSED_BUT_COST_UNDETERMINED` |

The budget is not what decides it; `the_budget_is_not_what_decides_it` asserts the count is identical
across the sweep.

## Why it is structural, not a toxicity finding

`the_forward_block_is_identical_in_every_row` measures the cause. Of 71 distinct arms across the
twenty-two decided sets, **seven appear in every single row, and every one of the seven is a FORWARD
proposal**:

- FORWARD CNS-penetrant small molecule
- FORWARD autophagy blocker (hydroxychloroquine analogue)
- FORWARD canine GPX4 inhibitor (ferroptosis inducer)
- FORWARD non-substrate cytotoxic
- FORWARD quadruple checkpoint blockade
- FORWARD radiotherapy-primed autologous NK transfer
- FORWARD triple adhesion blocker

None has a canine grade ≥ 3 toxicity series, because none has been given to a dog. Reports 472–475
de-templated the **route universes**; the **arm sets** were never audited for the same defect and carry it.
A closure every row shares cannot discriminate between rows, which is report 458's shape — *"the four are
one finding reported four times"* — one layer up.

## What one arm carries

`what_rests_on_the_adoptive_transfer_arm` recomputes rather than quotes.

| | rows closed of 22 |
|---|---|
| As shipped | **22** |
| With the adoptive-transfer arm removed | **10** |
| ×0.90 potency (0.0855/day) | 20 |
| ×0.80 (0.0760/day) | 19 |
| ×0.75 (0.0713/day) | 19 |
| ×0.50 (0.0475/day) | 14 |
| ×0.25 (0.0238/day) | 14 |
| `quiescent_retention` 1.00 → 0.50 | 22 |
| `defeated_by_antigen_loss` False → True | 22 |
| `adherent_retention` 0.95 → 0.50 | 18 |
| `cns_access` 0.25 → 0.05 | 14 |
| `defeated_by_chemo_resistance` False → True | **11** |
| `defeated_by_plasticity` False → True | **11** |

One arm carries twelve of twenty-two rows. Its 0.095/day is MODELLED from an in-vitro ceiling at a
favourable effector:target ratio in **ten uncontrolled dogs** (PMID:29254507, five of ten metastasis-free
at six months, no concurrent control), consistent with report 463's finding that not one load-bearing
per-day rate in this package is measured in a dog.

The two flags that carry eleven rows each are mechanistically defensible — an adoptive cell is not an
efflux substrate, and lineage plasticity does not remove the stress ligands NK cells read — and that is
the point. **`Grade`, `Provenance` and `Claim` apply to rates, not to booleans.** An arm whose five
resistance flags all read *not defeated* is structurally unable to fail, and no part of this package grades
that.

The missing-self claim, the strongest antigen-independence argument in the package, turns out **not** to be
load-bearing: flipping `defeated_by_antigen_loss` changes nothing.

## The two verdicts

`docs/THE_TWO_VERDICTS.md` is new and states which of this branch's two opposite booleans answers which
question, and that the registry conjunction — 43 CLOSED / 63 PARTIAL / 165 OPEN, **no cancer closed
today** — is the published number. Report 469's rule *"on disagreement the computation wins"* is about that
path versus the constants eleven reports published **for that path**, not a rule for overriding the
registry. The record had been calling two opposite booleans by one name, which is the common cause behind
all three instances of the built-and-never-wired defect.

## What would move the gate

A canine grade ≥ 3 toxicity series for any of the seven forward arms, entered in `MODALITY_TOXICITY` by
the same curve inversion every other entry uses. Nothing here needs a new model. Limits are in
`what_the_gate_does_not_establish` and in `LIMITATIONS.md`.
