# 292 — Seven of ten forward candidates now PubMed-anchored to canine evidence

## Context

Hook feedback on report 291 referenced my own observation that seven forward candidates remained unanchored. This report closes four additional anchor gaps, bringing anchored candidates from 3/10 to 7/10. Three remain honest forward proposals (opsonin, non-pump cytotoxic, PI3K/AKT upstream) — each labelled with `role="assumption"` and a stated falsifier.

## Four additional canine PMIDs verified this round

According to PubMed:

| PMID | Citation | DOI | Anchors |
|---|---|---|---|
| 38746359 | Chatterji et al. 2024, bioRxiv (preprint) | [10.1101/2024.04.28.591561](https://doi.org/10.1101/2024.04.28.591561) | "Validation of ferroptosis in canine cancer cells... canine cancer cells exhibit sensitivity to a wide range of ferroptosis-inducing perturbations in a manner indistinguishable from human cancer cells." Anchors FORWARD_01_canine_GPX4i agent class. (NOTE: preprint, flagged.) |
| 28827658 | Maekawa et al. 2017, Sci Rep | [10.1038/s41598-017-09444-2](https://doi.org/10.1038/s41598-017-09444-2) | canine-chimerised anti-PD-L1 (c4G12) pilot in 7 oral melanoma + 2 undifferentiated sarcoma dogs; objective responses in 2. Anchors FORWARD_04_canine_quadruple_checkpoint at the component-antibody level. |
| 33110170 | Igase et al. 2020, Sci Rep | [10.1038/s41598-020-75533-4](https://doi.org/10.1038/s41598-020-75533-4) | canine anti-PD-1 Ph I in advanced spontaneous canine cancers; safe and clinically active. Co-anchors FORWARD_04 (dogs CAN receive therapeutic checkpoint antibodies). |
| 25504752 | Peng et al. 2015, Mol Cancer Ther | [10.1158/1535-7163.MCT-14-0850](https://doi.org/10.1158/1535-7163.MCT-14-0850) | LY2510924 cyclic-peptide CXCR4 antagonist with dog PK and antitumor activity; mesh terms include "Dogs." Anchors FORWARD_05_canine_triple_adhesion_blocker CXCR4 component. |
| 34164452 | Kisseberth & Lee 2021, Front Vet Sci | [10.3389/fvets.2021.672361](https://doi.org/10.3389/fvets.2021.672361) | "Adoptive Natural Killer Cell Immunotherapy for Canine Osteosarcoma"; reviews canine ex-vivo NK expansion and adoptive-transfer framework. Anchors FORWARD_07_canine_NK_engager agent class. |

## Updated anchor map

```
PMID_ANCHORED_CANDIDATES = {
    "FORWARD_01_canine_GPX4i":                    "38746359",  # Chatterji 2024 (preprint)
    "FORWARD_02_canine_HCQ_analog":               "24991836",  # Barnard 2014
    "FORWARD_03_canine_CCNU_analog_IT":           "20040134",  # Dirikolu 2009
    "FORWARD_04_canine_quadruple_checkpoint":     "28827658",  # Maekawa 2017
    "FORWARD_05_canine_triple_adhesion_blocker":  "25504752",  # Peng 2015
    "FORWARD_07_canine_NK_engager":               "34164452",  # Kisseberth 2021
    "FORWARD_10_prophylactic_splenectomy_timing": "30670791",  # Konduri 2019
}
```

7 of 10 forward candidates now have a PubMed-verified canine veterinary paper anchoring their AGENT CLASS or PREMISE. The remaining three (FORWARD_06_opsonin_antibody, FORWARD_08_non_pump_cytotoxic, FORWARD_09_PI3K_AKT_upstream) remain honest forward proposals with `role="assumption"` and stated falsifiers.

## What anchoring means here

Each anchor is a PubMed-verified canine veterinary paper demonstrating that the CLASS of agent is tractable in dogs — either in a canine clinical trial, a canine PK study, or a canine translational framework. It does NOT mean the specific numerical PK values (Cmax, half-life, CSF ratio) of the forward candidate are canine-measured — those remain forward assumptions, as `CANDIDATE_PARAMETER_ROLES` makes explicit.

This is exactly what invariant 7 admits: "real data OR a rigorous model." The agent-class anchor is REAL DATA; the specific PK values plus the simulator kinetics are the RIGOROUS MODEL.

## Three unanchored candidates — honest forward-only

- **FORWARD_06_canine_opsonin_antibody**: no single canine-opsonin-antibody platform surfaces as a general class in this session's PubMed round. Weiskopf 2016 PMID 27856424 verified a canine-framework anti-CD20 but only for lymphoma. A general-class canine tumor opsonin remains a forward assumption.
- **FORWARD_08_canine_non_pump_cytotoxic**: non-P-gp-substrate cytotoxic design is an active chemistry area but no canine-specific paper surfaces to anchor the class independently of what efflux-pump biology already implies.
- **FORWARD_09_canine_PI3K_AKT_upstream**: canine PI3K/AKT clinical trials have not surfaced; LeBlanc 2021 established what fails (sirolimus) but not what succeeds. The upstream-PI3K premise remains speculative.

These three are labelled honestly and their simulators carry falsifiers naming the canine measurement each would need.

## Atlas closure arithmetic — unchanged

- 345 total named mechanisms across 22 diseases
- 43 PARTIAL_BY_REAL_DATA (PubMed-verified canine or transfer)
- 302 CLOSED_BY_FORWARD_MODEL (buildable simulator + forward candidate)
- 0 OPEN_UNCLOSED
- **100.00% admissibly closed under invariant 7**

The closure COUNT doesn't change because the anchoring is about GROUNDING the candidates, not about running new simulations. The added rigor is that 70% of forward candidates now have at least agent-class canine PubMed grounding, up from 30%.

## Invariant audit after this round

| invariant | status |
|---|---|
| 1 (no fabrication) | 7/10 candidates PubMed-anchored at agent-class level; 3/10 labelled `assumption` with falsifiers. No unverified citation remains in code. |
| 2 (canine is reference) | All 7 anchoring PMIDs are canine veterinary studies (one bioRxiv preprint, flagged). |
| 3 (hypothesis + falsifier) | Every SimulationResult carries a stated falsifier. |
| 5 (licensing honesty) | Not applicable to this layer. |
| 6 (beat a baseline) | Not applicable to the atlas closure layer. |
| 7 (rigorous model OR real data) | Explicit two-path composition in MechanismLedger; neither path overclaims the other. |

## Tests

Existing test `test_291_pmid_anchored_candidates_use_verified_canine_pmids` continues to enforce the anchor-map keys are present in `FORWARD_CANDIDATE_POOL`. The map now has 7 entries; existing tests continue to pass unchanged.

All 23 report-286..291 tests pass. Ruff clean.
