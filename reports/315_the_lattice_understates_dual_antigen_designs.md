# Report 315 — the same hole, two different statuses

Disease 6 of 22. HSA's verdict is less interesting than what building it exposed about my own
simulator.

## The finding

Melanoma (report 312) and HSA both show **16 untouched states**, identical in shape:
`chemo_resistant + antigen_negative`. They do not mean the same thing.

| | antigen arm | hole status |
|---|---|---|
| melanoma | Oncept, **one** antigen (tyrosinase) | **real** — survives any regrouping |
| HSA | **dual independent-antigen** vaccine | **partly a lattice artefact** |

A tyrosinase-low or amelanotic canine melanoma genuinely escapes Oncept, so melanoma's hole is a
property of the biology. HSA's buildable arm is designed so that **losing one antigen does not
escape it** — a cell must lose both. My trait lattice has a **single binary antigen axis**, so one
mutation defeats both antigens at once in the model. That is precisely the failure the design
exists to prevent.

## Why I did not just mark the arm antigen-independent

Three options were available:

1. mark it antigen-**independent** — wrong; it *is* antigen-directed;
2. mark it antigen-**dependent** — pessimistic; discards the redundancy;
3. take (2) and **state that the lattice understates the design**, grading at the adverse end.

This takes (3). Option (1) would have made the hole disappear and the routes close — which would
have looked like progress and been an artefact. **Hiding a hole is not the same as closing one.**

So HSA's OPEN antigen route is a **lower bound on the design, not a refutation of it**, and the
module carries `THE_LATTICE_UNDERSTATES_DUAL_ANTIGEN_DESIGNS = True` so the caveat travels with
the data rather than living only in prose.

## This is report 314's principle, applied

Report 314 found that MCT's 16-state hole vanished under a different (and more defensible)
grouping of the same agents, and concluded that *a hole count is only meaningful when it is
robust to how the arms are modelled*. Three diseases now show 16 untouched states and they sort
into three statuses:

| disease | 16 holes | robust? |
|---|---|---|
| melanoma | yes | **yes** — single antigen, real |
| MCT | yes, when bundled | **no** — vanished on splitting (report 314) |
| HSA | yes | **no** — lattice cannot credit dual antigens |

Only melanoma's survives scrutiny. Reporting all three as equivalent "16-state holes" would have
been the kind of uniformity this whole arc exists to eliminate.

## HSA's own result

`composite_closed = []`, nine routes open, and **zero** deployable-today claims contradicted —
because HSA claims nothing deployable today beyond conventional cytotoxics. All ten of its routes
were graded `real_path`, never `closable_now`. Contrast lymphoma (report 310), where six
claimed-deployable-today routes were traversed in simulation.

HSA is also the one disease here where the antiangiogenic arm is **on-lineage**: the tumour is of
endothelial origin, so a metronomic regimen acts on the tumour's own cell type rather than on its
support.

## What would remove the limitation

A **second independent antigen axis** in the trait lattice, so redundancy is credited and a
two-antigen arm requires two losses. That is a change to the simulator, recorded in
`LIMITATIONS.md` and deliberately **not** worked around at the disease level.

## Grounding

Lana 2007 ([PMID 17708397](https://doi.org/10.1892/0891-6640(2007)21[764:clocfa]2.0.co;2)): metronomic
cyclophosphamide/etoposide/piroxicam in stage-II splenic HSA, median OS/DFI 178 d versus 133/126 d
on doxorubicin. Kill rates remain **modelled per-day requirements**. No canine trial of the
dual-antigen construct is cited and none is asserted.
