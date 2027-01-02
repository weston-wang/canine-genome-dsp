# 015 — Apoptosis route (L4): higher-fidelity mitochondrial-priming model

Completes the route-modelling campaign begun in reports 008 (persister/L5), 009
(sanctuary/L6) and 014 (bypass/L3). This report upgrades **L4, apoptosis resistance**,
from a single kill rate to a mitochondrial **apoptotic-priming threshold model**,
grounded in the one measured canine BH3-mimetic dataset.

## 1. Why L4 needs a priming model

A BH3-mimetic does not kill at a dose-proportional rate; it kills only if it pushes the
cell past the mitochondrial-outer-membrane-permeabilisation (MOMP) threshold. A cell
whose anti-apoptotic reserve exceeds what a *tolerable* exposure can neutralise does not
commit to apoptosis at any dose. A single kill rate cannot represent that reserve.

The canine data make this concrete. According to PubMed, Jegatheeson et al. 2023
(*J Vet Intern Med*, [10.1111/jvim.16587](https://doi.org/10.1111/jvim.16587),
PMID 36433867) measured venetoclax sensitivity in primary canine haematological cancer
cells: neoplastic **T**-cell lymphoma EC50 ~0.023 µM (sensitive) vs most non-indolent
**B**-cell cancers ~288 µM (resistant) — a ~4-log gap — and **BCL2 protein level did not
predict sensitivity**. Since canine lymphoma/CLL is predominantly B-cell, L4 stays OPEN
for the main indication even with venetoclax available.

## 2. The model (`canine_onc.escape.apoptotic_priming`)

Normalise the BH3-mimetic neutralisation delivered at a given exposure to `x` and the
cell's anti-apoptotic reserve (neutralisation needed to breach MOMP) to `buffer`, with a
tolerability ceiling `x_max`:

    effective = min(x, x_max)
    committed = effective > buffer
    kill_rate = g0 if committed else 0

**Derived result.** If `buffer ≥ x_max`, the kill rate is identically 0 and dose
escalation cannot change it — the direct analogue of the persister `β+kp` cap, the
sanctuary access-shortfall and the bypass floor. Closing L4 then requires *lowering the
buffer*: a second agent neutralising a different guardian (navitoclax/BCL-xL, an MCL1
inhibitor). The minimum added neutralisation is `buffer − x_available`
(`min_added_neutralisation`) — the quantified open condition and the named combination.

## 3. Honesty guards (invariants 1, 2, 7) — tested

`apoptosis_closure` returns OPEN, naming the gap, when the canine reserve is not
calibrated to the bar (the default — the Jegatheeson data are in-vitro and lineage-split),
when a tolerable exposure cannot breach MOMP (the B-cell case), or when no bar-meeting
agent/combination delivers the needed neutralisation. Only a calibrated buffer cleared by
a real agent yields CLOSED — and even then it is cytotoxic commitment, DERIVED-graded,
not closure of the conjunction. Three new tests pin the zero-kill ceiling, the
`min_added_neutralisation` condition, and each refusal (52 escape tests, 175 full suite).

## 4. The modelling set is now complete

Four OPEN routes carry a kinetic/threshold model that *derives* its governing condition
and caps what any dose can achieve:

| Route | Module | Hard ceiling it derives | Named closure condition |
|---|---|---|---|
| L3 bypass | `bypass_kinetics` | effector-flux floor `(1-p)+c·p` | co-suppress bypass to `s_min = 1-θ/floor` |
| L4 apoptosis | `apoptotic_priming` | kill = 0 if `buffer ≥ x_max` | add `buffer − x_available` neutralisation |
| L5 persister | `persister` | eradication rate capped at `β+kp` | persister-directed `kp` above the bar |
| L6 sanctuary | `sanctuary` | delivered kill `φ·systemic` | trafficking effector / access `≥ bar` |

The remaining routes do not admit a comparable closed-form model: **L1** is a
pharmacokinetic efflux problem (addressed by the tariquidar probe, report 013), **L2** is
driver druggability (a yes/no on an obtainable agent, report 011), **L7** is heterogeneity
(closed only when every other route is closed for every subclone), and **L8/L9/L10** are
microenvironment/immune/metabolic (report 010). Each is handled in its own report at the
appropriate grade.

Every model keeps its route OPEN under current canine evidence, refuses to close on
illustrative/in-vitro inputs, and hands a trial designer an explicit, quantified
falsification target. No ledger status changed; no new platform-vs-branch discrepancy.
This is the "upgrade the model to higher fidelity" directive carried to its honest end:
the routes that *can* be modelled now are, and the models prove openness structurally
rather than asserting it.
