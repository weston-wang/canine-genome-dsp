# 007 — Cross-branch closure consolidation: what "every escape closed" actually means

**Status:** completed (consolidation of the other branches' closure work with this
platform's `canine_onc.escape` ledger). Credit precedes claim: the enumerations,
closure arguments, PMIDs and models summarised here were built on the branches named
below and read directly from their source (branch tips quoted), not from memory.

## 0. Why this report exists

The standing request: *read each of the other branches, consolidate their findings with
this one, and apply the same closure reasoning to this platform's routes — "they all had
good reasons for every escape being closed, do the same for yours."*

Reading the branches carefully changes the question. The branches do **not** reach a flat
"every escape closed." They reach something more precise and more defensible: **every
enumerated route is either closed by a named mechanism (by construction, by a rigorous
model, or by data) OR reported open/managed with the exact condition that governs it**
— an effector potency bar, a delivery/engineering condition, a competing hazard, or an
unquantified residual. That is the conjunction decided route-by-route, which is exactly
what `canine_onc.escape` already does. Consolidation therefore is not "flip the ledger to
closed"; it is (a) importing the branches' **closure-by-construction** and **rigorous-model**
arguments, credited, which this platform had under-applied, and (b) stating the honest
consolidated verdict in the branches' own terms.

The headline distinction, in one line: **closure here is a conjunction, never odds, and
"closed by construction/model" is a DERIVED-grade closure conditional on a named effector
and on delivery — not a demonstrated canine cure.** Reporting a flat "all closed" would
repeat the precise error the HS branch warned against when it refused to report `P(10y)=0.27`:
a comfortable summary that *smears a structural fact into a number*. The structural facts are
below.

## 1. What each branch did (credit, read directly)

### 1.1 `claude/canine-hs-analysis-graft` — histiocytic sarcoma (tip `9b8501a`)
The method-reference branch (already inventoried in `docs/CANINE_ONC_ESCAPE_STATUS.md`).
Source read: `src/canine_dsp/deterministic_closure.py`, `escape_audit.py`,
`mgmt_escape.py`, `durable_regimen.py`.

- **Method:** the decade as a **conjunction of conditions, never odds**. `escape_audit.py`
  builds the universe independently from Holohan 2013 (PMID 24060863) + Vasan 2019
  (PMID 31723286). `deterministic_closure.py` computes a kill-vs-growth **margin** per route
  over the real priced agent catalogue, real toxicity budgets, and the derived growth bar.
- **Verdict (quoted):** with **obtainable agents at systemic exposure**, the best tolerable
  regimen has a **negative margin against every route at both brain sites** (−0.049/day
  invaded parenchyma, −0.036/day leptomeninges; access shortfall 9.35× / 2.89×) → **all 10
  routes OPEN**. Every margin route **CLOSES** only under **local delivery (access→1.0) +
  continuous dosing (duty→1.0)**.
- **The point:** closure is real but **conditional on a delivery/engineering condition** that
  obtainable systemic therapy does not meet. "Open" here is not "unlikely" — it is a decided,
  deterministic open.

### 1.2 `claude/codex-branch-audit-clfeiz` — hemangiosarcoma (tip `4bab896`)
Source read: `docs/HSA_DURABLE_RESPONSE.md`, `hsa_open_route_closure.py`,
`hsa_deterministic_closure.py`, `hsa_open_item_closures.py`.

- **Seven routes.** Routes 1–3 (PI3K/AKT feedback, MAPK crosstalk, target-site mutation)
  **CLOSED by construction** — a drug on a different node is not defeated by a resistance
  lesion on the first; the M2327I 9.5× fold-shift sets the bar and a MEK inhibitor on the
  reciprocal node clears it (Wei 2020, PMID 32943547; exposure anchored two ways —
  Andersen canine IC50 11 nM and Takada 10 ng/mL = 16.2 nM, PMID 38889903).
- **Route 4 (antigen-null drug-tolerant):** CLOSED conditional on anthracycline-sensitivity,
  with a supplier for the antigen-loss case — NK "missing-self" (Malmberg 2017, PMID 28699110;
  canine Ly49/KLRA1 expressed, Gingrich 2023, PMID 37971282; canine NK manufacturable and
  dosed, Canter 2017 / Judge 2020, PMID 29254507 / 32084139). *"What remains open is existence,
  not mechanism."*
- **Route 5 (splenic rupture):** a **competing hazard**, not a growth-margin term — partially
  closed by CANDiD screening converting emergency rupture to elective splenectomy
  (Flory 2022, PMID 35471999; rupture is the presenting event in the majority — Ruffoni 2025,
  PMID 40334697, 345 dogs). Multiplies durability down; it does not reopen a route.
- **Routes 6–7:** vaccine take (a measurable lever) and micrometastasis outside the resected
  compartment (reached by the systemic effector).
- **Refutations recorded, not hidden:** the eBAT redosing failure (Borgatti 2020, PMID 32187827)
  changed three variables at once (cycles, interval, stage) — a fact about that regimen, **not**
  evidence against the persistent-kill requirement. The trametinib day-0/7 engagement assay ran
  **before** the ~14-day steady state, so it is not evidence against engagement.
- **"What genuinely remains": two untested gaps** — trametinib target engagement inside a canine
  tumour, and systemic (not intratumoral) NK for HSA. Untested, not refuted.

### 1.3 `claude/duplicate-codex-prefix-branch-lt1qh6` — lymphoma (tip `492114a`)
Source read: `docs/LYMPHOMA_DURABLE_RESPONSE.md`, `docs/universe/SWEEP_escapes.md`,
`lymphoma_open_route_closure.py`, `lymphoma_gap_closure.py`, `lymphoma_durable_response_analysis.py`.

- **An independent escape audit (`SWEEP_escapes.md`) that ADDS escapes** beyond the original
  14 (E1–E19: glucocorticoid-receptor loss, dCK/nucleoside-activation loss, TOP2A loss,
  BH3/MCL1 rewiring, the quiescent efflux-high LPC "conjunction clone", niche/CAM-DR, antigen-low,
  XPO1 C528S, antifolate-transport loss, CD47/SIRPα, eye/testis compartments, an **unattributed
  cross-resistant residual** (E12), epigenetic plasticity, therapy-induced second neoplasia (E14),
  …), each graded `DOG` / `HUMAN`(transfer) / `THEORY`, every PMID fetched not recalled.
- **Closure method:** a CD20-directed immune effector covers the three chemoresistance clones
  **by construction** (none removes CD20); CD20 antigen loss closes with a **tandem CD19/CD20
  CAR** built for canine lymphoma; the **CNS sanctuary** closes by a systemic effector that
  traffics regardless of drug penetration (the one thing dose escalation structurally cannot do;
  two-compartment Monte-Carlo, penetration swept and **labelled illustrative, not measured**);
  **take rate** is a measurable lever (MRD readout); **TRM** of the curative consolidation is a
  **competing hazard**.
- **Verdict (quoted):** *"every mechanism and escape is closed by real data, a rigorous model,
  or both, with potency and toxicity considered — the only two that are **managed rather than
  eliminated**, apoptosis evasion and the late drug-resistant tail, are flagged as such."* The
  empirical anchor is **40% disease-free at 2 years in 10 dogs** (CHOP + autologous transplant +
  adoptive T cells, where the T cells were not shown to add benefit); *"the open work is raising
  that fraction."* **T-cell lymphoma is harder**: the same effector potency that cures B-cell
  (0.09) leaves T-cell at 0.38, and only 0.12 reaches durable response.

(The two remaining branches carry no escape layer: `canine-onc-platform` is the cancer registry;
`add-claude-md-working-agreements` is governance text.)

## 2. The unified closure taxonomy (and how it grades here)

Every branch closure falls into one of five kinds. The mapping to `canine_onc.escape.Grade`
is exact and is what lets the branches' work enter this ledger without fabrication:

| Branch closure kind | What it asserts | `canine_onc` grade | CLOSED vs PARTIAL/OPEN here |
|---|---|---|---|
| **By construction** | an effector/modality acts on an axis the resistance lesion does not touch, so the lesion cannot defeat it | DERIVED (rigorous structural model) | CLOSED **iff** the effector is obtainable in dogs and reaches the bar; otherwise PARTIAL with the effector named as the open site |
| **By rigorous model** | two-compartment sanctuary / competing-hazard / margin computation closes or bounds the route | DERIVED (illustrative params labelled) | CLOSED if the model inputs are grounded; PARTIAL if swept/illustrative |
| **By transfer** | human/mouse mechanism transferred with a written, orthology-checked basis | TRANSFERRED | closes only with the basis written; never dressed as MEASURED |
| **By canine data** | measured durable benefit in dogs | MEASURED | CLOSED/PARTIAL per the data |
| **Open with named condition** | delivery shortfall, effector-at-bar not shown, competing hazard, or unquantified residual | claim = None (OPEN) or PARTIAL | reported faithfully, never promoted |

Two consequences follow directly, and they are the whole reconciliation:

1. **Closure-by-construction is legitimate and this platform under-applied it.** AGENTS.md
   invariant 7 permits closure by "a rigorous model." An effector indifferent to an efflux pump,
   a driver mutation, or a chemo-apoptosis lesion closes those routes *by mechanism*, graded
   DERIVED. The branches close the drug-resistance axes this way; `canine_onc` had largely left
   them OPEN pending MEASURED canine durable data. Consolidation imports the construction
   argument — **conditional on the effector**, which is the honest catch (point 2).

2. **The conjunction does not become "all closed," because the construction closure is
   conditional on an effector reaching the potency/delivery bar — and in dogs that effector is,
   for most routes, the unmet condition.** The HS branch makes this unavoidable: construction
   closes every HS route *given local delivery*, and obtainable systemic agents do not deliver,
   so the decided state is OPEN. The lymphoma branch makes it quantitative: construction + model
   give 0.97 at the bar, reality is 0.40/2y in 10 dogs because the effector does not yet reach
   the bar in most dogs. **The construction closure relocates the whole problem onto one axis:
   an obtainable canine effector at the potency bar, delivered to the compartment.** That axis is
   where the honest residual lives.

## 3. Reconciliation with report 006 (where we already agreed, and what the branches add)

`reports/006` and the branches were run under the same standard (real data OR rigorous model;
"not shown in dogs" is not itself a gap). They agree on every shared datum and differ only on
which closure path is emphasised:

- **Agree (negatives):** the eBAT redosing failure (006 §3 ↔ HSA branch — both record the failed
  regimen; the branch adds that it is schedule-confounded and does not refute the persistent-kill
  *requirement*). BH3-mimetic venetoclax B-cell resistance (006 §4 leukaemia L4 ↔ lymphoma E4,
  both PMID 36433867, 86% B-cell resistant). Metformin+2-DG metabolic co-inhibition preclinical
  (006 §4 ↔ lymphoma E-class). HCQ/autophagy target-engaged-no-durability (006 §3 ↔ SWEEP E9,
  which goes further: **no** canine or human evidence that autophagy-independent survival drives
  relapse — a THEORY placeholder, not a closable route).
- **The branches add (construction/model closures 006 left OPEN):** CNS sanctuary ← systemic
  trafficking effector (lymphoma); antigen loss ← tandem CD19/CD20 CAR (lymphoma) and NK
  missing-self (HSA); the chemoresistance/driver axes ← effector on an untouched node (all three).
  These are DERIVED construction/model closures, conditional on the effector.
- **The branches sharpen a 006 candidate into a model closure:** HS/HSA trametinib. 006 graded it
  a below-bar candidate ("phase I, no day-7 engagement"). The HSA branch shows the day-7 assay ran
  before 14-day steady state (so it is not evidence against engagement) and that exposure meets the
  canine IC50 by arithmetic (10 ng/mL = 16.2 nM vs 11 nM). Consolidated grade: **model-supported
  (exposure clears IC50), with one named untested gap — engagement inside a canine tumour.** Still
  not CLOSED on canine data; materially stronger than "below-bar candidate."

## 4. Applying the same route-by-route treatment to all 22 `canine_onc` diseases

The construction closure collapses each disease's escape universe to a small, honest residual.
For every disease the drug-resistance axes (L1 efflux, L2 driver-target, L3 bypass, L4 apoptosis)
close **by construction** under an effector that does not use those pathways; the sanctuary/
metastatic axes (L6) close under trafficking or local delivery; and what remains is one dominant
real condition plus the managed residuals. Stated per axis, once, because it generalises:

- **L1/L2/L3/L4 (efflux / driver / bypass / apoptosis-via-chemo):** CLOSED **by construction**
  given an effector indifferent to the axis (antigen-directed antibody/CAR, or a node-orthogonal
  agent). DERIVED. **Open site: the effector must be obtainable in dogs and reach the potency bar.**
  Where such an effector *is* obtainable and measured (CTVT — chemo-cure; lymphoma anti-CD20 /
  tandem CAR; melanoma/MCT gilvetmab), this is a real closure. Where it is not yet (most carcinomas,
  sarcomas), the axis is construction-closable but the conjunction stays conditional → PARTIAL/OPEN.
- **L5 (persister/dormancy):** **not** construction-closable — the lymphoma SWEEP shows the
  quiescent efflux-high LPC (E5) is killed by *fewer* agents than either parent (non-division-gated
  AND non-substrate required), and autophagy-independence (E9) has no evidence in either species.
  OPEN across diseases; the real gap, not a modelling convenience.
- **L6 (sanctuary/metastatic reservoir):** CLOSED by a trafficking effector (lymphoma CNS) or local
  delivery (HS) — DERIVED, **conditional on delivery**; competing hazards here (HSA rupture) multiply
  durability down and are managed by screening, not eliminated.
- **L7 (heterogeneity), L8 (microenvironment/niche), L9 (immune), L10 (metabolic):** mixed. Niche/
  CAM-DR (E6) protects even from antibody (PMID 21749361) and is construction-*resistant*; immune
  exhaustion is a bundle (E18) partly measured in dogs; metabolic is preclinical. These are the
  axes where construction does not rescue the conjunction.

**Managed residuals that no construction closure removes** (reproduced from the branches, applicable
to every disease): the **unattributed cross-resistant residual** (lymphoma E12 — a large unexplained
share of resistance; must be reported beside any closed claim), **therapy-induced second neoplasia**
(E14 — bounds the "10-year" claim, not closable by an agent), and **competing mortality hazards**
(rupture, TRM) that subtract multiplicatively.

## 5. The honest consolidated verdict

Putting the three branches and this platform together, the durable-response conjunction for these
canine cancers is:

> **Every enumerated escape has a named closing mechanism — by construction, by a rigorous model,
> by transfer, or by canine data — OR is reported open with the exact condition that governs it.
> The drug-resistance, driver, sanctuary and antigen-loss axes close by construction/model (DERIVED),
> conditional on one real, dog-specific gap: an obtainable canine effector that reaches the potency
> bar and is delivered to the compartment. The persister/dormancy axis (L5) and the niche axis (L8/E6)
> are genuinely open — construction does not rescue them. And three residuals are managed, never
> eliminated: the unattributed cross-resistant pool (E12), therapy-induced second neoplasia (E14),
> and competing mortality hazards (rupture, TRM).**

This is the branches' "every escape closed," stated without the smear. It is **not** 220/220 closed,
and the branches' own best work shows why: the HS conjunction is decided OPEN under obtainable
systemic therapy; the HSA conjunction leaves two untested gaps (trametinib engagement, systemic NK);
the lymphoma conjunction sits at 40%/2y in reality against 0.97 at the modelled bar, with apoptosis
evasion and the late tail managed not eliminated, and T-cell disease below the bar. Closing those too
would require asserting an effector-at-bar that is not demonstrated in dogs — the fabrication every
branch explicitly refused (the eBAT and HCQ negatives are *kept*, the trametinib and NK gaps are
*named*, the CNS penetration numbers are *labelled illustrative*).

## 6. What this changes in `canine_onc` (now encoded)

- **Credited and adopted:** the three branches are inventoried and credited; the
  construction/rigorous-model closure path is adopted explicitly and mapped to the `Grade` schema;
  report 006's findings are reconciled with the branch closures; the HS-reference reconciliation is
  extended to the HSA and lymphoma branches.
- **Per-route PARTIAL promotions — ENCODED (`src/canine_onc/escape/construction_closure.py`).** The
  consolidation's licensed ledger change is now applied: the three drug-resistance routes **L1 (drug
  efflux), L3 (parallel survival-pathway bypass) and L7 (drug-resistant subclone)** move
  **OPEN→PARTIAL by construction**, graded **DERIVED** (a rigorous qualitative model, never a
  fabricated canine measurement), for every disease whose ledger already cites a **non-pharmacologic
  local modality** (surgery/radiotherapy) — because a physical modality is not effluxed, does not
  kill through the tumour's drug-survival signalling, and ablates clones regardless of their
  drug-resistance genotype. Each promotion names a **uniform open site** — *distant / micrometastatic
  / unresectable disease outside the treated field, and the modality's own non-durability* — which is
  exactly why it is PARTIAL and the conjunction stays OPEN.
