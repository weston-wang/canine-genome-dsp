# Report 485 — the universe of 22 has no recorded selection rule

Asked directly: how were these 22 cancers selected? Answered from the commit record and the
catalogue rather than by inference. **There is no stated inclusion criterion, no incidence
threshold, and no cited epidemiological survey anywhere in the repository.**

This matters because CLAUDE.md rule 9 is about exactly this: *a result is only as complete as the
candidate universe it searched.* Every verdict this package produces is scoped to these 22, and
the scope itself was never derived.

## What the record says

**The eight "common" cancers are, item for item, one early ranking table.**
`reports/001_phase0_epidemiology.md` scored cancers on six axes — incidence, mortality
contribution, treatment limitations, unmet need, molecular-dataset availability, and potential for
improvement — in order to choose **one** Phase-1 anchor, which became lymphoma. Its table listed
eight cancers and described itself as *"evidence-weighted, not a fixed list"*:

> Lymphoma · Mast cell tumour · Hemangiosarcoma · Osteosarcoma · Melanoma (oral) ·
> Mammary carcinoma · Soft-tissue sarcoma · Urothelial carcinoma

`CANCER_CATALOG.json`'s eight `category: common` entries are that set exactly, with nothing added
or dropped. **A list assembled to pick a starting point was later reused as a universe.** The six
axes were applied to *rank* those eight, never to decide which cancers belonged in the set.

**The fourteen "uncommon" cancers have no recorded derivation.** All 22 arrived in a single commit
(`e2f66a1`), not grown one at a time as the work proceeded, under one justification: *"per the
mission's comprehensive epidemiological/molecular review."* No such review exists in the
repository. The escape-closure work then rolled across the set over the following commits
(`0ef279c`, `404e4ab`, `f849741`, `9a2ba1e`), but it extended an already-fixed list.

**The catalogue states no rule.** Its `category_legend` reads, in full:

| category | definition |
|---|---|
| `common` | "frequently diagnosed in dogs" |
| `uncommon` | "less frequent but clinically or biologically significant" |

No threshold, no denominator, no source. Searching the whole catalogue for `incidence`,
`prevalence`, `selection`, `inclusion` and `survey` returns **zero hits**. Each profile carries a
prose `epidemiology` sentence; not one carries a number.

So the universe is one model's judgement, recorded as a curated list. That is a defensible way to
start and an undefensible thing to leave unlabelled, because every downstream claim inherits it.

## Checked against population registries

The list is good but not complete. Against actual canine cancer registries:

| missing | evidence |
|---|---|
| **Squamous cell carcinoma other than oral** | SCC is 1.95% of 63,214 tumours in the Swiss registry (PMID:27406312). The catalogue carries `oral_squamous_cell_carcinoma` only; cutaneous and digital SCC, the bulk of it, is absent. |
| **Testicular tumours** | The Norwegian canine cancer project (PMID:19385278, n=14,401) found testicular neoplasia **more** frequent in dogs than in humans. Absent. |
| **Perianal / hepatoid gland tumours** | Adenoma/adenocarcinoma is the single most frequent diagnosis in the Swiss registry at **18.09%**. The catalogue covers specific members (mammary, thyroid, anal sac, gastrointestinal, pulmonary) but not this large remainder. |
| **Prostatic carcinoma** | Absent. The Norwegian data report prostatic malignancy as *less* common in dogs than in humans, so this omission is defensible — recorded for completeness, not as a defect. |

The benign leaders in the skin registries — lipoma 12.47%, hair follicle tumours 12.34%,
histiocytoma 12.10% (PMID:30131007, n=11,740) — are reasonably out of scope **if** the universe is
meant to be malignancies. The record never says it is.

**That is the actual defect.** Not that four tumour types are missing, but that with no stated
inclusion rule there is nothing against which an omission can be called an omission. The fix is
one paragraph in the catalogue: say what the universe is meant to cover (malignant,
naturally-occurring, canine, of some stated burden or interest), name the source, and then the
list becomes checkable by anyone, including by its own tests.

## What this does and does not change

It changes no verdict. The 22 rows are scored as they are scored, and the published
43 CLOSED / 63 PARTIAL / 165 OPEN stands. What it changes is the **scope sentence** that should
accompany that figure: not "no canine cancer is durable today" but "none of these 22 is, and these
22 were chosen without a recorded rule."

Sources via PubMed: PMID:27406312 `10.1016/j.jcpa.2016.05.011`; PMID:30131007
`10.1177/0300985818789466`; PMID:28659149 `10.1186/s12917-017-1126-0`; PMID:19385278
`10.1111/j.1600-0463.2008.125m2.x`.
