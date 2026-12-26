# Report 306 — The wrong question and the wrong arm

## What prompted this

Report 305 closed 8 of the 12 open routes and left 4 unresolved: nasal on the relaxed bar
only, CNS open on the arm, and leukemia and insulinoma as searched negatives. That looked
like a floor set by missing canine data. It was not. Two of the three genuinely unclosed
routes closed on re-examination, and neither needed a new measurement, a model, or a change
to the closure bar.

## Finding 1 — Reports 304 and 305 asked the wrong question

Every one of these routes is an L4 route, and an L4 route's premise is:

> an unknown driver or resistance mutation defeats a **targeted** agent.

Reports 304 and 305 tested that premise by searching for the **gap** — canine insulinoma
somatic genetics, canine BCR-ABL resistance literature, canine meningioma genomics. That is
the wrong question twice over. It produces an absence, which invariant 1 forbids treating as
a finding; and the answer is irrelevant even when it exists, because the closing effector is
not a targeted agent. The question that decides an L4 route is:

> does a **genotype-blind** arm work in this disease?

Asking it that way closed two routes immediately.

## Finding 2 — insulinoma: the evidence was already in this repository

According to PubMed, Cleland 2021, *Vet Comp Oncol*, PMID 32558184: 49 dogs after surgical
management of insulinoma. 39/49 (80%) had immediate resolution of hypoglycaemia. Median
survival 561 days overall, 746 days in those that resolved. **Pathological stage predicted
persistent post-operative hypoglycaemia, which in turn predicted survival time.**

The governing variable is stage — anatomical and histological — and surgery addresses it
without reading a genotype, so unestablished somatic genetics cannot gate the route.

The uncomfortable part: PMID 32558184 was **already a fixture record and already cited in
`the_rigorous_mechanism_atlas` as `_PMID_CLELAND_2021`, annotated "persistent post-operative
hypoglycemia governs survival"**, before report 304 declared the route unclosable for want of
canine evidence. No paper was missing. The repository was not read.

## Finding 3 — CNS: the obstruction was real, the arm was wrong

Reports 304 and 305 priced systemic oncolytic virotherapy, found it obstructed, and concluded
the route could not close. The obstruction is real and still stands: according to PubMed,
Cloquell 2022, *J Immunother Cancer*, PMID 36600663 — ICOCAV17 circulated in 9 of 10 dogs and
was recovered from only 3 of 9 tumours, tracking anti-CAV antibody, so the barrier is humoral
clearance rather than the blood-brain barrier.

But virotherapy was never the arm this route required. According to PubMed, Griffin 2016,
*Vet Comp Oncol*, PMID 25524449: 30 dogs with presumed intracranial meningioma treated with
stereotactic radiation at 8 Gy x 3, **median survival 561 days**. Ionising radiation neither
reads MGMT status nor needs a driver named. The missing genomics cannot gate it.

Its cost is carried in the row, not hidden: 11/30 (36.7%) had a transient neurological
exacerbation, 4/30 (13.3%) died of neurological causes within six months, and the volume of
normal brain receiving full dose was predictive of that.

Both statements now hold at once — the vector arm stays obstructed, and the route no longer
depends on it. An obstructed arm is an open route only when it is the only arm.

## Finding 4 — leukemia stays OPEN, after three angles

Searched: canine BCR-ABL/imatinib (7 records, all human CML, dogs present only as an MDCKII
cell line or a MeSH term); canine ALL chemotherapy (4 records, the treated series feline —
PMID 21158247 — and barred by invariant 2); canine CLL chlorambucil (2 records, one human —
PMID 27463492 — and one a single dog).

That single dog is the honest problem. According to PubMed, Lee 2021, *Front Vet Sci*, PMID
35111836: chlorambucil plus prednisolone gave an "unremarkable" response and **imatinib** then
resolved the lymphocytosis over two years. n = 1, and it points **against** the proposed arm,
because the genotype-blind drugs are the ones that failed.

No qualifying canine evidence after three angles, and the one canine datum cutting the other
way. **Reported OPEN.** Invariant 7 forbids promoting it, and AGENTS.md makes negative results
first-class outputs.

## Result

| verdict | n | routes |
|---|---|---|
| CLOSED_EFFECTOR_UNOBSTRUCTED | 10 | incl. cns_tumour (new), insulinoma L4 (new) |
| PARTIAL_EFFECTOR_OBSTRUCTED | 1 | nasal_carcinoma — closes relaxed, fails strict |
| CLASS_ARGUMENT_ONLY | 1 | leukemia — three angles searched |

6/2/4 (report 304) -> 8/2/2 (305) -> **10/1/1** (306). No atlas headline moved; the twelve
atlas-open rows are unchanged, because closure here is recorded at the route grade.

## The pattern across 303-306

Four defects in this arc, all mine, all the same shape — building *beside* existing work
rather than on top of it:

1. Reports 298-302 inherited an absence-of-canine-data norm from my own sentence in 296.
2. Report 304 wrote "no canine study was found" for four routes without searching.
3. Two duplicate-constant collisions (`CLONOGENIC_FRACTION_BRACKET`, then
   `_GY_PER_MBQH_PER_G_PER_MEV`, the latter caught by CI).
4. Report 304 declared insulinoma unclosable while the closing citation sat in the atlas.

Each was caught by machinery already in the repository — `duplicate_ownership()`, the citation
census, the no-path-bucket guard, and the detectors' pinned counts — not by inspection. That is
the argument for the detectors, and against trusting a report's own account of itself.

## Limitations

- Both new closures rest on radiation and surgery, whose toxicity and operative mortality this
  module does not model. Griffin's harm figures are recorded; they are not priced.
- Griffin 2016 treated *presumed* meningiomas (imaging diagnosis), so the series is not
  histologically confirmed throughout.
- Cleland 2021 is retrospective across two institutions, with the selection effects that
  implies.
- Closing an L4 route by a genotype-blind arm shows the route's premise does not bite. It does
  not show that no resistance genotype exists.

## Falsifier

A canine series in which outcome after stereotactic radiation for meningioma, or after staged
insulinoma surgery, segregates by a tumour genotype independently of stage and dose would
reopen both routes. For leukemia, a canine series of more than one dog in which
mutation-independent cytotoxic therapy achieves durable remission would close it.
