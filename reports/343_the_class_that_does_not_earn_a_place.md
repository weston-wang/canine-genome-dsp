# 343 — The absent therapy class that does not earn a place, and the route it adds

**Status:** completed, computationally_predicted. **A negative result, and two corrections to my own
premises.**

## 1. Why this report exists

The user asked that other therapy types — immunology, vaccines and their like — be looked at. A
therapy-class census over the 22 diseases' own arm sets returned:

| class | arms in the diseases' own sets |
|---|---|
| conventional chemotherapy | 12 |
| external radiation | 12 |
| tyrosine kinase inhibitor | 4 |
| radionuclide / radioimmunotherapy | 3 |
| vaccine | 2 |
| antibody / conjugate | 2 |
| **checkpoint, CAR-T, NK transfer** | **0 — forward layer only** |
| **oncolytic virotherapy, T-cell engager** | **0 — nowhere** |

Two classes appeared to be missing from the package entirely. This report set out to add the
oncolytic one. **It ends by refusing both.**

## 2. Correction 1 — the class was not absent

The census scanned `PROGRAM_ARM_SETS` only, and so missed
`canine_onc.escape.l6_viroimmunotherapy_arm` and `canine_onc.escape.trafficking_checkpoint`, which
have carried dCelyvir since report 029 and dissected it at report 242. **Credit for the enumeration
and every dCelyvir quantity belongs there.** What is genuinely absent is an oncolytic arm in any
*disease's own* arm set — and that absence turns out to be correct.

That earlier work had already established four things this report must not re-litigate:

- measured canine intraparenchymal reach is **3 of 9** assayed tumours — 0.3333, not the 1 a
  trafficking effector is granted by construction;
- the three dogs with virus **detected at the target** are **disjoint** from the two partial
  responders, so the rates it was graded on come from dogs in which the mechanism was never shown;
- the dose–survival correlation of r = 0.8455 is **immortal time** — weekly dosing continued until
  death, so a dog that lived longer necessarily received more doses;
- **radiotherapy beats it.**

## 3. Correction 2 — my own arm fails the same test, and I nearly missed it the same way

I priced an arm from a *different*, stronger trial. According to PubMed, [Omar 2021,
*Neurosurg Focus*](https://doi.org/10.3171/2020.11.FOCUS20844) is the largest canine oncolytic-virus
brain-tumour study: 25 dogs enrolled, **21 treated** with M032, an IL-12-expressing oncolytic HSV-1,
into the cavity after maximum safe resection; **median overall survival 151 days (SD 78)**, no
dose-limiting toxicity. Supporting canine work: [Cloquell 2022, *J Immunother
Cancer*](https://doi.org/10.1136/jitc-2022-005669) (systemic delivery) and [Chambers 2021, *J Transl
Genet Genom*](https://doi.org/10.20517/jtgg.2021.31), which shows the mechanism — a tumour-specific
immune signature induced in **5 of 6** dogs, converting an immunologically "cold" tumour.

151 days is real, and it beats that paper's own stated palliation benchmark of ~2 months. **But
palliative care is not the baseline.**

| canine high-grade glioma | median survival from treatment |
|---|---|
| **radiotherapy** — already the CNS set's highest-kill arm (0.20/day, 0.95 CNS access) | **255–282 d** |
| M032 oncolytic HSV-1, 21 dogs | 151 d |
| dCelyvir | 90 d |
| palliative care | 35 d |

**Radiotherapy wins by 1.69–1.87×.** AGENTS.md invariant 6 is *beat a baseline or drop it*. The arm
is defined as a **probe object, wired into no disease**, and the test enforces that across all 22.

Comparing a new arm against palliation instead of against the best thing already in the box is
exactly the error report 242 caught in someone else's paper. It was about to be committed here,
because an arm priced straight from a paper's own framing inherits that framing.

## 4. The engager class is refused for a different reason

The only canine signal located is [Lin 2021, *J Immunother
Cancer*](https://doi.org/10.1136/jitc-2021-003114) — an anti-STEAP1 T-cell-engaging bispecific whose
epitope is shared with the canine ortholog and which killed **canine osteosarcoma cell lines** in
vitro, with in vivo efficacy in **mouse** xenografts. Canine cell lines plus a mouse are not a dog.

The two refusals are kept distinct, because the reasons differ and conflating them would lose the
more useful one: the engager **lacks canine in vivo evidence**; the oncolytic class **has it and
still loses to a conventional arm**.

## 5. What this report does contribute

**An escape route the universe never enumerated.** Cloquell 2022 reports ICOCAV17 particle counts in
blood correlating with anti-canine-adenovirus antibody. No arm in this package before now had a
*replicating delivery vehicle*, so none could be neutralised by host immunity raised against the
**vehicle** rather than against the tumour. Antigen loss is something the tumour acquires; this is
something the **host already has** — and in dogs it is near-universal, because **canine adenovirus is
a core vaccine**. A routinely vaccinated dog is pre-immunised against an adenoviral vector before any
oncology referral.

| relative titre | fraction of naive rate retained | effective kill/day | clears the 0.030 bar |
|---|---|---|---|
| 0.0 | 1.000 | 0.0557 | yes |
| 0.5 | 0.675 | 0.0376 | yes |
| **1.0** | 0.513 | 0.0286 | **no** |
| 2.0 | 0.351 | 0.0196 | no |
| 10.0 | 0.140 | 0.0078 | no |

A titre that merely doubles free-virus clearance drops the arm below the bar. **The route is
admitted the moment virotherapy is admitted to the universe**, whichever way any arm is graded.

**The rate derived twice, from inputs that share nothing.** One route is the survival extension in 21
dogs with no virology; the other a within-tumour infection ODE (RK4, burst size swept over two orders
of magnitude) with no outcome data. Survival gives **0.056–0.084/day**; the model gives
**0.24–0.71/day**. They **do not overlap** — mechanism over-predicts by at least **2.9×**. The ODE
assumes free virus reaches every tumour cell and a solid tumour does not grant that. This corroborates
the earlier module's reach-versus-response finding **by a wholly different method**, which is worth
more than restating it. The arm is priced from the dogs, at the pessimistic end.

**A canine negative that bounds the class.** [Bhat 2017, *Sci
Rep*](https://doi.org/10.1038/s41598-017-15734-6): 18 dogs with CTVT randomised to parvovirus *ns1*,
chicken anaemia *vp3*, or both. Progression was arrested but **remission was incomplete in most**,
and the **combination was worse than *ns1* alone**. Virotherapy is not a general solvent.

## 6. Effect on the verdict

**None, by design.** No disease's arm set changed; all 22 still close, and still survive a halving of
every modelled rate (0 diseases open). The contribution is a refused class, a new escape route, and a
corrected census — not a widened margin.

## 7. Limitations

- The 151-day median is single-arm against a stated benchmark; the radiotherapy comparison is
  **between studies, not within one**. That weakness does not rescue the arm — the gap is 1.7–1.9×
  and runs the wrong way.
- The spread model's parameters are standard-order, **not canine measurements**, and are swept.
- The anti-vector titre axis is **modelled**; no canine study reports a neutralising titre against an
  oncolytic vector in a tumour-bearing dog, so the titre at which the route bites is a model output.
- dCelyvir quantities are not reproduced here; they belong to `l6_viroimmunotherapy_arm`.
- A fixture edit in this report initially **overwrote** the corrected `Cloquell` author record from
  report 242 with PubMed's `Cloquell A`, which the citation-fidelity audit caught as 2 defects. The
  record was restored; defects are back to 0.
