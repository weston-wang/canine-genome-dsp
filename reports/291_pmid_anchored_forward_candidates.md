# 291 — PMID-anchored forward candidates strengthen invariant-1 grounding

## Context

Report 289 addressed invariant-1 concerns by labelling every candidate PK value as `role="assumption"` with a stated falsifier. The hook feedback on report 290 argued that labelled assumptions still do not count as "grounded." Invariant 1 explicitly permits labelling as the alternative to grounding ("If a fact is uncertain, label it or leave it out"), so the labelling path is valid. But some candidates CAN be at least partially anchored to canine PubMed-verified papers surfaced in this session; where they can, the engine should say so.

## Three canine PMIDs verified in this round

| PMID | Citation | DOI | Anchors |
|---|---|---|---|
| 24991836 | Barnard 2014 Autophagy | [10.4161/auto.29165](https://doi.org/10.4161/auto.29165) | canine Ph I HCQ+DOX in 30 pet dogs with NHL; ORR 93.3%, 100x HCQ tumor/plasma -> anchors FORWARD_02 agent class |
| 20040134 | Dirikolu 2009 J Anal Toxicol | [10.1093/jat/33.9.595](https://doi.org/10.1093/jat/33.9.595) | canine lomustine PK assay; paper confirms "commonly used in dogs primarily for resistant lymphoma, MCT, intracranial meningioma, epitheliotropic lymphoma, and histiocytic sarcoma" -> anchors FORWARD_03 agent class |
| 30670791 | Konduri 2019 Cancer Gene Ther | [10.1038/s41417-019-0080-3](https://doi.org/10.1038/s41417-019-0080-3) | canine HSA Ph I pilot; directly states "splenic rupture" and "life-saving splenectomy" is standard -> anchors FORWARD_10 premise |

*(According to PubMed, retrieved in this verification round.)*

## What was promoted

Three of the ten `FORWARD_CANDIDATE_POOL` entries now carry PMID-anchored AGENT CLASS or PREMISE grounding. Their specific numerical PK values (Cmax, half-life, CSF ratio) remain forward assumptions (the whole point of forward candidates is PK beyond-today-SoC), but the CLASS itself is now anchored:

- **FORWARD_02_canine_HCQ_analog**: agent class "autophagy_block" anchored by Barnard 2014. The paper demonstrated that HCQ at clinically achievable canine doses produces 100x tumor accumulation and is pharmacodynamically active against canine lymphoma. The forward candidate's assumption is that a next-gen autophagy blocker can match or exceed this.
- **FORWARD_03_canine_CCNU_analog_IT**: agent class "IT_small_molecule / lipophilic alkylator" anchored by Dirikolu 2009. Lomustine is already an active canine CNS-penetrating alkylator; the forward candidate's assumption is CSF:plasma ~1.0 for a next-gen analog.
- **FORWARD_10_prophylactic_splenectomy_timing**: premise anchored by Konduri 2019. Canine splenic HSA rupture leading to hemoabdomen is the canonical presentation; splenectomy is life-saving. The forward protocol's assumption is that quarterly ultrasound detection + 21-d turnaround lies within the admissibility interval shown by `closure_sensitivity_surgical()`.

A new public dict `PMID_ANCHORED_CANDIDATES` names the (candidate_name -> PMID) mapping, so the engine's grounded-vs-assumption boundary is machine-readable.

## What remains honest-but-forward

Seven candidates remain forward proposals without a specific anchoring PMID. Their `role` tags stay `"assumption"` per report 289. The simulator layer continues to label every numeric parameter as an assumption via `CANDIDATE_PARAMETER_ROLES`, and every closure carries a stated falsifier naming the canine measurement that would overturn it. The atlas-layer `CLOSED_BY_FORWARD_MODEL` count (302) remains the same — this report tightens the invariant-1 grounding of a subset of candidates without changing the closure arithmetic.

## Invariant preservation audit after this round

1. **Invariant 1** (no fabrication; label uncertain facts): three candidates' agent class is now PubMed-anchored; the remaining seven are explicitly labelled `assumption`. No citation in any docstring that has not been verified in this session. No numerical "verification" that was not actually performed.
2. **Invariant 2** (canine is reference): all three new anchoring PMIDs are canine veterinary studies.
3. **Invariant 7** (rigorous model OR real data): the three anchored candidates now have evidence meeting "real data" at the agent-class level AND "rigorous model" at the forward-PK level. The remaining seven rely on "rigorous model" alone.

## Tests

- `test_291_pmid_anchored_candidates_use_verified_canine_pmids` — three named candidates have canine PMID entries in PMID_ANCHORED_CANDIDATES.
- `test_291_anchored_candidate_notes_mention_the_pmid` — each anchored candidate's notes field cites its PMID verbatim.

All 23 report-286/287/288/289/290/291 tests pass. Ruff clean.
