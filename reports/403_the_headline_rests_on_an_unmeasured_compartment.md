# Report 403 — The 21-of-22 headline rests on a CNS access value measured canine data contradicts

**Status:** completed (computational). **Routes closed by this report: 0. Rows opened: 20.**

## Why this report exists

The user's instruction was to look at what the sibling branches did about the CNS
sanctuary before accepting that the last open row needed a relaxed evidence bar.
That was the right instruction, and it found something far more important than
the row it was aimed at.

## What the sibling branch did

`claude/canine-hs-analysis-graft` splits the sanctuary into **three compartments**
— invaded parenchyma with an intact barrier, leptomeningeal/CSF, and
local/intrathecal/radiation — and prices access **per compartment per modality**:

| modality | parenchyma | leptomeninges | local |
|---|---|---|---|
| small molecule | **0.021** | **0.005** (measured, a chlorambucil CSF-vs-serum figure) | 1.0 |
| liposome | 0.01 | 0.30 | 1.0 |
| antibody | 0.001 | 0.01 | 1.0 |
| cell therapy | 0.50 | 0.50 | 1.0 |

It also records that **lomustine is not a P-gp substrate**, so an efflux
inhibitor does nothing for it — a correction it made after over-crediting a
metronomic arm twenty-fold.

Its thesis is worth quoting, because it is the better framing of the problem:

> *"Stop rescuing poorly-penetrant drugs. Use drugs that cross on their own. Every
> access figure this project has fought with belongs to a molecule that was
> selected for something else and then asked to cross a barrier it was never
> designed for. There is a whole class of oncology agents selected FOR CNS
> exposure, and this analysis had not costed one."*

Its live answer is a continuously dosed agent with **intrinsic access near 0.30**,
no efflux co-dose anywhere in the regimen, which closes both of its CNS
compartments and degrades gracefully as growth rises instead of collapsing.

## What that does to this branch

This branch has one scalar, `Arm.cns_access`, and **39 of 69 arms carry 0.85**.
The ported parenchymal figure for the same quantity is **0.021**. The largest
value anywhere in the field is **1.0**, which is **48×** the measurement.

Report 395 found that `Arm.cns_access` is documented for the CNS while 0.85 comes
from `SANCTUARY_ACCESS_WELL_PERFUSED`, documented for "lung, liver, regional
node", and declined to pick a meaning. Report 396 bracketed the cost of
correction at a span of 2 to 20 and shipped the span. **The sibling branch settles
it with a measurement, and the answer is the bad end of that span.**

| reading | rows closed of 22 |
|---|---|
| as shipped | **21** |
| permissive measured (every local field credited at 1.0 "by physics") | **15** |
| strict measured (full access only to agents physically in the compartment) | **2** |

Stable at 64 and 128 draws. The two survivors are **`cns_tumour`** and
**`leukemia`** — the one treated with agents aimed into the compartment by
construction, and the one that is disseminated and carries total-body
irradiation. Every other closure rested on systemic agents credited with reaching
the brain at 85 per cent of their systemic rate.

## Five values that are wrong without any measurement

| arm | shipped `cns_access` |
|---|---|
| lung lobectomy | 0.90 |
| **inhaled liposomal IL-2** | **1.00** |
| vincristine sulphate | 0.90 |
| vinblastine | 0.85 |
| doxorubicin, carboplatin | 0.85 |

A lung resection delivers no kill to the brain. The vinca alkaloids are among the
most efficiently effluxed substrates in oncology. Meanwhile the same field holds
values that are *right* — intrathecal cytarabine 0.95, stereotactic intracranial
radiation 0.95, caninized anti-CD20 0.00, every non-cranial field 0.00 — which is
why this reads as a constant pasted into the wrong column rather than as a
modelling convention.

## The deeper defect, which is not the access value

`simulate_program` seeds a CNS compartment for **every** disease at
`cns_seeding_fraction` of 1e-5 to 1e-3 against 1e11 cells — a million to a
hundred million brain founders in every modelled animal, insulinoma and
urothelial carcinoma included. The headline is the product of two unmeasured
choices: **(a)** assert a CNS reservoir in all 22 diseases, and **(b)** credit
systemic agents with clearing it. (b) is now contradicted. Whether (a) is
defensible per disease is **not settled here** and is the open question this
report hands forward.

## What this report refuses to do

Adopt the sibling branch's growth rate. It runs histiocytic sarcoma at
**0.055/day** against this branch's **0.19/day**, and taking the lower figure
would close the last open row immediately. It is not admissible:
`GROWTH_PER_DAY = 0.055` is a bare module constant under a docstring stating
every figure below it is **assumed** unless noted, and it carries no note. This
branch's 0.19 is derived from a cohort in which therapy demonstrably did nothing
(report 399's only admissible anchor). **An assumption does not displace a
derivation.** The histiocytic sarcoma bar stands and that row stays open.

## Falsification

Measure delivered kill fraction — not CSF concentration — for any one systemic
agent in canine CNS parenchyma. A value near 0.85 vindicates the shipped field
and restores the 21. A value near 0.021 confirms the collapse to 2. Report 402's
distinction holds either way: a concentration ratio is not a delivered-kill
fraction, so the 0.62 on this branch's CNS-penetrant forward arm remains a
requirement met in form and unmet in evidence.

> **Repaired by report 406.** The correction this report identified is now applied
> across all 22 diseases. It also resolves what this report left ambiguous: the
> collapse under the strict reading is **not** a biological finding but the
> exposure of a second defect — the engine's blanket CNS reservoir — which had
> been cancelling against the inflated access values.
