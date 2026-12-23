# 300 — Real canine data for the last eleven routes

**Status:** completed. One route closes on real canine data; ten stay `PARTIAL`.
Nothing here is a clinical recommendation.

## The defect in reports 297, 298 and 299

Three reports attacked these eleven routes, each with a better argument than the last, and the
count never moved. All three shared one defect: **they reasoned about the routes instead of
searching for canine measurements bearing on them.** Report 299 went furthest — it invented the
uptake bracket that then decided its own verdict.

One search fixed both halves of what was left.

## 1. The insulinoma neuropathy route closes

Reports 296–299 all said the two candidate mechanisms — metabolic hypoglycaemia and
immune-mediated injury — imply opposite interventions and that *no canine data separates
them*. **That claim was wrong.** According to PubMed, four canine reports discriminate, and all
four point the same way:

| study | n | finding | favours |
|---|---|---|---|
| **Van Ham 1997** ([DOI](https://doi.org/10.1136/vr.141.4.98)) | 1 | recovery from non-ambulatory tetraparesis to "an almost completely normal clinical state" on corticosteroids **despite persistence of hypoglycaemia and hyperinsulinism** | immune |
| **Braund 1987** ([DOI](https://doi.org/10.1177/030098588702400104)) | 21 | the same lesion in **16/21 (76%)** dogs with malignant tumours of many types — bronchogenic carcinoma 59%, mammary adenocarcinoma 59%, melanoma 48%, insulinoma 47% — **none of which cause hypoglycaemia**; demyelination/remyelination predominated | immune |
| **Braund 1987** ([DOI](https://doi.org/10.1111/j.1939-1676.1987.tb01992.x)) | 2 | demyelination, remyelination and axonal degeneration at 18–47% of fibres vs 0–11% in six controls | immune |
| **Moore 2002** ([DOI](https://doi.org/10.2460/javma.2002.221.811)) | 17 | **2 dogs had rapid resolution** of paraneoplastic neuropathy on streptozocin | immune |

Two of these are decisive on mechanism, for reasons that do not depend on authors' opinions:

- **Van Ham 1997 is a direct dissociation.** A deficit caused by hypoglycaemia cannot resolve
  while the hypoglycaemia continues. The deficit resolved; the hypoglycaemia did not.
- **Braund 1987's 21 dogs exclude hypoglycaemia as the necessary cause.** The identical lesion
  appears at 76% in euglycaemic tumour types. A mammary adenocarcinoma does not cause
  hypoglycaemia.

Two more support it mechanistically. **Demyelination predominating** points away from a pure
energy-failure axonopathy, which is characteristically axonal. And **rapid** resolution on
tumour-directed therapy implicates removal of a humoral factor, because axonal regeneration
runs at roughly a millimetre a day and cannot produce rapid recovery over limb-length nerves.

**Named mechanism:** immune-mediated paraneoplastic demyelinating polyneuropathy.
**Named defeater:** immunosuppression, which works independently of glycaemic control, plus
tumour-directed therapy.
**Status: `CLOSED_BY_REAL_DATA`.**

**Evidence strength, stated plainly:** the *mechanism* assignment rests on the 21-dog series.
The *defeater's efficacy* rests on one case report plus 2 of 17 dogs. That is real canine data
and it is low-n. The closure is reported at that strength and is not inflated; a test pins the
n values so a future edit cannot quietly promote it.

## 2. The thyroid reservoir arm meets report 298's criterion — and still fails

Report 299 derived a 2.21 MBq·h/g threshold and then said the question was unanswerable
because nobody had measured canine radionuclide uptake. **Canine uptake is measured**, in
thyroid carcinoma:

- **Chamseddine 2025** ([DOI](https://doi.org/10.1111/vco.13070)), 32 dogs: **specific
  administered activity predicted response** (p = 0.02, OR = 10.28) and the
  **tumour-to-salivary-gland dose uptake ratio predicted survival** (p = 0.02, OR = 1.57).
- **Jegatheeson 2022** ([DOI](https://doi.org/10.1111/vco.12770)), 66 dogs: 35.3% response
  rate (4 complete, 8 partial), PFI 301 d, OST 564 d.
- **Broome 2014** ([DOI](https://doi.org/10.1111/jvim.12406)), 544 dogs: radioiodine "is
  recommended for multifocal disease or metastasis."
- **Jankovic 2024** ([DOI](https://doi.org/10.1177/03009858231217245)), 33 tumours: the
  sodium-iodide symporter, pendrin, TPO and TSHR are expressed in canine follicular **and
  medullary** thyroid carcinomas.

Report 298 found that **zero of six** compartment arms met its coverage criterion. For thyroid
carcinoma an arm meets **both halves** of it and is in routine canine clinical use: beta
emission needs no host effector cell, and TSGR is a measured coverage readout that predicts
survival.

**The route still stays `PARTIAL`**, and the reason is the one report 299 derived. In the same
32-dog study, **metastasis stage remained a strong negative predictor of survival
(p < 0.01, OR = 0.35)**. I-131's beta range is of the order of millimetres, so its absorbed
fraction is **0.067 against a 200 µm deposit and 1.0 against a 2 cm mass**. The canine data
**confirms the geometric model and leaves the route open.**

The obstacle is now precisely identified, and it is not delivery, not coverage, and not
measurability. **It is emitter range.**

Per invariant 2 this does not transfer: the other nine `L6` diseases have no sodium-iodide
symporter equivalent and do not inherit even this.

## Where the routes stand

| | count |
|---|---|
| unclosed at report 299 | 11 |
| **newly closed on real canine data** | **1** |
| **remaining** | **10** |

All ten remaining are `L6` distant-reservoir routes. The insulinoma `L10` route is closed.

## A note on report 298's structural finding

Report 298 established that **`CLOSED_BY_REAL_DATA` = 0 across all 467 atlas rows**, and that
remains true — this closure sits in `the_last_eleven_routes`, not in the mechanism atlas, and
`test_298_no_mechanism_is_closed_by_real_canine_data` still passes unchanged. What report 300
adds is the platform's **first route-level closure resting on canine measurement rather than on
a forward model.** The distinction matters and is kept explicit rather than merged.

## The methodological lesson

Three reports reasoned; none searched. One search closed a route that all three had called
unresolvable, and supplied the measured canine dose-response that report 299 asserted did not
exist. **Reasoning is not a substitute for looking** — and inventing a parameter bracket, then
treating the verdict it produces as a finding, is the specific failure mode to avoid.

## Limitations

- The insulinoma closure's **defeater rests on n = 1 plus 2 of 17**. Corticosteroids were not
  compared against maintained euglycaemia in a controlled series, and no canine study measures
  an anti-neural antibody. The falsifier is stated in `insulinoma_neuropathy_closure()`.
- Braund 1987's 21 dogs had **subclinical** neuropathy detected on teased-fibre studies; the
  inference from subclinical lesion to clinical syndrome is an assumption.
- Chamseddine 2025 is a **32-dog retrospective** with radiomic feature selection, which carries
  real overfitting risk; Broome 2014 and Jegatheeson 2022 are retrospective too.
- TSGR is a *relative* uptake ratio, not an absorbed dose in MBq·h/g. It satisfies report 298's
  criterion of a measurable coverage readout but **does not directly test report 299's
  2.21 MBq·h/g threshold**, which remains unmeasured in dogs.
