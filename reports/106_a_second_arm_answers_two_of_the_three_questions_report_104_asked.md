# Report 106 — A second arm answers two of the three questions report 104 asked

**Status:** computationally_predicted (CP-081). **No route status changed.** The lymphoma program
stands where report 105 left it: **9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.**

## What this report is for

Report 104 closed L5, L7 and L10 with the CD47/SIRPα phagocytic arm, bringing the count to nine
closed routes, and recorded the cost of doing it that way in
`orthogonal_arm_closure.the_single_point_of_failure()`:

> nine of the ten cells now rest on one mechanism … what would decorrelate it is *a second
> antigen-independent, MOMP-independent arm with a canine rate*.

That is a specification with three conditions. This report prices a second arm against it and
finds it meets **two**.

## The arm

Low-dose-rate sequential half-body radiotherapy (LDR-HBRT), 6 Gy total, delivered as two
half-body fractions. According to PubMed, two canine studies, both **controlled**, which between
them are the strongest outcome evidence in this repository for any non-chemotherapy arm:

- **PMID 42525883** ([DOI](https://doi.org/10.1093/jvimsj/aalag144)) — 75 treated dogs against 115
  controls on a no-maintenance L-CHOP backbone. 6 Gy at 8–14 cGy/min, laterally opposed 6 MV
  photon fields at extended source-to-skin distance. Median PFS **532 d** (95% CI 389–782) vs
  **296 d** (260–331); median OS **752 d** (526–963) vs **457 d** (382–553); both *P* < .0001.
- **PMID 37700548** ([DOI](https://doi.org/10.1111/jvim.16840)) — 9 prospectively enrolled dogs
  against 9 blind-matched historical controls, stage III+ substage a B-cell, all in complete
  remission before irradiation. Two-year disease-free **56% vs 0%**; two-year survival **78% vs
  11%**; **median DFI and median OS both NOT REACHED** at the 730-day horizon against 261 d and
  286 d. HR 0.218 (0.06–0.77) and 0.173 (0.03–0.839). Stopped early on interim analysis.

The second is a **censored** survival shape in a controlled canine comparison — the shape report
034 permits to close, and one almost nothing else in this program has.

## What the arm is worth in this platform's units

Inverting each median on report 094's pinned lethal-burden depth (`DERIVED_DEPTH_LOGS`, the same
depth L4, L6 and L7 use) and differencing treated against control gives the arm's course-averaged
increment:

| Endpoint | treated /day | control /day | increment /day | % of bar | course logs | α_eff /Gy |
|---|---|---|---|---|---|---|
| PFS (42525883) | 0.083487 | 0.078294 | **0.005193** | 5.8% | 1.200 | 0.2878 |
| OS (42525883) | 0.085392 | 0.082418 | **0.002974** | 3.3% | 0.971 | 0.2330 |
| DFI (37700548) | ≥ 0.085253 | 0.076724 | **≥ 0.008529** | ≥ 9.5% | ≥ 2.704 | ≥ 0.6486 |

**0.0030–0.0085/day, 3.3–9.5% of the bar.** A real, controlled, measured canine arm — that closes
nothing on its own. Nothing in the ten-route enumeration has a requirement that small.

## The effective α is inverted from the outcome, not taken from a table

The canine α for lymphoma is not measured. So rather than assume one and multiply out, this report
multiplies each increment by its own endpoint duration to get the **course-level depth** the arm
adds, then solves `SF = exp(−(αD + βD²))` at D = 6 Gy, α/β = 10 for the α that reproduces it. That
is the only defensible direction: the measurement constrains the parameter, not the reverse.

`α_eff` is explicitly an **effective whole-body-equivalent** value. It absorbs the half-body
geometry, the inter-fraction interval, translocation of malignant cells from the unirradiated
half, and repopulation. **It is not a radiobiological α for canine lymphoma cells**, and a reader
who uses it as one will overstate what 6 Gy does to a cell. This is stated in
`effective_alpha_bracket()["what_alpha_eff_absorbs"]` and tested.

That the geometry carries much of the shortfall is not speculation. According to PubMed, PMID
42525883 reports on multivariable analysis that a **delay of more than 3 days between the cranial
and caudal fractions negatively impacted PFS (P = .002)** — direct canine evidence for the
translocation mechanism PMID 37700548's authors name as the protocol's central therapeutic
problem.

`sweep_effective_alpha()` re-attributes the *measured* depth across α/β from 3 to 20:
**ROBUSTLY_OPEN, 0/2002.** Changing α/β moves α and the depth together and cannot manufacture
kill. The sweep is in the module to make that impossibility explicit, not to look for a corner.

## Orthogonality: two axes out of three

| Axis | Orthogonal? | Why |
|---|---|---|
| Efflux (L1) | **Yes, by physics** | a photon is not P-glycoprotein cargo; dose is not attenuated |
| Antigen (L2, L7's antigen-negative corner) | **Yes, by physics** | the arm engages no target |
| The mitochondrial pore (L4, L8) | **No** | PMID 37700548 attributes LDR lymphocyte selectivity to "the induction of apoptotic pathways"; radiation kill in lymphoid cells runs substantially through p53-dependent MOMP |
| The cell cycle (L5) | **Not priced** | probably orthogonal — interphase apoptosis needs no cycle — but no canine measurement here separates cycling from non-cycling kill under irradiation |
| Anatomy (L6) | **No** | see below |

PMID 37700548's authors state the chemotherapy axis directly: *"intrinsic and acquired mechanisms
of cell resistance to chemotherapy and radiation are independent."*

So report 104's recorded weakness is **partially** discharged, and the module says exactly how
much: *"Report 104 asked for an antigen-independent, MOMP-independent arm and this one is
antigen-independent only."* L1, L2 and L7's antigen-negative corner no longer rest on the
phagocytic arm alone. **L4 and L8 — the two routes whose closures are built on the target running
no death programme — still rest on one mechanism.** That is the axis that matters most, and it is
unmoved.

## Why this cannot be applied to L6

L6 is the CNS sanctuary route and the obvious hope is that a barrier-independent modality answers
it. It does not, here, for a reason that is not about radiobiology: **PMID 42525883 excluded dogs
whose disease was predominantly extra-nodal, naming central nervous involvement among the
exclusions.** The dataset says nothing about the CNS compartment *by design*, and neither paper
states where the cranial field border sits, so whether the brain is inside the treated volume is
not extractable from either.

The arithmetic is reported anyway and labelled as arithmetic: the increment would cover **25.6%**
of L6's 0.020263/day deficit at the PFS figure and **42.1%** at the censored bound. Both numbers
are in `covers_this_share_of_l6s_deficit_if_it_could`, alongside the string *"it cannot be applied
to L6, so these shares are arithmetic and not evidence"*. Report 105's L6 requirement stands
unmet.

## The ceiling is marrow, and it is measured

Escalating the dose or shortening the interval is where the lost logs would come from, and both
are bounded by a measured toxicity. According to PubMed, before the caudal fraction PMID 42525883
found grade 3 bone-marrow hypocellularity in **16%** of the in-house group and **40%** of the
referral group, with nine dogs needing repeat aspirates for insufficient recovery; grade 3/4
toxicity occurred in 4.5% of treatments overall.

**The arm is marrow-limited rather than biology-limited.** That is a different and more tractable
constraint than most in this program — a marrow-sparing variant (nodal-field or total-skin
geometry, stem-cell support, interval compression under growth-factor cover) is an engineering
question rather than a biological unknown. **Nothing here prices one**, and this report does not
claim the increment would grow if one were built.

## Negative results recorded

1. The arm **closes no route**. Its increment is 3.3–9.5% of the bar at 6 Gy.
2. It is **not MOMP-independent**, so it does not discharge the half of report 104's requirement
   that bears on L4 and L8.
3. It **cannot be applied to L6**, the only non-closed route, because the larger study excluded
   the relevant dogs.
4. Neither comparison is **randomised**: the larger uses a contemporaneous institutional control,
   the smaller a blind-matched historical control and stopped early on interim analysis, which
   inflates effect size. The treated arms also differ from controls in chemotherapy schedule,
   which PMID 37700548's authors address and cannot eliminate.
5. `sweep_effective_alpha()` is **ROBUSTLY_OPEN at every α/β**, as it must be.

## What would move this

- A canine LDR-HBRT series that **reports the cranial field border** and includes or stratifies
  CNS-involved dogs — the only way this modality could bear on L6.
- A **marrow-sparing geometry** with a measured increment, which would test whether the 3.3–9.5%
  is set by the dose or by the half-body geometry.
- An arm that is **MOMP-independent** — the NK arm (blocked on one canine persistence half-life,
  report 063) or the BH3-mimetic (blocked on 18 uncollected per-dog EC₅₀s, PMID 36433867). Either
  would discharge the half of report 104's specification this arm leaves standing.
- A canine *in vitro* α/β or clonogenic survival curve for lymphoma, which would let `α_eff` be
  compared against a cellular α and the geometry loss quantified directly rather than absorbed.

## Code

`src/canine_onc/escape/radiotherapy_arm.py`; 12 tests in `tests/test_onc_escape.py`;
`orthogonal_arm_closure.the_single_point_of_failure()` gains
`partially_decorrelated_in_report_106`, which does **not** retract the original requirement.
