# 335 — Every forward arm has a canine anchor, and ablation says which one carries the closure

**Status:** completed, computationally_predicted. All six forward candidate arms now cite canine
evidence; four of them cited none before this report. Citation census 552/552, 0 defects.

## 1. The four uncited arms were not uncitable — I had not looked

Report 333 closed all 22 diseases using six forward candidate arms and reported, correctly, that
**four of the six carried no canine citation**. What it did not do was check whether canine
evidence *exists*. It does, for all four. Searching found it in one pass each.

| forward arm | canine anchor found | grade |
|---|---|---|
| quadruple checkpoint blockade | PMID 28827658, 33580183, 37792729 (c4G12) | **three peer-reviewed clinical studies** |
| CNS-penetrant small molecule | PMID 1742843 (CSF PK), 27240905 (80-dog outcome) | peer-reviewed; one is a **measured partition** |
| triple adhesion blocker | PMID 16105977 (AMD3100, 9 dogs, in vivo) | peer-reviewed, **but normal progenitors** |
| non-substrate cytotoxic | PMID 24975508 (canine lymphoid line) | peer-reviewed, **cell line only** |

What each actually shows, per PubMed:

- **Checkpoint.** c4G12, a canine-chimeric anti-PD-L1 antibody, has been through three studies: a
  pilot in 7 oral malignant melanoma + 2 undifferentiated sarcoma (responses 1/7 and 1/2); 29 dogs
  with pulmonary metastatic OMM, median survival **143 d against 54 d** in a **historical** control
  group of 15, complete response in 1/13 measurable (**7.7%**), adverse events any grade 51.7%; and
  12 dogs with assorted advanced tumours, objective response 2/8 (**25.0%**, 95% CI 3.2–65.1%),
  adverse events 66.7% including a grade 4 thrombocytopenia.
- **CNS delivery.** Cytosine arabinoside reaches CSF steady state 8.3 ± 1.1 µM against plasma
  14.1 ± 4.2 µM during a 12 h infusion in healthy dogs — **CSF:plasma 0.62 ± 0.14**, CSF
  elimination half-life 165 ± 28 min. Separately, 24 h constant-rate infusion versus intermittent
  subcutaneous dosing in 80 dogs gave 3-month survival **37/41 (90%) versus 22/39 (44%)** — but in
  meningoencephalitis of unknown origin, an *inflammatory* disease, against a historical
  comparator. It evidences delivery and schedule, not tumour kill.
- **Adhesion.** AMD3100 (plerixafor) mobilised autologous and DLA-identical allogeneic PBMCs that
  engrafted durably after 920 cGy TBI in 9 dogs, 97–100% donor chimerism at 33–61 weeks. Release
  from the CXCL12/CXCR4 niche works in dogs — **in normal haematopoietic progenitors**.
- **Non-substrate cytotoxic.** A canine lymphoid line made doxorubicin-resistant showed sharply
  increased P-gp/abcb1 with **unchanged MRP-1 and BCRP**, resistance to doxorubicin and vincristine
  **fully reversed by PSC833**, and — decisively — **was not resistant to prednisolone**. A
  non-substrate agent keeps working when P-gp is up. In vitro, one line.

## 2. One assumption was replaced by a measured value, in the adverse direction

The CNS arm had `cns_access = 0.95`, an assumption about intrathecal delivery. The measured canine
systemic partition is **0.62**. Report 335 adopts 0.62: it is lower, it makes closure harder, and
it is what a dog study reports. `CANINE_CSF_PLASMA_RATIO_MEASURED` now owns it.

**It changed no verdict** — and §3 explains why, which is more interesting than the correction.

## 3. The forward tier is not a uniform block — ablation, not assertion

`forward_arm_contribution_table()` runs two ablations over the real simulator across all 22
diseases. 119 routes are open on licensed arms; 0 with all six forward arms.

| forward arm | closes **alone** | open **without** it | irreplaceable | load-bearing |
|---|---|---|---|---|
| quadruple checkpoint blockade | **80** | 0 | 0 | **no** |
| triple adhesion blocker | 17 | **16** | **16** | **YES** |
| non-substrate cytotoxic | 16 | 0 | 0 | no |
| autophagy blocker | 4 | 0 | 0 | no |
| canine GPX4 inhibitor | **0** | 0 | 0 | no |
| CNS-penetrant small molecule | **0** | 0 | 0 | no |

Three things follow, none of which the top-line number shows.

**(a) Closing much alone and being load-bearing are different properties.** The checkpoint arm
closes 80 of 119 by itself — more than the other five combined — and is nonetheless entirely
redundant: drop it and the remaining five still close everything. The adhesion blocker closes less
than a quarter as much alone, yet is the *only* arm whose removal re-opens routes.

**(b) The weakest load-bearing link is an inference, not a measurement.** The conjunction rests on
the adhesion blocker, whose canine anchor mobilised *normal progenitors*. The step from that to
tumour-cell de-adhesion is a transfer. That is a sharper and more useful statement than "all 22
diseases close."

**(c) The weak citation is not carrying the result.** The ferroptosis arm — the one anchored only
by a **preprint** — closes **nothing** on its own. So does the CNS arm, which is why replacing its
assumed 0.95 with the measured 0.62 moved no verdict: that arm is not doing work under these
parameters. Honest, but inconsequential; saying only the first half would overstate the correction.

The favourable half of the picture: the arm doing most of the work is also the best-evidenced one.
The unfavourable half: its measured single-agent canine activity is 7.7–25%, and **no canine study
has tested four checkpoint axes at once**, so its modelled rate is a combination extrapolation and
keeps its ceiling.

## 4. Limitations

- Ablation is over a **modelled** trait lattice. An arm that closes nothing here may matter
  clinically; an arm that closes much here is not thereby demonstrated in a dog.
- Every per-day kill rate remains MODELLED. No canine study reports a per-day log-kill.
- Two of the six anchors use **historical** controls (33580183, 27240905) and one is **in vitro**
  (24975508). None of the six has a canine study of the arm *as specified*.
- The single-antigen lattice still understates dual-antigen designs (report 315), unchanged here.
