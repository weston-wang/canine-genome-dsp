# 018 — Driver (L2), niche/CAM-DR (L8) and metabolic (L10) models: the set is complete

Reports 008/009/014/015/016/017 modelled seven routes and justified leaving L2/L8/L10 as
"binary" or "isomorphic." That justification under-delivered: all three admit genuinely
distinct, grounded models. This report builds them, so **every escape route L1–L10 now
carries a derived-condition model**.

## 1. L2 — driver target (`driver_addiction.py`)

Report 011 framed L2 as a binary (is an obtainable canine inhibitor available). That is
necessary but misses the second axis: **oncogene-addiction depth**. With dependence
`δ ∈ [0,1]`, growth under driver-inhibition `i` is `g0·(1 − δ·i)`; as `i→1` growth floors
at `g0·(1 − δ)`. A non-addictive landscape (tumour-suppressor loss, OSA: `δ` low) cannot be
closed even by a perfect inhibitor — the floor stays above the bar. Closing L2 needs both an
addictive driver (`δ ≥ δ_min = 1 − bar/g0`) and an obtainable canine-corroborated inhibitor.
This makes the OSA-vs-CTVT contrast quantitative (CTVT: addictive clonal driver, curable;
OSA: no addiction, OPEN). `driver_closure` returns OPEN on an uncalibrated `δ` or absent
inhibitor.

## 2. L8 — niche / CAM-DR (`niche_protection.py`)

Cell-adhesion-mediated drug resistance is *distinct* from dormancy (L5): integrin/β1
engagement actively blunts the kill of still-cycling adherent cells. With adherent fraction
`f` and protection `π`, effective kill is `k·(1 − f·π·(1−d))` under a niche-disruptor `d`;
without a disruptor it caps at `k·(1 − f·π)` regardless of systemic dose. If that ceiling is
below growth, the niche-protected fraction sustains the tumour. Closing L8 needs a disruptor
(integrin/CXCR4 blockade) at `d ≥ d_min`. `niche_closure` returns OPEN on an uncalibrated
niche or with no established disruptor — the current canine state (no niche-disruptor in use).

## 3. L10 — metabolic dependency (`metabolic_dependency.py`)

A tumour dependent on a limiting flux (e.g. glutaminolysis) can be starved, but metabolic
plasticity provides a compensatory floor. With primary-flux fraction `p` and plasticity `φ`,
growth under primary inhibition `m` and compensatory co-inhibition `s` is
`g0·(1 − p·m) + g0·p·m·φ·(1−s)`; at `m→1, s=0` it floors at `g0·(1 − p·(1−φ))`. Closing L10
needs co-inhibiting the compensatory pathway at `s ≥ s_min`. Grounded in the glutaminase/CB-839
in-vitro candidate (Sakai 2025, PMID 40988645, cited in report 010); `metabolic_closure`
returns OPEN on the in-vitro basis.

These two (L8, L10) share the *floor structure* of the persister and bypass models, but carry
distinct parameters, grounding and interventions — so each is its own module, not an alias.
The earlier "isomorphic, don't build" call is retracted: the mathematics rhymes, the biology
and the named combination do not.

## 4. The modelling campaign is complete — all ten routes

| Route | Module | Derived ceiling / condition |
|---|---|---|
| L1 efflux | `efflux_kinetics` | intracellular floor `C_max/(1+ρP)`; `q_min` |
| L2 driver | `driver_addiction` | growth floor `g0·(1−δ)`; needs `δ≥δ_min` + obtainable inhibitor |
| L3 bypass | `bypass_kinetics` | flux floor `(1-p)+c·p`; `s_min` |
| L4 apoptosis | `apoptotic_priming` | kill = 0 when `buffer ≥ x_max`; added neutralisation |
| L5 persister | `persister` | eradication rate `β+kp` |
| L6 sanctuary | `sanctuary` | delivered kill `φ·systemic` |
| L7 heterogeneity | `clonal_coverage` | worst-subclone `max_i r_i` (conjunction, never odds) |
| L8 niche | `niche_protection` | kill ceiling `k·(1−f·π)`; `d_min` |
| L9 immune | `immune_dynamics` | kill ceiling `kmax·(1+r)`; `r_min` |
| L10 metabolic | `metabolic_dependency` | growth floor `g0·(1−p·(1−φ))`; `s_min` |

Every model keeps its route OPEN under current canine evidence, refuses to close on
illustrative/in-vitro inputs (invariants 1, 2, 7), and names a quantified falsification
target. Nine new tests across reports 016–018 (61 escape tests, 184 full suite). No ledger
status changed; the verdict across all 22 cancers stays a **faithful OPEN conjunction**; no
new platform-vs-branch discrepancy.

This is the definitive end of the "upgrade the model to higher fidelity" axis: there is no
escape route left without a derived-condition model. What remains genuinely open is not
modelling but **canine evidence** — every model converges on the same honest statement, that
the parameter it needs (reversion rate, compensation gain, pump level, addiction depth, niche
protection, immune ceiling, metabolic plasticity) is not yet measured in dogs at the bar, and
the invariants forbid inventing it.
