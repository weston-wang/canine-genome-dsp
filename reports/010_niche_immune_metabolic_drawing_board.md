# 010 — Drawing-board pass on the niche (L8), immune (L9) and metabolic (L10) routes

**Status:** completed (research sweep; one new named candidate recorded; no route closed).
**Scope:** the remaining systematically-OPEN routes after L5 (report 008) and L6 (report 009):
L8 microenvironment / niche / CAM-DR, L9 immune evasion, L10 metabolic dependency.
**Directive:** for each open route — different combination, higher-fidelity model, new research,
everything possible, at the bar (real data OR a rigorous model; no fabrication; negatives first-class).

## L8 — microenvironment / niche / CAM-DR (construction-resistant)

All three branches flagged the niche / cell-adhesion-mediated drug resistance (CAM-DR) as the one
axis a construction closure does **not** rescue: the protective stroma shelters residual cells even
from an antibody effector (lymphoma SWEEP E6). A 2024–26 canine search for a niche-disrupting
combination (CXCR4/plerixafor, integrin, bone-marrow/stromal-protection reversal) returned **no
canine outcome or mechanistic data**. There is therefore no canine niche-disruptor to grade, and L8
stays OPEN.

*Model note (no new module needed):* CAM-DR maps exactly onto the two-state math already built for
the persister route (`escape/persister.py`): a free pool and a niche-protected pool with the
cytotoxic kill scaled down in the protected state (`tau<1`), a protection-exchange rate, and a
niche-disruptor playing the role of the persister-directed kill `kp` (mobilise-then-kill). The same
derived ceiling applies — the achievable eradication rate is capped by the mobilisation/disruption
rate, so a cytotoxic alone cannot clear a protected niche, and closing L8 requires a niche-directed
agent at bar. None exists in dogs, so the model confirms OPEN rather than manufacturing a closure.
Re-using the persister model here (rather than duplicating it) is the honest "higher-fidelity"
result for L8: the openness is the same dormancy-ceiling structure, adhesion-mediated.

## L9 — immune evasion (effectors exist as PARTIALs; no new closure)

L9 is already the most-populated PARTIAL axis in the ledgers: melanoma (Oncept + gilvetmab anti-PD-1
+ ECT/IL-12 gene electrotransfer), MCT (gilvetmab), HSA (anti-eVim vaccine), OSA (oncolytic
VSV-IFNβ-NIS). The 2025 checkpoint search surfaced only the intratumoral anti-PD-L1 "HugPetmab"
first-in-dog study (n=7, PMID 42274559) already recorded as a below-bar probe in the melanoma
module. No new canine immune effector clears the durable-response bar, so every L9 PARTIAL stays
PARTIAL and the OPEN L9 routes (mammary, STS, several carcinomas) stay OPEN: canine checkpoint/vaccine
outcome data remain expression/prognostic or small single-arm, and no human ICI result is transferred
in to stand for missing canine evidence (invariant 2).

## L10 — metabolic dependency (one NEW named canine candidate)

A genuinely new canine finding, recorded as a first-class candidate. According to PubMed, glutaminase
is over-expressed in canine large-cell alimentary lymphoma cell lines (vs healthy-dog PBMCs), and the
glutaminase inhibitor **CB-839 (telaglenastat)** produced dose-dependent growth suppression, G0/G1
arrest and apoptosis, with metabolomics confirming glutamine accumulation and depletion of TCA-cycle
intermediates (Sakai et al. 2025, *Vet Med Sci*, [DOI](https://doi.org/10.1002/vms3.70601)). This is
the first concrete canine metabolic-dependency lead for lymphoma — but it is **in-vitro cell-line data
only** (CLC, Ema, Nody-1), with no in-vivo or clinical evidence and in alimentary (not multicentric)
disease. It is therefore a NAMED CANDIDATE, not a closure: the lymphoma CHOP ledger's L10 route is
updated from a bare "none" to cite this glutaminase/CB-839 lead while staying OPEN. The broader L10
axis (asparagine dependency via L-asparaginase for the ASNS-low subset; other metabolic nodes) remains
OPEN across diseases — no obtainable canine metabolic combination has cleared the bar.

## Verdict and honesty posture

No route was closed or promoted in this pass. L8 stays OPEN (construction-resistant; no canine
niche-disruptor; same dormancy-ceiling model as L5). L9 stays as graded (PARTIAL where a real effector
exists, OPEN otherwise; no new bar-meeting canine effector). L10 stays OPEN, now with a cited canine
in-vitro candidate (glutaminase/CB-839) wired into the lymphoma ledger. The "different combination"
search was run and is reported honestly, including where it found nothing (L8) — a first-class
negative.

## Reproduce

PMIDs fetched from PubMed in this session: Sakai 2025 (PMID 40988645, glutaminase/CB-839, canine
in-vitro); HugPetmab (PMID 42274559, already in the melanoma ledger). L8 canine niche-disruptor search
returned no matches. `PYTHONPATH=src pytest tests/test_onc_escape.py -q`.
