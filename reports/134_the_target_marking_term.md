# Report 134 — The target-marking term, and the two numbers L6 now turns on

**Status:** computationally_predicted. **Route status: L6 PARTIAL. Programme verdict: NOT DURABLE.**
Nothing in this report promotes an open route.

## What this report supplies

Reports 132 and 133 left L6 in an unusual state: an effector that is present, competent,
renewable and fast enough, facing a target with nothing on it to engage. Report 133 localised
the deficit to exactly two missing requirements in the binding sub-compartment — *target
surface signal to engage* and *opsonin delivery to the endoneurium of a nerve trunk* — and
`l6_effector_reach` had already named its shape: `THE_DEFICIT_IS_A_SURFACE_SIGNAL`.

The platform's `ARM_TABLE` prices kill rates. It has never been able to price an agent whose
product is a **surface marking on the target** rather than a death. This is the fourth instance
of that defect (report 121's mobiliser, `l6_effector_reach`'s calreticulin partner, report 131's
effector modifier, report 133's target marker). `l6_target_marking_term` supplies the term.

## Why radiation, and why report 118's refusal does not reach this use

Report 118 refused radiation as a **kill** arm for L6: MOMP-dependent, division-gated. That
refusal stands and is not reopened — **no kill credit is taken anywhere in this report.** What is
taken is mechanistically disjoint. Surface calreticulin translocation is an endoplasmic-reticulum
stress event in cells that *do not die*: radiation "alter[s] the biology of surviving cells",
calreticulin surface expression rises in vitro and in vivo "as an adaptive response to
endoplasmic reticulum stress, mediated by activation of the unfolded protein response"
(PMID 24480782), and the same modulation follows *sublethal* exposure (PMID 27893426). Neither
gate that defeats the kill arm binds a surface event in a survivor.

`l6_effector_reach` predicted exactly this. The prediction is now attached to its evidence.

## The structural property that distinguishes this term from every arm L6 has refused

Report 126's corollary holds that L6 "can only be closed by an arm whose reach is not a
geometry". A photon beam's reach **is** a geometry — but it is not a *transport* geometry. There
is no penetration front, no diffusion length, no convective boundary. The tunica media, the two
separable basement membranes and the perineurium that stop every delivered agent in this route
are transparent to it. Dose inside a field is a planning variable, and the canine planning data
exist: 34 of 46 dogs in PMID 16355679 had computer-generated plans holding high dose to a mean
35.3% ± 12.6 of relative brain volume.

That is why this term can be supplied where an opsonin cannot — and it is also why the residue is
what it is. A field has no front, but it must still *enclose* the compartment.

## The arithmetic

| Quantity | Value | Grade | Source |
|---|---|---|---|
| Ecto-calreticulin fold, 48 h | **1.5–2.4×** (MFI) | TRANSFERRED | PMID 31807524, 4 human carcinoma lines |
| Doses measured at | 0, 2, 4, 10 Gy | — | PMID 31807524 |
| Lymphoma marking schedule | **10 × 3 Gy = 30 Gy** | TRANSFERRED | PMID 30301812, murine A20/BL3750 |
| Canine brain tolerance (≤3 Gy/fr) | 50–55 Gy | **MEASURED, canine** | PMID 8532974 |
| Canine brain cohort | 46 dogs, 35–52.5 Gy, 2.5–4 Gy/fr, no late effects | **MEASURED, canine** | PMID 16355679 |
| Canine sciatic-nerve paresis ED₅₀ | **22 Gy single dose** | **MEASURED, canine** | PMID 12118540, beagles, 24 mo |
| Course BED (α/β = 2) | 75 Gy₂ vs ED₅₀ **264 Gy₂** | DERIVED | linear-quadratic |
| **Nerve margin** | **3.52×** in BED | DERIVED | — |
| Brain margin | 20–25 Gy headroom | DERIVED | — |

The 3 Gy fraction sits **inside** the 2.5–4 Gy band demonstrated in 46 dogs, and the 2 and 4 Gy
points where ecto-CRT was measured bracket it. **The marking dose needs no dose extrapolation at
all.** The α/β used to compare a fractionated course against a single-dose canine endpoint is a
conventional radiobiological parameter, not a canine measurement; it is declared as a stipulated
input and swept over 1.5–4 Gy → **ROBUSTLY_CLOSED, 2002/2002**.

### Lineage

The fold bracket is carcinoma-derived. Lineage is covered separately and in the right direction,
and **no fold is read off any of these**:

- Murine B-cell lymphoma, 10 × 3 Gy, raised calreticulin, Hsp70 and Hsp90; remissions abolished
  in `Batf3`⁻/⁻ animals lacking the cross-presenting dendritic cells (PMID 30301812).
- A B-cell lymphoma model where calreticulin up-regulation produced "an increase in the rate of
  phagocytosis by macrophages" (PMID 26537405) — the marking→rate link itself.
- 18 human indolent B-NHL patients: γ-irradiation raised surface calreticulin and "the extent of
  calreticulin and HSP90 surface expression … was significantly associated with the clinical and
  immunologic responses achieved" (PMID 20884630). γ-ray was combined with heat shock and UVC, so
  radiation's individual contribution is not isolated; cited for lineage and the
  signal-to-outcome link, never for a magnitude.

### The schedule finding, and why it is permitted

PMID 30301812 delivered the *same* total and the *same* fraction size over 4 days versus 12, and
the accelerated arm gave more complete and durable remissions. That is a **temporal** parameter of
a course, which report 130 permits; it is not a spatial fraction of a compartment averaged into a
rate, which report 130 forbids and report 129 was retracted for.

## A finding adverse to the naive arm

Irradiated cells **up-regulate the brake along with the signal.** CD47 and PD-L1 both rise
through ATR-mediated DNA-repair signalling, "observed across various human solid tumor cells", and
the rise "prevented phagocytosis by antigen-presenting cells"; rectal cancer patients responding
poorly to neoadjuvant radiotherapy had significantly elevated post-irradiation CD47
(PMID 35687697). Radiation alone therefore makes the phagocytic arithmetic **worse** — which is
precisely why abscopal remissions are "extremely rare". Recorded here because it is adverse.

### The asymmetry that keeps the arm coherent

A rising ligand needs an available receptor to signal through.

| | Target-side (anti-CD47 / SIRPα-variant decoy) | Effector-side (anti-SIRPα on monocytes) |
|---|---|---|
| Pays the radiation CD47 penalty | **Yes** — every extra copy must be saturated | **No** — no receptor left to signal through |
| Crosses a barrier | **Yes** — a delivered agent; report 126's corollary bites | **No** — enters as a cell (report 133's trafficking) |
| Canine status | **Reagent class exists**: the canine CD47/SIRPα axis is "conserved biochemically and functionally", high-affinity SIRPα variants antagonise canine CD47, and with canine anti-CD20 1E4-cIgGB the combination cured 100% of mice bearing canine lymphoma (PMID 27856424) | Canine SIRPα exists and the axis is conserved; no canine anti-SIRPα reagent is documented — an engineering step, not a mechanism gap |

