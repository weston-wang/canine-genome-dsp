# Report 118 — Radiotherapy is refused by measurement, not by missing data

**Route:** L6 (sanctuary), touching L7 · **Disease:** lymphoma · **Verdict effect:** none — L6 stays
PARTIAL, the programme stays NOT DURABLE · **Claim level:** computationally_predicted
(claim graded **CONTRADICTED**, non-load-bearing)

## The omission

Report 112 convicted report 107's compartment clearance bracket because five of the six canine
CNS-lymphoma cases carried concurrent CNS radiotherapy; report 116 confirmed that from the source's
own words. The repository then left radiotherapy as a **confound** and never priced it as an **arm**
— despite it being barrier-independent by physics, non-cycle-specific, and received by the two
longest-surviving dogs in the series (286 days with 44 Gy; 84 days with six fractions).

`radiotherapy_arm` does price radiotherapy, but it prices **low-dose-rate sequential half-body** RT
at 6 Gy, and correctly refuses to apply it to L6: PMID 42525883 excluded dogs with predominantly
extra-nodal disease, naming CNS involvement, and neither source states where the cranial field
border sits. That is a sound conclusion about a **different modality**. CNS-directed radiotherapy —
focal, fractionated — was never priced at all.

There is no canine CNS-lymphoma radiotherapy literature whatsoever: the search returns zero.

## The answer is refusal, and it comes from measurement

According to PubMed, PMID 10563430 ([DOI](https://doi.org/10.1023/a:1006206602918)) — Nelson,
*Journal of Neuro-Oncology* 1999, a radiation oncologist's review:

- At whole-brain **40 Gy plus a 20 Gy boost**, the Radiation Therapy Oncology Group measured a local
  control rate of **39%**, with **79% of recurrences inside the 60 Gy region**, and median survival
  11.6 months.
- This is *"quite different from the response of non-CNS Diffuse Large Cell Lymphoma where doses of
  30-40 and >40 Gy have a **75-90% local control rate**."*
- *"Neither systemic lymphoma nor PCNSL have a classic radiotherapy dose response."* What exists is
  a **threshold** between 30 and over 50 Gy, median 40 Gy.

The middle point is what makes this an L6 finding rather than a statement about lymphoma
radiosensitivity: **hold the histology fixed, change only the compartment, and 2.1× of the local
control disappears — at a higher dose.**

The third point is a structural objection to my intended method. A threshold is not a gradient, so
the linear-quadratic form is refused for this disease on its own terms, independently of any alpha.
That is why no sweep over alpha appears in this module as a closure test.

## The LQ model is falsified here by this repository's own numbers

I was about to multiply out an LQ model and price the arm optimistically. Doing it with the
repository's own figures stops that:

| α (per Gy) | depth at 60 Gy in 2 Gy fractions | vs 7.00-log compartment burden |
|---:|---:|:---|
| 0.2239 (exact eradication) | 7.00 logs | threshold |
| 0.2330 (`radiotherapy_arm` low) | 7.29 logs | eradicates |
| 0.2878 (`radiotherapy_arm` high) | 9.00 logs | eradicates |

The alpha that reproduces exactly the 7-log burden, **0.2239/Gy, lies below the whole inverted
range**, so no value in that range escapes the overprediction. The model predicts eradication
across it. **The measurement is 39%.** This is not a badly chosen parameter.

One transport is declared rather than hidden: `radiotherapy_arm` inverts its alpha from a **single
6 Gy fraction** and warns that the value absorbs geometry, inter-fraction interval, translocation
and repopulation — *"a reader who uses it as one will overstate what 6 Gy does to a cell."* Carrying
it into a thirty-fraction calculation is exactly that misuse. The argument does not rest on it: the
conclusion holds for **any** alpha at or above 0.2239/Gy, and the inverted range is quoted only to
show that this repository's own figures sit inside the overpredicting region.

The range is now read from `effective_alpha_bracket()` rather than hard-coded from that module's
prose — it is stated there in a docstring and exported as no constant, which is instance (b) of the
defect class again. My first draft hard-coded it.

## What the failure is not, and therefore what it is

| Mechanism | Status |
|:---|:---|
| Delivery | **excluded** — 79% of recurrences were *inside* the 60 Gy region |
| Penetration | **excluded by physics** — a photon has no blood–brain barrier |
| Target | **excluded by physics** — the modality engages no antigen |
| Cycle-gating | **excluded** — radiation kill in lymphoid cells runs substantially through interphase apoptosis |

What remains is a **resistant subpopulation inside a fully dosed volume.** That is clonal
heterogeneity — **L7's route, surfacing inside L6's compartment.** The ten-cell conjunction cannot
express that coupling, which is precisely the cost report 104 recorded. Closing L6 with
radiotherapy would require L7's closure to hold *inside* the sanctuary, which no cell in this
programme asserts.

## It also explains something the repository already held

Three of the five canine cases that received CNS radiotherapy were euthanised within ten days.
Report 112 recorded that as grounds to distrust the clearance bracket — correctly — but without an
account of it. The human outcome supplies one: radiation does not reliably control this disease in
this compartment, even at 60 Gy.

## What is *not* being claimed

Nothing here says radiotherapy does nothing. According to PubMed, PMID 17947720
([DOI](https://doi.org/10.1200/JCO.2007.12.5062)) reports **23.4 Gy as consolidation** after
chemotherapy-induced complete remission, with 2-year overall survival 67% and PFS 57%. What is
refused is radiotherapy as the arm that **closes the compartment on its own evidence**.
Consolidating a remission that something else induced is a different claim, and this programme's
conjunction asks for the inducing arm.

## The same search corroborated report 117's arm

According to PubMed, PMID 27132696 ([DOI](https://doi.org/10.1016/S2352-3026(16)00036-3)) —
IELSG32/MATRix, **227 patients, randomised phase 2** — adding **systemic thiotepa** 30 mg/m² to
methotrexate–cytarabine–rituximab raised complete remission from **23% to 49%** (HR 0.46), and from
30% with rituximab alone.

That is report 117's arm, in the right disease compartment, with its contribution isolated by
randomisation — consistent with the CSF:plasma parity of PMID 2491958 being the mechanism. It is a
**complete-remission proportion in humans, not a canine kill rate**, so report 117's deciding sweep
(thiotepa ≥ 81.8% as potent systemically as the priced canine lomustine) is untouched.

## Limitations

- The RTOG figures are **quoted through a review**, not read from the primary trial report.
- Local control is a population statistic over an unmeasured burden distribution. What is falsified
  is the model's prediction of **near-universal control**, not a point estimate for any dog's
  compartment.
- The 1e7 compartment burden is this programme's own partition and is measured in no dog.
- No canine CNS-lymphoma radiotherapy series exists, so **nothing on the canine side checks this
  transfer.** It is admitted because it runs in the negative direction: a modality that fails
  in-field at 60 Gy in humans is not promoted to a closing arm in dogs. A negative transfer carries
  the weaker burden of the two.

## Negative result

Eighth consecutive report leaving L6 PARTIAL, and the first to close off an entire modality rather
than narrow a parameter. The claim is graded **CONTRADICTED** and marked non-load-bearing: a refusal
closes an avenue, it does not create an open gap. Recording why a plausible arm fails is worth as
much as pricing one that works, and in this case it cost less than the report that would have
priced it wrongly.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both stipulated inputs are declared in `stipulated_inputs`.
