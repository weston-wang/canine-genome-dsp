# Report 176 — Which of this chain's cross-species transfers are licensed

Status: computationally_predicted (CP-152). Route L6: **unchanged, still PARTIAL**.
Programme verdict: **NOT DURABLE** (9 closed / L6 partial / 0 open).

## Why this report exists

Report 175 ended by naming two missing things: a canine `Kp,uu` for a potent SHP2
inhibitor, and a canine measurement of the 12.16-fold synaptic brake. Before
chasing either, this report asks a question that had gone unasked for five
reports: **the brake-relief arm is priced entirely in human numbers — is this
chain even allowed to carry them into a canine programme?**

Three human numbers are load-bearing:

1. the SHP2 inhibitor potency (ChEMBL `CHEMBL3864`, human enzyme) that report 174
   turned into a concentration requirement;
2. the two-site Hill exponent `n = 2` that report 174 used for the dose-response;
3. the `12.16`-fold total suppression that every relief-depth figure since
   report 171 is expressed against.

`AGENTS.md` invariant 2 permits human data as transfer input but forbids
substituting it for a missing canine value without an auditable basis.
`canine_onc.orthology` enforces that at the level of gene mapping, and its own
limitations note says mapping is not interchangeability. This report is the
residue-level layer that note points to. The evidence it uses — canine sequence —
is **canine data, not a transfer**.

## Method

- **The drug-contact surface is computed, not quoted.** Residues within 4.5 Å of
  SHP099 were taken from the deposited coordinates of PDB `5EHR` (ligand `5OD`).
  The asymmetric unit holds two independent copies, and chains A and B give the
  same 17 residues — the control that this is the binding site and not a packing
  artefact. All 17 identities match UniProt `Q06124` at the same numbering, so
  no offset correction is involved.
- **Sequences are vendored** at `data/vendored/brake_axis_sequences/brake_axis.fasta`
  (17 accessions, 11 kB) so the analysis runs offline and in CI.
- **Alignment is banded** global Needleman-Wunsch (BLOSUM62, linear gap −11).
  Banding is an assumption, so `align_orthologues` **refuses** any alignment whose
  optimal path reaches the band edge rather than returning a truncated optimum.
  The banded results were validated against a full (unbanded) alignment of every
  pair and reproduce it exactly, at 0.6 s instead of ~60 s.
- **Unreviewed annotations are handled by agreement, not by choice.** Canine
  PTPN11, SIRPA, CD47 and PTPN6 entries are automatic (TrEMBL). Every conclusion
  is computed across *all* canine annotations of the gene and is stated only
  where they agree. Canine MYH9 (`Q258K2`) is reviewed.

## Finding 1 — the conservation gradient

| Component | Role | Region | Identity | Annotations agree |
|---|---|---|---:|---|
| SHP2 (PTPN11) | drug binding | SHP099 contact set (5EHR) | **17/17 = 100.0 %** | yes (3/3) |
| SHP2 (PTPN11) | enzyme | whole protein | 589/593 = 99.3 % | no (99.33–99.49 %) |
| MYH9 (NM-IIA) | effector | whole protein | 1926/1960 = 98.3 % | n/a (reviewed) |
| SHP-1 (PTPN6) | enzyme | whole protein | 571/595 = 96.0 % | yes |
| SIRPα | signal wiring | cytoplasmic tail | 98/110 = 89.1 % | yes (2/2) |
| SIRPα | ligand binding | Ig-like V-type | 84/106 = 79.2 % | yes (2/2) |
| CD47 | ligand binding | Ig-like V-type | **70/109 = 64.2 %** | yes (5/5) |

The **ordering is the finding**. The intracellular enzymatic machinery a small
molecule acts on is near-identical between the species; the extracellular
receptor–ligand interface is the most divergent element in the entire axis.
Every ligand-binding row sits below every intracellular row. CD47's IgV identity
is exactly 64.2 % in all five independent canine annotations, so the divergence
is real and not annotation noise — the global figure varies (60.7–68.4 %) only
because of the alternatively spliced cytoplasmic tail.

All four SIRPα ITIM tyrosines (UniProt `P78324`: Y429, Y453, Y470, Y496) are
conserved in both canine annotations, so the downstream wiring is present in dog.

## Finding 2 — report 174's two-site exponent is not grounded

Report 174 set `n = 2` because MYH9 was said to have two essential tyrosines,
citing a 2025 review which attributes the pair "Y277/1805" to Tsai & Discher 2008
— the same paper this chain already uses for the 3.8×/3.2× components. Three
mechanical checks:

