# Report 426 — The function floor each row must clear

**Status:** completed. **Rows closed: 0. Verdicts changed: 0.**

Report 425 decomposed compartment access into **arrival × function** and found arrival measured, function not. This report **prices the function term**: it sweeps the unmeasured factor from 0 to 1 and bisects, per disease, the smallest value at which every escape route closes.

Two results — one useful, one unflattering.

## The useful one: the eleven undetermined rows now carry numbers

With the checkpoint arm's access set to arrival × function (arrival fixed at the measured canine cell-access class figure) and the three plain small-molecule forward arms repriced to the measured small-molecule figure, the sweep **reproduces report 424's partition by an independent route** — 7 rows close at function 0, 4 stay open at function 1, 11 need a floor between. Those eleven floors are no longer a shrug:

| row | function floor | | row | function floor |
|---|---|---|---|---|
| multiple_myeloma | **0.1119** | | agasaca | 0.8286 |
| urothelial | 0.1454 | | gastric_intestinal_carcinoma | 0.8286 |
| osteosarcoma | 0.4671 | | mammary | 0.8286 |
| hepatocellular_carcinoma | 0.5871 | | oral_scc | 0.8286 |
| insulinoma | 0.5871 | | melanoma | **0.8819** |
| nasal_carcinoma | 0.5871 | | | |

Multiple myeloma closes if roughly **an eighth** of the arriving T cells' potential kill is realised. Melanoma needs **seven-eighths**. That is a **7.88×** span, and it predicts which rows fall first if the measurement arrives partial.

## The unflattering one: the numbers are partly structural

Eleven rows produce only **six distinct floors**, and **every tie group shares exactly one growth bar**. Worse, inside the largest tie: the four rows at 0.8286 differ by **more than twofold in total base kill** (0.32 vs 0.68), by 2–4 in arm count, and 0–2 in ceiling-bound arms — and still land on the same floor **to four decimal places**. For those rows the checkpoint arm sets the margin and their own catalogues barely move it.

So per-disease differentiation here is weaker than eleven numbers make it look. It is **not absent**: a shared growth bar does not force a shared floor, and the bar of 0.030 alone yields **three** different floors (0.1454, 0.4671, 0.8286). **The bar is necessary and not sufficient** for the tie — report 420's finding about compartment access, recurring one layer down.

This is reported rather than smoothed over because **identical numbers across diseases are the exact defect shape this project was challenged on**, and the check that found it was run for that reason.

## What this does and does not change

No row is closed and no verdict changes. **A floor is a requirement, not a satisfaction of one**: saying melanoma closes if function reaches 0.8819 is not saying it does. Nothing measures it. What the report adds is that the remaining gap is now **a number per disease** rather than a missing term — and that the four rows open at function 1 cannot be closed by this arm at any value, so they need a different mechanism, as reports 418 and 424 already found.

## Limitations

Function is a **scalar standing in for a process that is not scalar**: Treg density, macrophage polarisation and IDO activity are distinct mechanisms collapsed into one multiplier, and no canine study resolves them into it. Arrival is fixed at a modality-class figure measured for an *administered* cell product, not for endogenous trafficking T cells. Route counts come from one seed at 128 draws and the bisection runs 16 iterations, so a floor is no more accurate than the engine beneath it. **The floors are thresholds in a model, not in a dog.**

> **Decided by report 429, against closure.** Three canine clinical studies of the chimeric anti-PD-L1
> antibody report **5 objective responses in 30 dogs with measurable disease (16.7%)**, with the
> field's own review calling efficacy "suboptimal." Nine of these eleven floors sit at or above
> 0.4671 — a term that must reach 0.83 in the brain is not supported by a sixth of dogs responding in
> the mouth and lung. **Those nine resolve toward OPEN.** Multiple myeloma (0.1119) and urothelial
> (0.1454) sit below the proportion and stay undetermined — and a response proportion is not this
> model's function term, so no floor is declared met.
