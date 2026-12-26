# Report 103 — The experiment was already run in the niche

> **NARROWED by report 213.** See report 102's banner: the correlated-failure warning this
> argument shares is a threshold ladder rather than a binary, and the set of routes resting on
> CD47 engagement is now six rather than five. This report's own L8 argument is unaffected,
> but L8 closed at a pinned corner and exposes no requirement rate, so it has no row in the
> ladder -- which report 213 records as a gap.

**Status: computationally_predicted.** L8 moves from PARTIAL to CLOSED. The lymphoma ledger
becomes **6 CLOSED / 4 PARTIAL / 0 OPEN**, and the program verdict stays **NOT DURABLE**.

## The route's own requirement text was out of date

`_decide_l8` said this route "has NO canine mechanistic data at all", which is why report 069
refused both to promote and to demote it: `π` had no canine value in either direction. That was
true of the arms then priced. It is not true of the phagocytic arm, and the reason is in the
**methods section of the arm's own source**, which reports 098–102 had not read closely enough.

According to PubMed, Weiskopf et al. (*Cancer Immunol Res* 2016, PMID 27856424,
[DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)) describe **three** models, not one:

| Model | Route | Treatment start | Result |
|---|---|---|---|
| **Disseminated** | 100,000 cells IV (retro-orbital); "efficiently engrafted and disseminated throughout the body" | 24 h | all controls euthanised; 50% NED at 200 d, P = 0.002 |
| **Advanced disease** | same engraftment | **day 6**, "when bioluminescence imaging **confirmed** lymphoma cells had disseminated throughout the body" | significantly less burden; **no significant survival gain (data not shown)** |
| **Localized** | 40,000 cells subcutaneously | 24 h | the anti-CD20 combination model; 10/10 cures |

The authors draw the disseminated/subcutaneous distinction themselves. It is not an inference.

## Two consequences, pointing opposite ways

**The priced rate is not a suspension rate.** Reports 098 and 101 derived the arm's rate from
the *disseminated* arm — cells that had homed and seeded in tissue. L8 asks what fraction of an
arm's kill survives when the target is niche-held. For this arm that fraction is **already
inside the number**, and multiplying by `adherent_retention < 1` subtracts it twice. This is the
same error class report 101 checked for in the other direction, when it confirmed the *added*
clearance is not double-counted against a bar that already contains spontaneous clearance. Where
it could fail is stated, not buried: treatment began at 24 h in the priced arm, so homing and
clearance overlap and the split between circulating and tissue-resident kill is unresolved.

**The day-6 survival null is the obvious objection, and it has no power where it matters.**
Report 098 logged it as a measured negative, correctly. What it does *not* establish is now
computed rather than asserted. Inverting the control cohort's own 21-day morbidity over report
098's existing seeding-fraction and lethal-burden sweeps gives a murine net growth of
**0.373–0.811/day** — a 20–45 h doubling. A treated cohort is displaced downward in log-burden
by `k·ρ·T` and then regrows at that rate, so a 7-day course buys `k·ρ·7/g_m` days.

| Corner | Implied survival delay | As a fraction of the 21-day control course |
|---|---|---|
| **Required retention × rate floor** | 0.8–1.8 d | **4–9%** |
| Half retention × rate floor | 1.4–3.1 d | 7–15% |
| Full retention × rate ceiling | 7.1–15.5 d | **34–74%** |

In cohorts of 7–10 animals, a 4–9% survival extension is not resolvable. **The null is a
statement about the length of the course, not about the niche.** It becomes informative only at
the top corner — which is the corner it does constrain, and the asymmetry is the finding.

This is not a power calculation, and is not presented as one: the day-6 cohort's survival
distribution is unpublished, so no α or β is computed. What is computed is the **effect size the
route's requirement implies**, which is what a reader needs in order to judge the null.

## Why CAM-DR cannot take this arm's retention down

The protection term `π = 0.99` models cell-adhesion-mediated drug resistance, whose mechanism is
integrin engagement **raising the apoptotic threshold** — β1-integrin → PI3K/AKT, BCL-2/BCL-XL
induction, p27 induction. A phagocytic arm asks the target to run no apoptotic programme: it is
engulfed and digested. This is report 102's L4 argument applied unchanged, and that is the
point rather than a coincidence — **one mechanism answers both routes because both routes are
built on the target's death machinery.**

