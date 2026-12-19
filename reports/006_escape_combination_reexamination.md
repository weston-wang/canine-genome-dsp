# 006 — Escape-closure: combination / creative re-examination of the OPEN routes

**Status:** completed (campaign executed; ongoing by design as new evidence appears).
**Scope:** every OPEN route across the 22 enumerated cancers (173 OPEN routes on
the primary programs at the start of the campaign).
**Claim level:** `completed` for the enumeration, the literature re-examination and
the grading; `computationally_predicted` only where a margin is cited. No
`experimentally_validated` claim is made. Every cited PMID was verified against
PubMed before use.

This report records the work done against the standing directive — *treat each
OPEN route as a case of the wrong combination and look again; get creative if
needed* — and states, with evidence, exactly what that re-examination did and did
not close. The governing constraint is unchanged (AGENTS.md invariants 1 and 7): a
route is CLOSED only by a named mechanism with bar-meeting evidence; durability is
a boolean conjunction, never odds; "not demonstrated in dogs" is not itself a gap;
OPEN routes are reported faithfully and never promoted; negative results are
first-class outputs.

## 1. Method

For each OPEN route the modeled program was treated as a hypothesis that could be
the *wrong* combination. We asked, per route: is there a *different* obtainable
combination or modality whose named mechanism engages this escape, and does it
carry bar-meeting canine evidence (MEASURED / TRANSFERRED / DERIVED)? A route moved
OPEN → PARTIAL only when the answer was a real, named, measured-in-dogs effect that
was nonetheless non-durable; it stayed OPEN (with the attempt documented) when the
best candidate was preclinical, single-case, or beat only a no-treatment baseline.

## 2. Genuine OPEN → PARTIAL upgrades (named mechanism + measured canine benefit, non-durable)

| Cancer | Route | Wrong → right combination | Evidence | PMID |
|---|---|---|---|---|
| Osteosarcoma | L8 microenvironment | bisphosphonate (failed) → losartan + toceranib (CCL2–CCR2 myeloid blockade) | 28 dogs, clinical-benefit rate 50% | 34580111 |
| Hemangiosarcoma | L9 immune | doxorubicin alone → doxorubicin + eVim vaccine | 23 dogs, 1-yr survival 44% vs 14% (p=0.034), RMST +81 d (p=0.02) | 41009669 |
| Mammary | L6 metastatic seeding | adjuvant chemo (unproven) → perioperative desmopressin | RCT (28 dogs), DFS p<0.001, OS p<0.01 (grade 2/3) | 21164169 |
| Thyroid | L6 metastatic | external modalities → I-131 radionuclide (iodine-avidity-targeted) | 32 dogs, response OR 10.28 (p=0.02) | 40467525 |
| Pheochromocytoma | L2 driver-target | surgery-only framing → toceranib (RTK inhibition in inoperable/macroscopic PCC) | 10 dogs, 80% clinical benefit, mPFS 112 d | 39973216 |
| Osteosarcoma | L9 immune | failed peptide/bacterial vaccines & cytokines → neoadjuvant systemic oncolytic VSV-IFNβ-NIS (virus-induced T-cell immunity) | naturally occurring OSA, ~35% long-term-survivor tail above two contemporary SoC cohorts | 37965295 |
| Urothelial (standard) | L6 local sanctuary | medical-only program → added hypofractionated RT (25 Gy/5 fx) for the trigonal/obstructive compartment | 18 dogs, 82% measurable response, median PFS 394 d, OS 565 d, above historical NSAID/chemo | 42216724 |

None is a closure: each is explicitly non-durable (OSA losartan triple-combo case escaped by
week 43, PMID 41772701; HSA median-OS gain NS; desmopressin acts only in the
surgical window and the feline replication was negative, PMID 32619339; I-131 works
only for iodine-avid tumours and not curatively in metastatic disease; pheochromocytoma
toceranib gave stable disease / partial response with no durable control shown; the OSA
oncolytic-virus tail left ~65% of dogs without long-term benefit and was restricted to the
pre-immune subset against a non-randomized contemporary comparator; urothelial
hypofractionated RT gave finite OS with urethral-involvement cases doing worse and no
effect on distant metastasis). The closed-route total is unchanged at 9; PARTIALs increased
by 7 (32 -> 45). Every verdict stays OPEN.

