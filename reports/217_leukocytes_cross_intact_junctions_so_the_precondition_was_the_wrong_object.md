# 217 — Leukocytes cross intact junctions, so the precondition reports 215 and 216 named was the wrong object

> **RECONCILIATION PAID by report 218.** This report showed the conjunct's two requirement
> figures give opposite robustness verdicts and declined to choose between them. Report 218
> chooses, from the conjunct's own disjunction language: report 210's figure is an ALONE
> requirement, report 203's a COMPOSED one, the composed bracket lies entirely below the alone
> figure, and a disjunction is satisfied by its easiest disjunct -- so the minimum, 0.008315,
> governs. This report's inverted baseline requirement of 0.73% should be read against that
> governing figure rather than against report 210's.

**Status:** computationally_predicted (CP-191). **Verdict effect: none.**
`binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the lymphoma programme stays
**NOT DURABLE**. Read `program_closure_summary()`; do not assert it.

**Module:** `canine_onc.escape.l6_trafficking_is_not_permeability` (17 exports, 13 limits).

---

## The correction

Reports 215 and 216 converged on a statement: the binding stratum is traversable under
inflammation, the disease does not supply the inflammation, therefore **an induced opening is a
precondition for a trafficking arm** — and report 216 added that the only canine-measured opening
is a nerve lesion.

**That framing is mechanistically mis-specified.** Leukocyte trafficking at the blood–nerve
barrier does not require the barrier to open.

According to PubMed, two results say so, and one of them is a paper this package has cited since
report 197.

- **[PMID 27460017](https://doi.org/10.1007/s00401-016-1599-0)** (Dong, Palladino, Helton, Ubogu,
  *Acta Neuropathol* 132(5):739–752, 2016). Electron micrographs of Guillain-Barré (AIDP) patient
  sural nerve show **intact electron-dense endoneurial microvascular intercellular junctions
  *during* paracellular mononuclear leukocyte transmigration**. The cell passes between endothelial
  cells through a junction that stays shut around it. The same study found large clusters of
  endoneurial CD11b+ leukocytes on demyelinating axons, and validated CD11b *in vivo*: 5 mg/kg
  function-neutralising anti-CD11b, given **after** disease onset in severe murine experimental
  autoimmune neuritis, improved severity, electrophysiology and histopathology against both vehicle
  and isotype controls.
- **[PMID 22552879](https://doi.org/10.1002/jcp.24100)** — already owned by
  `l6_effector_rate_factorisation` for its >3-fold trafficking increase and its 59% / 64.2%
  blockade reductions. The same experiment reports that TNF-α plus IFN-γ induced ICAM-1, E- and
  P-selectin, VCAM-1 and fibronectin connecting segment-1 time-dependently **"without alterations
  in junctional adhesion molecule-A expression."** *The package has been reading its own
  fold-change alongside a barrier-opening model that the same paper refutes.*

So the quantity this route turns on is **adhesion-receptor engagement**, not permeability. That is
why report 216's intravenous 67 kDa protein tracer did not appear in the endoneurial space while
leukocytes do cross: a solute needs the junction open and a cell does not. Report 216 recorded that
as limit 5 — "a protein tracer does not predict a cell" — and it is now a measured mechanism with
electron micrographs behind it.

**What is withdrawn is the governing statement, not the evidence.** Report 215's three canine
series stand, report 216's tracer results stand, the lesion finding stands. What falls is "an
induced opening is a precondition", and with it the conclusion that the absent barrier-modulation
arm is the binding obstacle. **It is not.**

**Direction of this finding: EASIER — the first in the 213–217 sequence that runs that way.** Four
consecutive reports ran harder, three of them correcting a framing of my own. This one runs the
other way, and saying so is the same discipline: the direction is read off the mechanism, not
chosen.

## A second requirement arrives, and nothing prices it

**[PMID 42851660](https://doi.org/10.3389/fneur.2026.1968458)** (Ubogu, *Front Neurol* 17:1968458,
2026) reports that **MHC class II expression on endoneurial endothelial cells is essential for
disease onset** in severe murine experimental autoimmune neuritis, shown with conditional knockout
transgenic mice, and proposes that antigen-specific effector-memory CD4+ T cells transmigrate by
engaging MHC class II-presented peptide on that endothelium during immunosurveillance — "an active,
molecular-dependent, coordinated multi-step mechanistic paradigm" — with monocyte and B-cell
infiltration following.

If the directional cue is **T-cell-receptor-driven**, a CD19/CD20-directed engineered construct does
not obviously have it: its receptor is aimed at the tumour, not at an endothelial MHC-II–peptide
complex. **Report 215's "shortened cell-class transfer" is therefore not one transfer but two, of
unequal cost** — harder for a CAR-type construct, easier for an engineered memory-CD4 platform. The
package contains neither arm and prices neither requirement.

## The inversion, and the defect it exposes

With the opening model gone the arithmetic runs entirely on owned quantities. Report 203's Monte
Carlo (20 000 samples) gives a 95th-percentile required per-cycle endoneurial reach of **2.20%**
(worst sampled corner 17.03%). Report 197 owns the activation fold of **3.0** — PMID 22552879's own
lower bound on "> 3-fold". Dividing gives the **baseline** per-cycle engagement a circulating
mononuclear effector would need *before* activation:

| against | required baseline per cycle |
|---|---|
| report 203, p95 | **0.73%** |
| report 203, worst sampled corner | **5.68%** |
| report 210's engagement fraction | **23.40%** |

Both report-203 figures are small, and PMID 42851660 describes the cue as operating "during
immunosurveillance" — so the nerve *is* surveyed. **But no baseline immunosurveillance rate for
peripheral nerve is measured in any species.** The inversion converts one unmeasured quantity into
a smaller unmeasured quantity; it supplies neither. What it buys is that the missing object is now
a **baseline rate**, and no longer a mechanism and no longer a fold-change.

**And here the route's own defect decides the answer.** Report 216 recorded as limit 9 that
`binding_stratum_served` carries two requirement figures in different units. Run the same sweep
against each:

- against report 203's requirement → **PARAMETER_SENSITIVE, closed fraction 0.2877**
- against report 210's figure → **ROBUSTLY_OPEN, closed fraction 0.0**

*The conjunct's robustness verdict depends on which of its own two requirement figures is used.*
That is not a result about biology. It is a reconciliation the package owes itself, and until it is
paid, **no sweep in this module decides the conjunct.** Neither figure is chosen here.

## What this does not establish (thirteen limits)

In `what_the_mechanism_does_not_establish()`. The governing one is first: **none of the three
mechanism results is canine.** PMID 27460017 is human sural nerve plus a murine model, PMID
22552879 is human cells in vitro, PMID 42851660 is murine. The package's canine evidence for this
stratum is presence and localisation (report 215) and tracer crossing (report 216); **the mechanism
of entry is transferred**, and the transfer runs *favourable* to the route — which is the kind this
package refuses when it is load-bearing. `trafficking_is_not_permeability_claim()` is therefore
declared `load_bearing=False`.

The others, in brief: no baseline rate exists; the canine endoneurial endothelium's activation is
unconfirmed (no dog has a measured endoneurial ICAM-1 or selectin induction); integrin engagement
may not be sufficient; a CD19/CD20 construct is not shown to carry the cue; reports 215 and 216 were
not wrong about what they measured; 3.0 is a lower bound, not a point estimate; the inversion's
unit composition is stipulated, not demonstrated; the conjunct disagrees with itself; the blockade
reductions bound GBS patient leukocytes and not a therapeutic cell; `_decide_l6` and `ARM_TABLE` are
untouched; and report 216's compression series still bound the **interstitial** route, which is the
one a systemic small molecule or antibody takes — the chemotherapeutic arm's barrier conjunct is
untouched by any of this.

## Next

Two acts, both now specific.

1. **Reconcile the conjunct's two requirement figures.** Until then any sweep against
   `binding_stratum_served` reports the choice of figure, not the biology. This is the first act,
   because it gates the second.
2. **Measure or bound the baseline.** The missing object is a per-cycle endoneurial engagement rate
   for a circulating mononuclear cell under immunosurveillance. It is one quantity, in one
   compartment, and 0.73% would do at report 203's p95.

Report 210's `cns_access` repair stands, now needing a stratum, a direction (report 216) and an
activation state.
