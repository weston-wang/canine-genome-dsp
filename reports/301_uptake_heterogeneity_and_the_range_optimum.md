# 301 — Measured canine uptake heterogeneity, and the range optimum it creates

**Status:** completed. Verdict: the ten `L6` routes stay **PARTIAL**. This report **closes
nothing** and makes the reservoir problem harder. Nothing here is a clinical recommendation.

## Report 300 made the same mistake it diagnosed

Report 300 diagnosed a defect in reports 297–299 — reasoning about routes instead of searching
for canine measurements — and then committed it. It asserted that the nine non-thyroid `L6`
diseases "have no equivalent of the sodium-iodide symporter." **That was not searched, and it is
wrong for at least two of them.**

According to PubMed:

**Osteosarcoma has a transporter-equivalent arm, given to dogs since 1996.** Bone-seeking
phosphonates localise to mineralising bone with no lesion localised:

| study | n | result |
|---|---|---|
| **Barnard 2007** ([DOI](https://doi.org/10.2460/javma.230.12.1877)) | 35 | 63% improved lameness; **median survival 100 d vs 134 d** for 162 amputation-only historical controls — **not significantly different** |
| **Vancil 2012** ([DOI](https://doi.org/10.2460/javma.240.11.1310)) | 20 | 4 subjective improvements, **13 progressive disease**, MST 144 d |
| **Milner 1998** ([DOI](https://doi.org/10.4102/jsava.v69i1.802)) | 9 | 1 complete involution to 20 mo, 2 non-responders, rest progressed; tumour-to-contralateral-limb uptake ratios measured |
| **Moe 1996** ([DOI](https://doi.org/10.1111/j.1748-5827.1996.tb01782.x)) | 1 | no recurrence or metastasis at 21 mo after maxillectomy + two doses |

**Pheochromocytoma has one too** — the noradrenaline transporter, via MIBG. **Bommarito 2011**
([DOI](https://doi.org/10.5326/JAAHA-MS-5605)), 1 dog, two 370 MBq doses of I-131-MIBG:
moderate uptake, stable disease 1.5 months, progression by 5 months, death 3 weeks after the
second dose.

The largest series is a **survival negative**. The arm palliates and does not extend life. Only
the single-dog adjuvant case suggests otherwise, and n = 1 is not a series.

## The measurement report 299 said nobody had made

**Kvinnsland 2002** ([DOI](https://doi.org/10.1007/s00259-001-0693-1)) measured radionuclide
uptake *inside* a spontaneous canine osteosarcoma, by digital-silicon-detector autoradiography
of sections containing both tumour and normal bone:

> "In the primary tumour, the uptake of ¹⁵³Sm was **highly heterogeneous**, while ⁸⁹Sr was more
> uniformly distributed."

Report 299 assumed a **uniform source**. It therefore could only err in the optimistic
direction: a region with no uptake receives dose only from its neighbours.

## The range optimum — why report 299's conclusion was incomplete

Heterogeneity does not simply subtract from the absorbed fraction. It pushes the **opposite**
way from deposit size, and that is this report's substantive result.

- A **short** range maximises the energy retained in a small deposit (report 299's `φ`).
- A short range **cannot bridge a cold region.** Rescuing an unlabelled volume requires
  cross-fire from labelled neighbours, which needs range of order the heterogeneity correlation
  length.

The two requirements fight, so the optimum is **interior**:

```
eta(R, L, f) = f + (1 - f) * min(1, R / L)
effective(d, R) = phi(d, R) * eta(R, L, f)
```

For a 200 µm deposit the optimum sits at **≈ 133 µm — the deposit's own mean chord length
(4r/3)** — and is robust across the swept uptake-fraction bracket (135, 135, 130 µm at f =
0.25, 0.50, 0.75).

| candidate | uniform `φ` (report 299) | with heterogeneity |
|---|---|---|
| At-211 α (60 µm) | 1.000 | 0.650 |
| **Ac-225 α (70 µm)** | **1.000** | **0.675** |
| **optimum (~133 µm)** | 1.000 | **0.833** |
| Sm-153 β (~3000 µm) | 0.044 | 0.044 |
| Y-90 β (11 000 µm) | 0.012 | 0.012 |

**Both real candidates miss the optimum, in opposite directions.** Sm-153's beta range is far
too long. Ac-225 and At-211 are *shorter* than optimal and pay a ~19% heterogeneity penalty
that report 299 never scored. Report 299's conclusion — range-match and the route closes — was
incomplete.

A long-range emitter takes no additional heterogeneity penalty; it was already losing on
geometry.

## The informative negative

**A PubMed search for radium-223 in dogs returns zero records.** Beta-emitting bone-seekers
have been given to dogs since 1996, and Ra-223 is a bone-seeking **alpha** emitter — the
range-matched, transporter-equivalent arm the geometry asks for, in the one disease that
already has the targeting vector. **No dog has received it.**

That is the specific buildable study, and its absence is exactly why the route cannot close on
evidence rather than on assertion.

## Verdict

**Ten `L6` routes stay `PARTIAL`.** This report corrects an unsearched claim, adds a measured
canine failure mode that makes the problem harder, and names the study that would settle it.
None of that is a closure.

## Limitations

- **The heterogeneity model is coarse by construction.** `eta` is a first-order correction to a
  uniform-source assumption, not a transport calculation. It treats cross-fire as a step
  function of `R/L`; real cross-fire falls off continuously with distance.
- **The correlation length is an assumption.** Kvinnsland 2002 reports uptake as "highly
  heterogeneous" but publishes no correlation length, so 200 µm is a neutral choice set to the
  deposit scale, and the uptake fraction is swept over 0.25–0.75. The *existence* of the
  penalty is measured; its *magnitude* is modelled.
- Kvinnsland 2002 is **one dog, one tumour**, and concerns the primary tumour rather than a
  micrometastasis. Whether micrometastatic uptake is equally heterogeneous is unmeasured.
- The Sm-153 series are **retrospective with historical controls** (Barnard 2007, Vancil 2012)
  or small case series (Milner 1998, Moe 1996). Barnard 2007's comparator is a separate cohort
  of 162 dogs, not a randomised arm.
- Bommarito 2011 is **n = 1**. One dog says nothing about whether MIBG can work in canine
  pheochromocytoma; it establishes only that the vector localises.
- Seven `L6` diseases still have **no identified transporter-equivalent vector**. This report
  does not claim to have searched all of them exhaustively — it claims report 300's blanket
  assertion was false, which two counterexamples establish.