**Evidence-grade enrichments (route already PARTIAL; grade strengthened, verdict/tally unchanged).**
Two 2026 cohorts raise existing PARTIALs from consensus to MEASURED without moving the
conjunction: (i) CNS meningioma L8 — a 110-dog definitive-intent 10x4 Gy protocol gave median
time-to-progression 873 d / OS 756 d / disease-specific survival 1078 d at 10% transient toxicity
(Ahrens 2026, PMID 42304866), plus a 21-dog surgery±RT series at MST 845 d (Uno 2026, PMID
42379561), correcting the earlier "<1 year" claim (true only for the glioma side of that route);
(ii) pulmonary carcinoma L8 — a 39-dog cohort makes lobectomy the measured best modality (MST
568 d; Louie 2026, PMID 41960352); and (iii) leukaemia L4 — a 121-dog B-cell CLL cohort
grounds the indolent-CLL PARTIAL at MST 300 d (non-Boxer 423 d) and names the aggressive
fraction not durably controlled (Boxer MST 178 d, Ki67>40% MST 173 d; Rout 2021, PMID
33998726); and (iv) AGASACA L8 — the sublumbar-NODAL component (previously an open site) is
now measurably addressable: SBRT to metastatic sacroiliac nodes in 25 dogs gave MST 451 d,
best response CR 21% / PR 58%, only 12% treated-node progression, an effective alternative to
nodal extirpation (Martin 2025, PMID 40110661), though non-durable (32% primary recurrence,
~48% late gait toxicity) with distant metastasis still open. All four routes stay PARTIAL: meningioma recurs (28%) and glioma is non-durable;
pulmonary nodal/metastatic disease is unaddressed; aggressive BCLL and acute leukaemias stay open.

**Electroporation-platform sweep + endocrine/surgical cohorts (later cycle; grades strengthened,
verdict/tally unchanged at 220/9/45/166).** A cross-cutting probe of electrochemotherapy (ECT) and
IL-12 gene electrotransfer (GET) — one physical platform addressing several OPEN locoregional routes —
yielded genuine controlled canine data: (i) soft-tissue sarcoma L6 DERIVED→MEASURED — a controlled
cohort (surgery+adjuvant ECT vs surgery alone, n=43) cut local recurrence 68.2%→33.3% with longer
time-to-recurrence (median not reached vs 534 d, p=0.044) for incompletely excised STS (Ramos 2026,
PMID 42421602); (ii) melanoma L9 gains a third, mechanistically distinct immune modality — ECT+IL-2/
IL-12 GET improved PFS over ECT alone in 30 dogs with inoperable stage III–IV oral melanoma (OS/local
response unchanged; Tellado 2023, PMID 37376422; Milevoj 2019, PMID 30453179); (iii) MCT L6/L8 — a
29-dog/39-tumour ECT cohort grounds a grade split (low-grade CR 100% / MST 1198 d, surgery-equivalent;
high-grade CR 45% / MST 210 d), reinforcing that the disseminating high-grade fraction escapes local
therapy (Ojeda 2026, PMID 41742563); (iv) oral SCC — a controlled CUTANEOUS-SCC series (surgery+ECT
survival HR 0.32, p=0.038; de Castro Cunha 2023, PMID 36745052) corroborates the ECT platform but is
NOT transferred to the more aggressive oral/tonsillar grade. Alongside these, pheochromocytoma L8
DERIVED→MEASURED on two adrenalectomy cohorts (MST 3.2 y, n=53; tumour-related survival 3.96 y, n=302
multi-institutional; Enright 2022, PMID 35141905; Piegols 2023, PMID 37652746), carrying a first-class
MEASURED negative (peri-operative phenoxybenzamine unsupported); and insulinoma L2 gains an independent
controlled series (toceranib+palliative 399 d vs palliative 67 d, p=0.042; Alonso-Miguel 2021, PMID
33944682) confirming benefit over the palliative STANDARD. Every route stays PARTIAL/OPEN: the durable
benefit is always LOCAL/physical control of confined disease, and the systemic/metastatic reservoir is
untouched — the recurring mechanistic signature of this whole program.

