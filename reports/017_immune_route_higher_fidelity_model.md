# 017 — Immune-evasion route (L9): higher-fidelity saturating-ceiling model

Report 016 named L9 as "the one genuine future model not yet built." This report builds
it, completing the route-modelling campaign: every escape route that admits a
non-isomorphic closed-form model now has one.

## 1. Why L9 needs a ceiling model

Immune killing is not a fixed rate. It saturates in effector level, and — decisively — is
*capped* by the immunosuppressive microenvironment (Treg, PD-1/PD-L1, COX-2/PGE2, myeloid
suppression). Past a ceiling, adding effectors adds no killing; the tumour excludes or
exhausts them. A fixed kill rate cannot represent that ceiling, which is what decides
whether immunotherapy can control the tumour.

The canine evidence shows a ceiling only partly lifted: caninized anti-PD-1 (gilvetmab)
gives a modest melanoma response (ORR ~20%, TTP ~56 d, Chon et al. 2026, JVIM,
PMID 42247661); the anti-tyrosinase vaccine (Oncept) is contested; and neoadjuvant systemic
VSV-IFNβ-NIS gives a ~35% long-term tail restricted to a pre-immune subset. Each raises the
ceiling partway; none lifts it past the growth bar across the population.

## 2. The model (`canine_onc.escape.immune_dynamics`)

Immune kill saturates in effector level `E`:

    kill(E) = kmax · E/(E + E½)

so as `E → ∞` the kill converges to `kmax`, the ceiling the microenvironment permits. A
checkpoint/relief agent raises the ceiling by `(1+r)`. The net on-therapy rate at
saturating effector is `g − kmax·(1+r)`.

**Derived result.** If `kmax·(1+r) ≤ g`, no effector level controls the tumour — the
immunosuppressive ceiling, not the effector dose, is binding. Closing L9 needs enough
relief: `r_min = max(0, (g+bar)/kmax − 1)` (`min_checkpoint_relief`), the quantified
condition and the named combination (effector + checkpoint/microenvironment relief).
Antigen-loss escape is handled separately by the L7 clonal-coverage conjunction; this
module is the effector-ceiling axis.

## 3. Honesty guards (invariants 1, 2, 7) — tested

`immune_closure` returns OPEN, naming the ceiling and `r_min`, when the canine ceiling is
uncalibrated (the default), when no bar-meeting relief agent is established (effector dose
cannot exceed `kmax`), or when the chosen effector/relief does not beat the bar. Only a
calibrated ceiling lifted past growth yields CLOSED (DERIVED) — and even then it is
effector control, not closure of the conjunction (antigen-loss L7, persister, sanctuary,
metabolic stay separate). Two new tests pin the ceiling/`r_min` result and each refusal
(58 escape tests, 181 full suite). Wired onto melanoma L9 (stays PARTIAL — the modest
measured ORR is the ceiling unlifted).

## 4. The route-modelling campaign is complete

| Route | Module (report) | Hard ceiling it derives |
|---|---|---|
| L1 efflux | `efflux_kinetics` (016) | intracellular floor `C_max/(1+ρP)` |
| L3 bypass | `bypass_kinetics` (014) | effector-flux floor `(1-p)+c·p` |
| L4 apoptosis | `apoptotic_priming` (015) | kill = 0 when `buffer ≥ x_max` |
| L5 persister | `persister` (008) | eradication rate `β+kp` |
| L6 sanctuary | `sanctuary` (009) | delivered kill `φ·systemic` |
| L7 heterogeneity | `clonal_coverage` (016) | worst-subclone `max_i r_i` (conjunction, never odds) |
| L9 immune | `immune_dynamics` (017) | kill ceiling `kmax·(1+r)` |

The remaining three routes are not modelled for a stated reason, not neglect: **L2** is a
binary driver-availability question (report 011); **L8** (niche/CAM-DR) is isomorphic to the
persister two-state model (free vs niche-protected pool, niche-disruptor = `kp`); **L10**
(metabolic dependency) is isomorphic to the bypass compensatory-flux model (a compensating
metabolic route is the bypass node). Building separate modules for L8/L10 would duplicate
existing mathematics, not add fidelity.

Every model keeps its route OPEN under current canine evidence, refuses to close on
illustrative/in-vitro inputs, and hands a trial designer an explicit quantified target.
No ledger status changed; the verdict across all 22 cancers stays a **faithful OPEN
conjunction**; no new platform-vs-branch discrepancy. This closes the "upgrade the model to
higher fidelity" directive: the routes that can be modelled are, those that are isomorphic
are identified as such, and the one binary route is named as binary — a complete, honest
accounting rather than an open-ended promise.