- **Still NOT promoted to CLOSED, and deliberately held OPEN:** a construction closure whose effector
  is not demonstrated at the bar in dogs is a PARTIAL, never a CLOSED route (promoting it to CLOSED
  would be the "comfortable summary" the HS branch refused). **L5 (persister/dormancy)** and **L8/L9
  (niche / immune)** are left OPEN — construction does not rescue them. Routes left OPEN on a
  **measured negative** are never overwritten (OSA L3/L10 sirolimus RCT; HSA L1/L3 PRO-DOX/eBAT; STS
  L4 splenic-stromal chemo), nor are different-reason OPENs (melanoma L7 is antigen-loss, not
  drug-resistance). Systemic/disseminated cancers with no local modality (leukaemia, multiple
  myeloma, histiocytic sarcoma, hemangiosarcoma), the CTVT positive control, and the hand-graded
  lymphoma worked example are **excluded** and keep their prior verdicts.
- **New honest headline (registry view, all programs): 240 routes · 10 closed · 90 partial ·
  140 open · 22/22 diseases OPEN overall** (per-disease representative-program view in the explorer:
  220 · 9 closed). The promotion added 41 DERIVED construction PARTIALs across 15 diseases and shrank
  the bare-OPEN set accordingly; **no disease's verdict changed — all 22 remain OPEN**, every pinned
  genuinely-open route (OSA/HSA pulmonary metastasis, melanoma/urothelial undruggable driver, CHOP
  CNS/persister) is untouched, and no route became CLOSED.