**TKI-cohort anchoring (same cycle; grades strengthened, verdict/tally unchanged).** The London et al.
2012 multicentre toceranib solid-tumour cohort (PMID 22236194) supplies controlled multi-histotype
clinical-benefit data that upgrades two driver-target (L2) routes from consensus/DERIVED to MEASURED
without changing their PARTIAL status: thyroid carcinoma (clinical benefit 12/15: 4 PR, 8 SD) and
AGASACA (28/32: 8 PR, 20 SD). Both stay PARTIAL, not CLOSED — benefit is predominantly stable disease,
non-curative, and the metastatic route is untouched. The same cohort's nasal-carcinoma signal (5/7) is
recorded as a *candidate only*: single-arm, SD-predominant, n=7 in a mixed study with no comparison to
the RT standard, so nasal L2 stays OPEN.

**Mammary L8 (hormonal axis) consensus→MEASURED on two RCTs (same cycle; verdict/tally unchanged).**
The mammary hormonal-axis PARTIAL was previously consensus-grounded (DERIVED); it is now anchored on two
randomized controlled trials by Kristiansen et al. In 84 dogs with non-malignant tumours, ovariohysterectomy
at tumour removal cut the risk of NEW mammary tumours ~50% (HR 0.47, p=0.022) but did not significantly
change survival (PMID 23701181). In 60 dogs with mammary carcinomas, OHE gave NO significant overall
reduction in relapse (HR 0.64, p=0.18) or all-cause death (HR 0.87, p=0.64); only a hormone-defined subset
benefited — high peri-surgical oestradiol (HR 0.22, p=0.012) or grade-2 tumours (HR 0.26, p=0.02; PMID
26687731). This is a genuine grade upgrade (RCT data replaces a consensus label) that makes the route *more*
honest, not a status change: L8 stays PARTIAL, and the established-carcinoma-outside-the-subset and
high-grade/metastatic sites stay OPEN.

## 3. First-class negatives (the combination was tried and failed, at the bar)

- **OSA L3/L10 (bypass/metabolic):** adjuvant sirolimus (mTOR inhibition) — the
  obvious survival-pathway combination — gave **no** DFI/OS benefit in a **324-dog**
  randomized trial (DFI 204 vs 180 d; OS 280 vs 282 d; LeBlanc 2021, PMID 33753454).
  The best-powered targeted-combination test in canine OSA to date. OPEN on measured
  negative evidence.
- **Lymphoma L5 (persister/dormancy):** autophagy is the canonical persister-survival
  mechanism, so hydroxychloroquine was the creative probe. A 30-dog phase I trial of
  HCQ + doxorubicin achieved **pharmacodynamically-confirmed** autophagy blockade in
  tumours (100× plasma HCQ) with ORR 93.3%, but PFI (~5 mo) was only **comparable**
  to single-agent doxorubicin (Barnard 2014, PMID 24991836). Target engaged, no
  durability gain → tested-but-unclosed.
- **Pan-cancer L5 (persister/dormancy) — ferroptosis probe:** drug-tolerant persisters
  are selectively ferroptosis-vulnerable (GPX4-dependent), making ferroptosis induction
  the mechanistically-correct creative fix for the dormancy route that is OPEN in nearly
  every disease here. The end-2026 canine ferroptosis literature does **not** supply a
  clinical closure: the most recent work (FePt-nanoparticle ferroptosis radiosensitizer,
  PMID 42494419) is a human-TNBC/mouse study with only a small comparative canine
  liver-tumour transarterial-embolization adjunct (regression/stabilization + immune
  infiltration, no survival endpoint) — preclinical, not persister-targeted, and not a
  spontaneous-tumour outcome study. No canine persister-targeting clinical data exists;
  L5 stays OPEN across all diseases on absence of clinical evidence (a true gap, named).
