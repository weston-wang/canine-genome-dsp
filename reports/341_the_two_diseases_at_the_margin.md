# 341 — The two diseases at the margin: bar settled, one fixed, one diagnosed

**Status:** completed, computationally_predicted. **One of the two fixes failed, and that is the
more informative half.**

## 1. What report 340 left open

Report 340 found that exactly two of 22 diseases accounted for the whole of report 339's aggregate:
hemangiosarcoma and histiocytic sarcoma each opened 7 routes when every modelled per-day rate was
halved. Both fall back to the global `_BAR = 0.090` and carry the thinnest arm catalogues in the
package. Report 340 explicitly declined to answer whether 0.090 is right for either. This report
answers it, adds each disease's mechanistically indicated arm, and reports that the two fixes did
not succeed equally.

## 2. The bar: defensible, at the low end, and deliberately not lowered

Every bar in `per_disease_bars_19` is `ln(2) / median_untreated_doubling_time_days`. No canine
study reports a doubling time for either disease, but survival after cytoreduction bounds it, since
residual disease must regrow from post-surgical to lethal burden within it. According to PubMed:

| source | n | finding |
|---|---|---|
| Wendelburg 2015, *JAVMA* ([DOI](https://doi.org/10.2460/javma.247.4.393)) | **208** (154 surgery-only) | median survival with splenectomy **alone: 1.6 months**; stage the only significant prognostic factor |
| Johnson 1989, *J Vet Intern Med* ([DOI](https://doi.org/10.1111/j.1939-1676.1989.tb03092.x)) | 100 | median **13 weeks** after splenectomy for splenic neoplasia (HSA most common, 43) |
| Moore 2017, *JAVMA* ([DOI](https://doi.org/10.2460/javma.251.5.559)) | 30 | only the **mitotic score** survived multivariate analysis: <11 mitoses/10 hpf → 292 d |

Moore's result matters beyond the number: proliferation rate — the quantity a bar encodes — is the
prognostic variable that survives adjustment.

Converting survival into a doubling time requires assuming how many doublings separate residual from
lethal burden, which **no canine study measures**. Across 8–12 doublings the bar is bounded at
**0.061–0.173/day**:

| anchor | 8 | 10 | 12 |
|---|---|---|---|
| Wendelburg (48 d) | 0.116 | 0.144 | 0.173 |
| Johnson (91 d) | 0.061 | 0.076 | **0.091** |

0.090 lies inside that interval, nearest Johnson at 12 doublings. But the values from the larger and
more recent series **bracket leukemia's 0.12 — the highest explicit bar in the package — with two
of three exceeding it.**

**Decision: leave the bar at 0.090.** It is defensible, and it sits at the *low* end of what canine
data supports. If anything hemangiosarcoma's bar should be *raised*, which would narrow its margin
further. Lowering it would manufacture robustness, and invariant 7 refuses sub-bar closure.
`test_341_the_bar_is_bounded_from_canine_survival_and_deliberately_not_lowered` fails if a later
reader lowers it to widen a margin.

*A correction made in place:* this module's docstring first claimed every Wendelburg-implied value
lies **above** 0.12. The module's own flag falsified that — 0.116 is not above 0.12 — and the claim
is corrected rather than left standing. Writing an overstatement into a module about honest bars
would have been the worst available place for one.

## 3. Hemangiosarcoma: the missing arm was aimed at its own lineage — **fixed**

Hemangiosarcoma is a tumour **of endothelium**. For every other disease here an anti-angiogenic
agent attacks the stroma feeding the tumour; in this one the malignant cell *is* the endothelial
cell, so the same agent attacks the tumour lineage itself. That is not an analogy — it is what the
disease is — and the catalogue had no such arm.

According to PubMed, Bray 2018, *J Small Anim Pract* ([DOI](https://doi.org/10.1111/jsap.12796)):
15 dogs with splenic haemangiosarcoma on continuous thalidomide after splenectomy — median survival
**172 days** (95% CI 93–250), **5/15 (33%) beyond one year** at 458–660 days, stage 2 303 d vs stage
3 40 d, 13/15 died of metastatic disease. Against 1.6 months for splenectomy alone in 154 dogs.

**Result: 7 → 0 open at half rate.** Breaking point moves 0.50 → 0.40, joining the lymphoma/MCT
tier. Priced at 0.08/day — *below the disease's own bar* — because 15 dogs with no concurrent
control does not license more. It is MOMP-independent, which §5 shows is why it worked: ischaemic
death as the vascular supply is withdrawn does not route through the intrinsic apoptotic pathway.

## 4. Histiocytic sarcoma: the strongest evidence in the package — **not fixed**

Canine HS has the best driver evidence here, and the discovery direction is the reverse of the
usual: the lesion was characterised in **dogs first**, then sought in people.

- Hédan 2020, *Int J Cancer* ([DOI](https://doi.org/10.1002/ijc.32991)): MAPK alterations in
  **63.9% (71/111)** — PTPN11 56.75% (63/111), KRAS 7.2%, BRAF 0.9%, mutually exclusive — PTPN11
  associated with the **visceral disseminated** subtype; then PTPN11 in **3/19 (15.7%) human** cases.
  MEK inhibitors beat PTPN11 inhibitors across **8 canine cell lines**.
- Takada 2018, *Mol Cancer Ther* ([DOI](https://doi.org/10.1158/1535-7163.MCT-17-1273)): canine
  cells particularly sensitive to trametinib; apoptosis via **caspase 3/7**; ERK target engagement
  confirmed; therapeutic plasma and tumour levels; significantly longer survival in an
  **intrasplenic orthotopic xenograft** of the disseminated form.
- Takada 2019, *Genes* ([DOI](https://doi.org/10.3390/genes10070505)): PTPN11 in **41/96 (43%)**
  Bernese mountain dogs, 3/13 golden retrievers; absent from lymphoma.

**Result: 7 → 6 open at half rate. Not fixed.** The arm is kept because the evidence is real and
buildable; the margin is reported unfixed because it is. There is **no canine clinical trial** —
Takada 2018 says such trials are warranted — so the anchor is cell lines plus an orthotopic
xenograft.

## 5. Why it failed — a structural diagnosis, not a shortfall of potency

| probe at ×0.50 (baseline 7) | open |
|---|---|
| MEK as evidenced (MOMP-dependent) | 6 |
| **+ made MOMP-independent** | **0** |
| + made quiescence-retaining, still MOMP-dependent | 6 |
| + both, kill raised 0.12 → 0.17 | 0 — **no gain over MOMP-independence alone** |

**Histiocytic sarcoma's gap is a MOMP-independence gap.** *(Corrected by report 342: MOMP-independence is SUFFICIENT on this arm but not NECESSARY. An ablation on the arm that actually closed the margin shows the individually necessary properties are indifference to chemo-resistance and to plasticity — reverting MOMP-independence closes it anyway. The remaining routes were chemo-resistance and plasticity routes. A single-arm probe cannot tell sufficiency from necessity, and this one did not.)* Three of its four existing arms —
lomustine, doxorubicin, liposomal clodronate — kill through the intrinsic apoptotic pathway, and its
only MOMP-independent arm is radiation to a *localised* lesion, which cannot reach the disseminated
visceral disease driving its bar. Trametinib kills by the same route as the three it joins. Raising
its kill rate changes nothing, which is exactly what distinguishes a structural gap from an
underpowered one.

**What would close it:** a *systemic* MOMP-independent effector for this disease. The package has
none — the NK arm is MOMP-independent but priced too low to carry the disease alone at a halved
rate, and radiation is local. Naming it is not closing it.

## 6. The asymmetry is the point

The histiocytic sarcoma arm rests on **far stronger** evidence than the hemangiosarcoma arm — a
driver in nearly two thirds of canine cases, eight cell lines and an orthotopic xenograft, against
fifteen dogs on a historical comparison — and it is the **weaker-evidenced arm that moved the
margin.** Evidence strength and structural usefulness are different properties, and here they point
opposite ways. A framework that conflated them would have predicted the reverse.

## 7. Programme state after this report

| | before | after |
|---|---|---|
| diseases opening at ×0.50 | 2 | **1** (histiocytic sarcoma) |
| routes open at ×0.50 | 14 | **6** |
| diseases fragile by the named threshold | 0 | 0 |
| robust to a third of modelled rates | 16 | 16 |

Report 339's finding is **not retired**: one disease opening is enough to fail a conjunction.

## 8. Limitations

- Neither per-day rate is measured; both are modelled and both arms are flagged as resting on a
  ceiling.
- Hemangiosarcoma's anchor is 15 dogs, single arm, no concurrent control, historical comparison.
- Histiocytic sarcoma's anchor has **no canine clinical trial** at all.
- The bar derivation turns entirely on an assumed doubling count no canine study reports.
- Covering states in a modelled lattice is not a clinical result.
- Thalidomide's `momp_dependent=False` is a mechanistic judgement about ischaemic death, not a
  measurement.
