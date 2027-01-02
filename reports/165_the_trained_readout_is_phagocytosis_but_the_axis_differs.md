# Report 165 — The trained readout *is* phagocytosis, but the opsonin axis is a separate question

**Status:** computationally_predicted. Route L6 remains PARTIAL; the programme remains NOT DURABLE.
**Scope:** canine multicentric / CNS lymphoma, route L6 (sanctuary), chemotherapy-priming +
CD47-blockade arm, MGMT-proficient stratum.
**Attacks:** the objection report 164 left binding — report 163's readout mismatch.

## What report 163 said, and where it was too strong

Report 163 bounded the persistence of a trained resident-myeloid state and named one limitation as
binding: what has been *measured* to persist is epigenetic reprogramming and an inflammatory
transcriptional phenotype, while the requirement is on a phagocytic index against an opsonised
target, and **"no published work ties their decay constants."**

Four studies measure engulfment itself rather than cytokines.

| compartment | species | still present at | target | epigenetics measured? | PMID |
|---|---|---|---|---|---|
| differentiated BMDM, agonist washed out, rested 3 d | mouse | 7 d | labelled *S. aureus*, viable *P. aeruginosa* | no | 34740960 |
| macrophages and neutrophils | channel catfish | 30 d | *Edwardsiella* spp. | **yes** | 36297197 |
| monocytes trained in vitro | caprine (newborn goat) | 11 d | LPS challenge, phagocytic ability | no | 31883447 |
| alveolar macrophages (resident mucosal pool) | mouse | 7 d | apoptotic cells (efferocytosis) | **yes** | 38279580 |

Three things follow.

**The bridge exists in one experiment.** PMID 36297197 measured H3K4me1/me3 and H3K27ac/me3
redistribution and mapped it by KEGG onto "genes controlling phagocytosis, phagosome functions",
with flow-cytometric phagocytosis raised and protection at one month. The readout that persists and
the readout the requirement is on are tied in a single experiment.

**The state is cell-intrinsic, by interruption test.** PMID 34740960 trained differentiated
macrophages ex vivo, washed the agonist out, rested them three days, and adoptively transferred them
into naive mice, where they reproduced the protective phenotype. The trained state travels with the
cell, not with the milieu that induced it.

**The field's own position runs against report 163's framing.** The same paper argues that
"examination of direct antimicrobial functions, such as phagocytosis … rather than reliance on
cytokine production alone, is a more accurate metric of the ability of an agent to confer trained
immunity." The readout report 163 treated as the available one is the one that paper treats as the
less reliable.

## Report 163's second objection narrows too

Report 163 carried PMID 30794653's untrained bovine alveolar macrophages as an open counter-finding
against site transfer within the resident myeloid compartment. PMID 38279580 trained mice
systemically with β-glucan and found histone modification in **alveolar macrophages** and enhanced
efferocytosis — the same resident mucosal pool.

The two results differ in species, agonist (aerosol BCG vs systemic β-glucan) and readout (cytokine
response vs efferocytosis), so neither refutes the other. What changes is that *"resident pools
cannot be trained"* is no longer a tenable reading of the bovine negative. Status: **NARROWED, NOT
DISCHARGED**.

## Where report 163 was not strong enough

Every one of those four measurements engages pattern-recognition, complement or apoptotic-cell
receptors against a **non-tumour** target. The requirement is on CD47-blockade-licensed,
calreticulin/LRP1-driven engulfment of an **antibody-opsonised tumour cell**. Report 163 asked
whether the inflammatory readout transfers to the phagocytic one. The sharper question, and the one
that remains open, is whether a trained *phagocytic capacity* transfers **across opsonin axes**.

Observations on the required axis: **0 of 4.**

## The model, and what it costs

Let σ be the fraction of the trained enhancement acting **downstream of receptor choice** — phagosome
maturation, actin remodelling, the metabolic and mitochondrial capacity to engulf, lysosomal
processing — and therefore applying whichever receptor initiates engulfment. Then only σ·e of the
measured index increase is available:

```
sigma * e * tau * A  >=  required_priming_fraction()
```

At report 164's worst region and the cellular-ceiling persistence:

| reference induction t½ | worst-region mean A | σ required (MGMT-proficient) | σ required (MGMT-deficient) |
|---|---|---|---|
| 0.25 d | 0.8133 | 0.6144 | 0.1316 |
| 0.5 d | 0.7348 | 0.6800 | 0.1457 |
| 1.0 d | 0.6015 | **0.8308** | 0.1780 |
| 2.0 d | 0.4368 | 1.1439 — **impossible** | 0.2451 |
| 3.0 d | 0.3423 | 1.4599 — **impossible** | 0.3128 |

More than six-tenths of the trained phagocytic enhancement must be receptor-independent even at the
fastest induction considered; more than four-fifths at a one-day induction half-time; and beyond two
days no value of σ suffices. **This tightens the residue rather than relieving it.**