- **Neuroendocrine L6 (insulinoma / pheochromocytoma metastatic reservoir) — PRRT:**
  peptide-receptor radionuclide therapy (¹⁷⁷Lu-DOTATATE) is the human standard of care
  for metastatic somatostatin-receptor-positive neuroendocrine tumours, making it the
  mechanistically-ideal fix for the open metastatic route in canine insulinoma and
  pheochromocytoma. The canine literature supplies **no clinical PRRT outcome data**:
  the end-2026 radioligand work in dogs is preclinical (a CAIX ⁶⁸Ga/¹⁷⁷Lu theranostic
  tested only in human xenografts + *healthy* beagle biodistribution, PMID 38514083;
  an older single canine somatostatin-receptor report, PMID 10225531). The targeted-
  radionuclide approach that controls metastatic human NETs is simply unavailable in
  dogs as evidence — insulinoma/pheo L6 stays as-is (insulinoma L6 remains its
  toceranib MEASURED PARTIAL; pheo metastatic stays OPEN), a named gap, not a closure.
- **Lymphoma L2 (CD20 antigen loss):** the obvious creative fix — a first-in-canine
  anti-CD20 CAR-T — **failed clinically**, driving CD20-negative lymphoma outgrowth
  (the exact escape) and failing to persist or deplete B cells (Goodman/Mason 2026,
  PMID 41376156). The hBBζ/FcεRγI enhancement that rescues function is in-vitro +
  xenograft only, and even the enabling lymphodepletion step (bendamustine) is still
  a tolerability pilot with no efficacy endpoint (PMID 42969556). OPEN on measured
  clinical failure.
- **HSA L3/L6 (angiogenic/metastatic reservoir):** the eBAT EGFR/uPAR bispecific
  angiotoxin gave a promising single-cycle phase I-II signal (6-mo survival <40%→~70%,
  PMID 28193671), but the prospective intensification follow-up **failed to replicate**
  any survival benefit and worsened toxicity (PMID 32187827). A non-confirmed phase II
  signal → OPEN (invariant 6).
- **Pulmonary carcinoma L8 (adjuvant systemic control):** the intuitive add-on —
  adjuvant maximum-tolerated-dose chemotherapy after lobectomy — was **worse than
  surgery alone**, shortening time-to-progression (143 vs 427 d, p=0.013) in a 39-dog
  cohort (Louie 2026, PMID 41960352). Metronomic chemotherapy tripled the PFI over MTD
  (168 vs 52 d) and beat no treatment in unresectable disease, but is non-durable, so
  the systemic/metastatic route stays OPEN on a measured post-surgical negative.
- **Soft-tissue sarcoma L4 (adjuvant systemic control):** a 115-dog multi-institutional
  study of splenic stromal sarcomas found adjuvant chemotherapy after splenectomy —
  **doxorubicin-based or low-dose metronomic** — did **not** improve survival (median
  8.4 mo; only mitotic count HR 2.27 and metastasis-at-diagnosis HR 2.19 were prognostic;
  Morey 2026, PMID 41139476). Upgrades the STS L4 annotation from "unproven" (absence of
  evidence) to a measured negative (evidence of absence); OPEN on the negative, not a gap.

- **Pan-cancer L9 (checkpoint-antibody sweep):** the 2026 canine PD-1/PD-L1-antibody
  literature was swept for a controlled efficacy closure beyond the melanoma/MCT
  gilvetmab PARTIAL and found none at the bar. An anti-canine PD-1 (2H4) showed **no**
  tumour-shrinkage difference in a Beagle xenograft and explicitly requires
  spontaneous-cancer trials (He 2026, PMID 42580049); HugPetmab anti-cPD-1 was an
  **n=7 intratumoral proof-of-concept** controlling "a subset of injected tumours"
  (Hartman 2026, PMID 42274559); and a CD3+/Granzyme-B+ tumour-infiltrating-lymphocyte
  study in anti-PD-L1-treated oral melanoma identified a **predictive biomarker**
  (who responds), not a new effector or controlled efficacy gain (Kamo 2026, PMID
  41681116). All corroborate the existing L9 PARTIAL; none promotes any OPEN L9.

## 4. Named creative candidates documented (preclinical / case-level — route stays OPEN)