The arm uses the **effector side**. PMID 35687697 supports exactly that conjunction: radiotherapy
with anti-SIRPα and anti-PD-1 gave complete responses in irradiated and abscopal tumours across
three murine models. The anti-PD-1 component addresses T-cell exhaustion — that is L9's route,
already closed — not the phagocytic term L6 needs.

Note the uncomfortable shape of this: **the reagent that exists for dogs is on the penalised
side**, and the side that answers report 126 has no canine reagent. That is stated, not smoothed.

## What closure now turns on: two numbers, not a missing term

### 1. The magnitude is *not* load-bearing — and that matters

The resident rate bracket already clears the guarded bar with **no marking multiplier at all**:
0.3304–1.0477/day against 0.099/day, a floor margin of **3.34×**. With the measured fold it
becomes 0.4956–2.5145/day, a floor margin of **5.01×**. So the 1.5–2.4× cannot be what closure
rests on, and `sweep_marking_multiplier` is declared **not load-bearing** in its own
`contingent_on` despite closing 2002/2002.

What marking supplies is not a boost but a **licence**. A phagocytic index increment measured
against an engulfable target does not transfer to a target carrying no eat-me signal. That was the
unstated hole in report 133's rate: `Δf` was borrowed from a context where the target *was*
engulfable. Marking is what licenses the borrowing.

### 2. Completeness *is* load-bearing, and it is unmeasured

Under report 120's rule the least accessible sub-population sets the requirement, and an unmarked
cell inside a sanctuary sees no backbone at all. So the load-bearing quantity is the **fraction**
of compartment cells marked, not the fold by which a marked cell's signal rises.