- **position 277 of human MYH9 (`P35579`) is phenylalanine**, not tyrosine, so the
  first member of the pair cannot be a phosphotyrosine in canonical numbering;
  the nearest tyrosines are 278 and 279. No isoform rescues this — isoform 2
  alters residues 1–136 and 980–1421;
- **the cited source names no MYH9 tyrosine at all.** Its only residue numbers are
  antibody specifications (Syk Tyr525/526, c-Cbl Tyr774);
- **UniProt annotates phosphotyrosines in `P35579` only at Y11 and Y754.**

This is a statement about the citation, not the biology: nothing here shows MYH9
lacks two essential tyrosines. It shows `n = 2` was not established by the
evidence offered for it. The consequence is that `n` must be **swept, not fixed**.

Separately, the human MYH9 tyrosine census: 34 tyrosines, 32 conserved in dog,
two substituted — **Y193His** (head) and **Y1861Phe** (tail). Those are reported
because they exist, not because either is known to carry function. Note that
Y1861 is 56 residues from Y1805 and is a different residue; the one mappable
member of the cited pair, Y1805, **is** conserved in dog.

## Finding 3 — the licences

| Quantity | Verdict | Basis |
|---|---|---|
| SHP2 inhibitor potency (IC50) | **GRANTED** | all 17 SHP099 contact residues identical in all 3 canine annotations |
| Two-site Hill exponent `n = 2` | **REFUSED** | the cited residue pair does not map; see finding 2 |
| 12.16-fold total suppression | **REFUSED** | set by the CD47–SIRPα interface, the most divergent element of the axis |

The granted licence is deliberately narrow: contact-surface identity removes a
**named falsifier** for the potency transfer. It does not prove equal potency,
because binding also depends on second-shell residues and conformational dynamics
that sequence identity does not report.

The third refusal is the substantive one, and it is stronger than report 175's
"a canine measurement is missing". It says *why* that measurement is the one that
matters: of every quantity in the chain, the brake magnitude is the one whose
physical determinant — a receptor–ligand interface — is the least conserved thing
in the system. Sequence gives no direction, only that this is the least safe
transfer. **L6 cannot be closed by measuring the human brake more precisely.**

## Finding 4 — what refusing two licences costs

Re-running report 174's requirement with `n` sampled over {1, 2, 3} and the total
suppression over a stipulated multiplicative band (×0.5 to ×2.0), 4000 draws,
relief depth held at report 171's governing row:

| | engagement θ | × IC50 |
|---|---:|---:|
| p05 | 0.8906 | 8.14 |
| median | 0.9185 | **11.27** |
| p95 | 0.9703 | **32.65** |

Report 174's two-site upper figure, derived from its own module, is 11.24. **The
median is unmoved (11.27 vs 11.24); the upper tail widens 2.90×.** So refusing
these two licences does not overturn report 174's central estimate — it shows the
spread was understated by roughly threefold.

## Self-check — report 150's rule applied to this report's own band

Report 150 established that a bracket which could not have refused measures the
choice of range, not the biology. The band swept above is **stipulated**, so the
rule applies here. At the p95 corner the required free brain concentration is
**48.97 nM**, against report 175's 1000 nM ordinary-oral ceiling. The band
**cannot refuse**, and therefore measures the width I chose. It is a legitimate
sensitivity statement and is *not* evidence that the requirement is attainable.
`report_150_check_on_the_stipulated_band()` reports this flag directly rather
than leaving it to prose.

## What this report does not show

Six named limits are returned by `what_sequence_cannot_license()`: equal potency;
the canine brake magnitude; the direction of any species difference; the canine
`Kp,uu`; whether MYH9 truly has two essential tyrosines; and whether either
substituted MYH9 tyrosine carries function.

## Housekeeping

The first version of this module redeclared five values owned elsewhere (12.16,
1.5 nM, 1000 nM, 11.24 and report 171's 0.8519 log-fraction).
`audit_dependent_quantities()` caught the last of these as a new unowned rate
literal (census 21 → 22). All five are now read from their owning modules and the
census is back to 21 / 13 / 7 / 1 with `no_drift_detected` true. This is the
defect class the detectors exist for, and it was introduced and removed inside
one report.

## Verdict

Sequence licenses the pharmacology of the brake-relief arm and refuses the one
number the arm is priced against. `decide_brake_axis_conservation()` returns
`arm_closes: False`, `route_moved: False`. **L6 stays PARTIAL; the programme stays
NOT DURABLE.**