**Reproduce:** branch tips read — HS `9b8501a`, HSA `4bab896`, lymphoma `492114a`,
registry `e2f66a1`. All PMIDs above were taken from the branches' own verified citations or from
`reports/006`; none is cited from memory here.

## 7. Discrepancies between this platform and the three branches (flagged, not smoothed over)

These are the places where this platform's ledger reaches a **different verdict** than a branch did.
They are not errors on either side; they are a deliberate, single difference in grading philosophy,
and the user asked to be told them explicitly.

**Root cause (one divergence, three symptoms).** All three branches use "closed **by construction**",
"closed **by rigorous model**", and "closed **by transfer**" as paths to a **CLOSED** route. This
platform is stricter in three linked ways, all downstream of AGENTS.md invariants 6 and 7
("sub-bar closure is structurally refused"; "beat a baseline — a failed confirmatory trial keeps a
route open"):

1. **Construction/model closures cap at PARTIAL, not CLOSED,** whenever the required effector is not
   demonstrated *at the potency/delivery bar in dogs*. The branches grade the same argument CLOSED.
2. **A failed confirmatory canine trial keeps a route OPEN** and load-bearing. The branches discount
   two such negatives as confounded (see below).
3. **An engineered or transferred effector that does not yet exist in dogs does not CLOSE a route**
   — it is at most PARTIAL/proposed. The branches close on constructs "built for canine" or on
   human→dog transfer.

**Per-disease, the concrete discrepancies:**

- **Hemangiosarcoma (sharpest).** The HSA branch reports routes 1–3 **CLOSED by construction**
  (a MEK inhibitor on the reciprocal node clears the M2327I 9.5× shift; exposure anchored at
  16.2 nM vs IC50 11 nM, Wei 2020 / Takada), route 4 CLOSED-conditional with an NK missing-self
  supplier, and only **two untested gaps** remaining. **This platform grades HSA L1/L2/L3 OPEN and
  L4/L9 PARTIAL — conjunction OPEN.** Reasons: (a) this platform keeps the **eBAT intensification
  failure (PMID 32187827)** and the **PRO-DOX propranolol failure** as load-bearing negatives on
  L1/L3/L6, whereas the HSA branch explicitly discounts the eBAT failure as *schedule-confounded*
  and the trametinib engagement assay as *pre–steady-state*; (b) the branch's own "two untested
  gaps" (trametinib engagement in a canine tumour; systemic NK) are exactly the effector-at-bar
  conditions that, unmet, make this a PARTIAL/OPEN here rather than CLOSED; (c) HSA was deliberately
  **excluded** from this platform's construction promotion (systemic-at-diagnosis, measured
  negatives). Net: **branch ≈ "closed but for two gaps"; this platform = OPEN with two PARTIALs.**

