# Report 404 — The sibling branch closed the last row. It was right about the kind of target; its premise is what fails.

**Status:** completed (computational). **Routes closed by this report: 0 — the closure is conditional on one assay.**

## The instruction, and what following it found

Read the other branch carefully, because it closed everything. It did. The
mechanism is credited to `claude/canine-hs-analysis-graft`,
`src/canine_dsp/core/breed_wide_durability.py`.

Its argument is the best argument in either branch:

> *"Every previous agent attacked a PATHWAY, and `catalogue.ESCAPES` is a list of
> ways to reroute around a pathway. **A synthetic-lethal agent attacks a
> GENOTYPE.** The tumour cannot reroute around having deleted MTAP — escaping
> would require re-acquiring a homozygously deleted locus, which is a reversal
> rather than a mutation."*

MTAP loss raises intracellular MTA; MTA partially inhibits PRMT5; an
MTA-cooperative PRMT5 inhibitor binds PRMT5 *together with* MTA and is therefore
active where MTA is high — in MTAP-deleted cells and effectively nowhere else.

## It reproduces here, at this branch's harsher bar

The sibling branch runs at 0.055/day; report 403 refused that figure as an
assumed constant. Tested instead at this branch's derived **0.19/day**, added to
the shipped twelve-arm set:

| | |
|---|---|
| arm added at the branch's **most conservative** swept access (0.30) | **6 open → 0** |
| stability | unchanged at 64, 128, 256 draws |
| required CNS access | **0.0394–0.0395** |
| required potency | **0.0197/day — 13% of the assumed 0.15** |

## What does the work is the argument, not the potency

Reverting one property at a time:

| property reverted | open routes |
|---|---|
| *(none — full synthetic-lethal profile)* | **0** |
| `defeated_by_plasticity = True` | 6 |
| `defeated_by_chemo_resistance = True` | 6 |
| `cns_access = 0.021` (report 403's ported measurement) | 6 |
| `adherent_retention = 0.0` | 6 |
| `quiescent_retention = 0.0` (division-gated) | **0** |
| `defeated_by_antigen_loss = True` | **0** |

The row was never held open by a potency deficit. It was held open by the absence
of an agent the surviving state **cannot reroute around**.

## The pathway-directed alternative fails — the load-bearing negative

A CDK4/6 inhibitor looked better grounded, because the biomarker is measured *in
this disease in this species*: canine HS lines carry CDKN2A down-regulated with
**Rb preserved**, and palbociclib inhibited growth in those lines **and in a
xenograft** (PMID 35278028); a review names the class as promising (PMID 38867335).

| | open routes |
|---|---|
| CDK4/6, division-gated, `defeated_by_plasticity = False` | 0 |
| CDK4/6, division-gated, **`defeated_by_plasticity = True`** | **6** |

**Rb loss is the canonical CDK4/6-inhibitor escape**, so `True` is the honest
setting — and under it the arm closes nothing. A pathway-directed agent with
*better* canine evidence fails; a genotype-directed agent with *worse* canine
evidence succeeds. That is the sibling branch's thesis confirmed from the other side.

## Is the forward path buildable? Yes — better than the branch documented

| compound | evidence |
|---|---|
| **AMG 193** (PMID 39293516) | first-in-human phase I, **authors' own word: CNS-penetrant**; 80 patients; MTD 1200 mg o.d.; **ORR 21.4%** across eight tumour types; **complete intratumoral PRMT5 inhibition confirmed in paired MTAP-deleted biopsies** ≥480 mg; no clinically significant myelosuppression |
| **MRTX1719** (PMID 37552839) | >70-fold MTAP-del selectivity; objective responses in MTAP-deleted melanoma, mesothelioma, NSCLC, MPNST |
| **BMS-986504** (PMID 40694535) | active in MTAP-deleted patients without earlier PRMT5-inhibitor toxicity |

Homozygous MTAP deletion occurs in ~10–15% of human solid tumours. This is a
dosed, biopsy-confirmed, CNS-penetrant drug class. **What is missing is not the drug.**

The branch's supporting arms are also real: hydroxychloroquine has a *canine*
phase I; gilvetmab is a caninized anti-PD-1; liposomal clodronate, statins and
radiation are routine. The branch also **retracted its own one unbuildable
component** — a P-gp/BCRP co-dose "no dog has ever been given" — which is a point
in its favour.

## What does not survive verification: the premise

The branch asserts CDKN2A/B + MTAP deletion as "the most recurrent genomic
aberration in canine histiocytic sarcoma." The verifiable canine literature says
something materially different:

- loci predisposing to HS lie **near** MTAP/CDKN2A, but **no causative coding variant has been identified** (PMID 36292578);
- the refined CDKN2A risk locus is attributed to **regulatory variants in non-coding regions and methylation**, linked to risk haplotypes (PMID 33793571);
- CDKN2A is **down-regulated** in canine histiocytic lines (PMID 35278028) — an expression finding, not homozygous co-deletion;
- **no variant appears specifically causal** (PMID 38867335).

**A germline regulatory risk haplotype does not raise intracellular MTA. Neither
does reduced CDKN2A expression.** The MTA-cooperative mechanism needs MTAP itself
absent from the tumour cell, and none of the above establishes that.
Methylation-silenced MTAP might suffice and is not demonstrated.

## Where the row now stands

**If** canine HS carries homozygous MTAP loss, the row closes on a clinical-stage
CNS-penetrant class at 13% of its assumed potency. **If it does not**, the class
is inert here and the row stays open.

The deciding test is **MTAP immunohistochemistry on canine histiocytic sarcoma
tissue** — a standard surrogate for homozygous deletion in human pathology. The
sibling branch called it "a single stain on tissue that may already be in a
freezer… the cheapest decisive test in this entire project." It is right.

Report 402 left this row needing 0.0033/day of unmeasured intraparenchymal kill —
a quantity with no path to evidence. It now needs **a named genomic fact with a
standard assay and three dosed drugs behind it.** That is a materially better
place to be open in, and it is still open.

> **Corrected by report 405.** The section above headed "what does not survive
> verification: the premise" is **withdrawn in its central claim**. Somatic
> deletion of the CDKN2A/B-containing region IS established in canine histiocytic
> sarcoma — 62.8% of 104 cases by array CGH, LOH in all 46 cases tested, and
> FISH-confirmed homozygous deletion in two (PMID 21615919). This report reached
> the opposite conclusion from four papers that are all about *predisposition*,
> having missed the somatic copy-number study — which is the paper the sibling
> branch's "104 cases" actually referred to. What remains unestablished is
> **MTAP-specific** loss at sub-megabase resolution, the array being 1 Mb and the
> MTAP–CDKN2A spacing ~0.1 Mb. Report 405 also strengthens this report's CDK4/6
> negative from argument to measurement: RB1 is deleted in 55.8% of canine HS and
> 83.3% of flat-coated retriever cases.
