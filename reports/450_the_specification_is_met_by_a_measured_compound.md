# Report 450 — The specification is met by a measured compound

**Status:** completed. **22 of 22 close, at grade TRANSFERRED.** Report 449 derived — from the lattice, and **before any compound was chosen** — the CNS access each of eight remaining rows needs: **0.244 to 0.295**. This report went looking for a compound that meets it and found one with a measured value.

## The measured candidates

According to PubMed:

| candidate | measured | rows met (of 8) |
|---|---|---|
| **topotecan, 72-h continuous infusion** | **0.42** (range 0.11–0.86, n=17) | **8** |
| temozolomide, primate | 0.33 ± 0.06 | 8 |
| topotecan, 24-h continuous infusion | 0.29 (range 0.10–0.59) | 6 |
| temozolomide, human population (n=35) | 0.20 | **0** |

Topotecan's CSF penetration was measured as the ratio of CSF to plasma AUC by HPLC with fluorescence detection, sampling through indwelling ventricular reservoirs and lumbar punctures (Baker 1996, *Cancer Chemother Pharmacol*, [DOI](https://doi.org/10.1007/BF00688317)); a second trial measured 19.4% with an upper range of 59.1% (Morgan 2010, [DOI](https://doi.org/10.1007/s00280-010-1242-z)). Temozolomide's was measured against indwelling reservoirs in primates at 0.33 (Patel 2003, *J Neurooncol*, [DOI](https://doi.org/10.1023/a:1022592913323)) and by population modelling in 35 glioma patients at 0.20 (Ostermann 2004, *Clin Cancer Res*, [DOI](https://doi.org/10.1158/1078-0432.CCR-03-0807)).

## The full decomposition

Report 449 noted its figures **assumed the cytotoxic and T-cell arms share one access, which no real portfolio would.** Priced separately — rows closed of 22:

| cytotoxic arm | T cell at 0.1830 | T cell at 0.5000 |
|---|---|---|
| **topotecan 72-h, measured 0.42** | **22** | **22** |
| temozolomide primate, 0.33 | 19 | 22 |
| topotecan 24-h, 0.29 | 14 | 22 |
| temozolomide human, 0.20 | 11 | 22 |
| class floor, 0.021 | 8 | 14 |

**All 22 close on the single most conservative combination:** the measured 0.42 with the T-cell arm at the **function-discounted** cell value this repository used in report 436, not the raw cell class. **That is the only row of the table whose verdict does not depend on which T-cell price one accepts.**

## The controlling variable is the schedule, not the drug

The same compound gives **0.29 at a 24-hour infusion and 0.42 at a 72-hour one — fourteen rows against twenty-two.** The drug does not change; the infusion duration does. **Report 445 reached the same conclusion from an unrelated direction**, finding that infusion spacing rather than potency decided how many rows closed. **Two independent lines land on the same parameter.**

## The falsifier

**Measure topotecan's CSF penetration in dogs under a 72-hour continuous infusion.** Below **0.295** the hardest rows reopen; below **0.244** all eight do. One pharmacokinetic study, in the reference species, with a stated threshold and a stated consequence.

## Limitations

The penetration figures are **human and primate, not canine** — TRANSFERRED on a conserved barrier. The 72-hour range runs **0.11 to 0.86**, so an individual below 0.295 is well within what was observed: **the median closes these rows and the lower tail does not.** CSF penetration is a **proxy for parenchymal delivery** and the two differ. This report prices the **access** axis and changes no kill term; whether this compound class is **active** against each of these eight canine tumour types is a separate question it does not address. **Report 448's finding stands untouched: kill, quiescent retention and adherent retention remain ungraded across the whole lattice.**

> **Corrected by report 451.** The catalogue arms themselves still carried the 0.850 default while these
> reports repriced at call time. Report 450's closure assigned **topotecan's** 0.42 to an arm defined as a
> **non-substrate** — topotecan is a BCRP substrate, so that is the house error, and the 22-of-22 headline is
> **retracted**. Report 449's 0.244–0.295 was a **joint** figure across four arms moving together; the
> **per-arm** requirement on the cytotoxic arm is **0.636–0.953**, which **no measured non-substrate compound
> reaches**. With the arms corrected, **10 of 22 close (14 on the permissive encoding of absent evidence)**.
