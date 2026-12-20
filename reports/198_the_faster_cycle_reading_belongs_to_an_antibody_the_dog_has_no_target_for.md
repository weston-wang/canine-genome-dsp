# Report 198 — The faster cycle reading belongs to an antibody the dog has no target for

**Status:** computationally_predicted (CP-172). Route L6 (sanctuary, lymphoma) remains **OPEN**.
`program_closure_summary()` returns 9 closed / `('L6',)` partial / `()` open → **NOT DURABLE**.

## What report 197 left closed

Report 197 opened two of the three factors in report 133's resident effector rate — the
effector-to-target ratio and the phagocytic-index increment — and found that the published floor
multiplied an inter-tumour worst case by a genetic knockout, a pairing describing no patient. With
the recruitment-competent arm the requirement was met across the whole measured E:T bracket, but at
a margin of **1.0110×**, which falls to **0.9002×** under the margin guard that L6 does not apply.

It left the third factor — the cycle bound `tau` — untouched. This report opens it.

## The whole route turns on one reading

`CycleBound`, report 132's dataclass, offers two readings of the same observation and its own
docstring calls both defensible:

| reading | arithmetic | value | per day |
|---|---|---|---|
| `conservative_days` | one completed cycle per assay | 2 h = 0.083333 d | 12.0 |
| `sequential_days` | `assay_hours / (events - 1)` | 1 h = 0.041667 d | 24.0 |

They differ by exactly **2.0000×**. Report 133 used the conservative one, "the weakest defensible
reading".

Taking the measured marked fraction of 0.24 and inverting report 141's operator for `r`, the
requirement is **0.44413/day** unguarded and **0.49880/day** guarded. Across the full grid of cycle
reading × recruitment arm × effector-to-target end × bar — sixteen corners, all computed, none
asserted:

| reading | arm | E:T | rate/day | vs unguarded | vs guarded |
|---|---|---|---|---|---|
| conservative | Ccr2 null | 0.35299 | 0.33039 | 0.7439× short | 0.6624× short |
| conservative | Ccr2 null | 0.82363 | 0.77092 | 1.7358× | 1.5456× |
| conservative | Ccr2 het | 0.35299 | 0.44900 | **1.0110×** | 0.9002× short |
| conservative | Ccr2 het | 0.82363 | 1.04766 | 2.3589× | 2.1004× |
| **sequential** | Ccr2 null | 0.35299 | 0.66079 | 1.4878× | **1.3248×** |
| **sequential** | Ccr2 null | 0.82363 | 1.54184 | 3.4716× | 3.0911× |
| **sequential** | Ccr2 het | 0.35299 | 0.89800 | 2.0219× | 1.8003× |
| **sequential** | Ccr2 het | 0.82363 | 2.09532 | 4.7178× | 4.2008× |

**On the sequential reading all eight corners clear, including the double-worst** — the genetic
knockout at the worst measured E:T, against the margin-guarded bar, at **1.3248×**. On the
conservative reading five of eight clear and the double-worst fails at 0.6624×.

Eighty-seven reports have hunted for a lever that survives its own worst corner. A factor of two in
`tau` is that lever. So the question is simply: is the faster reading available?

## What Figure 3A actually is

`measured_cycle_bound_days()` cites PMID 36389667 as

> human M0 macrophages, CFSE-labelled B-NHL targets at E:T 1:2, CD20 antibody at 10 ug/mL **with
> CD47 blocked**, 2 h co-culture; Figure 3A shows macrophages having engulfed three target cells

According to PubMed, the figure legend of Zeller et al.,
[*Front Immunol* 2022;13:929339](https://doi.org/10.3389/fimmu.2022.929339) (PMID 36389667,
full text read as PMC9647079) reads, verbatim:

> CFSE-labeled Carnaval cells were incubated with Cell Brite™ Orange labeled human M0 macrophages in
> the presence of rituximab (RTX), CD47-IgGσ **and LILRB1-IgGσ** (E:T cell ratio: 1:2). Shown are
> **three macrophages, having engulfed one or three Carnaval cells, or none**.

Two errors in one provenance string.

**The first is in the programme's favour.** The figure shows three macrophages that engulfed one,
three, or none — not three macrophages each having engulfed three. `events_observed = 3` is one
macrophage's count, which is exactly what the sequential reading needs. The quantity survives the
misdescription.

**The second is load-bearing: the condition is the triple, cited as the double.** LILRB1-IgGσ is
present in the figure and absent from the provenance string. The paper is explicit that this is not
incidental: serial ADCP "occurred in particular when rituximab was combined with CD47 and
anti-LILRB1 antibodies", and LILRB1 blockade "strictly required simultaneous CD47 blockade and the
presence of a tumor targeting CD20 antibody to become effective".