Modelling per-fraction marking as independent — an **upper bound** on completeness, since
correlated resistance to ER stress would make it worse, never better — the unmarked fraction after
*n* fractions is (1−p)ⁿ. Requiring fewer than one unmarked cell against the top of the platform's
own `LETHAL_BURDEN_SWEEP` (2.5 × 10⁹, the conservative corner):

- At the maximum tolerated canine course, **25 × 2 Gy = 50 Gy**: **p > 0.5792**
- At the murine marking course, 10 × 3 Gy: **p > 0.8851**

`sweep_per_fraction_marking_probability` → **PARAMETER_SENSITIVE, 336/2002.** Reported faithfully.

**Every ecto-calreticulin study in hand reports median fluorescence intensity, not per-cent
positive.** The term the arm turns on has no measured value in any species — and it is a single
flow-cytometry gate away from having one.

### 3. Field enclosability — the second residue

Marking has no front, but it has a field, and a field encloses contiguous anatomy.

- **Cranial sub-compartments: enclosable.** The perivascular and leptomeningeal sub-compartments
  lie inside one cranial field, and 34 of 46 dogs in PMID 16355679 had planned dose-volume
  coverage of exactly that field. **Their marking requirement is now met.**
- **Peripheral nerve: not, on the canine evidence.** Of the four canine neurolymphomatosis reports
  `l6_site_resolution` owns, **one** describes involvement a single field could enclose
  (PMID 21900543, femoral nerve alone). Three do not: PMID 40702997 (spinal nerve roots and
  ganglia), PMID 24419974 (radial nerves, caudal brachial plexus and C8 spinal nerve), and
  PMID 30129396 — "peripheral nerve bundles infiltrated in various organs", which explicitly is
  not enclosable.

**The same parameter breaks the effector.** A local field spares the marrow that replenishes the
effector pool. A field wide enough to enclose disseminated nerve involvement would irradiate the
source of the trafficking monocytes the arm depends on. Multifocality breaks coverage and effector
renewal at once — which is a coherent mechanism, not a coincidence, and makes the failure mode
sharper rather than vaguer.

## Falsifiers

1. A flow-cytometry per-cent-positive readout of ecto-calreticulin on canine B-cell lymphoma after
   2–4 Gy. **p > 0.58 sustained over 25 fractions closes the completeness condition; p < 0.58
   refutes the arm outright.** One assay, one number, a decided outcome.
2. A canine series establishing that neurolymphomatosis is predominantly mononeuropathic would
   close the coverage condition. **The four reports in hand point the other way.**
3. A canine anti-SIRPα reagent showing retained occupancy on monocytes after trafficking into
   nerve or perivascular space.
4. Any demonstration that canine lymphoma up-regulates CD47 after irradiation through a pathway
   that *also* defeats effector-side blockade would refute the asymmetry this arm rests on.

## Negative results recorded

- Radiation alone worsens the phagocytic balance (PMID 35687697). An arm built on radiation plus
  target-side CD47 blockade is *penalised by its own marking step*.
- In glioblastoma lines and normal astrocytes, "[i]mmunogenic markers were limited… HMGB1 was
  undetectable. No transcriptional activation of the cGAS-STING pathway was detected", while
  conventional radiotherapy still "increased calreticulin … exposure" (PMID 42115670). The
  canonical ICD programme is refuted; the narrow priming claim survives. This is what
  `l6_effector_reach` predicted, and the distinction is load-bearing for which claim is made.
- PMID 35397421 (JAK2/STAT3 route to the same CD47 up-regulation) carries a published correction
  (PMID 39492324). It is cited as corroborating only, and no number is taken from it.

## Limitations

No canine measurement of ecto-calreticulin exists in any lineage. The fold bracket is human
carcinoma; the lymphoma anchors are murine and human. The α/β ratio is a modelling convention, not
a canine measurement. The independence assumption across fractions is an upper bound. The arm's
effector-side variant has no canine reagent. The 46-dog planning envelope is intracranial and does
not transfer to a nerve trunk.

## Verdict

The deficit has moved from **an unpriceable missing term** to **two named, falsifiable numbers**,
and one of the two unserved L6 patterns — the cranial one — now has its marking requirement met.

**L6 remains PARTIAL. The lymphoma programme remains NOT DURABLE.** Twenty-four consecutive
reports have failed to close it, and this is the twenty-fourth.
