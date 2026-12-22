# Report 281 — Histiocytic sarcoma: aggressive forward paths (ported from the HS branch)

**Goal served:** apply the forward layer to histiocytic sarcoma with an AGGRESSIVE designed program, not the
conservative obtainable-only baseline; mine the second already-worked branch and credit it.
**Claim level:** computationally_predicted (a forward annotation; closes no route, moves none).
**Module:** `canine_onc.escape.the_histiocytic_sarcoma_open_routes_have_aggressive_closure_paths`.
**Provenance:** ported from `origin/claude/canine-hs-analysis-graft` (`docs/HS_STATUS.md`,
`src/canine_dsp/core/durable_regimen.py`, `src/canine_dsp/deterministic_closure.py`).

## The aggressive designed program

That branch analysed **primary intracranial HS** and closed **10/10 routes deterministically in both
compartments** (worst margin +0.0416/day in invaded parenchyma, +0.0592/day in CSF) with a five-agent
**all-oral** program and **no device**:

| arm | role | grounding |
|---|---|---|
| liposomal clodronate | histiocyte-lineage depletion (microenvironment) | depletes macrophage-lineage cells systemically |
| hydroxychloroquine | autophagy / persister | autophagy inhibitor in clinical use |
| anti-PD-1 | immune effector | caninized anti-PD-1 in canine trials |
| paxalisib | PI3K/mTOR; CNS access | confirmed P-gp/BCRP non-substrate, Kp,uu **0.31** measured ([PMID 27638506](https://pubmed.ncbi.nlm.nih.gov/27638506/)) |
| brain-penetrant microtubule agent | apoptosis-independent kill; CNS access | brain:plasma **0.80** measured ([PMID 18780814](https://pubmed.ncbi.nlm.nih.gov/18780814/)) |

**Transferred to the disseminated form** (this branch's registry entry) with a written direction: same
macrophage-lineage biology, the same systemic agents, and disseminated sites are *more* accessible than the
CNS sanctuary the worked setting had to clear.

## Result

All 10 routes grade **REAL_PATH** (buildable; agents real, access measured, kill modelled). So
`durable_if_every_real_path_delivered = True` **in the model**, and `durable_now_by_program_change = False`
(the agents need assembling at durability potency).

**The binding residual, carried verbatim from the source (not buried).** Access is solved by drug selection
(measured penetration clears the parenchyma bar 0.196 and CSF bar 0.0145; intrathecal bolus clears CSF ~14×
vs 2.89× needed, obtainable today). The binding constraint is the **per-day kill rate** — a reference
constant (0.15/day) standing behind a measured IC50 (1.77–2.69 ng/mL,
[PMID 25715778](https://pubmed.ncbi.nlm.nih.gov/25715778/)), a *concentration, not a rate*. And the access
exemplar carries a real warning: **sagopilone failed in human glioblastoma** (EORTC 26061, PFS6 6.7%, no
objective responses). **Brain-penetrant is not brain-effective.** Every route has a real path, but
"delivered" hinges on an unmeasured kill rate — a plan, not a demonstrated cure.

This is why HS grades stronger than hemangiosarcoma (report 280, blocked by rupture + a speculative
reservoir): the difference is real and grounded, not uniform optimism. The registry verdict stays OPEN.

## Limits

- Not closed or cured; REAL_PATH is a credible plan, not a walked one. Registry verdict stays OPEN.
- The per-day kill rate is a reference constant behind a measured IC50; access is solved, kill is modelled.
- Brain-penetrant ≠ brain-effective (sagopilone/GBM) — the sanctuary's kill milestone carries that falsifier.
- Disseminated ≠ intracranial; the closure is transferred with a written direction, not assumed identical.
- Sets no clearance value, moves no escape route.
