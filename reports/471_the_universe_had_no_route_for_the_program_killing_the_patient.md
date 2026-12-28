# Report 471 — Procedural mortality was never a route

**Claim level:** computationally_predicted. Nothing here is an observation in a dog.

## The gap

Every route in this package's 22 universes describes a way the **tumour** escapes: efflux, antigen
loss, persistence, niche protection, metabolic plasticity, sanctuary. **Not one describes the
program killing the patient.**

The durability question this platform answers — "will this program hold" — plainly includes whether
the animal survives the intervention. So the universe was incomplete in a direction no enumeration
audit would catch: **a missing route is invisible to a completeness check run against a taxonomy of
tumour escape.**

Report 468 made the gap load-bearing. It closed the last row with an allogeneic marrow graft
carrying transplant-related mortality of **7–55%** by era, and said in its own docstring that the
lattice charges none of it — so the row was closed against *relapse* and not against dying of the
procedure. **Carrying a cost in prose is not deciding it.**

## The rule is a bound, not odds

AGENTS.md forbids answering durability with a probability, so "45% survive, so it is probably fine"
is unavailable — and would be a poor argument anyway. The route is decided by comparing bounds.

Each row's growth bar already encodes a lethal window, since the bar is
`LETHAL_BURDEN_UPPER_BOUND_LOGS × ln(10) / window`. The window inverts out exactly:

| row | anchor window | inverted |
|---|---|---|
| lymphoma | 50.0 d | **50.0 d** |
| hemangiosarcoma | 48.7 d | 50.0 d (bar rounds to 0.09) |
| histiocytic sarcoma | 24.0 d | **23.7 d** |

An intervention with worst-case procedural mortality `m` is justified against a disease whose lethal
window is `w` only if its survivors live past the window the disease would have killed them in — that
is, only if it delivers a median of at least **`w / (1 − m)`**, the **break-even tail**. This invents
nothing: `m` is owned by report 468, `w` is the bar the row was already decided against.

## What it finds

The route closes for all 22 rows, **but by two different mechanisms, and the difference is the
result.**

**Twenty rows** close on report 338's antigen-independent arm, whose canine clinical safety is
**measured**. According to PubMed, Razmara 2024 reports two first-in-dog adoptive transfer trials
with **no serious adverse events** ([DOI](https://doi.org/10.1136/jitc-2023-007963)), and Canter 2017
reports its first-in-dog trial without dose-limiting toxicity
([DOI](https://doi.org/10.1186/s40425-017-0305-7)). For those rows the route closes on **real canine
data** — this package's strongest evidence class, and a rare one in it.

**Two rows — leukemia and histiocytic sarcoma** — close only with the allogeneic replacement arm, so
the 7–55% applies. Their break-even tails are **83 days** and **53 days**. Neither is established by
a canine *survival* series; under AGENTS.md "not demonstrated in dogs" is not itself a gap, so the
test is whether a rigorous argument clears the bar. It does, narrowly: Georges 2003 establishes
**sustained engraftment** in DLA-matched canine allogeneic marrow transplant, and a dog with
sustained engraftment is by construction alive past the engraftment window, which exceeds both
tails. **The route closes on an entailment of engraftment, not a measured tail.**

## Why the margin is the point

Histiocytic sarcoma needs only 53 days to break even, and it needs so little **precisely because the
disease kills in 24**. The mortality is justified by the lethality, so the justification is specific
to that presentation and does not travel.

Report 467's localised splenic cohort is the test. Median survival 427 d puts its bar near 0.01/day,
its window near 450 d, and its break-even tail at **about 1,000 days**. The same 55% mortality would
**not** be justified there. **Had the row needing replacement been the localised presentation rather
than the haemophagocytic one, this route would be OPEN.** A rule that closed every row regardless of
the disease would be worth nothing.

## Two wrong detectors, recorded

Both failures were the house error, in the subject this report is about.

1. The first keyed on whether report 469's wiring **added** a replacement arm. It **missed
   leukemia**, whose graft arm is baked into its registered set — so a row closed by a 7–55%
   mortality intervention read as carrying none.
2. The second matched graft words against the arm's name **and source**, and fired on **all 22**.
   Two causes: "allogeneic" names allogeneic **NK transfer** (measured safe) *and* allogeneic
   **marrow transplant** (7–55%) — one word, two interventions; and `FORWARD triple adhesion blocker`
   matched because its source **cites** transplant literature (AMD3100 mobilisation) while the arm is
   a CXCR4 antagonist. **A citation to a field is not membership of it.**

Matching the **name alone** survives both: a graft names itself a graft.

## Limits

The 7–55% spans eras, and the high end is early practice. No canine histiocytic sarcoma transplant
series exists, so that row's break-even is met by an argument about engraftment, not observed
survival. The window inversion assumes the bar was set from a **median** — true for the three
anchored rows, an assumption for the other nineteen on the default bar. **Morbidity short of death —
graft-versus-host disease, infection, transfusion dependence — is not a route here and is not
decided.** And mortality is charged only where an arm's published source reports it; an arm whose
source is silent is treated as silent, **not as safe**.
