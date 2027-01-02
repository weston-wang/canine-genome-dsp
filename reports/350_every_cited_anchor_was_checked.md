# Report 350 — Every cited anchor was read, not counted

Report 347 reported that four arms of eighty carry an anchor with a progression window, and report
349 measured those four. Both treated "four" as established. It was not: report 347 *found* four,
and nothing had checked the rest. I then compounded it by telling the user the remaining diseases
could not be anchored without data that does not exist — a claim I had not tested. This report
reads all 34 distinct PMIDs the 80 program arms cite and records what each actually reports.

## Three more windows

Reading added three usable anchors, taking the testable set from four arms to **seven**:

| disease | PMID | cohort | window | implied bound | carried | fold |
|---|---|---|---|---|---|---|
| insulinoma | 32558184 | Cleland 2021, 49 dogs, surgical series | 424 d euglycaemic | 0.01 | 0.21 | 21.0× |
| hemangiosarcoma | 29210452 | Bray 2018, 15 dogs, continuous thalidomide | 172 d MST | 0.03 | 0.08 | 2.67× |
| lymphoma | 32064697 | Cawley 2020, 52 dogs, rabacfosadine + L-ASP | 63 d PFS | 0.07 | 0.12 | 1.71× |

The insulinoma figure is not a 21× pricing error; it is the reach defect below, showing up as a
number. A resection priced as an unlimited continuous therapy will always look overstated against
a recurrence interval driven by the disease the resection never touched.

The rest genuinely carry no window, and that is now **measured rather than assumed**. They report
response or clinical-benefit rates (34580111, 39805316), a median that was **not reached**
(30663081, 33772819, 22126691), cell-line or xenograft activity only (32212266, 30135215,
40988645), mutation prevalence (31277422), a pharmacodynamic endpoint without efficacy (38662527),
or a pattern of failure without a time (33660342).

## Three arms described a paper that is not the one they cite

This is the defect class report 345 could not reach. That report counted arms with **no** PMID. The
sharper question is whether a cited paper *supports what the source says about it* — which a
presence check cannot ask. Three did not. **All three are corrected in place**, along with the
module docstrings that repeated them:

| arm | the source said | the paper is |
|---|---|---|
| `oral_scc / definitive radiation` | "Sharma 2021 canine oral SCC **radiation**" | a **surgery-alone** series in **juvenile** dogs — 25 under two years, no recurrences, median disease-specific survival **not reached** |
| `osteosarcoma / L-MTP-PE` | "improved **metastasis-free interval**" | **monocyte activity in normal dogs**; no tumour outcome of any kind |
| `mammary / mastectomy` | "canine mammary **surgical series**" | an **ESR1 DNA-methylation** study of 21 samples; no survival data |

None fabricates a measurement — every rate was already declared MODELLED — but each asserts
something about its own anchor that the anchor does not say. That is the citation-fidelity half of
AGENTS.md invariant 1, and the oral SCC case is the worst of the three: wrong modality *and* a
juvenile population whose outcomes must never be read across to adult disease.

## The reach limit has no field

Surgical and radiation arms say "reaches only resected tissue" in prose while every trait field
sits at its most effective value — `quiescent_retention` and `adherent_retention` at 1.0, every
`defeated_by_*` False, `rests_on_a_ceiling` False. **The `Arm` dataclass has no locoregional reach
field**; `cns_access` is a sanctuary-specific exception, not a general one. In the object, a
therapy confined to the excised field is indistinguishable from one that reaches every cell in the
animal. The limitation is prose, with no effect on the simulation.

## And none of it is load-bearing

Repriced to their anchor-implied bounds, flagged as resting on a ceiling, or cut to a retention of
0.2, these arms move **nothing**: the five diseases holding them open the same seven routes on
their own program and close with the forward layer either way. That is reports 344 and 349's
structure a third time — **the arms whose provenance is weakest are the arms that were not
deciding anything.** The verdict is untouched. What was wrong is what three sources said about
their papers, and that is now fixed.

## Limitations

Abstracts were read, not full texts, so a window reported only in a results table would have been
missed; where an abstract states a median was not reached, no full text can supply one. The 34
PMIDs are those cited by program arms, so forward-arm and methodology citations elsewhere are
outside this census. **Seven arms of eighty now carry a testable window, which leaves 73** priced
against class or mechanism evidence with no progression endpoint to check them against — the honest
residue of report 347's gap, narrowed by three and not closed.