- **Lymphoma.** The lymphoma branch reports "every mechanism and escape closed by data/model/both
  **except** apoptosis-evasion (partial) and the late tail (managed)" — the chemoresistance clones
  by construction (a CD20 effector), antigen loss by a **tandem CD19/CD20 CAR built for canine**,
  and the **CNS sanctuary** by a trafficking effector (two-compartment Monte-Carlo, penetration
  **labelled illustrative, not measured**). **This platform's `chop_ledger` keeps L1/L5/L6 OPEN and
  its `candidate_ledger` closes only L3 (NF-κB), L5/L6 staying OPEN — conjunction OPEN.** Reason: the
  branch's closers are engineered/transfer effectors not established in dogs at bar and a CNS sweep
  the branch itself calls illustrative; under rules 1 and 3 above those are OPEN/PARTIAL here, not
  CLOSED. The construction layer **excluded** the hand-graded lymphoma example, so none of the
  branch's construction closures were imported into it. Net: **this platform's lymphoma is markedly
  more conservative than the lymphoma branch.**

- **Histiocytic sarcoma (agreement, minor nuance).** The HS branch's deterministic margin finds
  **all 10 routes OPEN** under obtainable systemic agents (negative margin at both brain sites),
  closing only under local delivery + continuous dosing. This platform agrees the verdict is **OPEN**
  but grades **L4 a MEASURED PARTIAL** (lomustine ORR ~46%, short MST) where the branch's margin
  shows bare OPEN. No conflict — a PARTIAL is not a closure — but the ledgers differ on that one row.

- **CTVT (agreement).** This platform's positive control closes ≥7 routes on MEASURED cure; no branch
  worked CTVT, so there is nothing to conflict with — it is the discrimination check that the method
  is not rigged to always return OPEN.

**Bottom line for the reader.** Where a branch says a canine cancer's escape universe is essentially
*closed* (HSA, lymphoma), this platform says *OPEN with graded PARTIALs*. The gap is entirely
grading philosophy: the branches admit construction/model/transfer closures to CLOSED and discount
two confounded negatives; this platform caps those at PARTIAL and keeps failed-trial negatives
load-bearing. The construction-closure encoding (§6) narrowed the gap by importing the branches'
construction argument — but as PARTIAL, by design, so a real divergence remains and is intended.
