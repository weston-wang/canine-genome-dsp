# 302 — The reservoir terminus, against a named external evidence map

**Status:** completed. Verdict: the ten `L6` routes stay **PARTIAL** and are **reported OPEN
faithfully**, which is what invariant 7 requires of them. Nothing here is a clinical
recommendation.

## What this report fixes

Report 301 ended on a blanket statement it had not earned: that seven of the nine `L6` diseases
have no targeting vector, having searched only two. Invariant 7 permits a completeness claim
**only against a NAMED external taxonomy**. One exists, and this report uses it.

## The named external taxonomy

According to PubMed, **Becker 2026**, *Seminars in Nuclear Medicine*
([DOI](https://doi.org/10.1053/j.semnuclmed.2026.10.005)): "Companion animal nuclear medicine:
A translational evidence map for dogs and cats." A **PRISMA-aligned systematic evidence map**
drawn from MEDLINE via PubMed and Web of Science Core Collection, with supplementary Google
Scholar searching, reference-list screening and citation mining. **228 articles included.**

Its own accounting: **176 imaging alone, 34 therapy alone, 18 both** — **52 therapy articles in
total**, across dogs *and* cats *and* every indication. The canine domains it names are
"oncology PET/CT, osteosarcoma imaging and therapy, renal and hepatobiliary functional
scintigraphy, portosystemic shunt imaging, neurology/behavioural imaging, thyroid carcinoma and
radiosynoviorthesis."

For canine **oncologic radionuclide therapy** that is **osteosarcoma and thyroid carcinoma**.
Nothing else.

## What that settles

Report 300 found thyroid's arm; report 301 found osteosarcoma's, plus one pheochromocytoma case
report. Against Becker 2026 those are not two lucky hits — **they are the field.** The gap for
the remaining seven is a property of the evidence base, not of how hard this repository
searched.

| disease | status | vector | evidence |
|---|---|---|---|
| osteosarcoma | **tested and failed** | bone-seeking phosphonate (Sm-153-EDTMP) | 35 dogs, MST 100 d vs 134 d amputation-only, not significant |
| pheochromocytoma | **tested, n = 1** | noradrenaline transporter (I-131-MIBG) | 1 dog, stable 1.5 mo then progression by 5 mo |
| agasaca | no canine literature | none identified | — |
| gastric/intestinal carcinoma | no canine literature | none identified | — |
| hemangiosarcoma | no canine literature | none identified | — |
| mast cell tumour | no canine literature | none identified | — |
| melanoma | no canine literature | none identified | a PubMed search for canine melanin-targeted radionuclides returns zero |
| pulmonary carcinoma | no canine literature | none identified | — |
| urothelial | no canine literature | none identified | — |

Thyroid carcinoma, assessed in report 300, is the second tested arm and also failed on occult
disease: metastasis stage remained a strong negative survival predictor (OR = 0.35).

## Independent corroboration of the model's structure

**Maitz 2024**, *Vet Comp Oncol* ([DOI](https://doi.org/10.1111/vco.12969)), reviewing
companion-animal models in radiopharmaceutical development, names the key translational
challenges as "alterations in tumour microenvironment, hypoxia, **heterogeneity, and
geometry**", and observes that "the scale and geometry of tumours in dogs more closely mimics
those in humans than murine tumour models."

**Heterogeneity and geometry are exactly the two terms reports 299 and 301 modelled** — geometry
from the mean-chord absorbed fraction, heterogeneity from Kvinnsland 2002's canine
autoradiography — arrived at independently. An external review of the field names the same two
as governing.

This corroborates the model's **structure, not its magnitudes.** Maitz 2024 does not validate
the 133 µm optimum, the 2.21 MBq·h/g threshold or the 19% heterogeneity penalty. A test pins
that distinction, so an external citation cannot become a licence to inflate the model's
precision.

## The terminus

- **2 diseases** have a vector, it was given to dogs, and it **failed on occult disease**.
- **1 disease** has a vector tested in **one** dog, which progressed.
- **7 diseases** have **no canine targeted radionuclide therapy literature at all**, against a
  named external systematic evidence map.

Closing any of them would mean asserting an outcome for a therapy that **either failed when
tested or has never been administered to a dog**. That is the fabrication invariant 1 forbids
and the sub-bar promotion invariant 7 structurally refuses.

## What would close them

For **osteosarcoma**: a canine trial of **Ra-223** — a bone-seeking *alpha* emitter, for which
report 301 found **zero canine records** — read out against a measured absorbed dose and
circulating tumour DNA. The targeting vector already exists in that disease; only the emitter is
wrong.

For the other eight: a targeting vector must be **identified at all** before dosimetry is even a
question. That is axis `L2`'s problem, not `L6`'s.

## Five reports did not move the count

Reports 297–302 closed **zero** `L6` routes between them. What they produced is a reason that
went from a framing argument → two prospective canine failures → a named physical threshold →
a measured uptake-heterogeneity penalty that **invalidated part of report 299's own
conclusion** → a per-disease account grounded in an external systematic review.

Reporting an open route faithfully is what invariant 7 asks for. Promoting it is what invariant
7 refuses. The ten routes are open, and after six reports that statement rests on the published
state of the field rather than on an argument of mine.

## Limitations

- Becker 2026 is an **evidence map, not a meta-analysis** — it explicitly declined formal
  meta-analysis because of heterogeneity in species, indication, radiopharmaceutical, protocol,
  comparator and outcome reporting. It establishes what literature *exists*, not pooled effect
  sizes.
- "No canine literature" means **none indexed by the databases Becker 2026 searched, plus my own
  targeted searches**. Unpublished work, conference abstracts and non-indexed veterinary
  journals are outside both.
- The per-disease table records **vector status, not biological plausibility**. A disease with
  no identified vector may still have a targetable antigen nobody has radiolabelled.
- Maitz 2024 corroborates which variables matter. It does **not** validate any number this
  platform computed.
