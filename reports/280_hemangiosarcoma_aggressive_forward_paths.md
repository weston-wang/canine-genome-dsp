# Report 280 — Hemangiosarcoma: aggressive forward paths (ported from the HSA branch)

**Goal served:** apply the forward layer to hemangiosarcoma using an AGGRESSIVE designed program, not the
conservative obtainable-only baseline; mine an already-worked branch and credit it.
**Claim level:** computationally_predicted (a forward annotation; closes no route, moves none).
**Module:** `canine_onc.escape.the_hemangiosarcoma_open_routes_have_aggressive_closure_paths`.
**Provenance:** ported from `origin/claude/duplicate-codex-prefix-branch-lt1qh6`
(`docs/HSA_DURABLE_RESPONSE.md`; `src/canine_dsp/hsa_durable_response_analysis.py`, `hsa_gap_closure.py`,
`hsa_open_route_closure.py`). Kill rates are carried as modelled REQUIREMENTS, never measured potencies.

## The aggressive designed program

The registry decider grades obtainable standard care → all ten routes OPEN. The forward layer instead asks
whether each route has a real, bar-meeting path under a buildable multi-arm program. HSA's growth bar is
~**0.0515/day** (fastest resistant clone). Two arms reach it:

- **Persistent mechanism-agnostic arm** — metronomic oral chemotherapy (cyclophosphamide/etoposide/
  piroxicam), real in stage-II splenic HSA (Lana et al. 2007, *J Vet Intern Med* 21(4):764-9,
  [PMID 17708397](https://pubmed.ncbi.nlm.nih.gov/17708397/)): median OS/DFI 178 d vs 133/126 d on
  doxorubicin. Continuous, non-division-gated, anti-angiogenic → lowers the bar.
- **Dual independent-antigen vaccine** — two real Phase-2 HSA vaccines each add ~30 pp 1-year (Marconato
  et al. 2023, *Cancers* 15(17):4209, [PMID 37686485](https://pubmed.ncbi.nlm.nih.gov/37686485/);
  Engbersen et al. 2025, *Int J Mol Sci* 26(18):9096,
  [PMID 41009669](https://pubmed.ncbi.nlm.nih.gov/41009669/)); two additive antigens model ~0.06/day.

Together: ~0.06/day vs 0.0515/day = net **+0.0085/day**. The component agents exist, but not at the
potency/configuration that reaches durability (the modelled inhibitor is ~250× rapamycin; dual-antigen
additivity is a requirement, not a measurement) — so these are **REAL_PATH (buildable)**, not CLOSABLE_NOW.

## Result

| grade | routes |
|---|---|
| REAL_PATH (9) | L1, L2, L3, L4, L5, L7, L8, L9, L10 |
| SPECULATIVE (1) | L6 — disseminated micrometastatic reservoir |
| CLOSABLE_NOW / NO_PATH | none |

`durable_if_every_real_path_delivered = False` (L6 speculative). And **rupture / fatal haemorrhage** is an
independent competing risk — a dog with a controlled tumour that bleeds to death is a durable response by
the engine and a dead dog by any other measure. Screening (e.g. a validated liquid-biopsy sensitivity)
lowers the hazard but does not remove it, and no kill margin addresses it. So **hemangiosarcoma is NOT
durable even aggressively** (`durable_even_aggressively = False`). The registry verdict stays OPEN.

This matches the source branch's own honest finding (real vaccine potency ≈0.03/day falls 1.7× short of the
bar; rupture and micrometastasis left open) — ported into the strict forward grammar without promoting the
speculative route.

## Limits

- Not a treatment recommendation; no combination here has been given to a dog.
- REAL_PATH = modelled bar-meeting margin + a real precedent for the agent class; the durability-reaching
  potency is swept, not measured.
- Rupture caps joint durability independent of tumour control; L6 is excluded from durability, not closed.
- Sets no clearance value, moves no escape route.
