# Report 374 — three cohorts contradict the residual's bar, and the arm that fits is identified

Report 373 left one residual: histiocytic sarcoma traverses six routes, only at its assigned bar,
because every forward arm is slower than that bar. It named two unresolved things — whether the bar is
right, and what arm could exceed it. **This report addresses both and closes neither.**

## Three independent cohorts, one bound

Report 353's inversion bounds net progression on a cohort that progressed: `net ≤ L·ln(10)/T`.

| study | dogs | sites | median survival | implied ceiling | shortfall | extent |
|---|---|---|---|---|---|---|
| PMID 17338159 (Skorupski 2007) | 59 | 8 | **106 d** | 0.0425/day | **4.47×** | disseminated |
| PMID 32323304 (Purzycka 2020) | 30 | 2 | **117 d** | 0.0385/day | **4.94×** | disseminated |
| PMID 34878710 (Murray 2022) | 27 | 11 | **432 d** | 0.0104/day | 18.27× | localized, curative intent |

Skorupski: CD18 confirmed in 23, CCNU 60–90 mg/m², **46% response** in the 56 with gross measurable
disease; thrombocytopenia and hypoalbuminaemia predicted under a month. Purzycka: 24/29 with lung or
mediastinal involvement, responses common but **"usually short-lived."** Murray: curative-intent surgery
plus adjuvant CCNU.

**The assigned bar is 0.190/day — between four and five times what two independent disseminated cohorts
permit.** Report 348 had flagged this bar as contradicted by 2.11×; three further cohorts make it
**4.5–4.9×**, and they are not the same evidence — 59 dogs across eight institutions, 30 of one breed
across two, 27 across eleven.

## Why that does not close the six routes

**It would be trivial to close them.** Report 373 showed the disease closes at every swept bar up to
0.170, so any bound above would take the residual to zero — and the whole 22-disease program with it.

**That is exactly why this report does not do it.** A bar swapped at the moment it would clear the last
open row is **a bar fitted to the verdict**, and invariant 7 refuses sub-bar closure structurally, not
case by case. The three medians are also **overall survival, not progression-free survival** — they
include death from any cause and from treatment, so they bound a longer interval than progression and
the implied rates are conservative **in the direction that happens to favour the convenient answer.** A
principled re-derivation is its own work, with its own scrutiny, and must not arrive as a side effect of
wanting a program to close.

**Histiocytic sarcoma's six routes are reported OPEN at the assigned bar.** A test pins the refusal, so
a later edit cannot make the swap quietly. What changes is the characterisation: the residual rests on a
threshold **four independent lines of evidence now contradict**, three added here.

## The arm that fits, and the one measurement it lacks

PMID 19760220 (Hafeman 2010, *Cancer Immunol Immunother*, PMC11029889) treated canine malignant
histiocytosis with **liposomal clodronate**:

- MH cells **very susceptible** to liposomal-clodronate-induced apoptosis, while **other tumour lines
  were resistant**
- labelled liposomes showed susceptibility was **directly related to the efficiency of liposome uptake**
- in five pet dogs, a short course gave significant **regression in two of five**

**The selectivity is a function, not a marker level** — and that is the mechanistically interesting
part. Every other targeted arm in this package selects on *expression*: a receptor, an antigen, a
transporter. **Report 369 recorded what that costs** — CTVT strips CD1a, CD83, CD40, CD80, CD86 and MHC
I and II from host presenting cells, so an arm aimed at any of them **loses its address.**

A phagocytosis-delivered arm has no such address to lose. **It fails only if the tumour stops
phagocytosing — which for a histiocytic lineage means ceasing to be the thing it is.** Escape by
downregulation is therefore harder here than for any marker-directed arm in the set. That is a claim
about the escape route's **topology**, not about potency.

**What it lacks is a rate.** Two of five is a response fraction with no time attached in the abstract,
and PMC holds no full text — the same publisher withheld PMC11030039 at report 369. **It prices nothing
per day and closes nothing.** The missing measurement is named: **time to response under a
phagocytosis-delivered arm** — a dose-and-schedule study, not a discovery.

## The negative result

PMID 30478841 records that **lomustine is ineffective for haemophagocytic histiocytic sarcoma.** The
variant that most aggressively phagocytoses is the one conventional therapy fails — either a coincidence
or the sharpest form of the argument above, and **this package does not have the evidence to say which.**

## Limitations

All three medians are overall survival, pooling treatment and disease deaths. Skorupski is
retrospective and single-arm; Purzycka is one breed at two centres; Murray selects a localized,
operable population and so describes a different disease state. The clodronate pilot is five dogs with
no control arm and no time-to-response. The haemophagocytic negative is cited from an editorial summary,
not the primary paper. **No bar was changed, no verdict changed, no route promoted.**

> **Diagnosed at report 375.** The contradiction reported here is largely an ENTITY CONFLATION: the bar
> derives from CD11d+ macrophage-origin haemophagocytic HS (PMID 30478839, n=10), while the contradicting
> cohorts are CD18+ interstitial-dendritic-cell conventional HS. One registry key, two diseases. A second,
> independent defect: Elliott's dogs all had corticosteroids before diagnosis, so the clock starts late and
> the inversion overstates the bar. The repair is a SPLIT, not a number.

> **WITHDRAWN at report 377 as a category error.** Two of the three cohorts here were ACTIVELY TREATED --
> CCNU gave a 46% overall response rate (PMID 17338159) and lomustine gave partial responses in 5 of 6 dogs
> imaged (PMID 32323304). By report 353's arithmetic their medians invert to NET rates, which FLOOR the
> growth rate and cannot cap it. Both floors (0.0425, 0.0385) are SATISFIED by g = 0.19. There is no
> contradiction. Report 375's entity-conflation and late-clock defects survive; this report's numerical
> support for them does not.
