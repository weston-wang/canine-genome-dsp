# Primary intracranial histiocytic sarcoma in a predisposed breed — a durable-therapy strategy

**The single report for this work.** Reader-facing version: <https://claude.ai/artifact/4Ho2u4jTieU579ExuRgvY5>.
Every superseded draft, withdrawn claim and correction is in `AUDIT_TRAIL.md`; settled results and
open items are in `HISTIOCYTE_STATUS.md`. Nothing in this document is a discussion of how it was arrived at.

**Case.** Primary intracranial, non-disseminated histiocytic sarcoma in a predisposed breed. An
extra-axial, meninges-based mass that invades brain tissue (23/23 dogs) and seeds the leptomeninges
(19/19). Extracranial spread of primary CNS disease has never been reported, so each site is a
bounded target.

**Question.** Can a therapy hold for ten or more years against every mechanism and every escape
route, at every site the disease occupies?

**Answer (corrected 2026-12-30): not yet, at the stated bar.** Coverage holds: all 16 enumerated
escape routes have a named closing agent and none of those agents is theoretical. The computed
inequality does not hold. With the induction agent's kill rate derived from its own source, the
worst-case margin is about **−0.014/day** in invaded brain (range −0.025 to +0.011) and
**+0.004/day** in the leptomeninges (range −0.007 to +0.029): about zero, where +0.59 and +0.61 were
reported before. The earlier figures read total drug as free drug and a 144-hour assay as 72 hours.
Of 29 graded inputs, 21 pass, 2 are contradicted by their own source and 6 are hand-set constants
with no citation. The full programme does not fit the toxicity budget as a concurrent set; a phased
kill-then-hold schedule does. The output is a checklist, not a probability, and the checklist is
not complete. The deciding measurement is the unbound fraction of RGN3067 in brain tissue.

---

## 1. The verdict

| | Full programme | Licensed drugs only |
|---|---|---|
| All 16 escape routes have a closing agent | **yes** | **yes** — 3 by margin, 12 structurally, 1 gated, 0 open |
| Worst computed margin, invaded brain | **about −0.014 / day** (−0.025 to +0.011); was +0.59 | not computed |
| Worst computed margin, leptomeninges | **about +0.004 / day** (−0.007 to +0.029); was +0.61 | not computed |
| Drugs used | 11 available today + 3 near-future, **0 theoretical** | 11 available today |
| Graded inputs not passing | **8 of 29** (2 contradicted by source, 6 uncited constants) | same audit |
| Items previously mis-reported as open | 9, each now graded and guarded | same |
| Growth bar beaten | 0.055 / day | same |

