# 088 — The coverage union, and the three axes with no approved inhibitor

**Status:** computationally_predicted (model result + literature transfer; no canine measurement)
**Ledger effect:** none. Lymphoma stands at 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.
**Date:** 2026-12-18
**Module:** `src/canine_onc/escape/ferroptosis_defence_union.py`

## 1. The arithmetic report 087 named and did not do

Report 087 showed no kill rate closes L4 while coverage is short of 1, and said coverage union
across the ferroptosis-defence axes was the only construction that could close it. This report
computes that union. It also corrects report 087's own coverage figure.

## 2. A named external taxonomy

Invariant 7 permits a completeness claim only against a **named external taxonomy**. According to
PubMed, Sinha (Antioxidants 2026, PMID 42510591) supplies one: *"Central to this network is the
cysteine-glutathione-GPX4 axis, supported by parallel GPX4-independent systems including
FSP1-CoQ10, DHODH-CoQ10, GCH1-BH4, and NQO1-NADPH pathways"*
([DOI](https://doi.org/10.3390/antiox15070860)).

The same review reaches this report's structural conclusion independently: *"durable
ferroptosis-based cancer therapy will require disruption of multiple interconnected resistance
mechanisms rather than inhibition of a single molecular target."*

## 3. The model

A cell survives lipid-peroxidation stress if **any** of its intact defence axes is uninhibited. So
for an arm set `S` and `p_i` the probability axis `i` is intact:

```
coverage(S) = Π_{i ∉ S} (1 − p_i)
```

Closure needs `coverage = 1` exactly, because any surviving dog keeps L4's conjunction open. With
every `p_i > 0` that holds **iff `S` contains every axis**. Partial stacking never reaches it —
verified across the swept range, not argued.

## 4. What approved agents reach

Two of five axes have an approved, oral, Ro5-compliant agent:

| axis | agent | approved |
|---|---|---|
| GPX4 | altretamine (CHEMBL1455) | 1990 |
| DHODH-CoQ10 | leflunomide (CHEMBL960) / teriflunomide (CHEMBL973, first-in-class) | 1998 / 2012 |
| FSP1-CoQ10 | **none** (tool compounds iFSP1, viFSP1 only) | — |
| GCH1-BH4 | **none** | — |
| NQO1-NADPH | **none** | — |

Maximum coverage from both approved agents, sweeping the three unmeasured axes' prevalence:

| `p_intact`, other axes | coverage | closes |
|---|---|---|
| 0.10 | 0.7290 | no |
| 0.20 | 0.5120 | no |
| 0.3548 | 0.2685 | no |
| 0.50 | 0.1250 | no |
| 0.80 | 0.0080 | no |

**Never 1.0, at any prevalence.** L4 cannot close through the ferroptosis route with the agents
that exist, and the obstruction is neither potency, nor evidence, nor a canine measurement. It is
**three of the taxonomy's five redox axes having no approved inhibitor** — a specific, countable,
falsifiable statement, and the strongest form this route's OPEN verdict has taken.

## 5. This corrects report 087's coverage figure

Report 087 took a GPX4 arm's coverage to be the GPX4-**expressing** fraction, 0.3548 — a
single-axis model. Under the union model a GPX4 arm covers `Π over the other four (1 − p_i)`:

| `p_intact`, other axes | report 087 | union model | ratio |
|---|---|---|---|
| 0.10 | 0.3548 | 0.6561 | 0.54 |
| 0.20 | 0.3548 | 0.4096 | 0.87 |
| 0.3548 | 0.3548 | **0.1732** | **2.05** |
| 0.50 | 0.3548 | **0.0625** | **5.68** |

087's number sits *above* the union figure at high prevalence and *below* it at low prevalence, so
it is **neither conservative nor central — it is a different model.** Stated plainly rather than
defended: 087 used a single-axis coverage where a multi-axis one was required.

What survives untouched is 087's actual conclusion, because that conclusion was
rate-independent: no kill rate closes a coverage gap. The present report strengthens it by making
the gap countable.

## 6. Five axes is not the whole taxonomy

The same review names further resistance layers **outside** the five redox axes: NRF2-driven
transcriptional programmes, iron sequestration, lipid remodelling that reduces polyunsaturated
fatty acid availability, and ABC transporters regulating drug and glutathione flux. Covering all
five redox axes would leave those untouched, so `coverage = 1` from the five is an **upper bound
on a larger problem**, not a solution to it. This module does not model them, and says so rather
than implying the five are exhaustive.

## 7. Reproducing this

```python
from canine_onc.escape.ferroptosis_defence_union import (
    axis_coverage,
    best_coverage_by_axis_count,
    coverage_from_approved_agents,
    only_full_axis_coverage_closes,
    report_087_used_a_single_axis_model,
)

only_full_axis_coverage_closes()        # approved_agents_ever_close: False; blocking_count: 3
coverage_from_approved_agents(0.3548)  # 0.2685, names the three uncovered axes
report_087_used_a_single_axis_model()  # 087 vs union, both directions
axis_coverage(("GPX4",), 0.20)          # 0.4096 = 0.8**4
```

## 8. Limitations

- **Independence across axes is optimistic.** The review describes the network as *coordinated*
  and NRF2-driven — positively correlated — which would make true coverage **lower** than computed
  here.
- **Only GPX4's prevalence has a measurement**, and it is human (33/93 DLBCL, PMID 29463878),
  therefore transfer input under invariant 2. The other four axes' prevalences are unmeasured in
  any species for this disease and are **swept, never asserted**. No canine value exists for any
  of the five.
- **No kill rate appears anywhere in this module.** The result is rate-independent, as 087's was.
- Coverages are **conditional on an inducing stimulus**. The zero-axis row counts cells with no
  intact defence, which die only if lipid peroxidation is actually driven; it is not a claim that
  a third of cells are spontaneously ferroptotic.
- Inhibition is modelled as all-or-nothing per axis. Partial inhibition gives partial coverage,
  which cannot reach 1 either.
- Leflunomide and teriflunomide both carry black box warnings and show `veterinary: 0` in ChEMBL;
  no canine PK, tolerability or efficacy record is claimed for either, nor for altretamine.