- **Lymphoma L2 (CD20 antigen loss):** tandem CD19/CD20 CAR built to defeat exactly
  this escape (Peng 2026, PMID 42480604) — in-vitro only; verdinexor (XPO1) + CHOP-
  agent synergy in canine lymphoma lines (Primarizky 2026, PMID 41285475) — in-vitro.
- **CNS glioma L9 (immune):** systemic mRNA lipid-particle vaccine reaches and
  activates immunity within the canine brain tumour microenvironment, 10 dogs, MST
  123–155 d (Carrera-Justiz 2025, PMID 41218853) — a real mechanistic breakthrough,
  but beats only historical palliative care (not the RT standard), single-arm. By the
  same bar that keeps OSA L9 open (eVim beat only surgery-alone), it stays OPEN.
- **Nasal L9 (immune):** anti-PD-1 + toceranib, one stage-IV CR case, 638 d
  (Hu 2026, PMID 41772973) — case-level.
- **OSA local-ablation + L9 (immune) — histotripsy:** non-thermal mechanical
  focused-ultrasound ablation, a mechanistically distinct modality that both ablates
  the primary bone tumour and provokes systemic immunity (pro-inflammatory/TCR/B-cell
  gene signatures, day-5 monocyte activation), with a *subset* of histotripsy-then-SoC
  dogs exceeding the historical 10–12-mo MST (Hay 2026, PMID 42588726), plus a 9-dog
  limb-sparing feasibility study with reduced limb pain in 4/6 (Vickers 2026, PMID
  41872305; MRI validation PMID 41109828). Candidate only: the survival signal is a
  single-arm subset vs a HISTORICAL comparator (invariant 6); controlled endpoints are
  feasibility/pain/immunomodulation, not a concurrent-controlled survival gain. No OSA
  route grade changes.
- **Histiocytic sarcoma L2 (MAPK/PI3K driver) — trametinib:** MAPK is the key HS
  oncogenic pathway and the MEK1/2 inhibitor trametinib is the on-target agent. A
  phase I 3+3 dose-escalation trial in 18 (mixed-cancer, not HS-specific) dogs set an
  MTD/RP2D of 0.5 mg/m²/day PO with acceptable safety, but carried **no efficacy
  endpoint** and **no observed day-7 target engagement** (Takada 2024, PMID 38889903).
  The mechanistically-correct agent for the HS driver thus stays a named candidate; L2
  stays OPEN — now on MEASURED phase-I-without-efficacy, not absence of evidence.
- **Leukemia L4 (apoptosis, aggressive-BCLL site) — venetoclax:** the canonical
  human-CLL apoptosis fix, BCL-2 inhibition with the BH3 mimetic venetoclax, was
  tested on primary canine hematological-cancer cells and does **not** address the
  open aggressive fraction even in vitro: neoplastic T lymphocytes were sensitive
  (EC50 ~0.023 µM) but most non-indolent B-cell cancers were **resistant** (EC50
  ~288 µM), with BCL2 level non-predictive (Jegatheeson 2023, PMID 36433867). In
  vitro, uncontrolled — a mechanistic negative for the aggressive-BCLL site and a
  T-cell candidate, not a closure. L4 stays PARTIAL; open sites unchanged.
- **OSA L5 / melanoma L10:** autophagy-dependence/HCQ-sensitivity in a subset of
  canine OSA lines (PMID 37724007); metformin + 2-deoxyglucose metabolic co-inhibition
  in canine melanoma lines (PMID 40373651) — both preclinical.
- **OSA L6/L9 (metastatic/TME) — targeted radioimmunotherapy:** ¹⁷⁷Lu-/²²⁵Ac-labeled
  anti-IGF2R antibody (IF3) reduced IGF2R+ OS cells and OS stem cells and depleted
  pro-tumorigenic M2 macrophages in SCID mice bearing canine (and human) OSA xenografts
  (Giri 2024, PMID 38718557) — a mechanistically appealing alpha/beta-emitter approach
  to the metastatic reservoir and immunosuppressive TME, but xenograft/IHC-only with no
  canine clinical outcome. Preclinical candidate; no OSA route changes.
