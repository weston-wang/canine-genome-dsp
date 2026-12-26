# Report 408 — The route was never canine practice. The mechanism is duty.

**Status:** completed. **Routes closed: 0. Arms added to any catalogue: 0.** Corrects report 407, one commit old, **before** any catalogue was changed on its strength.

## What report 407 got wrong

It called lymphoma's open row *"short of an entry, not a mechanism,"* on the grounds that intrathecal cytarabine is established practice for canine CNS lymphoma. **The first half is wrong.**

According to PubMed, there is **no canine clinical series of intrathecal cytarabine**. A search pairing drug, route and species returns a single record — a **1973 study of CNS leukaemia in human children and adults**, in which dogs and monkeys appear only as pharmacology models ([DOI](https://doi.org/10.1002/1097-0142(197310)32:4%3C744::aid-cncr2820320402%3E3.0.co;2-j)). That is a human result with a canine assay attached: **precisely the substitution invariant 2 forbids**, and I was one commit from acting on it.

## What canine practice actually is

The same drug, a different mechanism — **systemic cytarabine constant rate infusion** in dogs with marrow or CNS lymphoma involvement, reported to improve outcomes in combination chemotherapy; 26 dogs on a modified CEOP protocol with a single cytarabine infusion ([DOI](https://doi.org/10.1111/avj.12895)).

The toxicity is not incidental to the claim: **65.3% gastrointestinal toxicity, 19.2% grade III/IV, 19.2% hospitalised**, five dogs delayed.

## So the mechanism is duty, not route

Cytarabine reaches the compartment in dogs **not because it is injected there but because it is infused for long enough.** That is the sibling branch's own distinction — a route can be wrong about the barrier, the geometry, or the **duration**, and duty *"is the term that killed every local route in this analysis."*

The two are not interchangeable in the model. A compartment route is priced by access near unity for the dose given; a duty cycle is a smaller access sustained over a longer exposure — and **this engine has no exposure-duration term at all.** Recorded as a modelling gap, not papered over.

## The surviving closures do not need the arm

Ablation rather than assumption:

| disease | corrected | without its compartment arm |
|---|---|---|
| `cns_tumour` | 0 open | **without stereotactic intracranial radiation → 7 open**; without intrathecal cytarabine → **0 open** |
| `leukemia` | 0 open | without total-body irradiation → **7 open** |

**Both surviving closures rest on radiation** — unambiguous about where it is delivered, and established canine practice. **The ungrounded arm is load-bearing for nothing.** That was worth checking rather than assuming.

## Consequence

No arm is added to the lymphoma catalogue. **The row stays open.** Its forward path is now a duty-cycle question with a measurable answer — a CSF exposure measurement in dogs under constant rate infusion — rather than a route asserted from a human paper.

## A pattern worth recording

This is the **third consecutive correction** in this arc where checking the primary source killed the convenient reading: 405 withdrew 404's premise claim, 407 withdrew the oral-penetrance shortcut, 408 withdraws 407's route claim. **Every one ran in the direction of closure.** That is a systematic bias in how this project generates candidate closures, not three unrelated slips — and it is the reason the simulation decides and the prose does not.

## Limitations

Absence of a canine intrathecal series is absence found by one search strategy; a textbook or proceeding outside this index could describe the practice, and this report claims only that the indexed literature does not support it. The duty-cycle account of cytarabine's canine CNS activity is inference from the chosen route of administration, not a measured exposure.
