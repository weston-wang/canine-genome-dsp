# Report 167 — the brake-relief arm is refused by capacity, not by access

**Status:** computationally_predicted (negative result; route not moved)
**Route:** L6 (sanctuary), canine lymphoma
**Module:** `canine_onc.escape.l6_brake_relief_ceiling`
**Predecessor:** report 166 (`l6_engulfment_stage_model`)

## Why this report exists

Report 166 ended by naming the missing mechanism — relief of the CD47/SIRPα signalling brake inside
the compartment — and recorded that no such arm was enumerated, dosed or priced anywhere in this
package. This report enumerates it.

The arm exists. It reaches the compartment. The residue did not move.

## The arm, and why access is not the obstacle

The brake runs CD47 → SIRPα → SHP-1/SHP-2 → dephosphorylation of non-muscle myosin IIA. Two sources
retrieved here confirm that chain **independently of PMID 18332220**, in settings this programme
cares about:

- **PMID 39291933** (mouse, pulmonary melanoma metastasis): CHI3L1 inhibits macrophage phagocytosis
  by "stimulating the SHP-1 and SHP-2 phosphatases and inhibition of the accumulation and
  phosphorylation of cytoskeleton-regulating nonmuscle myosin IIa", acting through CD47-SIRPα.
- **PMID 41217108**: SIRPA engagement "recruits the SH2 domain-containing protein tyrosine
  phosphatases (SHP)-1 and -2, initiating a signaling cascade that dephosphorylates different
  pro-phagocytic proteins, including the heavy chain (MYH9) of … NM-IIA".

The brake's output is therefore a **phosphatase**, so relief is a small-molecule problem, not a
macromolecular delivery problem. **PMID 40128633** supplies the access evidence: SHP099, an allosteric
SHP2 inhibitor, reduced glioma stem-like cell tumorigenicity *in vivo* in **orthotopic** models.

That matters because report 126's corollary — L6 cannot be closed by a *delivery* arm — does not
touch this. Relieving a signalling brake with a brain-penetrant small molecule is a different kind of
intervention from delivering an opsonin, and the 0.002 CNS access that killed the antibody arm does
not apply.

## Relief is graded, and the grading is measured

The 12.16-fold suppression is a product of two measured components (3.8× abundance, 3.2× phospho), so
relief is not binary. Each rung is a measured component, not an interpolation. The myosin-dependent
increment is derived **once** from the observed blockade fold against the full suppression; partial
relief divides the residual.

| relief state | residual S | relief | myosin share (f = 2 → 3) |
|---|---|---|---|
| no relief | 12.16 | 0% | 0.0896 – 0.1792 |
| phospho arm relieved | 3.80 | 46.6% | 0.2395 – 0.4113 |
| abundance arm relieved | 3.20 | 53.4% | 0.2722 – 0.4535 |
| **full relief** | **1.00** | **100%** | **0.5448 – 0.7264** |

## The ceiling that refuses the arm

Full relief is the ladder's limit, so the share at full relief is a **ceiling**: no relief arm,
however complete, exceeds it.

At the governing corner — the pessimistic end of the measured blockade-fold bracket, which report
157's corner and `corner_pessimism_audit` require this programme to take — that ceiling is **0.5448**
against the governing stratum's *easiest* requirement of **0.6144**.

> **The ceiling sits below the requirement. The arm is refused by capacity, not by access.**

This is a **different and stronger kind of refusal** than report 166's. Report 166 found a shortfall
that a relief arm could in principle have closed, and named the arm as missing. Supplying the arm
narrows the shortfall from **3.43–6.86× down to 1.13×** — and then stops. A capacity refusal survives
the arrival of the arm; an access refusal does not.

| stratum | induction half-time | required | relief needed (pessimistic) | relief needed (favourable) |
|---|---|---|---|---|
| MGMT-proficient | 0.25 d | 0.6144 | **impossible** | 79.6% |
| MGMT-proficient | 0.50 d | 0.6800 | **impossible** | 91.1% |
| MGMT-proficient | 1.00 d | 0.8308 | **impossible** | **impossible** |
| MGMT-proficient | 2.00 d | 1.1439 | unreachable | unreachable |
| MGMT-proficient | 3.00 d | 1.4599 | unreachable | unreachable |
| MGMT-deficient | 0.25 d | 0.1316 | 17.3% | 0% |
| MGMT-deficient | 0.50 d | 0.1457 | 22.0% | 0% |
| MGMT-deficient | 1.00 d | 0.1780 | 31.6% | 0% |
| MGMT-deficient | 2.00 d | 0.2451 | 47.8% | 15.9% |
| MGMT-deficient | 3.00 d | 0.3128 | 61.3% | 29.4% |

