# 338 — The conjunction no longer hangs on a single transfer

**Status:** completed, computationally_predicted.

## 1. The defect this closes

Reports 335–337 converged on one specific, nameable weakness, and it was not that routes were
open — none were. It was that the closure of all 22 diseases rested on a single point of failure:

- exactly **one** forward arm was load-bearing (report 335);
- it was load-bearing for **antigen independence alone** — report 336 showed its eponymous
  adhesion property could be gutted (1.00 → 0.55) and its kill rate halved, both with **zero**
  effect, while making it antigen-directed cost all 16 routes;
- and its canine anchor (PMID 16105977) is AMD3100 mobilising **normal haematopoietic
  progenitors** — a transfer to tumour de-adhesion, not a measurement of it;
- while report 337 showed the antigen axis itself closes only in the limit of near-perfect target
  independence.

So the question was not "can more routes be closed" but "can the one property everything hangs on
be supplied by something measured in a dog".

## 2. The mechanism that inverts the antigen axis rather than sidestepping it

Natural killer cells recognise **missing self**. Loss of MHC class I — precisely the lesion that
defeats every antigen-directed arm at once, and precisely the lesion that drives report 337's
correlated-loss fraction toward 1.0 where a second antigen target buys nothing — removes the
inhibitory KIR/Ly49 signal and **licenses** NK killing.

An NK arm is therefore not merely one more antigen-independent arm. **It is the arm whose trigger
is the other arms' failure mode**, and it is the only entry in this package with that property.
That is a mechanistic argument, not a parameter choice, which is what makes it the right candidate
rather than a convenient one.

And unlike the adhesion blocker, it has canine clinical evidence. According to PubMed, Canter 2017,
*J Immunother Cancer* (PMID 29254507), article type **Clinical Trial**:

| measurement | value |
|---|---|
| canine NK expansion (14 d, K562-C9-mIL21 feeders + 100 IU/mL rhIL-2) | **19.0-fold ± 8.6**, yield 258.9 ± 76.1 ×10⁶ |
| post-RT cytotoxicity in vitro, E:T ≥ 10:1 | **~80%** (P < 0.001) |
| canine PDX in vivo | significant growth delay (P < 0.01) |
| tumour homing after focal RT + IV transfer | significantly increased |
| **first-in-dog trial, spontaneous osteosarcoma** | **10 dogs; 5 metastasis-free at the 6-month primary endpoint**, one with resolution of suspicious pulmonary nodules |

Limits travel with it and are in the arm's own `source` string: **ten dogs, single arm, no
concurrent control**, six-month endpoint, and the 80% is an *in-vitro* ceiling at a favourable
effector:target ratio — the modelled per-day rate (0.095) sits far below what that fraction would
imply.

## 3. The repair, measured

| probe | open routes |
|---|---|
| all six forward arms | 0 |
| **without** the transfer-anchored arm | **16** |
| with the NK arm substituted for it | **0 — all 16 recovered** |
| with **both** present | 0 |
| NK arm alone | 91 |

**`no_single_arm_is_now_irreplaceable` is True.** Two independent arms now carry the load-bearing
property: one anchored by a transfer from progenitor mobilisation in 9 dogs, one by a clinical
trial in 10 dogs with the actual spontaneous disease. Removing either leaves the closure intact.

What changed is **which kind of evidence carries the load, not how strong that evidence is.** Ten
dogs without a concurrent control is still ten dogs without a concurrent control, and the test
asserts that sentence so no later reader can upgrade it.

## 4. The negative result, recorded because it is negative

A radiopharmaceutical is antigen-independent too, and is the obvious second candidate. In dogs it
did not deliver. Barnard 2007, *JAVMA* (PMID 17571994): samarium Sm 153 lexidronam, 37 MBq/kg IV,
1–4 doses, **35 dogs** with primary bone tumours —

- lameness improved in **20/32 (63%)** appendicular cases at two weeks, unchanged in 8 (25%),
  **worse in 4 (12%)**;
- median survival **100 d** overall, **93 d** appendicular, 3 dogs (8.6%) alive at one year;
- **not significantly different** from **134 d** for a historical cohort of **162** dogs treated by
  amputation alone.

So Sm-153 is **deliberately excluded** from the arm set, with the exclusion and its reason recorded
in the module (`_SM153_IS_EXCLUDED_AND_WHY`) and asserted in the test. An agent that does not
extend survival cannot be priced with a kill rate, and silently omitting it would hide a result
that bears on the whole radiopharmaceutical class in dogs. With report 336's HER2 *Listeria*
replication failure, this is the second canine therapy in this package whose historical-cohort
comparison came out null.

## 5. Limitations

- Per-day rates remain MODELLED. No canine study reports a per-day log-kill.
- The NK trial had **no concurrent control**, n = 10, and a 6-month endpoint; it reports
  metastasis-free status, not eradication.
- The 80% cytotoxicity is in vitro at E:T ≥ 10:1. In-vivo effector:target ratios in a bulky tumour
  are far less favourable and are not measured here.
- Covering a state in a modelled lattice is not a clinical result.
- NK homing was measured after **focal radiotherapy**; the arm's access assumptions outside an
  irradiated field are proposed, not measured.