### The joint feasible region

| σ | max reference induction t½ |
|---|---|
| 0.50 | infeasible |
| 0.60 | 0.178 d |
| 0.70 | 0.569 d |
| 0.80 | 0.900 d |
| 0.90 | 1.223 d |
| 1.00 | **1.5425 d** |

**Report 164's threshold is recovered exactly as the σ = 1 corner** (relative difference 0.0), which
is what makes this a refinement of report 164 rather than a competing calculation — the same role
report 161's duty cycle played as report 162's memoryless limit.

## What argues σ is substantial, without measuring it

- PMID 34740960 attributes the trained phenotype to "sustained enhancements in glycolytic and
  oxidative metabolism, increased mitochondrial mass, and membrane potential" — capacity to engulf,
  not capacity to recognise.
- The same paper reports the training to be **independent of Dectin-1 and TLR-2**, i.e. independent
  of the receptors that initiated it. The state is not receptor-specific even on the inducing side.
- PMID 36297197's KEGG mapping names **phagosome function**, downstream of every engulfment receptor.

None of these partitions the enhancement, and a partition is what σ is. This report publishes the
threshold and sweeps the parameter rather than assigning it.

**One assay would settle it:** the same trained-macrophage preparation assayed against an
antibody-opsonised target with and without CD47 blockade, compared against its microbial-target
enhancement in the same experiment.

## Robustness

`sweep_shared_machinery_fraction` over 0.1–1.0 at a one-day induction and the worst region:
**PARAMETER_SENSITIVE**, closed fraction **0.0869** over 2002 samples — the threshold sits high in
the bracket, which is the honest reading.

`axis_transfer_monte_carlo`: 20 000 samples, σ uniform on (0.1, 1.0) and reference induction
log-uniform on 0.1–20 d, at the worst region. Governing stratum met in **17.31%**; permissive stratum
in **72.07%**. The governing stratum is the minority outcome. The module states explicitly that this
is not a probability the arm works — both priors are stipulations — and points to the thresholds and
the frontier as the publishable quantities.

## A defect caught in writing this

`PhagocyticObservation.is_the_required_axis` was first written as a substring test
(`"antibody-opsonised" in receptor_axis`). PMID 38279580's axis is recorded as *"apoptotic-cell
recognition, not antibody-opsonised"*, so the test returned **True** for a record that explicitly
says the opposite, and the decision dict reported 1 observation on the required axis where the answer
is 0. It is now a declared boolean field, and a test asserts both that no record qualifies and that
the negated phrase is present in the prose — so the regression is pinned, not just fixed.

## What moves, and what does not

**What moves:** both of report 163's remaining objections narrow. The readout mismatch loses its
"nothing connects them" half. The site objection loses the reading that resident pools cannot be
trained.

**What does not move:** the route. The narrowing exposes a harder question with a higher threshold.
The residue is now two coupled unmeasured quantities — σ and the induction half-time — with a joint
feasible region whose edge the governing stratum sits near.

Route L6: **PARTIAL**. Programme: 9 closed / L6 partial / 0 open → **NOT DURABLE**.

## Falsification

- A trained-macrophage preparation showing no enhancement against an antibody-opsonised target, while
  showing it against a microbial one, would put σ near 0 and refuse the arm at the governing stratum.
- σ measured above ~0.83 with a one-day induction half-time, or above ~0.61 with a quarter-day one,
  would meet the governing requirement at the worst region.
- A measured induction half-time above two days would refuse the governing stratum at **any** σ.
- A phagocytic-readout experiment showing the enhancement gone by the 21-day dosing interval would
  refuse the arm regardless of σ, since report 163's bounds are cell-intrinsic rather than functional.

## Attribution

According to PubMed: Stothers et al., *Journal of Immunology* 207(11):2785–2798 (2021),
[10.4049/jimmunol.2100107](https://doi.org/10.4049/jimmunol.2100107); Petrie-Hanson & Peterman,
*Pathogens* 11(10):1140 (2022), [10.3390/pathogens11101140](https://doi.org/10.3390/pathogens11101140);
Angulo et al., *Developmental and Comparative Immunology* 105:103597 (2020),
[10.1016/j.dci.2019.103597](https://doi.org/10.1016/j.dci.2019.103597); Kang et al., *Advanced
Science* 11(14):e2308978 (2024), [10.1002/advs.202308978](https://doi.org/10.1002/advs.202308978);
Guerra-Maupome et al., *PLoS ONE* 14(2):e0212751 (2019),
[10.1371/journal.pone.0212751](https://doi.org/10.1371/journal.pone.0212751); von Roemeling et al.,
*Nature Communications* 11:1508 (2020),
[10.1038/s41467-020-15129-8](https://doi.org/10.1038/s41467-020-15129-8).

## Code

`src/canine_onc/escape/l6_opsonin_axis_transfer.py` — 22 exports, 6 tests in
`tests/test_onc_escape.py`.
