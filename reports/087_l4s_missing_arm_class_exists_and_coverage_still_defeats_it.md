# 087 — L4's missing arm class exists, is approved and orally dosable, and coverage still defeats it

**Status:** computationally_predicted (model result + literature transfer; no canine measurement)
**Ledger effect:** none. Lymphoma stands at 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.
**Date:** 2026-12-18
**Module:** `src/canine_onc/escape/l4_ferroptosis_candidate.py`

## 1. The question report 086 did not ask

Report 086 left L4 with exactly one arm surviving its escape conjunction (TP53-null **AND**
CD20-negative): the oncolytic virus at 0.0255/day, 0.283× the bar. But the nine-arm table is the
*program*, not the universe of options. L4 needs an arm that is **MOMP-independent AND
antigen-independent**. Is there an agent class with that profile the program never priced?

There is, and it is better evidenced than expected.

## 2. Ferroptosis has exactly the required profile

According to PubMed, Yang et al. (Cell 2014, PMID 24439385) define ferroptosis as *"a form of
nonapoptotic cell death"* regulated by GPX4, and their sensitivity profiling across **177 cancer
cell lines** found that *"diffuse large B cell lymphomas and renal cell carcinomas are
particularly susceptible to GPX4-regulated ferroptosis"*
([DOI](https://doi.org/10.1016/j.cell.2013.12.010)).

- **MOMP-independent**: non-apoptotic, proceeding by phospholipid peroxidation rather than
  BAX/BAK pore formation, so L4's anti-apoptotic buffer *at MOMP* does not block it and TP53-null
  founders do not defeat it.
- **Antigen-independent**: a small molecule requires no surface antigen, so CD20 loss is irrelevant.
- **Lineage-level, not anecdotal**: DLBCL ranks among the most susceptible lineages in a 177-line
  panel.

## 3. And the class is dosable, not a tool-compound curiosity

Altretamine (hexamethylmelamine) has been approved since **1990**, is **oral**, and is
Ro5-compliant with zero violations (MW 210.3, ALogP 0.07, QED 0.70; ChEMBL `CHEMBL1455`, ATC
L01XX03). According to PubMed, Li et al. (Br J Cancer 2026, PMID 42393460) show it induces
ferroptosis by **DNMT3A-mediated epigenetic silencing of the GPX4 gene** and **HSC70-dependent
lysosomal degradation of GPX4 protein** ([DOI](https://doi.org/10.1038/s41416-026-03531-w)), and
PMID 37703744 refers to it as *"an FDA-approved ferroptosis inducer"*
([DOI](https://doi.org/10.1016/j.bioorg.2023.106839)). So the class is not confined to covalent
probes such as RSL3 or ML210.

## 4. It still does not close L4 — and the reason is coverage, not potency

GPX4 inhibition requires a cell that *depends* on GPX4. According to PubMed, Kinowaki et al. (Lab
Invest 2018, PMID 29463878) measured GPX4 expression in **33 of 93 DLBCL cases — 35.5%, Wilson
95% CI 0.265–0.456** — with GPX4-positive patients showing significantly worse overall and
progression-free survival, GPX4-overexpressing cells resistant to ROS-induced death, and
GPX4-knockdown cells sensitive ([DOI](https://doi.org/10.1038/s41374-017-0008-1)). In the
remaining cases GPX4 is not the load-bearing defence — alternative axes (FSP1–CoQ10, GCH1–BH4)
carry it — and a GPX4-directed arm has no leverage.

A durability verdict is a **conjunction over the population**. Any dog in the uncovered fraction
retains L4's escape state with only the oncolytic against it:

| ferroptosis arm rate | covered dogs | uncovered dogs | closes for all |
|---|---|---|---|
| 0.0645/day | 0.0900/day, 1.00× | 0.0255/day, 0.283× | **no** |
| 0.1500/day | 0.1755/day, 1.95× | 0.0255/day, 0.283× | **no** |
| 0.5000/day | 0.5255/day, 5.84× | 0.0255/day, 0.283× | **no** |
| 5.0000/day | 5.0255/day, **55.8×** | 0.0255/day, 0.283× | **no** |

**No rate closes it.** At 5.0/day — 56× the bar, far beyond anything any agent delivers — the
route is still open, because the uncovered 64.5% is untouched. Required coverage is 1.0000; the
transferred figure is 0.3548; the shortfall is **64.5 percentage points**.

This is the answer a simulation gives when asked to extrapolate until closure: **the obstruction
is not a number that more potency reaches, it is a population the arm does not reach at all.**
The complement holds and is tested — at coverage 1.0 a rate of 0.0645/day does close, and
0.0644/day does not — so the result is a statement about coverage specifically, not a model that
can never close.

The same structure already decides L2 (antigen loss) and L7 (clonal founders). Recording it here
makes it a general property of this platform rather than three separate findings: **a
dependency-limited arm cannot close a route whose verdict quantifies over every dog.**

## 5. Three canine gaps, named rather than waved at

1. **No canine GPX4 target exists in ChEMBL.** A gene-symbol search returns five GPX4 targets —
   one human `SINGLE PROTEIN` (CHEMBL4295754), one mouse (CHEMBL4523148), three human
   protein–protein interactions — and **no *Canis familiaris* entry**. There is no canine
   bioactivity record to transfer from.
2. **No canine lymphoma ferroptosis study exists.** PubMed returns a single record for canine
   lymphoma ferroptosis and it is a doxorubicin-cardiotoxicity review (PMID 42893846), not a
   lymphoma arm ([DOI](https://doi.org/10.1111/vco.70124)). Canine lymphoma necroptosis returns
   **zero**.
3. **The 35.5% is human.** Invariant 2 makes human data transfer input only. The canine
   GPX4-dependent fraction in multicentric B-cell lymphoma is unmeasured and is **not**
   substituted — the figure is carried with its species label, grade `TRANSFERRED`, cohort and
   Wilson interval attached, and `canine_value` explicitly `None`.

## 6. A modelling bug caught by its own test

`coverage_limited_closure` initially gated the verdict on the uncovered stratum unconditionally,
so it reported "does not close" even at coverage 1.0, where that stratum is **empty**. An empty
stratum cannot keep a route open. The function now gates each stratum only when it is populated,
and the complement test in §4 exists because that is what caught it.

## 7. What changed

**L4 stays OPEN**, and the open site moves decisively: from *"no agent class has the required
profile"* to *"an approved, orally dosable agent has exactly the required profile against a
target whose lineage is a top-ranked sensitivity hit in a 177-line human panel, and the route
still fails because the dependency is a minority of cases."*

The experiment L4 names is therefore **no longer a kill-rate assay**. It is a prevalence
measurement: the GPX4-dependent fraction of canine multicentric B-cell lymphoma —
immunohistochemistry on archived nodes — and the FSP1/GCH1 axes in the remainder.

## 8. Reproducing this

```python
from canine_onc.escape.l4_ferroptosis_candidate import (
    coverage_limited_closure,
    gpx4_coverage_transfer,
    no_rate_closes_a_coverage_gap,
    the_arm_class_exists_and_is_dosable,
)

the_arm_class_exists_and_is_dosable()        # both properties, altretamine, caveats
gpx4_coverage_transfer()                      # 33/93, CI 0.265-0.456, canine_value None
no_rate_closes_a_coverage_gap()               # any_rate_closes: False
coverage_limited_closure(0.0645, coverage=1.0)  # closes only at full coverage
```

## 9. Limitations

- **No rate is asserted.** No ferroptosis-inducing agent has an in-vivo net kill rate for lymphoma
  in any species. The table sweeps the rate and the conclusion is rate-independent by
  construction; that is the point, not an evasion of it.
- Altretamine carries a **black box warning**, has **no canine PK or tolerability record**, and no
  veterinary approval (`veterinary: 0` in ChEMBL).
- Coverage and rate are treated as independent — an arm either has a target or does not. Partial
  GPX4 dependency would give partial benefit rather than none, which is optimistic, but cannot
  rescue the verdict: the route is open even at absurd rates.
- Whether GPX4-**negative** cases are ferroptosis-*resistant* (alternative defences) or already
  ferroptosis-*primed* is not settled by the cited work. The survival data cut against the primed
  reading, since GPX4-negative patients did better clinically. Under either reading coverage is at
  most 1.0 and the canine value is unknown.
- The uncovered stratum is credited with the oncolytic alone, which inherits report 086's
  cross-disease, cross-site transfer (PMID 36600663, canine glioma, intracranial).