So the 1 h engulf-to-re-arm interval is a property of the **triple**. The platform already knew
this: report 132's `composition_is_measured_not_assumed()` states that "TLR4 repolarisation acts on
`delta_f`; LILRB1 co-blockade acts on repeat engulfment, i.e. on `tau`", and its proposed
perivascular arm is "the caninized anti-CD20 mAb and CD47/SIRPalpha blockade the platform already
holds, **plus LILRB1 co-blockade**". The lever was identified correctly and its source condition was
recorded incorrectly.

## The third member has no canine target

Invariant 2 forbids substituting a human value for a missing canine one. Here the missing thing is
not a value but the **target**. Ensembl's comparative-genomics tables were queried directly for this
report (`rest.ensembl.org/homology/symbol/...`):

- Human `LILRB1` (`ENSG00000104972`) returns **134 homology relations across 43 species**, and
  **zero** `ortholog_one2one` in any of them. Human itself carries **20 within-species paralogs**.
  That is the signature of a lineage-expanded receptor cluster, not a conserved single gene.
- **No Canidae appear at all** — in a table that contains four other carnivores: giant panda
  (`ailuropoda_melanoleuca`), American black bear (`ursus_americanus`), polar bear
  (`ursus_maritimus`) and American mink (`neovison_vison`). The pipeline reaches Carnivora and
  returns nothing for any canid. `target_species=canis_lupus_familiaris` returns `"homologies": []`.
- The dog does have the **family**. Mouse `Pirb`, the rodent functional counterpart, returns four dog
  genes, all many-to-many: `ENSCAFG00845002074`, `ENSCAFG00845002278`, `ENSCAFG00845002306`,
  `ENSCAFG00845002346`. Mouse `Lilrb3` returns **the same four**. Mouse `Lilrb4` returns none. A
  correspondence identical for two different query genes is family-level, not gene-level.

An antibody raised against human LILRB1 therefore has no named canine counterpart to bind, and the
four candidates cannot be reduced to one by homology.

## What this does to the platform

**Report 133's conservative choice is vindicated, and now for a stated reason.** Taking one cycle per
assay discards exactly the serial-engulfment advantage the triple supplies — the advantage a canine
programme cannot have. The arithmetic was right; only the provenance string was wrong. No published
number moves.

**The perivascular arm's third member is not available in dogs.** Report 132 publishes it as a named
member of a strict conjunction ("the arm is the triple or it is nothing"). It must either drop that
member or name which of four genes carries the function. This report records the problem and does not
rewrite the arm.

**Report 197's margin does not improve.** It stands at 1.0110× unguarded, 0.9002× guarded.

**L6 stays OPEN.** `decide_tau_lever_orthology()` returns `route_moved: False`.

Sweeping `tau` across the gap between the two readings at the worst E:T:
`cycle_bound_days__heterozygous__unguarded` is **ROBUSTLY_CLOSED**; the other three are
**PARAMETER_SENSITIVE**. The gap is the finding, not a nuisance.

## Defect class: target orthology

A fourth defect class, after composition (197's arm class), endpoint class (193) and
unit-within-dimension (178): **an arm whose mechanism requires a molecular target whose canine
counterpart is unestablished.** It is exactly what invariant 2 and `canine_onc.orthology` exist to
catch, and it was not caught, because the arm was priced on an effect size rather than on a target.
No detector is built here. A candidate check — every arm naming an antibody target, resolved against
canine orthology — is recorded in LIMITATIONS as named and not built.

## What would settle it

Identify which of the four dog LILR/PIR-family genes encodes an MHC class I-binding inhibitory
receptor on canine macrophages, and whether blocking it promotes serial phagocytosis of canine
lymphoma cells under anti-CD20 plus CD47 blockade. **Four genes, one assay** — and if the answer is
one of them, the route's arithmetic clears every corner, including the double-worst under the margin
guard.

## Direction of this result

It refuses a published arm's third member rather than advancing one. The programme is tighter after
it, not looser. That is the eighty-eighth consecutive report not to close L6, and the first to find
the closing lever and then find it unreachable on the target rather than on the dose, the barrier or
the schedule.

## Limits

Eight, in `what_the_orthology_check_does_not_establish()`. The first is the governing one: Ensembl
reporting no canid is a **database absence, not a demonstrated absence in the animal**, and NCBI's
ortholog table refused automated fetching, so only one database was consulted.