**Zero** governing rows are possible at the pessimistic end. Closure on the governing stratum requires
the favourable end of a measured bracket **and** ≥79.6% relief **and** an induction half-time no
slower than half a day — a conjunction of three favourable corners, which this programme's corner
discipline refuses.

## The one enumerated agent cannot reach the ceiling anyway

SIRPα recruits **SHP-1 *and* SHP-2**, and SHP099 is SHP2-selective, so the SHP-1 limb survives it. The
phospho-arm rung (0.2395–0.4113) is used as an **upper bound** on what a SHP2-only agent could reach,
not as its value — no retrieved measurement fixes where it sits.

And SHP099's orthotopic activity transfers as **pharmacokinetics only**: it targeted the tumour's
PDGFRA-SHP2-ERK axis, not a resident microglial SIRPα-SHP2 brake. The molecule arrives; that it
relieves *this* brake in *this* cell is not established.

## Robustness

`sweep_residual_suppression()` returns **ROBUSTLY_OPEN at 0.0000** over 2002 samples. That unanimity
is informative rather than an artefact of range choice, because the sweep's favourable endpoint **is
full relief** — the complete physical range of the intervention. Report 150's rule is satisfied in its
mirror image: a sweep that cannot accept, over the whole of what the intervention can do, is a
statement about capacity.

`brake_relief_monte_carlo()` (20 000 samples) separates the two questions: governing fraction
**0.0679**, permissive **0.9546**, and — the governing output — the fraction of the fold bracket whose
*ceiling* reaches the requirement at all is **0.6640**. A draw whose ceiling fails cannot be rescued
by any relief arm. Median share 0.3410; min 0.0897; max 0.7239. The prior can both refuse and accept.

## What survives

1. **The permissive (MGMT-deficient) stratum** is met at all five induction half-times at the
   pessimistic end with 17–61% relief, and at the three fastest with no relief at all at the
   favourable end. Unchanged from report 166.
2. **The basal branch is untouched.** The brake acts on the motor, so it is irrelevant to the actin
   stage. If trained enhancement acts there, report 166's 0.8208–0.9104 stands and the governing
   stratum's easiest requirement is met with no relief arm at all.

After this report the stage attribution is no longer merely the largest term in the estimate — it is
the **only remaining route** to a closed arm on the governing stratum, because the myosin branch is now
ceiling-refused at the governing corner. That is a narrowing of where the uncertainty lives, not a
reduction of it.

## Verdict

L6 remains **PARTIAL**; the programme remains **NOT DURABLE** (9 closed, L6 partial, 0 open), read from
`program_closure_summary()` and not asserted. `route_moved` is `False`.

## Sources

According to PubMed:

- Tsai RK, Discher DE. J Cell Biol 180(5):989–1003, 2008. PMID 18332220.
  [DOI](https://doi.org/10.1083/jcb.200708043) — stage decomposition and suppression components.
- Ma B, et al. *Chitinase 3-like-1 Inhibits Innate Antitumor and Tissue Remodeling Immune Responses by
  Regulating CD47-SIRPα- and CD24-Siglec10-Mediated Phagocytosis.* J Immunol 213(9):1279–1291, 2024.
  PMID 39291933. [DOI](https://doi.org/10.4049/jimmunol.2400035) — SHP-1/SHP-2 → NMM IIA in a tumour
  setting.
- Ansin N, et al. *Phospho-activated non-muscle myosin IIA heavy chain supports different mechanisms
  of virus uptake.* J Virol 99(12):e0024125, 2025. PMID 41217108.
  [DOI](https://doi.org/10.1128/jvi.00241-25) — SIRPA → SHP-1/-2 → MYH9 dephosphorylation.
- Yu X, et al. *Targeting PDGFRA-SHP2 signaling enhances radiotherapy in IDH1-mutant glioma.* Neuro
  Oncol 27(8):2023–2034, 2025. PMID 40128633. [DOI](https://doi.org/10.1093/neuonc/noaf086) — SHP099
  activity in orthotopic brain tumour models; the compartment-access evidence.

All values are **transferred** from human and mouse systems to canine resident microglia. Nothing here
is a canine measurement, a dosing proposal, or a clinical recommendation.