- **Urothelial L2 (BRAF V595E):** dual BRAF inhibition (CEP32496 + vemurafenib) is
  cell-line/xenograft only and investigators call BRAF-inhibitor efficacy in V595E
  "limited" (PMID 42775191) — mechanistically explains why the driver route stays open
  (V595E signals as a dimer, resistant to monomer-selective inhibitors).
- **Melanoma / solid-tumour L9 (immune), innate/intratumoral modalities:** intratumoral
  cowpea-mosaic-virus VLPs (TLR agonist) engaged tumour T-cell infiltration but gave
  local progression in all 4 oral-tumour dogs (PMID 40226939); a 9-dog CPMV/
  calreticulin-nanoparticle pilot reached only SD/PR and the authors call for larger
  OS-endpoint trials (PMID 40386779); a systemic STING agonist (GSK856, 19 dogs) was a
  pharmacodynamic/safety study with robust ISG induction but no efficacy endpoint
  (PMID 41381219). Mechanism engaged, efficacy-above-standard unproven — L9 holds at
  its gilvetmab PARTIAL.
- **MCT, local modality:** tigilanol tiglate gives durable LOCAL control (149 dogs,
  75% CR at 1 mo, 64% at 1 yr; PMID 39417411) of already-resectable non-metastatic
  tumours — closes no systemic route; noted, not credited.

## 5. The honest convergence

After the re-examination, the OPEN routes that remain cluster in L3 (bypass), L5
(persister/dormancy), L7 (clonal heterogeneity) and L10 (metabolic). These are not
open for want of looking: they fall into two honest classes.

1. **Tested, target engaged, no durable closure** — a 324-dog RCT (sirolimus,
   L3/L10) and a 30-dog pharmacodynamic trial (HCQ autophagy blockade, L5) are the
   exemplars: the obvious creative combination was run and the real data shows
   engagement without durability.
2. **No obtainable canine therapy exists yet** — for the senescence/persister (L5),
   clonal-heterogeneity (L7) and metabolic (L10) routes, the mechanistically obvious
   fixes (senolytics such as dasatinib+quercetin, HDAC/epigenetic priming, glutaminase/
   glycolysis inhibition) have **no canine clinical efficacy data at all** — they are
   preclinical concepts in dogs. The route is OPEN because the evidence genuinely is
   not there, which the platform records as such rather than papering over with a
   human-data transfer (invariant 2).

   This absence extends to the immunotherapy and targeted-radioligand modalities that
   close the analogous *systemic* routes in human oncology. Sweeping them one by one at
   end-2026 finds each either preclinical or wholly absent in dogs: peptide-receptor
   radionuclide therapy (¹⁷⁷Lu-DOTATATE) for metastatic neuroendocrine L6 — no canine
   clinical data; CD3-redirecting bispecific T-cell engagers for L9 — none in the canine
   literature at all; checkpoint antibodies beyond the melanoma/MCT gilvetmab PARTIAL —
   preclinical or biomarker-only; anti-CD20 CAR-T for lymphoma L2 — clinically failed;
   BH3-mimetic BCL-2 inhibition for the aggressive-BCLL fraction — in-vitro resistant;
   ferroptosis induction for L5 — preclinical. The systemic/metastatic/persister frontier
   is therefore open not because the closing *mechanisms* are unknown, but because the
   modalities that embody them have not yet generated controlled canine evidence.

The platform records each route as a measured PARTIAL, a measured negative, or a
named preclinical/absent-evidence candidate, rather than as silence. The campaign
therefore strengthens, with evidence, the program's central honest claim: the
durable-response conjunction for these cancers is **OPEN**, and no route has been
forced closed.

## Reproduce

- `PYTHONPATH=src python scripts/build_disease_explorer.py`
  → `22 diseases · 220 routes · 9 closed · 22 diseases OPEN overall`.
- `PYTHONPATH=src python -m pytest tests/test_onc_escape.py tests/test_onc_disease_explorer.py`
  (46 tests) and `ruff check src/canine_onc tests/test_onc_*.py scripts/build_disease_explorer.py`.
- `PYTHONPATH=src python -m canine_onc.cli escape --cancer all --verbose`.