## The requirement, compartment-resolved

Report 069 established that the averaged model is the wrong object for a conjunction, and named
the condition that should decide the route: **the shielded stratum must clear `bar(1+G) =
0.099/day` on its own**, a condition in which the adherent *fraction* does not appear at all.
This report supplies an arm that meets it.

* Priced drug arms in the shielded stratum: `0.270 × 0.01 = 0.0027/day` — **short by 36.7×**.
  That is report 069's figure, reproduced unchanged.
* With the phagocytic arm at the floor of its measured bracket: **0.3316/day = 3.35×** the
  guarded requirement.
* Sweep over the arm's rate across the measured in-vivo bracket (0.3289–0.8224/day):
  **ROBUSTLY_CLOSED, 2002/2002**, with **zero transitions** across 401 grid points — the same
  signature L3, L4 and L9 carry, so the promotion is not a boundary artefact.
* If a reader rejects the double-count argument outright, the route fails only for an in-niche
  retention below **0.2928** — only if a macrophage loses more than **70.7%** of its engulfment
  to the compartment it natively works in.

The averaged model's pivot is retained in the cell's requirement text for the record, and its
sweep is retired rather than kept alongside the one that now decides, so exactly one sweep
decides each route and `sweep_resolution_audit`'s per-route capture stays unambiguous.

## Recorded against the closure

* **The grade is TRANSFERRED.** The niche is a disseminated NSG mouse, not a canine lymph node.
  The direction is argued conservative — NSG macrophages are functionally impaired and the host
  lacks T, B and NK help — but that is an argument, so no floor is claimed.
* **The day-6 effect size is in Fig. 4F** and is not extractable here. A figure is not a number,
  and this module invents none. Report 099 hit the same wall on the same class of datum.
* **Report 100's canine in-node flux is used as a SCALE CHECK only.** The dog's spontaneous
  clearance of 0.330–1.170/day is largely engulfment of cells that have **already died**, while
  blockade enables engulfment of **viable** cells. Shared compartment, different substrate. The
  flux supports the compartment's capacity to operate at this scale inside a canine node; it
  does not establish that the two processes are the same, and the route is decided on the direct
  in-vivo disseminated rate, where no such substitution is needed.
* **The adherent fraction of canine nodal lymphoma is still unmeasured.** Report 069 asked for
  it and it is still worth having; the condition that decides the route simply does not contain
  it.
* **L8 is the second closed cell decided against the guarded bar**, after L4. Report 070's
  criticism now covers four of six closed cells rather than all of them.

## Falsifiable predictions

1. Macrophage engulfment of canine lymphoma is not reduced by more than 70.7% by stromal
   contact. **Falsified by** an ex vivo phagocytosis assay comparing stroma-adherent with
   suspended canine lymphoma targets.
2. The day-6 burden reduction in Fig. 4F corresponds to a rate at or above 0.0977/day
   (0.099 − 0.0027, the arm's share of the shielded requirement). **Falsified by** extracting
   the fold reduction and finding it below that.
3. Most of the priced arm's clearance acted on tissue-resident rather than circulating cells.
   **Falsified by** a disseminated-model experiment with treatment delayed until homing is
   complete that fails to reproduce the rate.

Each prediction, if falsified, returns L8 to PARTIAL. None of them is a clinical recommendation.

## What did not move

The program verdict. **L5, L6, L7 and L10 remain PARTIAL, the conjunction is a boolean AND, and
it still fails.** Two closures in two reports have removed the routes that were decided by
*assumption*; what remains are four routes decided by *parameter ranges that straddle their
thresholds*, which is a different and harder problem.

## Files

* `src/canine_onc/escape/l8_niche_retention.py` — new; the adjudication.
* `src/canine_onc/escape/lymphoma_closure_program.py` — `_decide_l8` now decided by the
  compartment-resolved sweep; the averaged sweep is retired and documented.
* `src/canine_onc/escape/sweep_resolution_audit.py`, `closure_exhaustion.py`,
  `combination_repricing.py` — pinned state updated, with the superseded diagnoses preserved as
  comments rather than deleted.