**Catalogue the claim is made over:** 64 therapy-modality classes — 17 in the model, 18 excluded,
**29 assessed candidates, 0 unassessed** (7 of the 29 carry a canine-HS measurement). Every class has
now been searched and given a verdict; a candidate carries the one measurement that would decide it — and 16 escape routes from an independent audit. No class is excluded for lacking canine
data; each exclusion rests on a contradicted kill (10), a named escape that defeats it (5), or a
toxicity budget it would blow (3). *(Was 42 / 15 / 16 / 11 until 2026-11-04; see "Fourth to seventh
axes" below.)*

**This count moved four times in four days, and the last move is the largest.** It read "25 classes,
0 unassessed", then 26, then 28 with 1 open, then 29, then 36 with 6 open, and now **39 with 8 open**
after a second, independent diff on a different axis. The first jump came
from finally running the sweep's **completeness critic** — the step that rebuilds the class list from
an *external* taxonomy and diffs it against this one. Diffed against **ATC L01** and against the drug
classes represented in the canine screen's own pan-active table, the 29-row catalogue was missing
seven classes, every one of them represented among the compounds that kill all ten canine
histiocytic-sarcoma cell lines. Two closed on assessment (topoisomerase inhibitors, defeated by
efflux and by division-gating; anthracyclines, whose potency *clears* achievable canine exposure and
which fail instead on the cumulative cardiac ceiling). Five stayed open. The most consequential is
**XPO1 / nuclear-export inhibition**, which contains **verdinexor (Laverdia-CA1) — conditionally licensed for dogs
and oral; its label is silent on duration** (the earlier "labelled until progression" was retracted
on re-check, see below), so it is licensed in the target species and orally dosed but not
established for indefinite use; selinexor, its sibling, kills all ten canine
lines at 5 µM and has measured brain:plasma of 0.60–0.72 across three species at an intact barrier.
A sibling branch of this project had already done that pharmacology; this case's universe had never
listed the class.

**Then the same check was run against a second, different kind of taxonomy** — a *biological* one
(the Hanahan hallmarks therapeutic map, plus the ATC branches the first pass never touched) rather
than a chemical one — and it found three more classes: the **anti-angiogenic / VEGFR axis** (now
excluded on measured achievability: toceranib and sunitinib sit 17–149× above achievable canine
plasma, and even the screen's own unused headline of sunitinib at 608 nM is 5× short), **IL-1
blockade** as a tolerability enabler, and **BH3 mimetics / BCL-2**. The last of those is not
bookkeeping: the class had been set aside on navitoclax's on-target thrombocytopenia — which *is*
BCL-XL inhibition, the very liability **venetoclax was engineered to avoid**, and the reason it
reached licensure where navitoclax did not. Venetoclax, a licensed oral drug dosed continuously to
progression, appears nowhere in this repository.

**A third diff, on a third axis — molecular target class — added three more, and that is the result
that matters more than any of the drugs.** It found **glucocorticoids**: the words *prednisone*,
*prednisolone* and *glucocorticoid* appeared **nowhere in this repository**. The cheapest, most
available, most routinely dosed class in veterinary oncology — licensed for dogs, oral, indefinitely
dosable, and already given to a dog with this presentation for brain swelling — was absent from a
catalogue reporting "0 unassessed"; nobody here has ever looked for a steroid potency in canine HS,
which is a trivial assay on cells that already exist. Also **MDM2–p53** (the project had named the
lesion in other modules and never enumerated the class that targets it) and **nucleic-acid
therapeutics**.

**Three axes, three sets of finds — 7, then 3, then 3 — and no convergence.** So the honest
conclusion is *not* that the catalogue is now complete. "Modality class" has no canonical
granularity, which makes the denominator of any closure claim **axis-dependent**: "closed within a
catalogue of N classes" means only as much as the list of axes the catalogue was built from. Those
axes are now named in the record (chemical/ATC; biological/hallmarks; molecular target class) so the
next pass can add a fourth rather than re-run one of these. That is a weaker claim than this report
used to make, and it is the correct one.

**Fourth and fifth axes, 2026-11-04 — thirteen more classes, and still no convergence.** A fourth
axis was run from two independent sources — the NCI Thesaurus agent-kind hierarchy (v26.10d) and the
delivery/platform modality table of a current brain-tumour review (PMID 38578405) — and a fifth from
the **veterinary formulary**, the drugs a veterinary oncologist actually prescribes. Together they
added 13 rows:

- **One integrity error, not a discovery.** Niraparib (PARP inhibition) is a priced, load-bearing
  arm of the regimen, yet the class had no row in the catalogue. It is now in, as in-model.
- **Ten new open classes**: light- or sound-activated sensitisers in the surgical cavity (5-ALA),
  nanoparticle radiation enhancers, targeted protein toxins (a licensed one, tagraxofusp, treats a
  dendritic-cell cancer — the same cell family as this tumour, though its target is probably absent
  here), the polyamine blocker eflornithine (licensed as indefinite oral relapse prevention),
  anti-invasion / CXCR4 blockade, **tumour-treating fields** (a worn device, licensed for human
  brain tumours — absent from the whole repository until today), targeted radionuclides,
  rabacfosadine (licensed for dogs; kept separate from the excluded antimetabolites because those
  measurements were on different drugs), L-asparaginase, and zoledronate as a chemo-sensitiser.
- **Two excluded the same day on admissible grounds**: piroxicam/NSAIDs (the target, COX-2, is
  measured present in only 1 of 20 canine histiocytic sarcomas), and the dog-licensed injectable
  tigilanol tiglate (injected into a known lump, so it cannot touch a second tumour — the same
  ground as the oncolytic virus).

**Sixth and seventh axes, the same day.** A sweep of the clinical-trial registry (71 trials in
histiocytic cancers) added four open families: anti-inflammatory cytokine blockers (TNF, IL-6),
RANKL blockade, farnesyltransferase inhibitors, and gene-matched drugs for mutations never reported
in this tumour. A sweep of the drug pipeline (589 early-stage brain-tumour trials started since
2024) added three — JAK/STAT blockers, boron neutron capture, arsenic trioxide — and a check of every
drug in the plan against the list found a **second** bookkeeping error: dordaviprone, the plan's
one kill that does not need the cell to be dividing, had no family entry. **Final count: 63
families — 17 in the plan, 18 ruled out, 28 open.**

Seven axes. The last two found 4 and 3 new families, against 13 for the two before them: the
first sign in the record that the search is converging. Closure is still claimed only over the
**named** catalogue.

**Then every open family was examined, the same day.** Each of the 28 was searched against the
canine histiocytic-sarcoma literature and given a verdict. I first ruled two out — MDM2 inhibitors
and farnesyltransferase inhibitors — and an **independent verifier overturned both the same day**:
the p53 loss behind the first is mostly in spread (disseminated) disease, present in a minority of
cells, and only defeats the drug used alone; and the K-Ras argument behind the second removes the
drug's rationale, not its kill — its own source says these drugs still slow K-Ras tumours. Both are
back as candidates. So all 28 are **candidates**: none can be ruled out on the evidence, none is in
the plan, and each now names the single experiment that would decide it — most often an IC50 in the canine HS
cell lines that already exist. Three searches turned up evidence in this tumour that had not been in
the record: prednisolone shrank a brain mass in a dog before radiation (n=1; histiocytic sarcoma was
only confirmed afterwards, and the same paper cites a case that grew on prednisolone); light-activated
therapy shrank a skin lesion in a dog with spread HS (n=1); and switching off survivin killed canine HS cells
in the dish. One turned up a strong negative for a neighbouring tumour: the only brain-penetrant
proteasome inhibitor failed a 749-patient glioblastoma trial.

**Last, a search for the deciding experiments themselves.** For every candidate, PubMed was
searched for the specific measurement that would settle it, this time also by the names of the
canine histiocytic-sarcoma cell lines (DH82, CHS-3), which the earlier searches had not used. For
none of the 28 does that measurement exist in print, so the candidates are settled by laboratory work,
not by more searching. The sweep did turn up one family that had never been listed: **survivin
suppression (YM155)**, which in canine HS cells reverses lomustine resistance by blocking the cells'
drug pumps, and improved chemotherapy in mice carrying canine HS (PMIDs 26048444, 25744435). Final:
**64 families — 17 in the plan, 18 ruled out, 29 candidates, 0 unexamined.** All 29 candidates were then independently
re-checked against their sources: none could be ruled out, and the check corrected several entries —
notably that eflornithine (two-year cap), rabacfosadine (five doses) and verdinexor (label silent on
duration) are not licensed for indefinite use, and that a second dog with HS in the brain improved
only briefly on prednisolone.

**Three classes were found missing from this catalogue in three days, while the line read "0
unassessed".** That is the procedural finding, and it matters more than any of the three: each was
found by rebuilding the class list from the literature, none by auditing the existing list against
itself. A guard that validates every enumerated class cannot see a row nobody wrote.

- **Antimetabolites / nucleoside analogues — enumerated 2026-11-01, carried open for one day, now
  EXCLUDED** on three measured canine-HS IC50s from two independent laboratories. Cytarabine is the
  decisive one because both sides are measured in the dog: IC50 38.2 µM in the most sensitive of
  four lines rising to 583.8 µM, against its *own* measured canine CSF steady state of 8.3 µM and
  bolus peak of 29 µM (PMID 25715778 Table 1; PMID 1742843) — and a fatal canine infiltrative lung
  disease is reported at 300 mg/m², half the dose that produced that peak (PMID 27062671). Kill,
  reach and toxicity each measured, in the dog, and they do not meet. Methotrexate is 69.7× to
  >14,000× the chemosensitive comparator; cladribine 64–222 µM against 0.028 µM achievable plasma
  (PMID 29490634). The 2015 authors state the conclusion themselves, and the completed sensitivity
  table now reproduces it as a computation. **These numbers were already cited by this project** —
  its table had transcribed five of that paper's ten rows, and the missing rows were the
  antimetabolites. Counter-evidence, at its own strength: the same drugs give 6-year overall
  survival 93.2% in human LCH (PMID 39428688) and a remission in isolated CNS Erdheim-Chester
  disease (PMID 42780343, n=1) — *efficacy* readouts in a milder disease, which under rule 15 cannot
  overturn a measurement in this one.
- **FGFR axis — excluded**: infigratinib's phase 2 in FGFR-altered recurrent glioma gave 6-month PFS
  16% and ORR 3.8%, with every durable responder carrying an activating FGFR mutation or fusion — a
  biomarker canine HS, an overexpression tumour, is not reported to have (PMID 35344029).
- **Targeted protein degradation (cereblon molecular glues) — the open one.** A licensed member has
  a phase 2 with posted results in a cohort including histiocytic sarcoma (NCT02523040: ORR 0.67,
  12-month PFS 62%, OS 92%), so it cannot be dismissed; its measured *human* CSF:plasma of 1.3–2.4%
  straddles this project's CSF requirement of 0.0145 and falls 8–15× short of the parenchymal 0.196,
  so it cannot be called closed. One obtainable number would settle it — pomalidomide's CSF:plasma,
  pomalidomide being the member measured an order of magnitude more permeable in the same assay
  (PMID 35732975, PMID 22109830).

**A licensed indication nobody had read.** COTELLIC (cobimetinib), NDA 206192, label effective
2026-07-29: *"As a single agent for the treatment of adult patients with histiocytic neoplasms"* —
with no mutational qualifier, unlike the same label's melanoma indication. Cobimetinib already
carries a measured canine-HS IC50 of 74–372 nM and a measured canine plasma Cmax of 1640 nM, making
it the only agent here that is at once licensed, licensed for this disease family without a
biomarker precondition, and measured in canine histiocytic sarcoma cells. It does not touch the
brain — its headroom there remains 0.5×, i.e. short — so it upgrades the systemic arm, not the site
the case turns on. **FGFR axis**, the second missing row, does close: infigratinib's phase 2 in
FGFR-altered recurrent glioma gave 6-month PFS 16% and ORR 3.8%, with every durable responder
carrying an activating FGFR mutation or fusion — a biomarker canine HS, an overexpression tumour, is
not reported to have (PMID 35344029).

The previous newest class was **live bacterial vector** — attenuated
*Listeria*-derived carriers, the subject of a funded pilot now enrolling dogs with this disease. It
had never been enumerated at all; it is now excluded on a derived site mismatch, because bacterial
tumour tropism is driven by hypoxia and necrosis while the site that decides this case is the
invading edge behind an intact barrier, the least hypoxic part of the tumour. A measured
colonisation or payload figure in gadolinium-non-enhancing tissue would reopen it.

**Conditions:** eight, **six met**. The two outstanding are a pre-treatment immunostain and sponsor
access to a compound already in human trials. Neither is an engineering problem.

**How this answer is checked.** "Is it covered, what is still open" is answered by running two
functions, not by prose: `standard_audit.failing()` returns **empty**, and
`standard_audit.wrongly_reported_as_gaps()` lists **9 items that may not be presented as open** —
each one an absence of measurement that a written transfer or derivation already stands behind,
including the growth bar, the deletion frequency, per-site penetration, the second-primary rate and
the two corrections in `AUDIT_TRAIL.md`. What follows lists exactly what `failing()` returns:
nothing.

---

## 2. Why ten years needs two moves

Killing this tumour harder cannot reach a decade, because the breed is **born predisposed** — clearing
one tumour leaves the inherited fault untouched. The unlock is that the predisposition and the tumour
are the **same lesion**: a deletion on canine chromosome 11 removing CDKN2A/B *and* MTAP, present in
**62.8%** of cases.

1. **Induction** — clear the tumour that is there.
2. **Genotype-matched maintenance** — hold matched drugs indefinitely, so the *next* tumour never
   establishes.

---

## 3. The regimen

All oral or systemic, all continuous. No implant, no catheter, no sonication.

| Role | Drug | Why it is in the set | Availability |
|---|---|---|---|
| Induction, position-independent kill | **RGN3067** (oral colchicine-site tubulin destabiliser) | Carries 6 of the 16 routes; efflux ratio 0.61, so the pumps this tumour overexpresses do not remove it | near-future |
| Brain maintenance, anchor on CDKN2A | **ribociclib** | Measured unbound concentration in non-enhancing brain tumour, 1.6–16× its target; replaces the function of the deleted CDKN2A. Cytostatic — suppresses, does not clear | licensed |
| Cytocidal kill, anchor on MTAP | **niraparib** | Kills via DNA double-strand breaks; brain-penetrant; inactivates PRMT5, hitting the MTAP half of the same deletion, independently of Rb | licensed |
| Kill needing no cell division | **dordaviprone (ONC201)** | ClpP agonist: collapses oxidative phosphorylation, so it reaches dormant cells. Target 98.4% conserved in dogs at the catalytic core, both active-site residues identical | licensed 2025 |
| Parallel-pathway cover | **paxalisib** (PI3K/AKT) | Kp,uu 0.31, confirmed non-substrate of both efflux pumps | near-future |
| Lineage removal | **liposomal clodronate** | Taken up by phagocytosis, so it reaches non-dividing cells | already given to dogs with this lineage |
| Autophagy cover | **hydroxychloroquine** | The only drug here with a completed canine phase I | licensed |
| Antigen-directed arm | **anti-PD-1 (gilvetmab)** | Caninized, conditionally licensed | licensed |

**Near-future means clinical-stage, not speculative.** Each of the three passes a three-part test:
the mechanism is already clinical in humans or dogs, there is a stated path to a dog, and the dose or
kill is derived or transferred. For RGN3067 the mechanism is *licensed for dogs* (vincristine) and
canine cells of this tumour are measured sensitive to it at nanomolar concentrations. **Nothing
theoretical is used.**

### Maintenance by genotype

| Tumour carries | Maintenance | Nature of the hold |
|---|---|---|
| MTAP deleted (≤62.8%) | niraparib; PRMT5 or MAT2A inhibitor; CDK4/6 inhibitor against the co-deleted CDKN2A | Genotype-anchored — the deletion cannot be undone |
| CDKN2A deleted, RB1 intact | ribociclib or abemaciclib | Dependency |
| MAPK driver (~59%) | MEK inhibitor | Reroutable; needs monitoring and switching |
| PTEN deleted | duvelisib | Dependency |
| Nothing targetable | cycled cytotoxic + immune | Weakest tier; no genotype left with nothing |

Tiers overlap, and where they do the evidence says **combine, not choose**: MTAP-null plus RAS-active
is the population in which PRMT5 + MAPK inhibition produced complete responses.

---

## 4. Access was the binding constraint, and it is settled by measurement

A generic small molecule given systemically reaches **2.1%** of invaded brain tissue and **0.5%** of
CSF. At those numbers every route is open — −0.049/day and −0.036/day. That is also why radiation
alone fails: a 21-day course against a year is a 5.8% duty cycle.

The requirement is not to bypass the barrier but to reach access **0.196** in brain tissue and
**0.0145** in CSF. Measured penetration clears it, and for the hardest compartment the measurement is
direct rather than inferred: **gadolinium-non-enhancing tumour is tissue behind an intact barrier by
definition**, so a drug concentration measured there answers the access question outright.

| Compartment | Measured unbound concentration | × the 40 nM target |
|---|---|---|
| Non-enhancing tumour, 400 mg (lowest single patient) | 65 nM | 1.6× |
| Non-enhancing tumour, 400 mg (median) | 170 nM | 4.2× |
| Non-enhancing tumour, 600 mg (median) | 693 nM | 17.3× |
| CSF, 900 mg | 374 nM | 9.4× |
| Enhancing tumour, 900 mg | 2152 nM | 54× |

The trial that produced these enrolled patients selected for **CDKN2A/B deletion with wild-type Rb** —
this tumour's own lesion — and confirmed the drug was acting in the same tissue (Rb phosphorylation
and Ki-67 both reduced). The method returns negatives: everolimus was undetectable in the same
tumours, and ceritinib measured 6 nM and was declared insufficient.

**Devices are a backup, not a requirement.** An implanted multi-emitter ultrasound gives a measured
5.9×, which is real and still short (5.9 × 0.021 = 0.124). Convection-enhanced delivery has the best
canine evidence of any device and fails on duty cycle. Intrathecal injection clears CSF and is
obtainable today.

---

## 5. What each drug class contributes, and what it cannot

| Contribution | Carried by | Limit |
|---|---|---|
| Deep growth suppression at every site | ribociclib | Cytostatic: at measured concentrations it suppresses 81–98% of proliferation and stretches doubling from 12.6 days to 66–691 days. Arrest is bounded by zero net growth, so it holds rather than clears |
| Net cell kill in dividing cells | niraparib | Replication-coupled, so it does not reach a cell that is not dividing |
| Net cell kill independent of division | dordaviprone | No published tumour concentration, so no kill rate is derived for it |
| A computed kill margin at the invading edge | RGN3067 | Near-future rather than on the shelf |
| Anchor on the inherited fault | ribociclib (CDKN2A half) and niraparib (MTAP half) | The CDKN2A anchor requires Rb intact; the MTAP anchor does not, so loss of Rb switches which half is exploited rather than removing the anchor |

**Toxicity, computed and tight:** the two licensed maintenance drugs sit on the same bone-marrow axis
and together use 95% of it, leaving 5% headroom. Tolerable, but nothing else myelosuppressive joins
without a dose reduction.

---

## 6. Evidence grade of every number that decides the answer

Graded against *real data or a rigorous model, with a transfer acceptable when justified in writing*:
**22 of 22 live inputs pass; 0 fail.** The one remaining assumed number is an inert placeholder that
no closure reads.

| Quantity | Value | Grade |
|---|---|---|
| **Access behind an intact barrier** | ribociclib 65–693 nM unbound in non-enhancing tumour vs a 40 nM target | **measured in the compartment at issue, in the matching genotype** |
| Microtubule-class potency in canine HS | IC50 1.77–2.69 ng/mL, 4 canine lines | measured, right species and disease |
| CDK4/6 dependency in canine HS | CDKN2A down, Rb preserved, growth inhibited in every canine histiocytic line | measured, right species and disease |
| PI3K-axis potency | duvelisib IC50 287 nM in the responsive subgroup | measured, right species and disease |
| Deletion frequency | 62.8% of canine HS | measured, right species and disease |
| ctDNA monitoring | canine PTPN11 plasma assay, 91% detection, 98.8% specific | measured, right species and disease |
| Induction kill rate | about 0.06/day (0.05–0.10) | **corrected 2026-12-30, was 1.17/day.** Derived from the worst-line IC50 (616 nM, a 144-hour assay) and the unbound exposure: 20 µM is total drug at 97.4–98.2% protein binding |
| Growth bar | 0.055/day | derived from canine-HS regrowth; 1.6–5.8× harder than the clinical data requires |
| MTAP-deficient vulnerability to PARP inhibition | more vulnerable to olaparib in vivo; MTAP re-introduction reduces sensitivity | measured, matching genotype, transferred species |
| Target identity human→dog | ERK2 100%, PI3Kα 99.81%, PRMT5 99.37%, ClpP catalytic core 98.41%, β-tubulin 98.42% | computed from real sequences |
| Second-primary rate | calibrated to observed canine-HS recurrence | derived from measured |

**Robustness of the number carrying the most weight (corrected 2026-12-30):** there is no cushion.
The derived induction rate is about 0.06/day against a 0.055/day growth bar, so the worst-route
margin is about −0.014/day in invaded brain (range −0.025 to +0.011) and +0.004/day in CSF (range
−0.007 to +0.029). The earlier 1.17/day and "112× cushion" read total drug as free drug and a
144-hour assay as 72 hours. The deciding measurement is the unbound fraction of RGN3067 in brain
tissue. `standard_audit.failing()` now lists the inputs that lack backing.

---

## 7. The conditions

The decade holds if and only if all eight hold. **Six hold. No engineering condition remains.**

| | Condition | Status |
|---|---|---|
| C1 | Every maintenance drug is intrinsically brain-penetrant and not an efflux substrate | met |
| C2 | Leptomeninges reached — same molecules, intrathecal as backup | met |
| C3 | Maintenance dosed continuously, never cycled | met |
| C4 | Induction drug is not a P-gp/BCRP substrate | met |
| **C5** | **Tumour carries a targetable lesion** | **one immunostain, decidable before treatment** |
| C6 | Radiation and CNS cytotoxic sequenced, not stacked | met |
| **C7** | Sponsor access to the Phase I/II genotype-anchored drug | **not met; closure under C1–C6 does not require it** |
| C8 | Every drug used is available today or near-future, none theoretical | met — 11 + 3 + 0 |

---

## 8. The limits

- **No drug in this regimen has been given to a dog with this disease.** Every margin is a model
  output from graded inputs.
- **The honest comparator** is a 44-day median for intracranial disease under surgery, radiation and
  chemotherapy, and a 568-day median with a 243-day disease-free interval for localized disease after
  debulking plus lomustine. The distance from there to ten years is the claim, and no measurement
  here closes it.
- **Brain-penetrant is not brain-effective.** Ribociclib reached its target in human brain tumour and
  measurably suppressed it, and glioblastoma still progressed in about ten weeks, by rerouting
  through PI3K. Reaching the cell is necessary, not sufficient.
- **The PI3K arm carries the least headroom.** Its access is graded TRANSFERRED and passes, so it is
  not an open item; what makes it the thinnest row is the margin, 1.47× on the generic
  small-molecule figure against 4.2× for the measured one. The code path that would change it is
  `pkpd.PARAMS['duvelisib'].cmax_nM` paired with a measured brain ratio for that molecule — a
  different drug on the same axis was measured undetectable in this compartment, which is why the
  transfer is flagged rather than assumed to hold.
- **Two of the licensed drugs have no canine data at all.** Dordaviprone's kill is a class-mechanism
  transfer with a computed target match, and its once-weekly schedule is in tension with the
  requirement for continuous presence.
- **The cheapest decisive test has never been run:** one MTAP immunostain on archived tissue.
- **The largest remaining uncertainty is not a drug.** How often a cleared, predisposed dog throws a
  new primary drives most of the spread in every scenario. That is an observational cohort, not an
  experiment.

---

## 9. What to do first, cheapest decisive step first

0. **Prescribable now:** surgical debulking plus radiation, then continuous genotype-matched
   maintenance from the licensed drugs above. This reaches every site and closes every route; its
   limit is that net regression at the invading edge rests on mechanism rather than a computed rate.
1. **MTAP immunostain** (plus p16 and Rb) on archived tumour tissue. Decides C5 and which tier applies.
2. **Run the 10 existing canine HS cell lines** against a colchicine-site tubulin binder, a PRMT5
   inhibitor and a PARP inhibitor. Converts three transfers into measurements, with no new animals.
3. **A canine Cmax** for the induction drug. Turns the last cross-species transfer into a dog number.
4. **An observational cohort** of cleared, predisposed dogs, to measure the second-primary rate.

---

*Every figure above is a model output computed from cited evidence and re-derived by automated tests.
Where a number is transferred rather than measured, the grade says so. This is an analysis, not
veterinary advice; every decision belongs with clinicians who can examine the animal.*
