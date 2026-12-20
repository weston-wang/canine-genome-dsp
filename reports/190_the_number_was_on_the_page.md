# 190 — The number was on the page

**Route:** L6 (sanctuary), lymphoma. **Sub-compartment:** peripheral nerve (neurolymphomatosis).
**Module:** `canine_onc.escape.l6_measured_marking_fraction`
**Claim level:** computationally_predicted (CP-164). **Corrects:** CP-162 and CP-163.
**Arm status: REFUTED ON MEASURED DATA. Route status: PARTIAL. Programme: NOT DURABLE.**

## The defect

Reports 188 and 189 both treated the achievable scrambled fraction as a quantity with no
measurement and swept it log-uniformly across its whole physical range. The source that
establishes the mechanism reports it. According to PubMed, Singh et al., *Bioeng Transl Med*
2021;6(3):e10233 ([DOI](https://doi.org/10.1002/btm2.10233), PMID 34589605) gives the
Annexin V-positive fraction for **seven conditions across two human tumour cell lines**, plus
knockdown and transfection controls.

That is report 150's defect in a third form. The first was a bracket that could not refuse
(report 150). The second was a bracket that could not admit (report 189). This is a bracket
laid over a number that was already on the page.

## What the measurement says

| Condition | Annexin V⁺ | control |
|---|---|---|
| MDA-MB-231, 33 kHz US alone | 0.13 | 0.06 |
| MDA-MB-231, paclitaxel 10 nM + US | 0.17 | 0.13 |
| MDA-MB-231, nocodazole 50 nM + US | 0.20 | 0.10 |
| A375p melanoma, US alone | 0.14 | 0.06 |
| **A375p, nocodazole 50 nM + US** | **0.24** | 0.12 |
| **MDA-MB-231, RhoA V14 transfection + US** | **0.52** | 0.18 |
| MDA-MB-231, Piezo1 KD + US (control) | 0.10 | 0.10 |

Report 189's corrected requirement is **0.8558** at the binding floor rate and **0.7093** at
the ceiling rate.

- Highest fraction under **any** condition: **0.52** — short of the easier requirement by
  **1.36-fold** and of the binding one by **1.65-fold**.
- That corner needs transfection with constitutively active RhoA, which has **no in-situ route
  to a nerve trunk**. Report 142's second horn, returning.
- Highest fraction by any **pharmacological** combination: **0.24** — short by **2.96-fold**
  and **3.57-fold**.

**The arm is refuted on the measurement, not open for want of one.** Nothing measured clears
either requirement, and the deliverable corner misses by more than threefold.

A second modelling error follows from the same source: the Annexin V assay was run **12 h after
insonation**, so these are endpoint apoptotic fractions, not a transient surface-exposure duty.
Report 189's duty-cycle framing is the wrong shape for this readout.

## The fluence ceiling was in the wrong unit class

Report 188 enforced `NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2 = 100.0` on this arm as a
refusal condition, and I recorded that as a **defect fixed** (bound enforcement 1 → 0). It was
a defect **introduced**. That constant is the maximum tolerated **light** fluence from a
topical aminolevulinic acid photodynamic trial (PMID 33470897). Mechanoptosis is a mechanical,
non-sensitised acoustic modality with no photosensitiser. An optical energy density cannot
bound an acoustic exposure; the verdict the comparison produced was arbitrary.

This is precisely the blind spot `l6_one_sided_bound_estimator.the_chain_is_unit_consistent()`
named at report 178 — *"the blind spot is unit-within-dimension and is NOT one of its six
triaged findings"* — and for which no detector was ever built. `kind_agreement_audit`'s
vocabulary is dimensional, so an optical `MJ_CM2` compared against an acoustic exposure reads
as kind-agreeing. A named, unbuilt detector let a real false enforcement through, and the
enforcement was recorded in `RESEARCH_STATUS.json` as progress.

## Priced in the right unit class

According to PubMed, Jiang et al., *Sci Rep* 2016;6:22773
([DOI](https://doi.org/10.1038/srep22773), PMID 27102358) gives a measured in-vivo nerve
exposure envelope: rat sciatic nerve reversed autograft, transcutaneous, **1 MHz, 20% duty,
PRF 1 kHz, SATA 250 / 500 / 750 mW/cm², 5 min per session every other day for 12 weeks**.
250 mW/cm² improved axonal regeneration; 750 mW/cm² was statistically indistinguishable from
untreated control on gait index, CMAP recovery, muscle wet weight and fibre density. Needle
thermometry beside the nerve showed **no temperature change at any of the three intensities**,
so the whole envelope is non-thermal.

The arm's exposure is 33 kHz, 7.7 mW/cm², 50% duty, 2 h.

| Comparison | Value |
|---|---|
| intensity fold below the lowest beneficial nerve dose | 32.5× |
| **mechanical index ratio to the lowest beneficial dose** | **0.97** |
| mechanical index ratio to the highest tolerated dose | 0.56 |
| cumulative session time vs any nerve session | 24× longer |

Mechanical index is the right metric for a mechanism its own source establishes as non-thermal
and cavitation-mediated: for a plane wave `MI ∝ √I / √f`. Intensity alone makes the arm look
32-fold safe; on the index it sits **level with the lowest beneficial nerve dose** (within 4%)
and 1.8-fold below the highest tolerated one. Pricing on intensity rather than the index would
have understated the hazard, because at fixed intensity the index rises as frequency falls —
and this arm runs 30-fold lower in frequency.

**Fluence feasibility: PLAUSIBLE ON THE MECHANICAL INDEX, UNTESTED ON DURATION** — a sharper
statement than report 189's UNDETERMINED, and arrived at by fixing a unit error rather than by
acquiring data.

## What this does not establish

Nine limits in `what_the_measurement_does_not_establish()`. The substantive ones:

1. **No canine evidence.** Every fraction is human tumour cell lines in vitro.
2. **No lymphoma cell line.** Breast carcinoma and melanoma; a canine B-cell line might
   scramble differently, in either direction.
3. The nerve envelope is **rat** sciatic nerve at 1 MHz, transferred to 33 kHz on the index.
   The index is the right metric; the 30-fold frequency transfer is not itself validated.
4. **No nerve study retrieved tests a 2 h continuous session.** The intensity arm of the
   dosimetry is settled; the duration arm is not.
5. Cells were insonated on matrigel in a water tank 8 cm above the transducer. Neither the
   acoustic field in a nerve trunk nor the attenuation reaching it is modelled.
6. The refutation is of **this arm at this requirement**. The other two marking nodes report
   188 identified remain separately unpriced.
7. `l6_mechanoptotic_marking_arm` still enforces the optical ceiling in code. The application
   is withdrawn in the record; the code is left as evidence of the error.

## The one lead this leaves

The RhoA V14 corner reaching 0.52 against 0.13 for ultrasound alone shows the mechanism's
ceiling is **contractility-limited, not intrinsic**. A pharmacological contractility agonist
with access to the endoneurium would be the thing to price. No such agent is priced here, and
inventing one would be fabrication.

## Status

`program_closure_summary()` read, not asserted: 9 of 10 lymphoma routes closed,
`partial = ('L6',)`, `open = ()`, verdict **NOT DURABLE**. Refuting an arm removes a candidate;
it does not move a route. This is a negative result, recorded as a first-class output.
