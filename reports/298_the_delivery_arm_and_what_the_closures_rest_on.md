# 298 — The reservoir delivery arm, and what the closures actually rest on

**Status:** completed (analysis + audit). Claim level: `computationally_predicted` for the
delivery analysis; the audit section is `completed`. Nothing here is a clinical
recommendation.

This report does two things report 297 asserted instead of checking, and the second one
**downgrades** a claim rather than adding one.

## 1. The delivery arm: I was wrong that coverage is impossible

Report 297 left the ten `L6` distant-reservoir routes `PARTIAL` on this argument: *an occult
reservoir is a delivery problem, and you cannot deliver to a site nobody has localised.*

**That objection is false as stated.** An effector can cover a *compartment* without the
lesion inside it ever being localised — inhaled therapy covers the whole lung, half-body
radiotherapy covers an anatomic volume, elective nodal irradiation covers a draining basin,
intracavitary therapy covers a body cavity, and a ligand-targeted radionuclide goes wherever
the ligand binds. Of the **six** compartment arms assessed here, **zero** need the lesion
localised.

So the question was never whether coverage is possible. It is whether it works. In dogs that
has been tested prospectively, and the answer is why these routes stay open.

### What the canine trials measured

**Positive — in macroscopic disease.** According to PubMed, Khanna 1997 *Cancer*: nebulised
IL-2 liposomes in dogs with spontaneous pulmonary metastases — **2 of 4** dogs with
metastatic pulmonary osteosarcoma had **complete regression**, stable >12 and >20 months,
with minimal toxicity ([DOI](https://doi.org/10.1002/(sici)1097-0142(19970401)79:7%3C1409::aid-cncr19%3E3.0.co;2-3)).
Bronchoalveolar effector lytic activity rose by day 15 — and was back to baseline by day 30.

**Negative — in the occult adjuvant setting, twice, prospectively:**

1. **Rebhun 2025** *Front Immunol* (NCI-COTC030): adjuvant inhaled rhIL-15 with amputation
   and chemotherapy for *localised* canine osteosarcoma, powered to cut metastatic failure
   from a historical 40% to 20%. Disease-free and overall survival came out **statistically
   inferior to a well-validated historical control cohort, and the trial was halted for
   futility** ([DOI](https://doi.org/10.3389/fimmu.2025.1672790)).
2. **Gualtieri 2025** *Vet Comp Oncol*: elective nodal irradiation for canine oral malignant
   melanoma, 100 dogs at four institutions. **"ENI did not measurably alter the oncologic
   outcomes"** — no difference in 1-year nodal (p = 0.174) or distant (p = 0.563)
   progression-free interval; only T-stage survived multivariable analysis
   ([DOI](https://doi.org/10.1111/vco.70005)).

The arm exists, it is deliverable, it clears macroscopic disease, and both controlled canine
tests in the *occult* setting returned futility and no effect. Per the repository's rule that
negative results are first-class outputs, **that is the finding** — and it is a far better
ground for leaving `L6` open than report 297's framing argument was.

### Why it failed, and the criterion that follows

Rebhun 2025 measured a mechanism, not just futility. PBMC cytotoxicity fell significantly
after surgery and again after chemotherapy (**−18.2 ± 16.1%, P < 0.001**), and dogs whose
cytotoxicity *rose* survived longer (**P = 0.004, r = 0.62**). An immune-effector arm was
deployed into a host whose effector compartment the primary therapy had just suppressed.

That yields a design criterion — this report's forward-looking output, and **not** a closure:

> A compartment-covering arm for the occult reservoir must (i) **not depend on host effector
> cells** that surgery and chemotherapy suppress, and (ii) carry a **measurable coverage
> criterion**, because a field or dose chosen against invisible disease is chosen blind.

Both failed arms violate (i) — inhaled IL-15 is an NK/T-cell agonist, and ENI's contribution
beyond local control is substantially immune. Both violate (ii): neither reported reservoir
burden, only survival. **Zero of the six arms assessed meets both conditions today.**

The arm that would: **ligand-targeted systemic radionuclide therapy with absorbed-dose
dosimetry, read out against circulating tumour DNA.** Beta emission needs no host effector
cell; dose plus ctDNA kinetics supply the coverage readout survival cannot. No canine trial
has run it, so **report 298 closes nothing** and the ten `L6` routes stay `PARTIAL`. Naming a
buildable study is not closing an escape route.

## 2. The audit that downgrades a claim

Report 296 part 2 declared its 84 axis closures "inherited" from the atlas's 455/467 closure
rate and left it there. Declaring a weakness beats hiding one, but it is not an audit.
`the_inherited_closures_audited()` checks each route for what it is grounded in:

| | n |
|---|---|
| closures audited | 84 |
| grounded in **real canine data** | **0** |
| grounded in a **forward model** | **84** |
| ungrounded | 0 |
| forward-model closures with non-positive margin | 0 |

Every one is a model prediction. Not one rests on a canine measurement. Chasing that through
the whole atlas gives the structural result:

| `effective_status` across all 467 atlas rows | n |
|---|---|
| `CLOSED_BY_FORWARD_MODEL` | 302 |
| `PARTIAL_BY_REAL_DATA` | 153 |
| `OPEN_UNCLOSED` | 12 |
| **`CLOSED_BY_REAL_DATA`** | **0** |

> **Not one escape route in this platform is closed by canine measurement.** Every closure is
> a forward-model prediction with a named falsifier. Real canine data never clears the closure
> bar — it tops out at `PARTIAL`.

This is a bigger overstatement than report 294's templating defect, and it was concealed by a
headline that reads "455 of 467 admissibly closed." That number is true against the
*admissibility* rule (`CLOSED_BY_FORWARD_MODEL` or `PARTIAL_BY_REAL_DATA` both count), and it
is not a count of demonstrated closures. The breakdown must travel with the number, and
`test_298_no_mechanism_is_closed_by_real_canine_data` now fails if a real-data closure appears
without the governance files being updated to say so.

## 3. A correction to report 297

Report 297 listed PMID 40677085 as melanoma's radiation effector. That paper is Gualtieri
2025 — a **negative** result for elective nodal irradiation. The citation is legitimate for
the *modality precedent* the apoptosis-bypass argument needs (all 100 dogs received
hypofractionated RT ≥ 30 Gy) but must not be read as evidence that nodal compartment coverage
closes a reservoir. The inventory entry is renamed to
"hypofractionated radiotherapy ≥ 30 Gy to oral malignant melanoma" and carries the negative
result in its note. Report 297's verdicts are unchanged: 38 closed, 0 open.

## Final state of the escape programme

| grain | routes | disposition |
|---|---|---|
| mechanism (report 296) | 12 | 11 closed **by forward model**, 1 open (insulinoma neuropathy) |
| SOC axis | 132 | 84 forward-model + 38 forward-model (reports 296–297), **10 `PARTIAL`** |
| atlas, all rows | 467 | 302 model closures, 153 real-data partials, 12 open, **0 real-data closures** |

**11 routes are not closed**, and after this report that rests on measurement rather than on
framing: the delivery arm was sought, found, delivered and prospectively tested in dogs, and
it failed in the setting that matters.

## Limitations

- The two negative trials are a historical-control phase-2 (Rebhun 2025) and a
  four-institution retrospective (Gualtieri 2025). Neither is a randomised controlled trial,
  and Gualtieri explicitly cautions about non-standardised staging and population
  heterogeneity. They are the best available canine evidence, not definitive.
- The coverage criterion is **derived from two failures**, so it is a hypothesis about why
  they failed, not an established principle. Its falsifier is stated in
  `the_coverage_criterion()`.
- Khanna 1997 is n = 4 for the osteosarcoma subgroup. Two complete regressions in four dogs
  is a real signal and a very small denominator.
- The audit confirms each closure is grounded and that model margins are positive. It does
  **not** re-derive the atlas's evidence grading or establish that the underlying verdicts are
  correct.
