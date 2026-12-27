# `canine_onc` escape-closure: status, credit, and HS-reference inventory

State of the escape-closure layer (`canine_onc.escape`) ported into the
combination-discovery platform. Read this before answering any "did we cover X /
what's still open" question about the escape layer. Update it in the same session
as any new result.

## Reconciliation against the reference branch (read directly, not from memory)

The method here was reconciled against the reference branch
`claude/canine-hs-analysis-graft` by reading its source directly
(`src/canine_dsp/deterministic_closure.py`, `escape_audit.py`), not from the
earlier port notes. The correspondence, element by element:

| Reference (`canine_dsp`) | Here (`canine_onc.escape`) | Status |
|---|---|---|
| decade as a CONJUNCTION, never odds (`conjunction()`; "I don't want odds") | `ClosureLedger.is_closed()` ANDs routes; `forbid_odds()` guard | **reproduced** |
| `ClosureKind.MARGIN` = computed kill-rate exceeds the growth bar | `margin.py`: Emax/Hill `KillModel` vs `GrowthBar`; `margin_closure()` refuses CLOSED on a non-positive margin | **reproduced** (kill-vs-bar) |
| independent `escape_audit.py` from Holohan 2013 (PMID 24060863) + Vasan 2019 (PMID 31723286), outcomes ALREADY_IN_LIST / SUBSUMED / NEW_GAP | `audit.py` rebuilds from the SAME two reviews (+ Hanahan 2022 hallmarks); reports `new_gaps` / `complete_against_taxonomy` | **reproduced** |
| evidence graded by `core.evidence.Provenance`; no closure on a bare assumption | `evidence.py` `Grade`/`Provenance`/`Claim`; CLOSED on sub-bar evidence raises | **reproduced** |
| `ClosureKind.STRUCTURAL` / `GATED` (closure by drug choice/schedule, or a genotype gate) | folded into the evidence `note`/`sites_open` rather than a separate enum | **equivalent, typed differently** |
| quantitative `margin_ledger` / `access_shortfall` over a PRICED agent catalogue with access + duty and a best-tolerable-regimen deterministic search | the ENGINE is ported (`regimen_margin.py`: `PricedAgent` requiring provenance, `PricedRegimen.margin_against`, `best_tolerable_regimen`, `access_shortfall`, `quantitative_margin_ledger`); it runs on the grounded lymphoma compartments and **abstains (`UNPRICED`) for ungrounded cancers rather than fabricating PK** | **engine ported; coverage bounded by grounded data** |

**Conclusion of the reconciliation:** the *method core* — conjunction-not-odds,
the external-taxonomy independent audit (identical source reviews), the
evidence-grading bar, and the computed kill-vs-growth MARGIN closure — is
faithfully reproduced. The one honest shortfall is quantitative, not
methodological: the reference's priced regimen-search / access-shortfall
machinery is ported only for lymphoma's derived kill rates; the other cancers'
quantitative margins would need grounded IC50/exposure inputs and are left as
qualitative-ledger verdicts rather than invented (invariant 1). This is the same
gap already recorded under "Known gaps".

## Cross-branch closure consolidation (see `reports/007`)

The HS reference is one of three branches with a closure layer. All three were read
directly and consolidated in `reports/007_cross_branch_closure_consolidation.md`:

| Branch (tip) | Scope | Closure method | Verdict (as read) |
|---|---|---|---|
| `canine-hs-analysis-graft` (`9b8501a`) | histiocytic sarcoma | deterministic margin, conjunction-not-odds | **all 10 routes OPEN** under obtainable systemic agents (neg. margin both brain sites); every route CLOSES only under local delivery + continuous dosing |
| `codex-branch-audit-clfeiz` (`4bab896`) | hemangiosarcoma | construction + rigorous model + competing hazard | routes 1–3 CLOSED by construction; 4 closed conditional on anthracycline-sensitivity (+ NK missing-self supplier); rupture a managed competing hazard; **two untested gaps remain** (trametinib engagement in a canine tumour; systemic NK for HSA) |
| `duplicate-codex-prefix-branch-lt1qh6` (`492114a`) | lymphoma | construction + two-compartment model + take-rate + competing hazard; independent SWEEP adds E1–E19 | every route closed by data/model/both **except** apoptosis-evasion (partial) and the late drug-resistant tail (managed); TRM subtracts; reality 40% DFI/2y in 10 dogs; T-cell below the bar |

**The consolidated verdict (report 007 §5):** every enumerated escape has a *named*
closing mechanism — by construction, rigorous model, transfer, or canine data — or is
reported open with the exact governing condition. The drug-resistance/driver/sanctuary/
antigen-loss axes close **by construction/model (DERIVED), conditional on one real
dog-specific gap: an obtainable canine effector reaching the potency bar and delivered to
the compartment.** L5 (persister) and L8 (niche/CAM-DR) are genuinely open — construction
does not rescue them. Three residuals are *managed, never eliminated*: the unattributed
cross-resistant pool (lymphoma E12), therapy-induced second neoplasia (E14), and competing
mortality hazards (rupture, TRM). This is the branches' "every escape closed" stated
without the smear: it is **not** a blanket 220/220, and the branches' own best work shows
why.

**Per-route PARTIAL promotions — encoded (`escape/construction_closure.py`, report 007 §6).**
The licensed ledger change is now applied, not merely described: the three drug-resistance
routes **L1 (efflux), L3 (parallel-pathway bypass), L7 (drug-resistant subclone)** move
**OPEN→PARTIAL by construction** (graded **DERIVED** — a model, never a fabricated canine
number) for every disease whose ledger already cites a non-pharmacologic local modality
(surgery/radiotherapy), each naming the uniform open site *distant/unresectable disease the
modality does not reach, plus its own non-durability*. This is deliberately **not** promotion
to CLOSED, and it deliberately leaves OPEN: **L5 (persister)** and **L8/L9 (niche/immune)**;
routes held OPEN on a measured negative (OSA L3/L10 sirolimus; HSA L1/L3 PRO-DOX/eBAT; STS L4);
melanoma L7 (antigen-loss, not drug-resistance); and the excluded systemic cancers (leukaemia,
multiple myeloma, histiocytic sarcoma, hemangiosarcoma), the CTVT positive control and the
hand-graded lymphoma example. Net effect: **+41 DERIVED construction PARTIALs across 15
diseases**, no verdict changed (**22/22 still OPEN**), no route made CLOSED. Registry-wide tally
**240 routes · 10 closed · 90 partial · 140 open**; the explorer's representative-program view
reads **220 · 9 closed**.

**Higher-fidelity route models — ALL TEN routes (reports 008/009/014/015/016/017/018).** Every
escape route now carries a kinetic/threshold model that *derives* the governing condition and
caps what any dose can achieve, each refusing to close on illustrative/in-vitro canine inputs:

- **L1 efflux/MDR** (`escape/efflux_kinetics.py`) — pump-vs-influx steady state; intracellular
  fraction `1/(1+ρ·P·(1-q))`, floored below the cytotoxic threshold at high MDR, minimum
  efflux inhibition `q_min`; grounded in the tariquidar reversal PMID 37175843.
- **L3 bypass** (`escape/bypass_kinetics.py`) — two-node compensatory flux; primary-inhibition
  floor `(1-p)+c·p`, minimum co-suppression `s_min = 1-θ/floor`; grounded in the canine-melanoma
  cyclin D1→D2 finding PMID 40723239.
- **L4 apoptosis** (`escape/apoptotic_priming.py`) — mitochondrial priming; kill = 0 when the
  anti-apoptotic buffer ≥ tolerable exposure, minimum added neutralisation `buffer − x_available`;
  grounded in the ~4-log canine B-vs-T venetoclax EC50 split PMID 36433867.
- **L5 persister** (`escape/persister.py`) — two-state `P⇌Q`; eradication rate capped at `β+kp`.
- **L6 sanctuary** (`escape/sanctuary.py`) — two-compartment delivered-kill `φ·systemic`; access
  shortfall `bar/delivered`.
- **L7 heterogeneity** (`escape/clonal_coverage.py`) — a **boolean conjunction over subclones**
  (`population_rate = max_i r_i`, never a probability-of-resistance — invariant 7); covered only
  if every subclone declines past the bar; grounded in the ~4% BRAF-V595E clonality PMID 38659202.
- **L9 immune** (`escape/immune_dynamics.py`) — saturating-kill ceiling `kmax·E/(E+E½)`; if the
  immunosuppressive ceiling `kmax·(1+r)` is below growth no effector dose controls the tumour,
  minimum microenvironment relief `r_min = (g+bar)/kmax − 1`; grounded in the modest canine
  anti-PD-1 signal (gilvetmab ORR ~20%, PMID 42247661). Antigen-loss escape is the separate L7
  conjunction.
- **L2 driver** (`escape/driver_addiction.py`) — oncogene-addiction depth; growth floored at
  `g0·(1-δ)` under full inhibition, so a non-addictive (tumour-suppressor-loss) landscape cannot
  be closed even by a perfect inhibitor; needs `δ ≥ δ_min` *and* an obtainable canine inhibitor.
- **L8 niche/CAM-DR** (`escape/niche_protection.py`) — adhesion protection; effective kill
  `k·(1 − f·π·(1−d))` capped at `k·(1−f·π)` without a disruptor, minimum niche disruption `d_min`;
  distinct from dormancy (L5) in parameters and intervention.
- **L10 metabolic** (`escape/metabolic_dependency.py`) — primary-vs-compensatory flux; growth
  floored at `g0·(1 − p·(1−φ))` under primary starvation (metabolic plasticity), minimum
  compensatory co-inhibition `s_min`; grounded in the glutaminase/CB-839 in-vitro candidate.

All ten keep their routes OPEN under current canine evidence; each refuses CLOSED/PARTIAL on an
uncalibrated/in-vitro basis and hands a trial designer an explicit quantified target. (L8 and L10
share the floor *structure* of the persister and bypass models respectively but carry distinct
parameters, grounding and interventions, so each is its own module rather than an alias.)

**Quantitative extension (`survival_margin.py`).** The reference's defining
move — refuse odds, *compute a margin*, and show that a finite survival is a
positive net growth rate (a slowing, structurally OPEN, not a bet) — is now
reproduced for cancers whose grounded quantity is a measured median survival time
rather than a PK-derived kill rate. Using only the RATIO of measured MSTs (an
exponential-burden-to-fixed-lethal-threshold model, so no absolute kill rate or PK
is invented), it computes the fold reduction in net growth rate a program buys:
e.g. massive HCC lobectomy grows ~5.4x net-slower than the non-surgical arm
(1460 vs 270 d; Liptak 2004), myeloma melphalan/prednisolone a conservative
≥9x slower than untreated (540 vs ~60 d; Matus 1986), and — from a clean
within-study two-arm ratio with no asserted baseline — adding firocoxib to nasal
radiotherapy buys only ~1.37x net slowing (335 vs 244 d; Cancedda 2015), and — from
a placebo-controlled RCT (Hahn 2008, PMID 18823406) — masitinib buys ~1.57x on MCT
time-to-progression (118 vs 75 d; 3.37x as first-line), quantifying why that KIT
route is PARTIAL not CLOSED. Entries are added only where the numbers are
PubMed-verified; cancers without a defensible measured baseline are deliberately
left out rather than given an invented one. Osteosarcoma (amputation + carboplatin MST
321 d; Bergman 1996, PMID 8683484, significantly longer than amputation alone
P<.001; ~2.4x lower-bound slowing), urothelial carcinoma (vinblastine +/- piroxicam
PFI 199 vs 143 d; Knapp 2016, PMID 27376143; ~1.39x) and histiocytic sarcoma
(lomustine MST 106 d; Skorupski 2007, PMID 17338159; ~3.5x lower-bound vs a
conservative untreated baseline) extend the set further. Together with the lymphoma
priced engine, **eight cancers now carry a computed quantitative margin** (lymphoma
kill-vs-bar; HCC, myeloma, nasal, MCT, OSA, urothelial, HS
net-rate-from-time-to-event); all others are qualitative-ledger OPEN until grounded
inputs exist. The guard
(`survival_margin_status`) **refuses to upgrade any finite-MST slowing to CLOSED**
without independent no-regrowth/cure evidence — so survival data quantitatively
*vindicates* the qualitative ledger (every finite-MST PARTIAL is correctly not
closed) and only the cure-grade signals (CTVT complete remission; HCC resection
with no local recurrence) are consistent with a closed route. This narrows the
quantitative gap from "lymphoma only" to "lymphoma (kill-vs-bar) + the
PMID-anchored survival cancers (net-rate-from-MST)"; the full priced regimen
search across all 22 cancers remains unported for want of grounded PK inputs.

## Settled (do not re-raise as new)

- **The verdict is a conjunction, never odds.** `ClosureLedger.is_closed()` ANDs
  the routes; `forbid_odds()` raises if a probability is passed as a verdict.
- **The bar is "real data OR a rigorous model."** "Not demonstrated in dogs" is
  not, by itself, a gap. A justified transfer closes a route, graded
  `TRANSFERRED` with a written direction. See `ESCAPE_METHODOLOGY.md` §2.
- **Both lymphoma programs are `OPEN`.** CHOP closes 1/10 routes; the candidate
  (doxorubicin + caninized anti-CD20 + verdinexor) closes NF-κB and partials
  efflux/apoptosis/immune/heterogeneity, but the **CNS sanctuary (L6) is open at
  every evidence grade** and the **drug-tolerant persister (L5)** is not closed
  by obtainable agents. A decade-durable response is **not established**. This is
  the lymphoma branch's settled finding, carried faithfully.
- **Ten cancers are now worked** (registry `canine_onc.escape.registry`), spanning
  both tiers and including a positive control. The six systemically-aggressive
  **common** canine cancers — lymphoma, cutaneous **mast cell tumour** (MCT),
  **urothelial carcinoma** (UC), **appendicular osteosarcoma** (OSA), **oral
  melanoma**, visceral **hemangiosarcoma** (HSA) — plus the two surgical **common**
  cancers **mammary carcinoma** and **soft-tissue sarcoma** (STS); the uncommon
  **histiocytic sarcoma** (HS, the escape-method-reference cancer); and **CTVT** as
  a positive control. All verdicts are `OPEN` (CTVT included, on rare-failure
  PARTIALs), each grounded by PMID or labelled consensus:
  - CTVT (positive control): vincristine → complete remission in ~100% of
    immunocompetent dogs (Scarpelli 2010, PMID 19109042; ocular Komnenou 2015,
    PMID 25888603), so **7/10 routes CLOSE on MEASURED remission** (two more DERIVED
    from the cure); 3 PARTIALs remain (P-gp resistance, rare/immunocompromised
    metastasis, MHC-low evasion). The 7/10-vs-0–1/10 closure gap is the proof the
    method discriminates.
  - HS (method reference, ported from `claude/canine-hs-analysis-graft`): lomustine
    is the one MEASURED PARTIAL (ORR ~46%, MST ~106 d; Skorupski 2007, PMID 17338159);
    all other routes OPEN.
  - Mammary / STS (surgical): a local-control PARTIAL each (ovariohysterectomy/early
    excision; wide excision ± radiotherapy of the tumour bed), both now **MEASURED**.
    Mammary L8 (hormonal axis) is anchored on two RCTs: ovariohysterectomy at excision
    cut new-tumour risk ~50% (HR 0.47, p=0.022; Kristiansen 2013, PMID 23701181) but
    gave **no** overall benefit for established carcinoma (relapse HR 0.64, p=0.18) —
    only a hormone-defined subset benefited (high peri-surgical E2 HR 0.22, p=0.012;
    grade-2 HR 0.26, p=0.02; Kristiansen 2016, PMID 26687731). STS L6 is a **MEASURED
    PARTIAL** — a controlled cohort (surgery + adjuvant electrochemotherapy vs surgery
    alone, n=43) cut local recurrence 68.2%→33.3% with longer time-to-recurrence
    (median not reached vs 534 d, p=0.044; Ramos 2026, PMID 42421602). Systemic and
    high-grade metastatic routes stay OPEN for both.
  - OSA: adjuvant carboplatin is a **MEASURED PARTIAL** (MST ~279 d, 2-yr survival
    11.3%; McMahon 2011, PMID 21488959); the pulmonary micrometastatic reservoir
    (L6) is OPEN, and the pamidronate bone-microenvironment attempt added no
    benefit (Kozicki 2015, PMID 23663234) so L8 is OPEN.
  - Oral melanoma: the Oncept vaccine immune route (L9) is **PARTIAL and
    contested** — USDA-licensed, engages anti-tyrosinase immunity, but survival
    benefit is mixed (Pellin 2022, PMID 36356074); not promoted to CLOSED. BRAF is
    rare in canine melanoma, so the target route (L2) is OPEN for want of a driver.
  - HSA: doxorubicin is a modest MEASURED PARTIAL; early haematogenous metastasis
    (L6) is OPEN. Enumeration credits the HSA analysis on
    `origin/claude/codex-branch-audit-clfeiz` (cited, not reproduced).
  The first three verdicts, unchanged:
  - MCT: the KIT route (L2) is a **MEASURED PARTIAL** closure — toceranib
    (ORR ~37–43%, median duration ~12 wk; London 2009, PMID 19470739) and
    masitinib (TTP 75→118 d, mutant-and-WT KIT; Hahn 2008, PMID 18823406) are
    *canine-registered* yet only partial and transient. Even the flagship canine
    targeted therapy does not close the conjunction.
  - UC: the signature **BRAF V595E driver (L2) is OPEN** — a druggable lesion
    (59% of UC, PMID 38659202) with **no obtainable, canine-corroborated
    inhibitor**; only the COX-2 microenvironment (L8, piroxicam) is partially
    closed. A sharp comparative-oncology negative result. A **second, candidate
    program** (`urothelial_sorafenib_ledger`) ports the latest 2026 evidence:
    sorafenib + piroxicam, first-line in 43 dogs, ORR 62.8% / OS 407 d (Maeda
    2026, PMID 42680778). It PARTIALs three routes (L4 cytoreduction, L8
    angiogenic/COX-2 microenvironment — the dominant, VEGFR-attributed benefit, L9
    immune/CX3CL1 association) and is the explorer's surfaced primary program, yet
    **the verdict stays OPEN**: the benefit is VEGFR/immune-attributed, not BRAF
    (the dedicated BRAF inhibitor CEP32496 is called "limited," PMID 42775191), so
    L2/L3 stay OPEN and finite OS = positive net rate. Searching the latest
    research improved the program without manufacturing a closure.
- **Completeness is only against the named taxonomy.** The lymphoma universe is
  complete against Hanahan-2022 hallmarks + Holohan-2013/Vasan-2019 resistance
  axes; a different taxonomy may add axes. The audit says so.
- **The platform's methodological self-audit is `OPEN`.** Leakage (M1) and
  multiplicity (M6) controls are named but unmet; baseline (M3) and selection
  (M7) are `PARTIAL`. The software does not claim to be clean.

## Inventory of the HS method reference (HS-branch `CLAUDE.md` rule 3)

Every escape/closure component of `origin/claude/canine-hs-analysis-graft` (the
method reference), listed before the port. Scope for this port: bring the
escape-closure *rigour* into `canine_onc` combined with the platform mission. An
item is **skipped** only where it does not bear on that, with the reason. Skips
are flagged for the user's confirmation and were not confirmed interactively.

| HS component | what it does | status here |
|---|---|---|
| `core/evidence.py` `Measurement`/`Population`/`ProvenanceError`, provenance-as-structure | a value cannot be read for a population that did not produce it | **Adapted** (`escape/evidence.py`): `Grade`/`Provenance`/`Claim` with the same intent — provenance is required structure; a `TRANSFERRED` claim must state its direction; `MEASURED` is reserved for the case under analysis. The per-`(species,disease,agent)` triple `value_for()` guard is **not** reproduced (no numeric potency store in `canine_onc` yet); folded into grading. Revisit when `canine_onc` stores potencies. |
| `deterministic_closure.py` | the decade as a conjunction of closed routes, not a probability; names a successor agent per route | **Ported** (`escape/routes.py`): `ClosureLedger.conjunction()` + `is_closed()`; `forbid_odds()` guard. The HS "successor agent per reroute → switch, not terminal" is represented by `closing_mechanism` per route. The margin/growth-bar arithmetic is HS-specific and **skipped** here (no canine-lymphoma PK/PD clock in `canine_onc`; it lives on the lymphoma branch). |
| `escape_audit.py` | independent universe rebuilt from the literature (Holohan/Vasan + per-class + case biology), diffed by mechanism; ALREADY_IN_LIST / SUBSUMED / NEW_GAP | **Ported** (`escape/audit.py`): same three outcomes, diffed by axis against Hanahan-2022 + Holohan-2013 + Vasan-2019. The **per-drug-class** and **case-specific** enumeration arms are **partly adapted** — the methodological self-audit (M7) records the drug-universe-vs-ATC-L01 diff as still `PARTIAL`. Revisit when the drug universe is audited against ATC L01. |
| `standard_audit.py` | grades live inputs against the stated bar; separates genuine gaps from "not shown in a dog" | **Ported** (`escape/standard_audit.py`): `failing()`, `wrongly_reported_as_gaps()`, `audit_claims()`. |
| `core/mgmt_escape.py` | HS/brain-specific MGMT repair escape | **Skipped**: no lymphoma analogue (the P-gp efflux route plays the equivalent "resistance mechanism measured present" role, L1). Flagged. |
| `docs/AUDIT_TRAIL.md`, HS write-ups | HS narrative outputs | **Skipped** as outputs; this layer's write-up is `ESCAPE_METHODOLOGY.md` + this file + report 004. |
| HS growth-bar derivation (`pkpd.GROWTH_PER_DAY` → derived, conservative) | the single most load-bearing number, made `DERIVED` | **Skipped here, inherited on the lymphoma branch** (bar ~0.090/day set by P-gp, chemo moves it ~2%). `canine_onc` references the branch's bar as provenance; it does not recompute it. |

## Inventory of the lymphoma-branch enumeration (credit)

The ten-route lymphoma escape universe and every grounded number are ported from
`origin/claude/duplicate-codex-prefix-branch-lt1qh6`
(`docs/LYMPHOMA_STATUS.md`, `LYMPHOMA_COVERAGE_LEDGER.md`,
`LYMPHOMA_DURABLE_RESPONSE.md`). Mapping:

| `canine_onc` route | axis | branch source |
|---|---|---|
| L1 P-gp/ABCB1 efflux | pharmacokinetic | bar ~0.090/day; valspodar RCT negative (PMID 28357033) |
| L2 CD20 antigen loss | target | exons 4–5 absent (PMID 32002286) |
| L3 NF-κB via TRAF3 loss | bypass | TRAF3 58.1% founder (PMID 39922874) |
| L4 TP53 apoptosis resistance | apoptosis | TP53 25.6% founder (PMID 39922874) |
| L5 drug-tolerant persister | phenotypic | two-state dormancy; short ~1.16× |
| L6 CNS sanctuary | sanctuary | open at every grade; closes only with trial-stage CD20 CAR-T + RT |
| L7 clonal heterogeneity | heterogeneity | ~3% late drug-resistant tail |
| L8 microenvironment/niche | microenvironment | unscoped in dogs (flagged) |
| L9 immune evasion/checkpoint | immune | anti-PD-1 potency ASSUMED; caninized anti-CD20 established (PMID 38662527) |
| L10 asparagine dependency | metabolic | ASNS-low subset (L-asparaginase compartment) |

Candidate anchored set and its margins (branch): doxorubicin + caninized
anti-CD20 + verdinexor, +0.101/day, clears by day 51, TP53 closes on strict
potency at only +0.009; CAR-T persistence ~14–50 d (PMID 32002286, 35898541);
half-body irradiation durability (PMID 42525883).

## Known gaps (factual)

- **L8 microenvironment is thin.** It is OPEN in both ledgers and backed only by
  the branch's "no canine mechanistic data found" note. It is honestly a weak
  axis, not a closed one.
- **The derived kill-vs-bar margin is now ported** (`escape/margin.py`): an
  Emax/Hill `KillModel`, a provenance-carrying `GrowthBar`, and
  `margin_closure()` that decides CLOSED/PARTIAL/OPEN by the arithmetic and
  **refuses to assert CLOSED on a non-positive margin**. `candidate_margin_checks()`
  recomputes verdinexor's kill-vs-bar margin here (+0.180/day) from the
  branch-DERIVED kill rate (0.27/day), rather than citing a verdict. **Still
  partial:** only kill rates the branch actually derived are ported (others would
  be ASSUMED without grounded IC50/exposure inputs, so they are omitted, not
  invented); the full population-PK/IC50 catalogue is not reproduced. The margin
  layer confirms the kill side of the grades; the qualitative ledger remains the
  verdict.
- **Drug-universe audit (M7) is `PARTIAL`.** The escape universe is diffed vs an
  external taxonomy; the *drug* universe is not yet diffed vs ATC L01.
- **Methodological M1/M6 are OPEN.** No ML model (leakage control) and no emitted
  hypothesis tests (multiplicity control) exist in `canine_onc` yet; the
  requirements are named, not met.
- **All 22 catalogue cancers are now enumerated.** Ten are worked in dedicated
  modules (below), spanning both tiers and including a positive control; the
  remaining twelve uncommon cancers are enumerated together in
  `uncommon_escapes.py` (see the paragraph after this list):
  - *common, systemically aggressive* — lymphoma, MCT, urothelial, osteosarcoma,
    oral melanoma, hemangiosarcoma (all OPEN, each with its one grounded PARTIAL);
  - *common, surgical-local-control* — mammary carcinoma and soft-tissue sarcoma.
    These are candidly a weaker fit for the durable-*systemic*-response frame:
    wide excision (± radiotherapy / ovariohysterectomy) achieves durable **local**
    control. Mammary's local PARTIAL (L8 hormonal axis) is now **MEASURED** on two
    ovariohysterectomy RCTs (PMID 23701181, 26687731 — new-tumour risk reduced, no
    overall benefit for established carcinoma beyond a high-E2/grade-2 subset); STS's
    local PARTIAL (L6 tumour bed) is **MEASURED** on a controlled adjuvant-
    electrochemotherapy cohort (PMID 42421602). Every systemic route and the
    high-grade distant-metastatic route stay OPEN. The thinness is itself the
    honest finding — these diseases offer little for pharmacological escape-closure
    to close.
  - *uncommon, method reference* — **histiocytic sarcoma**, the cancer the
    escape-closure method was first worked on (ported from
    `claude/canine-hs-analysis-graft`): lomustine is a MEASURED PARTIAL (ORR ~46 %,
    MST ~106 d; PMID 17338159), every other route OPEN.
  - *positive control* — **CTVT**. Vincristine monotherapy achieves complete
    remission in ~100 % of immunocompetent dogs (PMID 19109042; extragenital/ocular
    PMID 25888603), so the method **CLOSES 7/10 routes on MEASURED remission data**
    (two further closures are `DERIVED` from that cure) and leaves 3 genuine
    PARTIALs (rare P-gp vincristine resistance, rare/immunocompromised-host
    metastasis, MHC-low immune evasion in immunosuppressed hosts). The verdict is
    therefore honestly OPEN, but the closure fraction (7/10 vs 0–1/10 for the
    aggressive cancers) is the point: the method is **not rigged to always return
    OPEN** — it closes routes when the biology, measured, supports it.

  The remaining **12 uncommon cancers are now enumerated too**
  (`canine_onc.escape.uncommon_escapes`), completing full `CANCER_CATALOG`
  coverage (**22/22**): multiple myeloma, leukaemia, AGASACA, insulinoma, thyroid
  carcinoma, nasal carcinoma, pulmonary carcinoma, hepatocellular carcinoma,
  gastric/intestinal carcinoma, pheochromocytoma, CNS (glioma/meningioma) and oral
  SCC. Each is built from the same external-taxonomy axis skeleton (one route per
  axis, so complete by construction) and is honestly OPEN. Closures are grounded
  one of two ways, never fabricated:
  - **PMID-verified MEASURED** closures/PARTIALs — multiple myeloma (melphalan/
    prednisolone, MST 540 d; Matus 1986, PMID 3721983), nasal carcinoma (RT
    standard-of-care with high local recurrence, COX-2/firocoxib QoL-only; Cancedda
    2015, PMID 25703137); **hepatocellular carcinoma**, a surgical discriminator
    where curative-intent liver lobectomy CLOSES the local tumour-bed route on
    measured data (no local recurrence, MST >1460 d; Liptak 2004, PMID 15521445)
    while the verdict stays OPEN on the metastatic minority; **insulinoma** (L2
    toceranib MEASURED PARTIAL — PFI 561 d/OS 656 d, PMID 35079406, with an
    independent controlled series beating palliative care 399 vs 67 d, p=0.042, PMID
    33944682); and **pheochromocytoma** (L8 adrenalectomy upgraded consensus→MEASURED
    on two cohorts, MST 3.2 y n=53 / 3.96 y n=302, PMID 35141905 + 37652746, carrying
    a measured negative that peri-operative phenoxybenzamine is not survival-
    associated). All stay OPEN overall on systemic/metastatic routes.
  - **Qualitative consensus** local-control/medical closures for the rest, graded
    `DERIVED` with a named `consensus:…` source and **no invented ORR/MST numbers**.
    These state exactly what surgery/RT/medical management close (the local primary)
    and what they leave open (systemic/metastatic disease).

  `canine-onc escape --cancer X` still returns an explicit "not enumerated" for any
  cancer outside the catalogue (never silent, never fabricated). Adding one remains
  a data-gated drop-in: enumerate routes against the external taxonomy, grade each
  closure to the bar, register the ledger factory. The method does not change.

## Leverage from other branches + latest-research check (2026-12)

Three further pieces of work were pulled in after a direct re-reading of the other
branches (addressing the standing goal to *leverage work already done* and to
*search the latest research*):

1. **Grounded lymphoma priced catalogue, ported with credit.** `regimen_margin.py`
   no longer carries a verdinexor-only stub; it carries the PMID-anchored canine
   agent catalogue from `claude/duplicate-codex-prefix-branch-lt1qh6`
   (`LYMPHOMA_COVERAGE_LEDGER.md` + `core/lymphoma_catalogue.py`), re-verified
   against PubMed: verdinexor (DERIVED, PMID 40872651 × 30143046), canine anti-CD20
   mAb (MEASURED 0.099/day, PMID 38662527), venetoclax (PARTIAL/T-only, PMID
   36433867), hydroxychloroquine (HINGE, PMID 24991836), the CHOP cytotoxics
   (REGIMEN-CALIBRATED) and prednisolone (BRACKET), with compartment-specific access.
   Each `PricedAgent` carries an evidence `grade` + honest `caveat`. The computed
   headline reproduces the branch's **final** position after its full-universe
   sweep: systemic margin **+0.18/day (CLOSED)**, CNS sanctuary **−0.029/day
   (OPEN, 1.48× short)** → verdict **OPEN**. The derived-vs-clinical mismatch for
   verdinexor and the "every agent load-bearing / CNS agent is buildable-not-existing"
   conditions are surfaced in the ledger, never smoothed over.

2. **Interactive layman-readable explorer** (`scripts/build_disease_explorer.py` →
   `docs/disease_explorer.html`). A single self-contained page, generated from the
   live ledgers, showing every disease's escape routes in plain English with their
   CLOSED/PARTIAL/OPEN status, evidence grade, taxonomy-completeness, and computed
   margins. Honest headline across the catalogue: **22 diseases, 220 routes, 9
   closed, every disease OPEN overall** — no disease has all routes closed.

3. **Latest-research check (2024–2026, PubMed-verified; a first-class negative
   result).** No new finding closes a currently-open route; all are
   preclinical/pilot or non-durable, so no verdict changed:
   - OSA eVim vaccine: OS 300 vs 90 d surgery-only, P=0.0004 (van Renssen 2026,
     PMID 43131762) — a MEASURED but finite-MST immunotherapy benefit → OSA immune
     route (L9) gains an effector *direction* but stays OPEN (slows, does not close).
   - OSA T-DM1: HER2+ in 4/4 lines, T-DM1 > trastuzumab in vitro/xenograft (Sakai
     2025, PMID 40128930) — preclinical antigen-directed effector, not a closure.
   - Lymphoma PD-1/CD28 chimeric switch-receptor CAR-T (Yoshimoto 2024, PMID
     39314237) and bendamustine lymphodepletion for CAR-T preconditioning (Lenz
     2026, PMID 42969556) — the exact CAR-T-persistence direction the branch flagged;
     both preclinical/pilot, immune route stays OPEN.

4. **HS-branch priced catalogue reviewed and deliberately NOT ported (negative
   result).** `claude/canine-hs-analysis-graft`'s `core/catalogue.py` prices every
   agent with an **ASSUMED** potency (trametinib, lomustine, clodronate, anti-PD-1,
   …; its own header says so, and clodronate is "no kill rate measured in any
   species") — only the *access* numbers are MEASURED (chlorambucil brain
   penetration, PMC6128565) and the growth bar 0.055/day is DERIVED (Skorupski,
   PMID 19453368). Seeding `PRICED_CATALOGUE` from assumed potencies is exactly the
   fabrication the `UNPRICED` abstention exists to refuse (invariant 1), so
   histiocytic sarcoma **stays UNPRICED** in the priced engine. Its grounded
   closure evidence remains the qualitative ledger (lomustine L4 MEASURED PARTIAL,
   PMID 17338159) and the survival-margin anchor (lomustine 106 d vs 30 d → 3.53×,
   OPEN). The abstention is the correct output, not a gap to fill with assumptions.

5. **Deep per-disease OPEN-route sweep (report 019; 2025–2026, PubMed-verified).**
   Where report 013 gave each disease one currency query, this sweep enumerated
   each disease's OPEN routes and ran mechanism-specific queries against them.
   L5 (persister/MRD) and L10 (metabolic) are OPEN in ~all 24 program-ledgers, so a
   universal-route closure would move many diseases — none was found. Five findings
   encoded, all graded **sub-closure** (no verdict changed): canine-lymphoma MRD
   molecular-relapse lead-time 42–168 d (Kang 2026, PMID 42847792) + ctDNA/MRD review
   (PMID 42794612) → L5 stays OPEN (detection, not eradication; now *bounds* the
   persister model's falsification window); bendamustine CAR-T preconditioning
   (Lenz 2026, PMID 42969556) → lymphoma L9 route text wired to match this list;
   duvelisib (PI3Kγ) selective for the Akt-addicted canine-HS "Group A" subgroup
   in vitro, IC50 287 nM (Sakuma 2026, PMID 42129963) → HS L2 gains a *different*
   candidate beyond the trametinib MEK probe, L2/L3 stay OPEN; ¹⁸F-FDG PET/CT
   glycolytic-flux readout in canine OSA (Martin 2024, PMID 38655687) → OSA L10
   stays OPEN (imaging, not a metabolic agent); canine-mammary metabolic-
   reprogramming candidates (Tamarindo 2023, PMID 37685021) → mammary L10 stays
   OPEN. **Discarded on verification:** PMID 42320588 (vodobatinib) is a rat/human
   ADME study using MDCK canine-kidney cells, not canine oncology — encoding it
   would have been a misattribution. **Key finding:** the 2026 canine literature on
   these routes is detection/monitoring, descriptive, or in-vitro/early-phase — not
   bar-meeting eradication. The OPEN verdict is therefore current, not stale, and
   the missing evidence is specifically *in-vivo canine durability* of persister-,
   metabolic-, and driver-directed combinations. **Round 2** (report 019) covered the
   remaining diseases (agasaca, CNS, gastric/intestinal, hepatocellular, insulinoma,
   nasal, oral SCC, pheochromocytoma, pulmonary, STS, thyroid) and the L6 sanctuary
   axis: one new grounded-OPEN encoding — pulmonary L2 gains NAMED candidate drivers
   (recurrent SDC4::NRG1 fusions converging on HER2, PTEN-axis disruptions; Sakthikumar
   2026, PMID 41914575), genomic target ID only, route stays OPEN. A second "canine"
   hit was discarded on verification: PMID 42096576 (Science STING "CRYSTAL") used dogs
   only as a safety species, not canine-tumor efficacy. **Round 3** probed the specific
   L9/L10/L6 cells across the uncommon diseases and returned almost entirely negatives
   (a strong first-class negative: no new metabolic/immune/sanctuary closure-grade canine
   literature for them). One grounded-OPEN encoding — hepatocellular L2/L9 names a
   genomics-guided multimodal candidate (olaparib + cytoreductive surgery + canine IL-15;
   n=1, non-durable; Dan 2026, PMID 42904074), both routes stay OPEN; one discard
   (PMID 40165710, a Roux-en-Y reconstruction series, not a cancer therapy).

## Tests and entry point

- `tests/test_onc_escape.py` + `tests/test_onc_disease_explorer.py` (46 tests):
  grading, the sub-bar-closure refusal,
  the odds guard, the independent audit (incl. a deliberately incomplete ledger
  flagged with NEW_GAPs), the kill-vs-bar margin decision, the methodological
  self-audit, the registry/aliases, taxonomy completeness across every worked
  cancer, the OPEN-but-grounded verdicts for the aggressive and surgical cancers,
  the HS reference (lomustine the only PARTIAL), and the CTVT positive control
  (≥7/10 CLOSED on bar-meeting evidence, ≥5 on MEASURED remission, verdict still
  OPEN).
- CLI: `PYTHONPATH=src python -m canine_onc.cli escape --cancer {lymphoma|mct|urothelial|osteosarcoma|melanoma|hemangiosarcoma|mammary|soft_tissue_sarcoma|histiocytic_sarcoma|ctvt|all|list} --verbose`.

## Trafficking effector + checkpoint blockade (report 030)

L9 is load-bearing: 53 cells across L1/L4/L5 couple to it (report 029). The one combination
with a mechanistic rationale in dogs pairs a *trafficking* effector (φ = 1 by construction,
`escape.sanctuary`) against checkpoint relief of the kill ceiling (`escape.immune_dynamics`).

**Status: L9 NOT closed anywhere. Tally unchanged at 144 OPEN / 83 PARTIAL / 23 CLOSED.**

Three findings, encoded in `canine_onc.escape.trafficking_checkpoint`:

1. **Kill exceeded growth by direct measurement** in 2/7 dCelyvir responders — net −0.0255
   and −0.0351/day over 8 weeks (PMID:36600663), derived from measured size change and
   duration with `g` unknown. Strongest immune result in the platform.
2. **The unmeasured ceiling cancels.** A non-responder needs `r ≥ bar/g`; `kmax` drops out,
   so no measurement of the immunosuppressive ceiling could sharpen the bound. At `bar ≈ g`
   checkpoint blockade must at least **double** the kill ceiling.
3. **The measured rate misses an eradication bar by 3.5–8×** inside its own observation
   window. This refuted the analysis's advance expectation of PARTIAL-on-eradication, which
   is recorded as refuted rather than quietly dropped.

Monte Carlo (`escape.robustness`) relocates the decisive unknown from `kmax` and `r` to
**durability**, boundary ≈ 361 days of sustained response against 56 days observed.

Deciding measurement: net on-therapy rate under the combination in effector non-responders,
by serial MRI volume on the PMID:36600663 schedule — no new assay or endpoint.

No canine combination data exists; PMID:33005623 is a protocol, not results.

## Personalized medicine (report 031)

**Status: nothing closed. Tally unchanged at 144 OPEN / 83 PARTIAL / 23 CLOSED.**

Unlike the immunotherapy gap (report 029, a *coverage* gap), personalization adds no agent.
The deployed canine platform's five-agent ex vivo panel — doxorubicin, vincristine,
cyclophosphamide, lomustine, rabacfosadine (PMID:33025640, n=261) — is already catalogued in
full.

- **Selection invariance:** personalization is a selection operator on an existing agent set,
  so axis coverage is invariant under it. L1 and L5 stay ABSENT.
- **The real gap is scope:** `Provenance` has no scope field, so all 250 cells read "the case
  under analysis" as the disease. `escape.personalization.PatientScope` names
  POPULATION / STRATUM / INDIVIDUAL; a test asserts the gap and fails when it is fixed.
- **Response ≠ durability:** assay-guided rescue gave a second complete remission, then
  relapse at 38 days and death (PMID:41929729).
- **Honest discrimination:** test-set ROC-AUC > 0.65, not the in-sample > 0.95.
- **Summary statistics underdetermine personalization:** the venetoclax B-cell figure
  288 ± 700 μM admits 0–85.5% of dogs being sensitive (distribution-free, Cauchy–Schwarz).
  An upper bound only — it settles nothing, and closes nothing.

## Three-branch reconciliation re-checked after reports 030–031 (2026-12)

Reports 030 (trafficking + checkpoint) and 031 (personalization) were **not** driven by the
three branch diseases. 030 started from **CNS tumour**, because that is where the canine
trafficking-effector data lives (PMID:36600663); 031 started from **lymphoma**, because that
is where the ex vivo platform lives (PMID:33025640). Only one of the three was touched, and
incidentally. Re-checked against `reports/007`:

| Disease | Branch verdict (as read) | This platform now | Status |
|---|---|---|---|
| Histiocytic sarcoma (`canine-hs-analysis-graft`) | all 10 routes OPEN under obtainable systemic agents | 9 OPEN + **L4 PARTIAL** | **Known divergence, method-level.** Mine grades the measured lomustine ORR 46% / vinorelbine 38.9% as supporting PARTIAL; the branch's deterministic-margin arithmetic found a negative margin. Mine is the more generous reading. Not reconciled to a single answer. |
| Hemangiosarcoma (`codex-branch-audit-clfeiz`) | routes 1–3 CLOSED by construction | L1/L2/L3 **OPEN** | **Pre-existing, documented.** `construction_closure` gates promotion on a documented *local modality*; HSA has none in the allow-list (splenectomy does not define a field containing disease that is metastatic at diagnosis in most dogs). Report 007 §5 already rejected the blanket construction closure. |
| Lymphoma (`duplicate-codex-prefix-branch-lt1qh6`) | every route closed except apoptosis-evasion (partial) + late tail | best program: 1 CLOSED / 4 PARTIAL / 5 OPEN | **Pre-existing, documented** (report 007 §5: the branches' "every escape closed" holds only conditional on an obtainable canine effector meeting the bar and reaching the compartment; L5 and L8 genuinely open). |

**One new discrepancy, created by report 031 and now fixed.** The lymphoma L4 text asserted
that non-indolent B-cell canine lymphoma *"is venetoclax-resistant in vitro"* and that the
BH3-mimetic fix therefore *"does not apply"*. That is stronger than the cited evidence
supports: 288 μM is a **population mean** with SD ~700 μM over 18 dogs, and
`escape.personalization.admissible_sensitive_fraction` bounds the admissible sensitive
fraction at **0–85.5%** distribution-free. The claim now reads that the mean is unreachable
while the distribution is uncharacterised.

This matters more than a wording nit: **BH3-mimetics act at MOMP, downstream of the p53
transcriptional programme**, so a venetoclax-sensitive subset would *not* be defeated by the
TP53-null founders that are this route's named residual — and TP53-null founders are
precisely the lymphoma branch's single admitted open gap. The one agent class that could
address the branch's gap is the one the published summary statistics cannot adjudicate.

**No verdict moved.** L4 stays PARTIAL; tally unchanged at 144 OPEN / 83 PARTIAL / 23 CLOSED.

## Report 032 correction — response is not closure

**Tally: 144 OPEN / 83 PARTIAL / 23 CLOSED → 156 OPEN / 71 PARTIAL / 23 CLOSED.** Twelve cells
moved PARTIAL → OPEN; none moved toward closure.

`PARTIAL` requires the bar to be met at some site. Twelve cells used it to mean "an agent did
something measurable" while conceding non-durability in their own text — most often on an
**ORR, which is a patient-level proportion, not a kill rate**. The platform already held the
right principle for CLOSED (*"a finite survival time is a slowing, not a closure"*) and had
never applied it to PARTIAL.

Root cause was structural: `RouteClosure.evidence` was asserted to be `None` whenever OPEN, so
there was no way to record *"analysed, measured, and it does not close"* — attaching real data
forced the grade up. OPEN cells may now carry sub-bar evidence, must begin their mechanism
with `none` (machine-checked at construction), and expose `evidence_meets_bar`.

Untouched: the ~35 construction/irrelevance PARTIALs (a surgical field genuinely has no
efflux), multiple myeloma L4 (front-line MST 540 d; the concession is about salvage), and
osteosarcoma L9 (a ~35% long-term-survivor tail in a biomarker-defined subset — a durability
endpoint, not a response proportion; its contradictory "non-durable" wording was corrected).

**Histiocytic sarcoma is now 10/10 OPEN, agreeing with the reference branch** — reached by
applying the branch's standard (kill margin vs growth bar) to a cell graded on a response
rate, not by adopting its number. The hemangiosarcoma divergence still runs the other way.

## Report 033 — the HSA divergence investigated; a correction to this document

**No ledger cell changed. Tally stays 156 OPEN / 71 PARTIAL / 23 CLOSED.** Unlike report 032,
this investigation found no error in this platform's HSA verdicts.

**Correction to the reconciliation table above.** This document, and report 007 before it,
recorded `codex-branch-audit-clfeiz` as *"routes 1–3 CLOSED by construction"*. That quotes the
branch's route matrix and its `conjunction()` headline, and **drops the conditions the branch
itself lists**. Routes 1–3 are gated there by *"vaccine height must reach ~1.40x measured
(1.50x at the conservative bar)"*, status **TRANSFERRED**, settled by an unrun five-arm
growth-rate readout. The branch states a **conditional** closure; its headline function omits
the condition (`conjunction()` returns no `conditions` key despite its docstring promising
one); my summary quoted the headline. The over-reading was mine.

Three substantive findings:

1. **The divergence is program scope.** The branch closes routes 1–3 via the vaccine's T-cell
   arm on a sound orthogonality argument (*"resistance to a drug does not change what the
   immune system was trained to see"* — the same argument report 029 uses). This platform
   encodes the **standard of care**, splenectomy + doxorubicin, which contains no vaccine. A
   mechanism that is not administered closes nothing, so those cells are correctly OPEN.
2. **The two reference branches do not share a closure criterion.** `canine-hs-analysis-graft`
   requires a computed kill margin above the growth bar; `codex-branch-audit-clfeiz` decides
   `CLOSED if any(reaches(m, site) ...)` — reach, with potency held in a separate list. Reach
   is necessary and never sufficient; a guard test now asserts no CLOSED cell here rests on
   reach alone (audited: 0 of 23).
3. **eVim — the only vaccine with canine HSA outcome data — is explicitly disqualified** for
   the T-cell arm routes 1–3 require ("ERstrePs qualifies, eVim does not"), and ERstrePs has
   no canine HSA efficacy anchor.

**Adopted as outstanding:** the branch's **site dimension** is a real advantage this platform
lacks. Its own docstring credits splitting by anatomical compartment with exposing two routes
it had wrongly called closed. This platform's HSA universe is not site-resolved.

## Report 034 — the branches' criterion adopted: closure decided by model + sweep

**No ledger cell changed. Tally stays 156 OPEN / 71 PARTIAL / 23 CLOSED.** What changed is the
standard by which a verdict is reached.

`canine-hs-analysis-graft` defines `ClosureKind.MARGIN = "computed kill margin exceeds the
growth bar"`; `duplicate-codex-prefix-branch-lt1qh6` sets an explicit ~0.090/day bar and
**sweeps** its potencies, stating in its own docstring that they are *"illustrative placeholders
swept across ranges"*. Both decide on a model. This platform had been answering "not measured in
a dog", which invariant 7 never required: the bar is *"real data **OR a rigorous model**"*, and
`Grade.DERIVED` describes the **inputs**, not the conclusion.

`canine_onc.escape.model_closure` (new) implements the criterion for the seven diseases with a
matched treated/untreated median-survival anchor in `ANCHORED_SURVIVAL`:

- **A finite treated median can never clear the bar.** Inverting the pair gives
  `margin = -ln(10)·L/T_t`, negative at every value of the unmeasured lethal-expansion
  parameter `L`, swept 2–6 logs. The sweep is unanimous because `L` does not enter the sign.
  A reported finite MST is therefore **positive evidence of an open route**, not absence of
  evidence — which is the HS branch's numerical result derived in general.
- **The fold-shortfall is parameter-free**: `g/k = T_t/(T_t - T_b)`, in which `L` cancels.
  Myeloma 1.12x, histiocytic sarcoma 1.39x, osteosarcoma 1.73x, MCT 2.74x, urothelial 3.55x,
  nasal 3.68x. All seven sweeps `ROBUSTLY_OPEN`, 0 of 2002 samples clearing.
- **The model refuses where the inputs cannot carry it.** A censored treated median is a lower
  bound and cannot fix a finite growth rate. Exactly one disease is flagged —
  hepatocellular carcinoma after lobectomy — which is independently the one disease holding a
  genuine CLOSED local-control cell. The boundary reproducing itself is a consistency check,
  and a test asserts it.

**Cross-check (independent derivations, no shared inputs):** the HS branch prices agents against
a derived bar and gets **-0.049/day** (parenchyma) / **-0.036/day** (CSF); this module inverts
measured survivals and gets **-0.087/day**. Same sign, same order. A test asserts the bracket.

**Scope caveat, stated in the module docstring:** the inversion prices a **whole program**. It
says nothing about which route carries the shortfall — it bounds the conjunction, not the
terms — so it is surfaced at ledger level (inside the per-disease record the explorer headline
is built from, deliberately not in a side list: report 033 found the HSA branch's headline
dropping exactly this kind of condition) and attached to **no route cell**.

## Lymphoma branch — the third verification, recorded

Reports 032 and 033 read the histiocytic-sarcoma and hemangiosarcoma reference branches at
their tips and recorded what they found. The lymphoma branch,
`claude/duplicate-codex-prefix-branch-lt1qh6` (`492114a`), was read the same way; this records
the result so all three are on the page.

**Finding: the branch does not claim what the reconciliation table above implies it claims.**
Row 43 records it as *"every route closed by data/model/both except apoptosis-evasion (partial)
and the late drug-resistant tail (managed)"*. That is an accurate quotation of its route matrix,
and the branch's own docstring qualifies it in two ways:

- *"Growth rates, kill ceilings and immunotherapy potency are **illustrative placeholders swept
  across ranges**"* — the closures are model closures over swept inputs, not data closures.
- *"**no combination described has been given to a dog**"*.

Its own `the_gap_that_matters` states that everything which could clear the ~0.090/day bar is
*"either not yet potency-measured in a dog or carries real treatment-related mortality"*.

**Conclusion: no divergence, and no error on either side.** The branch and this platform agree
on the arithmetic and on the gap. Where they differ is in what gets written in the status
column: the branch records a swept-model closure as CLOSED and states the qualification in
prose; this platform requires the qualification to be *in* the cell, which `ClosureLedger`
enforces. Report 034 adopts the branch's **criterion** (computed margin, unknowns swept) while
keeping that stricter bookkeeping, which is why adopting it changed no verdict here.

This also means the three branches differ among themselves — HS requires a computed margin
above the bar, HSA decides on reach, lymphoma decides on a swept model with the potency
admittedly unmeasured — so "match the branches" is not a single standard. Where they conflict,
this platform follows the strictest: HS's.

## Report 035 — the non-small-molecule modalities, priced

**No ledger cell changed. Tally stays 156 OPEN / 71 PARTIAL / 23 CLOSED.**

The immune analysis existed; the **pricing** did not. `PRICED_CATALOGUE["lymphoma"]` holds 11
agents of which 10 are small molecules, so every immune and cell-therapy option lived as prose
inside an OPEN cell rather than as an arm run against the 0.090/day bar.
`canine_onc.escape.cell_therapy` models `k(t) = k_peak · 2^(−t/τ)` and gives three structural
results:

- **A.** A one-shot effector's total log-kill budget is `k_peak·τ/(ln2·ln10)` — finite.
- **B.** Required persistence scales as **(x−1)⁻²** near the bar. The one measured canine
  effector (anti-CD20 mAb, 0.099/day, PMID 38662527) sits at **1.10×**, needing an
  **11,344-day** half-life for 3 logs. Sweeping τ over 1–1000 days: **ROBUSTLY_OPEN, 0/2002**.
- **C.** Antigen-negative relapse time `ln(1/f_neg)/g` contains **neither potency nor
  persistence**. L2 is therefore not closable by a better antigen-targeted construct — which
  is what the canine CAR-T result measured (CD20-negative outgrowth, no persistence,
  PMID 41376156; CD20 exon 4–5 loss, PMID 32002286). The only closure is a second
  antigen-**independent** arm above the bar: the tandem CD19/CD20 construct, in vitro only
  (PMID 42480604).

**Abstentions are recorded, not hidden.** CAR-T, gilvetmab/c4G12, bendamustine lymphodepletion
and dCelyvir carry no canine-lymphoma potency anchor and are left unpriced with the reason
attached, in the same spirit as `regimen_margin`'s `UNPRICED` status.

## Report 036 — a designed lymphoma program, decided route by route

**This does not change the 22-disease ledger tally (156 OPEN / 71 PARTIAL / 23 CLOSED).** It
adds a *designed* program alongside the three clinical lymphoma ledgers and decides all ten
routes against the 0.090/day bar.

**Verdict: NOT DURABLE — 2 CLOSED / 4 PARTIAL / 4 OPEN**, against CHOP's 1 closed and 7 open.
Closures: L1 (efflux) and L2 (CD20 loss), both **by irrelevance** — against a non-effluxable,
antigen-independent backbone those escapes are unavailable at any magnitude. L2 follows the
precedent already set in the rabacfosadine ledger, not a new argument.

**Every non-closed route carries the figure that would close it**, enforced at construction:
suppression ≥0.50–0.92 (L3), MOMP neutralisation up to 0.95 (L4), persister kill ≥0.0284/day
(L5), backbone ≥0.225/day (L6), retained sensitivity ≥0.33 (L7), adherent fraction ≤0.63 (L8),
checkpoint relief ≥0.818 *or* a ceiling of 0.30/day (L9), plasticity floor <0.0818/day (L10).

**The cross-cutting finding.** L6, L7 and L8 all reduce to a condition on one quantity — the
antigen-independent backbone's systemic kill — at 0.225, 0.300 and 0.099/day respectively. The
binding 0.300/day sits **just above** the only published figure (verdinexor's derived 0.27/day,
contradicted by its own phase-II ORR of 37%), so no point in the swept range closes all three.
Measuring that one rate settles three routes; each single-route experiment settles one.

**L6 moved on new canine evidence.** Nimustine — a BBB-penetrant nitrosourea — with
prednisolone in two CSF-confirmed canine CNS lymphomas gave **censored** survival of >2583 d
and 1218 d (PMID 37756055), the only survival shape report 034 permits to close. Graded PARTIAL
at n=2, with the countervailing lomustine data (PMID 41495378, PMID 10499719) in the same claim.

**Two guards added after this module's own first run failed them.** `MARGIN_GUARD` rejects a
closure inside the noise of its assumed inputs — it caught L10 closing on a 0.6% margin from an
unmeasured dependency fraction. And a closure sweep may no longer contradict its route's status:
the first run graded L10 PARTIAL on a `ROBUSTLY_OPEN` sweep, which is precisely the error report
032 corrected across twelve cells, so the mapping is now a function and a contradiction raises.

## Report 037 — every in-vitro rate recalibrated against CHOP's measured durability

**Does not change the 22-disease ledger tally.** It re-decides report 036's three pivot routes
and explains the priced catalogue's longest-standing internal contradiction.

Inverting CHOP's ~176 d median PFS against the Bliss-additive sum of its four in-vitro-derived
arm kills (0.52/day) and the 0.090/day bar gives `eta = g*PFS/(k_add*T_ind)` = **0.229** at a
19-week induction. In-vitro rates therefore overstate **delivered** kill ~4.4×, and
verdinexor's 0.27/day delivers **0.062/day — sub-bar**. That is what an ORR of 37% with
non-durable responses looks like, so the conflict the catalogue could only annotate
(*"DISAGREES with measured clinical durability"*) is now explained.

Two further structural results:

- Substituting `eta` into the depth expression cancels `k_add` **and** `eta`, leaving
  `depth = g*(PFS - T)/ln(10)` — the bar, the PFS and the induction duration, with **no agent
  potency in it at all**.
- Two independent constraints bracket the induction from both sides: `eta <= 1` forces
  `T >= 30.5 d`, and achieving a complete remission's depth forces `T <= 99.2 d` at 3 logs. The
  kill must be delivered **early**, which is how CHOP is actually given — the calibration
  reproducing that unprompted is a check on the method.

**Re-deciding the three pivot routes** (designed-program additive sum 0.64/day):

| Route | Threshold | Verdict |
|---|---|---|
| L8 niche | 0.099/day | **CLOSED** at every admissible `eta`, and no longer dependent on the unmeasured adherent fraction report 036 rested it on |
| L6 CNS | 0.225/day | **CLOSED iff CHOP reaches ≥4 logs of remission depth** — converting an unmeasured penetration into one readable number, which MRD (PMID 42847792) can read |
| L7 subclone | 0.300/day | **PARTIAL at every `eta`** |

**The honest headline:** the additive argument was the last remaining route to L7's binding
threshold, and calibrating it against CHOP's own durability closed that route off. No
combination of currently priced canine agents delivers 0.300/day. The calibration was built to
settle the question either way, and it went against closure on the route that matters most.

## Report 039 — scheduling is not a substitute for potency

Cycling and MRD-guided interception were the two remaining levers that needed **no new
measurement**. Both are now closed off as routes to closure, rigorously rather than by
assertion.

- **Result 1.** One on/off cycle changes log-burden by `[(k-g)*T_on + g*T_off]/ln(10)`, linear
  in cycle count, so cycling ratchets only if that is negative. For a sub-bar program it is
  positive at **every** duty cycle (asserted across on-times 7–300 d, off-times 0–168 d), so no
  schedule gains depth and the nadir is bounded by one cycle. This generalises report 034: a
  finite median survival implies a negative margin, and a negative margin implies no schedule
  rescues it.
- **Result 2.** The measured 42–168 d canine MRD lead time (PMID 42847792) converts to
  **1.64–6.57 logs** below clinical burden — a large, genuinely measured advantage that shifts
  the trajectory down **without changing its slope**. It buys time, not closure.
  `logs_below_clinical` takes no kill argument, which is the result encoded in the signature.
- **Result 3, and the better number.** Burden closes a route in exactly one way: fewer than one
  cell remains. Reported as a **count**, never an extinction probability (invariant 7 forbids
  odds). Inverting it gives `k >= g + log10(N0*f)*ln(10)/T_on` = **0.402/day** at 10¹¹ cells and
  a 70-day on-time, which **supersedes report 036's 0.300/day**: that came from a *rate*
  comparison and says nothing about finishing the clone; this comes from a count and is what
  eradication costs. A test asserts the count threshold exceeds the rate threshold.

The designed program is PARTIAL against it: **ROBUSTLY_OPEN (0/2002)** at the calibrated
mid-case of 0.196/day, short by 6.3 logs, but reaching eradication at the top of report 037's
delivery bracket. So the route turns on the same single delivery-efficiency measurement.

**This is a negative result and it is first-class output.** The remaining routes cannot be
closed by cleverness about schedule; a potency measurement is genuinely required.

## Report 040 — stratum scope, and the transfer that was being declined

Two of the four open lymphoma routes were blocked by this platform, not by the biology.

**Scope is now expressible.** `Provenance` carries `scope` ∈ {population, stratum, individual}
with `scope_fraction` and `scope_basis`, validated so a stratum claim must name its fraction and
basis and a non-stratum claim is refused one. `is_population_wide` is false on a stratum claim, so
it cannot be quoted as the disease-level verdict — the overstatement report 032 had to correct
twelve times is now prevented by construction. `personalization.scope_is_expressible()` returns
`True`; every pre-040 claim defaults to `population`, so nothing on record changed meaning.

**L4, re-decided by distribution and split by lineage.** Fit a log-normal
(`σ² = ln(1+(s/m)²)`, `μ = ln m − σ²/2`) *and* a gamma (`k=(m/s)²`, `θ=s²/m`) to the published
two-moment canine venetoclax summary, and claim a stratum only where both agree. Run on **both
lineages of the same study** (PMID 36433867):

| lineage | published | median | mean/median | log-normal | gamma | agree |
|---|---|---|---|---|---|---|
| B (non-indolent) | 288 ± 700 µM | 109.6 µM | 2.6× | 0.0004–0.0425 | 0.3062–0.4518 | **no (840×)** |
| T | 0.023 ± 0.018 µM | 0.0181 µM | 1.3× | 1.000 | 1.000 | **yes** |

- **T-lineage: CLOSED, stratum-scoped.** 1–10 µM sits 55–552× above the median; robust by more
  than two further logs (still closes at 0.0036 µM). Graded `DERIVED`, fraction recorded at the
  floor of an assumed 20–40% share, which enters no closure test.
  `identifiability.T_CELL_OPPORTUNITY` identified this parameter and recorded that acting on it
  needed a disease universe the platform lacks; the scope axis supplies the third option.
  **Credit is that module's.**
- **B-lineage: OPEN.** A gamma of shape 0.169 piles mass at zero and the log-normal does not:
  two moments do not pin the left tail, and the left tail *is* the stratum. A negative result
  about the **publication** — the 18 per-dog EC₅₀ values settle it and no modelling replaces them.
- **No human potency is imported.** Nanomolar human venetoclax against a measured canine 288 µM
  mean would be substituting a foreign number for a **contrary native** one (invariant 2).
- **The T closure does not move the designed program**, which is B-lineage (anti-CD20 arm,
  L2 = CD20 loss). Borrowing it across strata is what invariant 7 forbids.

**L5: OPEN → PARTIAL.** Nitrosoureas are cell-cycle **nonspecific** (adducts and interstrand
crosslinks regardless of phase — the reason they are the alkylators of choice in low-growth-fraction
human intracranial tumours). Transferred as a bound, 0.10–0.50 of cycling kill, direction written
down, graded `TRANSFERRED`: `kp` = 0.0150–0.0750/day against a 0.0284/day requirement →
`PARAMETER_SENSITIVE` → **PARTIAL**, pivoting on whether the quiescent:cycling ratio exceeds
**0.189**. Legitimate because **no canine number for that quantity exists at all** — the transfer
fills a void rather than contradicting a native value. That is the boundary: *extrapolate where
there is no data* and *overwrite data you dislike* are different operations.

**A false negative caught in this work.** The gamma CDF's series expansion returns 0 beyond
`x = k+1` (the `exp(−x)` factor underflows while the sum diverges), which produced a spurious
"sensitive fraction 0.0000" at 10 µM on the first T-lineage run. Replaced with the standard
series/continued-fraction split and verified against the exponential closed form at shape 1.
A numerical bug in a closure test is **not** symmetric in its consequences.

**Designed program after 040: 2 CLOSED / 5 PARTIAL / 3 OPEN — verdict unchanged, NOT DURABLE.**

## Report 041 — three open routes, one number

The three routes report 040 left OPEN in lymphoma are not three problems. L4, L7 and L9 are all
decided by **the per-day kill an antigen-directed cellular effector delivers in a dog**.

- **L4 by irrelevance** — granzyme B cleaves caspase-3 and BID directly and complement MAC is
  lytic, so neither traverses the MOMP block a BCL2-high clone raises. Same pattern as L1/L2.
- **L7 by mechanism independence** — the 187-dog measured cross-resistance (PMID 38961691) is to
  CCNU / L-asparaginase-prednisone / rabacfosadine. Applying it to an effector would transfer a
  measured **negative** outside the mechanism it was measured in.
- **L9 by raising the ceiling** — not by relieving the checkpoint, which report 035 showed is
  hopeless at 1.10× the bar (persistence requirement scales as `(x−1)⁻²`).

`k = g + logs·ln(10)/T`, CR depth swept 2–4 logs (never measured in dogs), time to CR swept
30–90 d (90 d anchored to a 260-patient real-world cohort, PMID 35850429; **30 d assumed**):

```
transferred kill    0.1412 – 0.3970 /day   =  1.57× – 4.41× the bar
measured canine mAb                           1.10× the bar      (PMID 38662527)
persistence for 3 logs   28 – 449 d   vs   11,344 d at 1.10×
```

| route | threshold | source of the threshold | verdict |
|---|---|---|---|
| L4 | ≥ 0.1980/day | bar + 10% guard ÷ worst MOMP retention (0.50) | PARTIAL |
| L9 | ≥ 0.1800/day | **read out of `immune_dynamics`** — relief hits zero at `kmax = g + bar`; report 035's prose "0.30/day" was loose | PARTIAL |
| L7 | antigen retention | report 035 result C: `t_return = ln(1/f_neg)/g`, no potency term | PARTIAL |

L4's threshold is **higher** than L9's, because L4 is charged the worst MOMP discount *and* the
margin guard — apoptosis resistance is the harder of the two, inverting the earlier ranking.

**Admissible because no canine CAR-T potency exists** (the transfer fills a void) and the one
measured canine effector is a different modality, so nothing native is overwritten — the exact
converse of report 040's refused venetoclax transfer.

**Nothing closes**, and the guard is in the type: `EffectorTransfer.__post_init__` raises on
`CLOSED`, `_status_capped_at_partial` maps `ROBUSTLY_CLOSED` → `PARTIAL`. A ceiling transfer
establishes *"closes IF a canine construct matches an optimised human product"* — a conditional.

```
designed program            2 CLOSED / 5 PARTIAL / 3 OPEN   NOT DURABLE   (open: L4, L7, L9)
+ cellular effector arm     2 CLOSED / 8 PARTIAL / 0 OPEN   NOT DURABLE   (open: none)
```

**No route in canine lymphoma is left OPEN — and the conjunction still fails.** PARTIAL is not
CLOSED, and a dog is not treated under "some conditions." The remaining openness has been
converted from *unmeasured* into *one measurement*: a canine dose-finding study of a tandem
CD19/CD20 effector with a **log-burden** readout reports the delivered kill, the persistence and
the antigen-negative fraction together.

## Report 042 — mechanistic sub-models in place of swept placeholders

Every remaining PARTIAL route was PARTIAL for one structural reason: its verdict rested on a
parameter **swept log-uniformly**, and a sweep wide enough to contain the truth is wide enough to
straddle the threshold. Two of those parameters are mechanistically determined, and both are now
modelled.

**L7 — mutation supply, not a swept fraction.** `f_neg` is the frequency of a pre-existing variant
in a population that grew by division, so Luria–Delbrück fixes it (a **named external model**, as
invariant 7 requires), with the Lea–Coulson median and the two-step form
`N·mu_a·mu_b·ln(N)²/2` for dual loss, feeding report 039's last-cell **count**:

| design | escape founders at 1e12 cells, `mu` 1e−7 → 1e−6 | clone exists throughout? |
|---|---|---|
| single-antigen effector alone | 2.76e6 – 2.76e7 | yes |
| tandem CD19/CD20 alone | 3.82 – 382 | yes |
| single-antigen + backbone | 8.29e4 – 8.29e5 | yes |
| **tandem + backbone** | **0.11 – 11.4** | **no** |

Only the **combination** empties the pool. Closed-form pivot **`mu = 2.955e−7` per division**; the
sweep collapsed from five logs to one, and the pivot sits inside it → PARTIAL.

**The move that would have closed it is forbidden by measurement.** Multiplying the backbone arms'
resistant fractions as if independent would drive the founder count below one everywhere — but in
187 dogs the post-CHOP tail is cross-resistant across CCNU, L-asparaginase/prednisone *and*
rabacfosadine (PMID 38961691). What stands between L7 and closure is a canine result that says no,
not an absent model.

**L6 — a closed form in place of three inconsistent guesses** (0.40 in the L6 decision, ~0.50 for a
CNS-penetrant nitrosourea, ~0.40 for a glucocorticoid, none derived). Brain mass balance integrated
`0 → ∞`:

```
φ = 1 / (1 + k_dec·τ_eq),   τ_eq = V_b/PS
φ = 0.194 – 0.994     (τ_eq 1–60 min, chemical t½ 10–120 min)
required φ = 0.333 at the backbone sweep top, 1.000 at its floor
pivot: equilibration slower than 28.9 min fails at the sweep top
```

Three consequences an assumed fraction hides: spontaneous decomposition does **not** cancel between
compartments (drug entering brain decomposes there before the gradient equilibrates); lipophilicity
enters only through `τ_eq`; **efflux, not polarity, is the thing to ask about**. The derived bracket
*contains* 0.40 and 0.50. Still PARTIAL because `φ` is a **ceiling** and because the requirement is
1.000 at the sweep floor — **L6 is a backbone question wearing a barrier's clothing**, which report
036 found from route structure and this model confirms from kinetics.

**Status unchanged: 2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE.** What changed is the kind of thing
each PARTIAL rests on.

**The general conclusion of reports 034–042:** modelling converts unknowns into measurable
quantities with units; it cannot manufacture measurements. Every route that moved did so because a
model *determined* a parameter. Every route that did not is one where the parameter is **empirical**
and no mechanism fixes it. Five experiments retire the five remaining pivots — a canine fluctuation
assay (L7, 2.955e−7/division), a brain:plasma unbound AUC ratio (L6, τ_eq 28.9 min), a
cellular-effector dose-finding study with a **log-burden** readout (L4/L9, 0.198 and 0.180/day), a
quiescent-vs-cycling cytotoxicity assay (L5, ratio 0.189), and flow cytometry for the
stroma-contacted fraction (L8, ~0.63).

## Report 043 — the whole program simulated: the conjunction closes under two named conditions

The previous twelve reports asked the ten routes **one at a time** with unanimity sweeps — a method
that cannot return a closure when a range is wide, and that answers a question nobody is treated by.
A dog has one tumour whose cells carry **combinations** of traits. This simulates that: five binary
traits × two compartments = **64 states**, L4 applied as a multiplier on the MOMP-dependent arms.
Linear within each trait combination, so the solution is a **closed-form 2×2 matrix exponential** —
no integrator, no tolerance (checked against `scipy.linalg.expm` to 1e−9).

**A false negative caught in the first run:** a deterministic ODE exponentiated a **0.086-cell**
founder into 4.4e4 cells — the last-cell fallacy run *backwards*. States below one expected founder
are no longer instantiated; 32 of 64 then have no founder, and the residual falls to 182 cells.

**The effector is what makes the program work at all** (180 d, N₀ = 1e11):

| program | residual | eradicated |
|---|---|---|
| no cellular effector | **3.88e11** (above the starting burden) | no |
| + effector at bracket floor (0.141/day) | **182 cells** | no |
| + effector at bracket top (0.397/day) | 1.8e−14 | **yes** |

**The residue is one corner:** CNS × chemo-resistant × adherent — **L6 × L7 × L8** — at a net
−0.0228/day, reached only by the trafficking effector. Negative, so that corner is a **duration**
problem, the first route in thirteen reports to reduce to a variable a clinician controls.

**The program has a hole: 16 of 64 states have a kill of exactly `0.0000/day`.** Every chemotherapy
arm falls *together* to the measured cross-resistant tail (PMID 38961691 forbids independence) and
both antigen arms fall *together* to antigen loss. A zero-kill state grows at the full bar forever,
so **no duration, potency or schedule reaches it** — which is why the worst-case residual *grows*
with treatment time. Filling it needs an arm that is neither chemotherapeutic nor antigen-directed.

**Whether the hole is occupied is report 042's closed-form pivot**, `mu = 2.955e−7`. Ensemble of 256
draws over every uncertain parameter, effector at its pessimistic floor:

| `mu` | 180 d | 360 d | 720 d | 1440 d |
|---|---|---|---|---|
| full range 1e−7 – 1e−6 | 9/256 | 115/256 | 230/256 | 230/256 — **never all** |
| below pivot 1e−8 – 1e−7 | 9/256 | 121/256 | **256/256 ERADICATED_IN_ALL** | — |

**The conjunction closes, as a cell count, iff (1) the dual-antigen-negative chemo-resistant founder
pool is empty and (2) therapy runs ≈720 days at the pessimistic effector price** — 180 days at its
bracket top. Above the pivot, condition (2) is irrelevant and longer therapy is worse.
**Potency and duration do not substitute for founder absence.**

This **corrects** reports 034–042's closing statement. It is not "five experiments retire five
pivots": **one** measurement — the per-division antigen-loss rate — gates the entire conjunction, and
the other four only set the required duration. The per-route ledgers are deliberately not rewritten
(still 2 CLOSED / 8 PARTIAL / 0 OPEN): a simulation of a conjunction is a different claim from ten
route verdicts.

## Report 044 — the orthogonal (oncolytic) arm closes the 64-state hole structurally

`program_simulation.oncolytic_arm()` adds an eighth arm priced from PMID:36600663 (MEASURED
canine, 2/7 responders, **high-grade glioma** — a disease transfer, TRANSFERRED, no direction
claimed). It is the only arm in the table defeated by neither chemo-resistance nor antigen loss,
so it fills all 16 zero-kill states of report 043: `missing_arm()` returns `n_untouched = 0`.

`simulated_route_status()` adds the per-route readout the analytic ledgers cannot express. Under
the sub-bar reading of the same measurement it reports five routes OPEN-BY-SIMULATION — which is
**one** surviving state carrying five traits, not five independent failures. Under the above-bar
reading all routes read CLOSED-BY-SIMULATION and the ensemble eradicates 256/256 by 365 d.

`deepest_state_requirement()` reports the limit honestly: 14 of 64 states stay sub-bar even on
the generous reading, and the orthogonal arm needs **0.2250/day** (bar ÷ 0.40 retention,
invariant to the reading) for all 64 to clear it on potency. The generous reading's eradication
rests on the last-cell **count** of report 039, not on potency, and is labelled as such.

Analytic per-route ledgers are **unchanged** and remain the governing record
(2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE). The simulation readout is reported alongside them,
never in place of them: it answers "is this escape traversed when the whole program runs", which
is a different question from "can this route be closed on its own evidence".

## Report 045 — radiotherapy as the second orthogonal arm; closure becomes a disjunction

`radiation_orthogonality` prices low-dose-rate half-body radiotherapy from PMID:42525883 —
**canine multicentric lymphoma itself**, so no disease transfer is needed. It is orthogonal to
both hole-forming traits mechanically (P-gp does not transport photons; no antigen is addressed;
the measured cross-resistant tail was measured across drugs only), and its penalties are priced
rather than waved past (MOMP-dependent interphase death, OER-based hypoxic protection at 1/3
adherent retention, CNS relief only from the cranial field).

It is modelled as **depth, not rate**: priced as a rate it spans 92×, the width being the
unmeasured delivery window. `rate_framing_is_an_artifact()` records that, and the corollary — a
one-time depth increment cannot close a positive-net-rate state.

`closure_condition()` therefore reports a **disjunction**: rate closure (orthogonal kill ≥
0.090/day) OR founder closure (depth ≥ log₁₀ of the founder pool). At published point estimates
the conservative oncolytic reading closes by founder count (11.45 → 0.29 cells); the generous
reading closes by rate even at radiation's CI floor. Only "conservative + CI-floor" closes by
neither, and that is the exact signature of all five survivors in the 1024-draw ensemble
(burden 3.8e11–9.9e11, depth 0.599–0.804 logs).

**Discrepancy against the carried branch figures** is recorded in `CARRIED_CLAIM_NOT_VERIFIED`:
the "39% vs 8.7% at 2y; 18% vs 4.4% at 5y" carried into `lymphoma_escapes` is not in the
published abstract. Nothing in this module depends on it.

Analytic per-route ledgers remain unchanged and governing (2 CLOSED / 8 PARTIAL / 0 OPEN).

## Report 046 — valency closes the founder route unconditionally; two ledgers kept apart

`valency_closure` generalises report 042's two-step count to `N·Πμ·ln(N)^k/k!`. Each added
specificity divides the founder pool by ~μ·ln(N)/k. A **trivalent** construct's pool does not
reach one cell until 1.41e15 cells, against a ~3e13 physical ceiling for a 30 kg dog — so unlike
every earlier closure, the pivot lies **outside the achievable range**, and the sweep at the
ceiling is ROBUSTLY_CLOSED 2002/2002 (valency 2 is ROBUSTLY_OPEN 0/2002). It is equivalent to a
bivalent μ of 3.035e-9, which is 97× below report 043's gating pivot.

With the **conservative, sub-bar** oncolytic reading the 64-state ensemble is ERADICATED_IN_ALL
at 1024 draws × 4 seeds (365 d with radiotherapy; 420 d without), and the per-route readout
returns CLOSED-BY-SIMULATION on all ten routes.

**Two ledgers, kept apart.** The obtainable-program ledger is UNCHANGED and governing —
2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE — with a regression test pinning all three tuples.
`designed_program_route_basis()` gives per-route grounds for the designed trivalent program and
is deliberately not a `ClosureLedger`. The gap between them is an **engineering** one: no
trivalent canine construct has been reported. `independence_is_the_load_bearing_assumption()`
names what would break it and what each failure mode's remedy is.

## Report 047 — L4, L7 and L9 are one coupled requirement, and an argument is retracted

`momp_independence` shows the three OPEN routes are gated by one measured lesion: TP53 loss at
25.6% founder frequency (PMID:39922874). A TP53-null cell is apoptosis-resistant (L4), resistant
to the apoptotic fraction of every DNA-damaging backbone agent (L7 — hence the cross-resistant
tail spanning three drug classes together, PMID:38961691), and blunts an antibody-dependent
effector (L9). Three requirements become one: the MOMP-independent fraction of program kill, which
must reach `bar / total kill` = 0.333 at the top of the backbone sweep.

**An argument is retracted.** Radiation does NOT close L7 by irrelevance. Efflux is orthogonal to
radiation (P-gp does not transport photons); apoptosis resistance is not, because interphase death
runs through p53 → BAX/BAK, the node the DNA-damaging drugs share.
`why_radiation_does_not_close_l7_by_irrelevance()` records this. The potency side of the ledger is
**harder** after this report.

On potency the requirement is unmet: `obtainable_momp_independent_kill()` is 0.0/day. On count it
closes — `coupled_state_founder_count()` gives 5.67e-6 founders at valency 3 (5.2 orders below one
cell) versus 0.6157 at valency 2 (only 0.2 orders, marginal). Under a **near-total MOMP block**
(0.01–0.30) the trivalent program is ERADICATED_IN_ALL 1024/1024 × 3 seeds at 450 d with the
sub-bar oncolytic and no radiotherapy: the block does not change the answer because the closure
never rested on apoptotic competence.

Obtainable-program ledger unchanged and governing: 2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE.

## Report 048 — the designed program's ledger closes 10/10, adjudicated by ClosureLedger

`designed_lymphoma_ledger` corrects an error in reports 044–047: those declined to write their
closures into a ledger because the closing arms are unlicensed, but invariant 7's bar is
*evidence* ("real data OR a rigorous model"), and `evidence.py` says "not demonstrated in dogs" is
not a gap on its own. Availability is a translational fact, not an evidence grade.

Each route's `Claim` is written with its true grade and `RouteClosure` is allowed to refuse. It
refuses nothing: **CLOSED, 10/10, zero OPEN, zero PARTIAL** — two routes on MEASURED canine
evidence (L5 PMID:42525883, L6 PMID:36600663), one on a written-direction TRANSFER (L4), seven on
rigorous models over measured inputs. A test proves the guard is live by offering an ASSUMED claim
and catching the refusal.

`shared_assumption_audit()` is the counterweight: **6 distinct assumptions, not 10 confirmations.**
L2, L4 and L7 all rest on locus independence and fail together if it does. One experiment —
sequencing antigen loci in dogs relapsing after a *bivalent* construct — tests all three.

Both ledgers are kept. `lymphoma_closure_program` (obtainable, today) remains **2 CLOSED /
8 PARTIAL / 0 OPEN, NOT DURABLE** and governing, regression-tested. They answer different
questions and neither replaces the other.

## Report 049 — the obtainable program gains the radiotherapy arm; L6 closes

`obtainable_with_radiotherapy` adds low-dose-rate half-body radiotherapy (PMID:42525883 — 75 dogs,
canine multicentric lymphoma, obtainable today) to the obtainable arm list, which was assembled
before report 045 identified it. The result is differentiated:

- **L6 PARTIAL → CLOSED.** The pivot requiring 0.225/day systemic kill at φ = 0.40 existed only
  because a *drug* must cross the blood–brain barrier. An external beam deposits dose wherever the
  field is placed; the cranial half-body field encompasses the neuraxis. The trial corroborates
  that field placement is operative — delaying the caudal field worsened PFS and OS.
- **L8 is WORSENED.** The oxygen enhancement ratio protects hypoxic niche cells 2–3×, so this arm
  widens the protected/unprotected gap. A guard refuses to record a worsened route as CLOSED.
- **L5 helps, stays PARTIAL** (989/2002): nitrosourea 1.17–5.86 logs plus radiotherapy 0.350 logs
  at its least favourable pairing, against 3 logs required. Depth-dependent.
- L3 helps only via the MOMP-independent fraction; L10 neutral.

**Obtainable + radiotherapy: 3 CLOSED (L1, L2, L6) / 4 PARTIAL / 3 OPEN. NOT DURABLE.**
`lymphoma_closure_program` is untouched and still returns 2 CLOSED / 8 PARTIAL / 0 OPEN for the
arm list it prices; this module prices a different arm list.

### Report 050 — anti-CD20 depletion pharmacodynamics (lymphoma L9)

`canine_onc.escape.antibody_pharmacodynamics` re-prices the caninized anti-CD20 arm
from the **pharmacodynamic** readout of PMID:38662527 (42 dogs, canine B-cell
lymphoma) rather than its response rate. Measured CD21+ depletion to 0.04 of baseline
at day 7 and 0.01 at day 21 inverts to **0.4598/day** and **0.2193/day** — 5.11× and
2.44× the `LYMPHOMA_BAR_PER_DAY` of 0.090, and 4.6×/2.2× the 0.099/day figure report
041 carried.

Both exceed report 041's no-relief ceiling `g + bar = 0.180/day`, so L9's required
checkpoint relief falls from **0.818 to zero**: the requirement is removed, not met.
`sweep_l9_on_measured_depletion()` returns **ROBUSTLY_CLOSED, 2002/2002**.

Graded `TRANSFERRED` with `transfer_direction` naming the blood→node compartment
transfer as a **CEILING, not a floor**; the doxorubicin co-administration is disclosed
in the provenance note.

L4 and L7 move **OPEN → PARTIAL** (not CLOSED): complement-dependent cytotoxicity is
MOMP-independent lytic kill from an obtainable arm, but the required CDC share
(0.196–0.410) is unmeasured in dogs and would be an ASSUMED grade.

**Obtainable lymphoma program after this report:** CLOSED `L1, L2, L6, L9`; PARTIAL
`L3, L4, L5, L7, L8, L10`; **OPEN: none**; verdict **NOT DURABLE** (a conjunction needs
every route CLOSED). `lymphoma_closure_program.program_closure_summary()` is unchanged
at 2 CLOSED / 8 PARTIAL / 0 OPEN for the arm list it prices, pinned by regression test.

### Report 051 — governing lymphoma ledger: L9 CLOSED, L4/L7 CDC closure rejected

`lymphoma_closure_program.program_closure_summary()` now returns **CLOSED `L1, L2, L9`;
PARTIAL `L3, L5, L6, L8, L10`; OPEN `L4, L7`; NOT DURABLE** (was 2 / 5 / 3).

**L9 CLOSED.** `_decide_l9` priced the caninized anti-CD20 arm at 0.099/day, the response-rate
reading of PMID 38662527. The same study reports CD21+ depletion to 0.04 of baseline by day 7
and 0.01 by day 21, i.e. 0.4598/day and 0.2193/day. Both exceed `g + bar = 0.180/day`, so
required checkpoint relief falls from 0.818 to zero and the sweep over the measured envelope is
ROBUSTLY_CLOSED. A data-extraction correction, not a new arm.

**L4/L7 CDC closure REJECTED** (retracts part of report 050). CDC is MOMP-independent but
antigen-DEPENDENT; `antigen_loss_defeats_cdc_closure()` shows the TP53-null-and-CD20-negative
and cross-resistant-and-CD20-negative states are populated at **every** swept corner
(5.90 / 0.69 founders at the most favourable, 3.5e6 / 4.2e5 at presenting burden). CD20 loss is
measured in dogs (PMID 41376156, PMID 32002286). Recorded as a negative result; the mechanism is
retained as `candidate_mechanism` on L4 and as `REJECTED closure` notes on both.

**Two couplings fixed.** L2's "exactly the same rate" phrasing is corrected to name the
antigen-independent backbone (closure unchanged). `effector_transfer._not_a_downgrade` stops an
added arm from overwriting a CLOSED base status with a ceiling-capped PARTIAL.

**Requirement for L4/L7, unchanged:** MOMP-independent, drug-resistance-independent kill at
>= 0.090/day from an **antigen-independent** arm.

### Report 052 — antigen-independent stack (lymphoma L4, L7)

`canine_onc.escape.antigen_independent_stack` applies all three constraints an L4/L7-closing arm
must satisfy at once -- MOMP-independent (report 047), drug-resistance-independent
(PMID 38961691), antigen-independent (report 051) -- and finds exactly two obtainable arms
surviving: oncolytic adenoviral lysis and the mitotic-catastrophe fraction of half-body
radiotherapy. Excluded arms are retained with reasons (anti-CD20 CDC: antigen-dependent;
radiation interphase apoptosis: MOMP-dependent; L-asparaginase: measured negative, PMID 32064697;
BH3-mimetic: acts at MOMP rather than bypassing it).

**Correction to report 047:** `obtainable_momp_independent_kill()` returned 0.0 only because the
oncolytic entry was flagged `obtainable: False` for want of a licence -- the criterion error
report 048 named and report 049 had already corrected for HBRT. It now returns **0.0255/day**,
28% of the bar. No magnitude changed.

**Requirement:** required mitotic-catastrophe fraction = (0.090 - 0.0255) / r_radiation, i.e.
**0.073** at the top of report 045's rate bracket and **6.71** (impossible) at the bottom.
`sweep_stack_closes()` returns PARAMETER_SENSITIVE even at the favourable end.

**L4 and L7 remain OPEN**, now with a single named threshold rather than an unspecified gap.
Governing lymphoma ledger unchanged: 3 CLOSED / 5 PARTIAL / 2 OPEN, NOT DURABLE.

### Report 053 — L4 requirement corrected; prednisolone refuted (lymphoma)

`canine_onc.escape.p53_independent_induction` corrects report 047's framing of L4 from
"MOMP-independent kill" to **p53-INDEPENDENT induction**. The route is TP53 loss; a TP53-null
cell is not MOMP-blocked, since TP53 loss removes transcriptional BAX/PUMA/NOXA induction without
deleting BAX/BAK or closing the pore, so any p53-independent BH3-only induction still executes
MOMP in it. MOMP-independence is sufficient, not necessary. L7 and L9 are unaffected.

The widened class has four members and **none clears the bar**: the glucocorticoid axis
(measured negative, below), complement-dependent cytotoxicity (refuted in report 051), the
oncolytic arm (0.0255/day, 28% of bar), and the BH3-mimetic (the one undecided candidate).

**Prednisolone is now a measured canine negative.** The Canine Lymphoma Steroid Only trial --
prospective, 15 institutions, 109 previously untreated dogs, prednisone monotherapy -- reports
median overall survival **50 days (95% CI 41-59)**, PMID 34125606. A finite median survival means
burden reached a lethal threshold on treatment, so the net rate stayed positive and the kill is
strictly below 0.090/day. The bound needs no inversion, no untreated baseline and no assumed
lethal-burden log count, and the module deliberately refuses to convert 50 days into a per-day
rate. `survival_margin.survival_margin_status` already encodes the same guard.

**L4 remains OPEN**, with two of three candidate mechanisms now carrying measured canine
refutations rather than silence. Governing ledger unchanged: 3 CLOSED / 5 PARTIAL / 2 OPEN.

### Report 054 — L4 non-identifiability (lymphoma)

`canine_onc.escape.l4_identifiability` computes what the repository had only asserted. The 18
per-dog canine venetoclax EC50 values behind L4's one surviving candidate were published as a
mean of 288 uM and an SD of 700 over 18 dogs (PMID 36433867). Enumerating every non-negative
configuration consistent with those moments gives a feasible sensitive fraction of
**[0.000, 0.833]**, FLAT across thresholds from the canine T-cell EC50 of 0.023 uM up to 10 uM.
Zero is always feasible: 17 values at 123 uM and one at 3093 uM reproduce the moments exactly
with no sensitive dog. The route closes near the top of the interval and fails near the bottom,
so the published data is consistent with both.

Verdict **NON-IDENTIFIABLE** in the sense `identifiability` defines -- the observable cannot
recover the parameter however much more of it is collected -- which is strictly stronger than a
data gap. The sufficient experiment is named exactly: the release of 18 already-measured values,
not a trial and not a new assay. Independently tightens the 0-85.5% figure carried from another
branch to 15/18 = 0.833. A second ambiguity (sample SD vs standard error; as SEM the interval
widens to [0.000, 0.944]) is recorded without changing the verdict.

**L4 remains OPEN.** Governing ledger unchanged: 3 CLOSED / 5 PARTIAL / 2 OPEN, NOT DURABLE.

### Report 055 — Monte Carlo over the feasible EC50 set (lymphoma L4)

`canine_onc.escape.ec50_family_discrimination` samples the feasible set report 054 only bounded.
Three families moment-matched to the published mean 288 uM / SD 700 (PMID 36433867) and
rejection-sampled to reproduce both moments give, at a 1 uM sensitivity threshold:
lognormal median sensitive fraction **0.000** and P(majority sensitive) **0.000**; gamma **0.333**
and **0.045**; bimodal mixture **0.500** and **0.510**. Two standard unimodal families, identical
first two moments, opposite answers.

The cause is exact: CV = 700/288 = 2.43 forces gamma shape k = 1/CV^2 = 0.169, and k < 1 puts the
gamma mode AT ZERO, while the same moments put the lognormal median at 109.6 uM. No further
moment of the same 18 values separates them.

**Power result:** the families differ in mass below 1 uM by three orders of magnitude, so
`values_needed_to_discriminate` shows **three to five individual values** detect the
discriminating families at >= 0.70 confidence while the lognormal stays near zero across all 18.
The adjudicating dataset is three numbers, not eighteen. A single value does not settle the
fraction but does eliminate a family, which is what the verdict turns on.

The fraction counted is of **dogs**, not cells, so L4's verdict is intrinsically stratified and a
population-level verdict hides the stratum size a personalised program needs.

**L4 remains OPEN.** Governing ledger unchanged: 3 CLOSED / 5 PARTIAL / 2 OPEN, NOT DURABLE.

### Report 056 — L7 point-value artifact (lymphoma)

`canine_onc.escape.l7_stratification` shows `_decide_l7`'s ROBUSTLY_OPEN verdict was an artifact
of pricing retained subclone sensitivity as a constant 0.30. The cell cited PMID 38961691 for
cross-resistance; that study (187 dogs, six pooled studies) reports first-line CHOP PFI as
SIGNIFICANTLY ASSOCIATED with rescue response, PFI and survival -- an association being a
statement that the quantity varies between dogs. A constant denies exactly that, and zero spread
is the only reading under which the closeable stratum is empty.

Holding the mean at the cell's own 0.30 and allowing spread (Beta, with `k` log-uniform over the
backbone sweep), P(an individual dog closes) goes from **0.0000** at the point value to **0.0071**
(kappa=200), **0.0609** (20), **0.1317** (5) and **0.2197** (1) -- non-empty for every finite
spread. Required retained sensitivity is bar/k: 1.000 at the backbone floor, 0.333 at the top.

`sweep_l7_by_retained_sensitivity` returns PARAMETER_SENSITIVE, so **L7 moves OPEN -> PARTIAL**
with its uncovered stratum named. The stratifier is first-line CHOP PFI, observable BEFORE rescue,
which makes it a decision rule rather than a retrospective label. The spread SIZE is not
established (associations, not a distribution), so the stratum is reported as a range.

**Governing ledger: 3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4), NOT DURABLE.**

### Report 057 — cohort prevalence vs clonality (lymphoma L4, L3)

`canine_onc.escape.cohort_prevalence_vs_clonality` identifies that the 25.6% (TP53) and 58.1%
(TRAF3) frequencies the ledger carries from PMID 39922874 are **per-dog cohort prevalences** --
11/43 = 25.58% and 25/43 = 58.14%, both exact, from a 43-dog WGS cohort -- while downstream code
reads them as within-tumour cell fractions.

Combined with these being FOUNDER (clonal) lesions, the correct reading is a stratification with
opposite signs: in the ~25.6% of dogs carrying TP53 loss, ~100% of tumour cells are TP53-null, so
every MOMP-dependent arm is defeated across the whole tumour (WORSE than the ledger's 25.6%); in
the other ~74.4% the lesion is absent at diagnosis.

The non-carrier stratum is **not** closeable: de novo TP53-null founders number 460 at the most
favourable swept corner (N=1e10, mu=1e-8) and 1.4e7 at presenting burden, populated at every
corner, so protection belongs to the moment of diagnosis rather than to the program.

**L4 stays OPEN** -- repriced, not closed, and harder in the carrier stratum. Recorded as a
negative result and the fifth instance of one defect (a varying quantity priced as a single
number), the first to worsen the position. Governing ledger unchanged: 3 CLOSED / 6 PARTIAL /
1 OPEN (L4), NOT DURABLE.

### Report 058 — joint Monte Carlo over L4's feasible arm set (lymphoma L4)

`canine_onc.escape.l4_joint_feasible_set` samples the four arms that pass BOTH of L4's filters
-- p53-independent AND antigen-independent, which excludes complement-dependent cytotoxicity on
report 051's grounds -- jointly rather than one at a time, with arms sharing the mitochondrial
pore contributing their maximum rather than their sum, under three priors and both readings of
whether mitotic catastrophe shares that pore.

Between 87.4% and 99.99% of the feasible set clears the 0.090/day bar, and the conjunction fails
in all six cells. The set's floor is 0.0255/day (28% of the bar) under every prior, because the
oncolytic point is the only non-zero lower bound: the glucocorticoid's measured bound is an UPPER
one, and the BH3-mimetic and catastrophe brackets are magnitude ranges open at the bottom.

Three of the four arms have ceilings that alone exceed the 0.0645/day deficit while exactly one
has a floor, so a conjunction decided by its worst corner is not moved by finding further
high-ceilinged arms -- which explains why reports 047, 050, 052, 053 and 054 each found a
plausible arm and none changed the verdict. What closes L4 is a LOWER bound at or above
0.0645/day on any single eligible arm.

A first version of the sampler omitted the corners and an optimistic prior returned exactly
1.000; corners are now included, as robustness.sweep includes its endpoints, and no cell reaches
unanimity. The high closing share is explicitly NOT grounds for PARTIAL, which requires the bar
be met on bar-meeting evidence; the module refuses that promotion in code and in test.

**L4 stays OPEN.** Governing ledger unchanged: 3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4),
NOT DURABLE.

### Report 059 — L4's closure region from canine survival inversion (lymphoma L4)

`canine_onc.escape.l4_closure_region` reprices L4's arms by inverting measured canine medians
instead of sampling brackets open at the bottom, and SUPERSEDES report 058's optimistic share:
the closing fraction falls from 87-99.99% to about 6%. Report 058's structural finding -- that a
conjunction is decided by its worst corner, so ceilings are the wrong statistic -- survives and is
what this report acts on.

Requiring only that a glucocorticoid cannot kill at a negative rate bounds the lethal-burden depth
outright at L <= 1.954 logs, from PMID 34125606 and the bar alone, with no untreated arm and no
assumed lethal count. A fifth arm passes BOTH L4 filters: cytotoxic T cells raised by the
autologous HSPPC vaccine of PMID 24300788 (randomized, placebo-controlled, double-blinded, 19 dogs
with DLBCL, median lymphoma-specific survival 505 d vs 159 d) kill via granzyme B, which cleaves
caspase-3 directly and bypasses the pore, and the polyclonal multi-antigen response is not evaded
by the single-antigen loss that forced report 051 to exclude complement-dependent cytotoxicity.
Its magnitude is small -- a 3.18-fold survival extension is at most 0.0194/day, 22% of the bar --
because survival inverts as 1/r.

L4 closes IF AND ONLY IF the depth is at most 0.706 logs (a 5.08-fold burden rise to death) AND at
least 71.7% of glucocorticoid killing survives TP53 loss, rising to 100% at that crossover. Both
axes are bounded and the region is 6.0% of the admissible box.

**L4 stays OPEN**, now characterised by two bounded numbers with a computed boundary rather than
by an absent lower bound. Governing ledger unchanged: 3 CLOSED (L1, L2, L9) / 6 PARTIAL /
1 OPEN (L4), NOT DURABLE.

### Report 060 — phi resolved by topology transfer (lymphoma L4)

`canine_onc.escape.glucocorticoid_p53_independence` resolves the second of the two coordinates
report 059 left on L4. The share of glucocorticoid killing that survives TP53 loss is fixed at 1.0
on a TRANSFERRED claim: dexamethasone-induced thymocyte apoptosis is undiminished in p53-deficient
mice while irradiated thymocytes from the same animals are resistant (PMID 8353276), and
glucocorticoid-induced apoptosis is considerably INCREASED in p53-nullizygous mice while
radiation-induced apoptosis is reduced (PMID 10435642). So 1.0 is the conservative reading, and
the route's 0.717 requirement is met. Graded TRANSFERRED, never MEASURED, direction mouse
thymocyte -> canine B-cell lymphoma, justified in writing as a TOPOLOGY rather than a magnitude
transfer: NR3C1 and BCL2L11 are conserved in the dog, the receptor is itself the transcription
factor inducing BIM, and the finding is the ABSENCE of a p53 requirement.

The same two papers cut against the radiation arm. Radiation-induced apoptosis IS p53-dependent,
so in a TP53-null cell only mitotic catastrophe survives, giving the catastrophe fraction a derived
floor of 0.1667 from the linear-quadratic beta share at 2 Gy with alpha/beta = 10 Gy. This changes
nothing: at the bottom of report 045's rate bracket it is 0.0016/day, 1.8% of the bar. Recorded as
an honest negative and as report 058's asymmetry appearing a second time.

L4 now turns on ONE bounded number -- it closes if and only if the lethal-burden depth is at most
0.7058 logs, 36.1% of the derived 1.9543-log ceiling -- which is a measurable property of canine
lymphoma geometry rather than of any drug. **L4 stays OPEN**: a requirement that would be met if an
unpinned parameter fell in the right part of its range is not a closure. Governing ledger
unchanged: 3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4), NOT DURABLE.

### Reports 061-062 — effector completeness and the canine NK arm (lymphoma L4)

`canine_onc.escape.l4_effector_completeness` checks reports 058-060's ad-hoc arm list against a
NAMED taxonomy, as invariant 7 requires: cell_therapy.LYMPHOMA_EFFECTORS plus its documented
absences. The catalogue holds exactly ONE canine-lymphoma effector with a measured potency and it
is antigen-targeted, so none of its members passes L4's antigen-independence filter, and
immune_coupling grades canine lymphoma DISEASE_REFUTED on exactly that axis. Closing L4 without
determining the lethal-burden depth would take depth-INDEPENDENT eligible arms totalling
0.0451/day; the only candidate class passing both filters on mechanism was natural-killer
effectors, absent from the repository entirely.

`canine_onc.escape.nk_effector_arm` fills that hole with canine evidence. NK killing is via
granzyme B, which cleaves caspase-3 directly, and missing-self recognition is non-MHC-restricted,
so antigen_negative_takeover_days -- the result that kills every CAR arm here -- cannot be applied
to it. The arm is obtainable in dogs on first-in-dog trial evidence with no serious adverse events
(PMID 38631708), and canine cytotoxicity is measured at 72% at 20:1 and 98% at 40:1
(PMID 41761154), with canine CIK cells at 61.5% at 10:1 (PMID 42526683). No study reports the
assay duration, so it is swept across 1-24 h; potency is not the binding constraint at any point,
reaching 14x the bar at the least favourable reading.

The arm still does not close L4. logs_delivered is a log BUDGET while L4 requires a SUSTAINED rate,
so the arm counts only under repeat dosing, and the required canine NK persistence half-life --
0.695 days, 16.7 hours, at 21-day dosing -- is reported by no study. The persistence sweep returns
ROBUSTLY_CLOSED across 1-1000 days and is explicitly REFUSED as a closure, because the requirement
sits below that interval's floor, which is a convention rather than a canine measurement: a sweep
cannot test a bound it inherits. This is report 058's asymmetry a third time. PMID 41761154's own
metabolomics further identifies tryptophan metabolism as a mechanism of canine NK inhibition in
tumour interaction, so repeat dosing recovering the budget is contradicted by the source supplying
the potency.

**L4 stays OPEN**, with the reason shifted from "no such arm exists" to "this arm's persistence is
unmeasured and a log budget is not a sustained rate". Governing ledger unchanged: 3 CLOSED (L1, L2,
L9) / 6 PARTIAL / 1 OPEN (L4), NOT DURABLE.

### Report 063 — the canine NK trial's actual protocol (lymphoma L4)

Report 062 priced the NK arm at a 21-day interval borrowed from the CHOP cycle. The full text of
PMID 38631708 (PMC11029326) shows the trial infused on days 0 and 7 -- a 7-day interval -- with
3 ug/kg rhIL-15 after each infusion and again at 20-30 h, plus a two-week twice-daily inhaled
IL-15 regimen. Correcting it lowers L4's requirement from a 0.695-day (16.7 h) persistence
half-life to 0.232 days (5.6 h).

The trial enrolled 9 dogs autologously (melanoma n=4, OSA n=5) with no treatment-related serious
adverse events, plus a 5-dog allogeneic melanoma cohort after palliative RT, with one partial
response, one stable disease, cohort median survival 145 d and a 445-d longest survivor. That
activity is recorded and NOT used: 9 dogs, no control arm, wrong disease. The IL-15 redosing at
20-30 h is labelled design intent rather than a persistence measurement.

Decisively, no persistence half-life is reported and the authors themselves state that ongoing
knowledge gaps in canine NK immunobiology require further characterization of factors impacting in
vivo efficacy and PERSISTENCE. The gap is therefore documented by the trial that would have
measured it rather than asserted by this repository.

**L4 stays OPEN**, with its requirement now a canine NK persistence half-life of at least 5.6 hours
under the trial's own schedule. Governing ledger unchanged: 3 CLOSED (L1, L2, L9) / 6 PARTIAL /
1 OPEN (L4), NOT DURABLE.

### Report 064 — L4's residual is identifiable and unmeasured (lymphoma L4, terminal)

`canine_onc.escape.l4_residual_identifiability` performs the last available check and then
classifies L4's residuals. PMID 38631708's full text (PMC11029326) shows the trial isolated PBMCs
at SIX post-infusion timepoints for 3'-Tag-RNA-seq and reported clustering by patient rather than
by treatment timepoint, so it supplies no positive evidence of NK persistence. That is read
narrowly as absence of a detectable bulk-blood transcriptome signal rather than as evidence the
cells did not persist, since transferred NK cells traffic into tissue.

Both of L4's closure routes are then classified DIRECT on identifiability.ObservableStatus, with
empty blocking_unknowns and closure_is_computable True: the lethal-burden depth (<= 0.7058 logs,
bounded above at 1.9543) and the canine NK persistence half-life (>= 5.6 h at the trial's 7-day
schedule). This is the OPPOSITE class from report 054's venetoclax residual, which no further
collection could recover. L4 is identifiable and UNMEASURED, twice, independently; either number
alone closes it and neither is measured.

Computation on this route is finished. A simulated verdict over a single directly-measurable
parameter with no canine value equals the assumption fed to it, which invariant 1 forbids. Eight
models across reports 050-063 each narrowed the route; what remains is two numbers. **L4 stays
OPEN, reported as a negative result rather than a pending one.** Governing ledger: 3 CLOSED (L1,
L2, L9) / 6 PARTIAL / 1 OPEN (L4), NOT DURABLE.

### Report 065 — L3's flux fraction is a per-dog prevalence (lymphoma L3)

`canine_onc.escape.l3_flux_fraction_audit` finishes report 057's correction. That report found the
ledger reading PMID 39922874's TP53 (11/43) and TRAF3 (25/43) frequencies as cell fractions and
corrected only the TP53 case on L4. The TRAF3 case belongs to L3, and the error there is worse:
0.581 is passed to BypassKinetics.primary_frac, which is the share of baseline effector FLUX
carried by the inhibitor-sensitive node, so a count of dogs stands in for a fraction of signalling
flux -- three levels with no conversion between them.

Reading the lesion correctly as clonal, since it is a founder lesion, raises the required bypass
suppression from 0.9197 to 0.9500 at the worst swept gain, further above the 0.90 the closure test
allows: as in report 057 the correction makes the carrier stratum HARDER. And no point value for
this parameter is conservative, because the monotherapy floor is (1 - p) + c*p = 1 + (c - 1)*p, so
the sign of p's effect is the sign of (c - 1) -- above unit gain a larger primary share is worse,
below it better, at unit gain irrelevant. L3's existing sweep varies the gain at a FIXED p,
exploring a line through a two-dimensional space; sampled jointly, 95.2% of the (p, c) box closes
and the conjunction still fails, which is report 058's shape for report 058's reason.

**L3 stays PARTIAL** -- status unchanged, foundation corrected. The module does not claim to know
the true flux fraction, only that 0.581 has no title to be it. Governing ledger unchanged: 3 CLOSED
(L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4), NOT DURABLE.

### Report 066 — the guards executed (software verification; no ledger change)

`canine_onc.escape.closure_guard_audit` constructs eight false closures and
records what the code does. 6 refused / 2 accepted; all six named guarantees hold
(`GUARD_PROBES_EXPECTED_TO_REFUSE`, regression-tested).

Refused: CLOSED with `evidence=None`; CLOSED on `ASSUMED`; CLOSED on
`CONTRADICTED`; PARTIAL with no named open site; OPEN whose `closing_mechanism`
does not begin "none"; `RouteDecision` CLOSED against a `PARAMETER_SENSITIVE`
closure sweep.

Accepted (known holes, documented not closed): `sweep_is_closure_test=False`
disarms the cross-check; a `TRANSFERRED` claim asserting an unmeasured number
meets the bar. Corrected claim: the structural guards refuse the *lazy* false
closure; the *articulate* one is refused only by invariant 1.

Ledger unchanged and asserted unchanged in tests: lymphoma 3 CLOSED (L1, L2, L9)
/ 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.

### Report 067 — L10 audited (no ledger change)

`canine_onc.escape.l10_dependency_product`. The L10 closure test collapses to one
product once `g0` and the bar cancel: `p*(1-phi) > MARGIN_GUARD/(1+MARGIN_GUARD) =
1/11 = 0.090909`, checked against `plasticity_floor` at 35 grid points. Necessary
bounds: `phi < 10/11` whatever `p` (the live sweep's 0.99 endpoint is above it, so
the PARAMETER_SENSITIVE verdict is set by a corner `p` cannot rescue), and
`p > 1/11` even at zero plasticity. With the glutaminase arm the composite is
`p*(1 - phi*(1-s)) > 1/11`; at the assumed (0.60, 0.99) only `s > 0.1429` is
needed. Joint MC over (p, phi, s), 20,002 draws with both corners: closing fraction
0.68833 / 0.81522 / 0.85341 at `s` ceilings 0.0 / 0.5 / 1.0, PARAMETER_SENSITIVE
throughout, infimum 0.

Structural: `s` multiplies only re-routed asparagine flux, so at `p -> 0` both arms
are useless by construction (growth = 0.090000/day = the bar) and CB-839's observed
MONOTHERAPY effect (PMID 40988645) cannot be represented. Corrected model needs an
independent glutamine fraction `q`; identifiable, unreported, deliberately not
fabricated. `p` is also an ASNS stratum, not a per-cell flux share — the third
instance after reports 057 (L4) and 065 (L3).

Ledger unchanged: lymphoma 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8,
L10) / 1 OPEN (L4) → NOT DURABLE.

### Report 068 — L6 audited (no ledger change)

`canine_onc.escape.l6_pivot_bracket`. (1) `lymphoma_closure_program` imports nothing
from `cns_kinetics`, so L6's verdict reads an assumed `phi = 0.40` while the platform
holds a DERIVED bracket 0.19384–0.99426; a test asserts the import is still absent.
(2) The reported 0.225/day pivot is a point artifact — under the bracket it spans
0.0905–0.4643/day and the pessimistic corner exceeds the 0.270/day sweep top, with
17.43% of the bracket failing at that top. (3) Closure at the sweep top is exactly
`k_dec*tau_eq <= 2`, i.e. `tau_eq <= 2.8854*t_half`, so the whole swept range clears
iff `t_half >= 20.794` min — a buffer hydrolysis measurement. Joint MC over
(tau_eq, t_half, kill), 20,002 log-uniform draws with corners: 0.76787 closing,
PARAMETER_SENSITIVE, worst corner open. (4) Structural: the derivation applies
`k_dec` symmetrically because nitrosoureas decompose spontaneously, so it cannot
price prednisolone (metabolically cleared), the second agent the closing mechanism
names; corrected form `phi = (PS/V_b)/(PS/V_b + k_brain)` specified, `k_brain`
unreported in dogs, not fabricated.

Same shape as report 067: in both routes the model cannot represent one of the two
arms the closing mechanism names.

Ledger unchanged: lymphoma 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8,
L10) / 1 OPEN (L4) → NOT DURABLE.

### Report 069 — L8 audited (no ledger change)

`canine_onc.escape.l8_shielded_compartment`. Closure collapses to
`f*pi <= 1 - (1+G)/kappa`, `kappa = k/bar`. But `k*(1 - f*pi)` averages a shielded
stratum killed at `k*(1-pi)` with a free stratum killed at `k`; resolving them, the
shielded stratum clears iff `pi <= 1 - (1+G)/kappa = 0.6333` at the sweep top, a
condition independent of `f`. The sweep pins `pi = 0.99`, where the shielded stratum
is killed at 0.0027/day against 0.099/day — short by 36.7×. So the live decision froze
the governing parameter and swept the one that drops out. Joint MC over (f, pi, k),
20,002 draws with corners: averaged 0.62359 closing vs compartment-resolved 0.33292,
disagreeing in 0.29067 of draws, shielded verified never more optimistic. Takeover
(credited to `cell_therapy.antigen_negative_takeover_days`): the shielded stratum
reaches 99% of burden in 15.2 d from the quoted pivot, 34.4 d from f=0.01 — the pivot
is an initial condition, not a requirement. Also: the requirement quotes the pivot at
an implicit `pi = 1` (0.633333) while the sweep uses 0.99 (0.639731); the reported
figure is the stricter one.

L8 neither promoted (compartment reading is worse) nor demoted (`pi` unmeasured in
either direction). Third variant of the 067/068 pattern.

Ledger unchanged: lymphoma 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8,
L10) / 1 OPEN (L4) → NOT DURABLE.

### Report 070 — L5 audited (no ledger change)

`canine_onc.escape.l5_burden_scale`. The requirement `max(0, ln(10)*L/T - beta)` reads
only `beta`, `T` and `L` — `alpha` and `tau` never appear (nine combinations verified
identical at 0.028376/day). Fourth collapse: it depends on `L/T` and is linear in
`beta` with slope −1, retiring the route entirely at `beta >= 0.038376/day`. Two burden
scales for one disease: L4's DERIVED 1.9543-log ceiling (PMID 34125606) versus L5's
unjustified 3.0 logs, a 1.8918x overstatement — not corrected here, because the rival
reading (absolute burden at presentation) points the opposite way. At the derived
burden the requirement and the transferred range's bottom coincide to 1.735e-18 by
independent chains, and the sweep then closes 2001/2002 with the one failure being the
endpoint at that margin — a floating-point artifact, not a sensitivity. L5 is also the
one route omitting `MARGIN_GUARD`: with it the pivot moves 0.1000 → 0.1100 and failures
go 1 → 142 of 2002. Joint MC over (L, T, beta, ratio) with the guard, 20,002 draws with
corners: 0.68068 closing, PARAMETER_SENSITIVE, 0.12594 of the box needing no persister
agent at all.

Status right, reasoning not. Fourth variant of the 067–069 pattern.

Ledger unchanged: lymphoma 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10)
/ 1 OPEN (L4) → NOT DURABLE.

### Report 071 — guard consistency across all ten routes (no ledger change)

`canine_onc.escape.guard_consistency` parses `lymphoma_closure_program` with string
literals excluded and reports guard use in executable code. **Only L8
(`_clears_with_margin`) and L10 (`bar/(1+G)`) apply `MARGIN_GUARD`; eight routes test
against the bare bar**, and every CLOSED cell (L1, L2, L9) was decided against the bare
bar — the weaker standard. Bars in use: bare 0.090000, L8-guarded 0.099000,
L10-discounted 0.081818 per day; the two guarded forms differ but are each conservative
in the direction appropriate to their quantity.

**Corrects report 070**, which said L6 applies the guard. It does not (`_bar()` carries
no guard; `min_penetration` is `bar/systemic`). The error came from reading the
requirement text instead of the predicate; the module now derives the answer from the
AST and a test pins it, so it cannot go stale silently. L2 and L5 are flagged as
discussing the guard without applying it.

Not claimed: that the eight are wrongly decided. `MARGIN_GUARD` is an assumed 10%, and a
per-route policy is as defensible as a uniform one — but the split is undocumented, so
two routes' CLOSED verdicts mean different things.

This closes the lymphoma route sweep: all ten audited (057–065 L3/L4, 067 L10, 068 L6,
069 L8, 070 L5, 071 cross-route). L7, already repriced distributionally by report 056,
is the one route the lens found nothing new in.

Ledger unchanged: lymphoma 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10)
/ 1 OPEN (L4) → NOT DURABLE.

### Report 072 — exhaustive combination search over the arm table

**Module:** `canine_onc.escape.combination_closure_search`. **Ledger effect: none.**
3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.

First enumeration of `program_simulation`'s arm subsets. Three arms priced in earlier
reports but never added to `ARM_TABLE` are added here as `NEW_ARMS`: the canine-measured
oncolytic (0.0255/day, PMID 36600663, rate measured intracranially in canine high-grade
glioma), radiation's mitotic-catastrophe share only (0.0096/day — report 060 established
radiation apoptosis is p53-dependent, so only the LQ beta component survives the TP53-null
escapee), and the NK effector as a parametric constructor (`nk_arm_at_persistence`) rather
than a table entry, because its persistence is unmeasured.

| finding | value |
|---|---|
| subsets enumerated | 511 (all non-empty subsets of nine arms) |
| subsets that eradicate | **0** |
| seven-arm residual | 182.329 cells (99.357% in CNS) |
| nine-arm residual | 8.0518 cells (99.350% in CNS) |
| delivered-rate pivot | **0.00799478/day** into the CNS adherent compartment |
| invariance of that pivot | relative spread 0.0 across five trait profiles |
| MOMP-dependence penalty | exactly 2.0 (= 1 / `momp_retention`); exactly 4.0 at 0.25 |
| oncolytic adherent-retention pivot | **0.81850** (assumed 0.50) |
| joint MC, nine arms | 0.48595 eradicating, PARAMETER_SENSITIVE |
| joint MC, + NK @ 0.141/day | 0.91920 eradicating, PARAMETER_SENSITIVE |
| best conditioned cell | 0.99975, PARAMETER_SENSITIVE |
| dominant blocking quantity | `cns_seeding_fraction` (failure median 9.03× overall) |

Two things the search established that the route audits had not:

1. **The combination question has a definite negative answer, and the obstruction is not
   an arm.** Adding every priced arm, including a full-strength antigen-independent
   CNS-competent effector, leaves 8% of the joint parameter space un-eradicated, and the
   quantity that separates those draws is the CNS-seeded share of the starting burden —
   a staging variable no therapy can change.
2. **Unanimity at n = 2000 is not closure.** The tightest conditioned cell is unanimous at
   the draw count `escape.robustness.sweep` uses as its convention, and that unanimity
   dissolves at 20,000 draws (0.99995). The rule-of-three bound at n = 2000 is 1.5 × 10⁻³,
   thirty times looser than the cell's measured failure rate. `the_obstruction_is_cns_seeding`
   re-draws any unanimous cell at `RESOLUTION_MULTIPLE = 10×`; `escape.robustness` does not.

The falsifiable target: the oncolytic's adhesion-versus-suspension cytotoxicity ratio on
canine B-lymphoma cells. Above 0.8185 the designed program eradicates in this model at
default parameters; below it the CNS adherent state persists.

Also fixed here: six names were in `canine_onc.escape.__all__` without being imported, so
`from canine_onc.escape import *` raised. Pre-existing at HEAD; pinned by a test.

### Report 073 — corner audit over the complete escape space

**Module:** `canine_onc.escape.combination_closure_search` (extended). **Ledger effect: none.**
3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.

Report 072 enumerated arm *subsets*; this enumerates the *escape space* — 2⁵ traits × 2
compartments = 64 corners — and tests the combination's delivered kill at each against the
guarded bar (0.099/day).

| finding | value |
|---|---|
| corners enumerated | 64 |
| corners below the guarded bar | **26** |
| trait shared by all 26 | **`antigen_negative`** (only one) |
| worst corner | `systemic:chemo_resistant+antigen_negative+quiescent+adherent`, 0.006227/day, short 15.9× |
| single-trait margin floor | `CNS:chemo_resistant`, 0.171501/day = 1.7323× guarded bar |
| single-trait margin ceiling | `systemic:wildtype`, 0.715303/day = 7.2253× |
| arms independent of both antigen loss and resistance | 2 of 9 (oncolytic, radiation mitotic share) |
| their combined kill on the double escape | 0.030303/day vs 0.090/day bar → grows at +0.059697/day |
| rate that lifts **every** corner | **0.115967/day** for one antigen- and resistance-independent arm |
| NK at its priced 0.141/day | suffices; worst corner then 0.119027/day |
| oncolytic (right independences, measured rate) | short by **4.55×** |

Two things this settles:

1. **Every route taken singly is closed by the combination** (1.73×–7.23× margin). The
   seven requirements reports 066–071 priced separately against single arms — L3 bypass,
   L4 NK persistence, L5 quiescent ratio, L6 half-life, L7 retained sensitivity, L8 niche
   protection, L10 co-inhibition — are each satisfied once the arms act together. Priced
   per-arm they looked like seven problems; they are one.
2. **The conjunction breaks on a pair that includes a CLOSED route.** Antigen loss is L2,
   graded CLOSED. The combination holds at every single-trait corner and fails at 26
   corners that all carry it. This is the concrete case for invariant 7's insistence that
   durability is a conjunction, never a per-route tally.

Corrects report 072: `JOINT_DRAW_RANGES` had omitted `mu_antigen`, pinning it at 3e-7
where dual-antigen loss founds below one cell, so the double-escape state was never
instantiated; and report 072's "the residual is a CNS delivery problem" holds only at
default parameters. Both corrected in place; report 072's two pivots stand but are not the
binding constraint.

Second resolution finding: report 072's 10x re-check of a unanimous Monte Carlo cell is
itself insufficient. With `mu_antigen` swept the tightest cell is unanimous at 300 draws
and again at 3,000 (the 10x re-check), failing only at 20,000. The re-check now runs at
`max(draws * RESOLUTION_MULTIPLE, RESOLUTION_FLOOR_DRAWS = 20_000)`.

### Report 074 — the conjunction requirement vs canine-measured effectors

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

| finding | value |
|---|---|
| requirement (report 073) | 0.115967/day sustained, antigen- and resistance-independent |
| measured peak rates (24-h assay floor) | 0.9545 / 1.2730 / 3.9120 per day = 8.2x / 11.0x / 33.7x |
| binding quantity | **per-cycle retention `r`** — unreported in dogs, previously prose not parameter |
| structural result | total logs → `per_cycle/(1−r)`, independent of cycle count |
| spread across 7–21 d intervals at r = 0.50 | **0.000041/day** — no schedule rescues attenuation |
| ceiling at perfect retention, 7 d | 0.130641/day — reachable |
| ceilings at 10 / 14 / 21 d | 0.0941 / 0.0627 / 0.0418 per day — unreachable at **any** r |
| required retention on a 7-day schedule | **r ≥ 0.989899** over 25 infusions |
| best conditioned cell (r ≥ 0.99) | 0.9965, PARAMETER_SENSITIVE |

Falsifier: serial cytotoxicity on blood drawn before each of several NK infusions in the
same dog (gives `r` directly), plus the assay duration the three published fractions omit.

Also lands `rechecked_verdict`, a shared helper applying the rule-of-three multiple and the
20,000-draw absolute floor — the third site that needed it.

### Report 075 — why the combination search cannot close a route

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

Reports 072–074 searched for a closing combination three ways (arm subsets, escape corners,
measured effector rates) and each returned a sharper requirement instead of a closure. This
identifies why.

| finding | value |
|---|---|
| off-diagonal fluxes in `simulate_program` | **1** — quiescence exchange (`alpha`/`beta`) only |
| traits with no dynamics | `chemo_resistant`, `antigen_negative`, `adherent`, `plastic` |
| double-escape founder threshold | `mu_antigen = 7.034550e-07`, inside the swept (1e-7, 1e-6) |
| residual just below / above | 79.77 / 12,708.53 cells |
| step factor on a 0.2% parameter change | **159×** |

The simulator represents the outgrowth of pre-existing subclones, not escape under
treatment pressure. A combination that suppresses the *emergence* of antigen loss — what
closing L2 under pressure means — is not expressible in it. Reports 072–074's requirements
are therefore correct statements about eradicating pre-existing escapees and are **not**
statements about durability under pressure; that distinction was not drawn there.

What a closure would need first: per-day trait-state transition rates under treatment, so
an arm can be credited with suppressing a transition rather than only killing its product.
A model extension, not a parameter sweep.

### Report 076 — flux-bearing escape simulator (`canine_onc.escape.escape_flux`)

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

Builds the trait-state flux report 075 named as missing. 64 states solved at once;
mutational transitions replication-coupled so **killing suppresses escape**; adherence and
plasticity reversible, genetic traits not; all 64 states reachable where the static model
seeds 32.

| configuration | static | flux | agree |
|---|---|---|---|
| nine priced arms | 8.0518, not eradicated | 10.076, not closed | yes |
| + NK at 0.141/day | 1.223e-8, eradicated | 2.747e-9, closed | yes |

| sweep over the 12 unmeasured rates | draws | closing | verdict |
|---|---|---|---|
| nine arms | 1,000 | 0.30800 | PARAMETER_SENSITIVE |
| + NK at 0.141/day | 20,000 | 1.000000 | **ROBUSTLY_CLOSED** |
| + NK, protected states permanent (off-rate 1e-6/day) | 1,000 | 1.00000 | ROBUSTLY_CLOSED |

Worst residual over 20,000 draws: 0.00267 cells in
`systemic:chemo_resistant+antigen_negative+adherent+plastic` — the same double escape
reports 073–074 found.

**The extension did not change the verdict**, which is the honest headline: it removes
report 075's objection that the closure question was unanswerable, and cross-validates the
static result under a model built very differently. No route goes CLOSED because report
074's gating quantity stands — the NK arm reaches 0.141/day only on a 7-day schedule with
per-cycle retention ≥ 0.9899, which no canine study reports.

Self-caught: the first draft started the tumour wild-type, dropping the measured 3%
cross-resistant tail, and would have manufactured a closure (0.043 cells against the static
model's 182.3). Initial conditions now match `program_simulation`'s seeding.

### Report 077 — what the escape-suppression feedback buys

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

| quantity | static (073/074) | flux (077) |
|---|---|---|
| closure requirement | 0.115967/day | **0.101484/day** (87.5%, −12.5%) |
| required per-cycle retention, 7-day schedule | 0.989899 | **0.978141** |
| permitted loss per infusion | 1.01% | **2.19%** (×2.16) |
| intervals that reach the requirement | 7 d only | 7 d only |

Verified at 20,000 draws per bisection probe. A **400-draw bisection gave 0.094020/day,
7.9% low** — the same rule-of-three defect reports 072–074 found three times, here in this
module's own first estimate. The error mattered: a 10-day schedule caps at 0.094062/day,
agreeing with the bad pivot to four figures, so acting on it would have concluded that
10-day dosing works. It does not.

The gating quantity is unchanged — canine NK repeat-infusion retention, unreported — but
its threshold is now about twice as easy to hit.

### Report 078 — the effector arm was priced at an unreachable effector-to-target ratio

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE. This report makes the
L4 closure *harder*, not easier.

The added antigen- and resistance-independent arm of reports 072–077 was a constant
per-capita rate from assays at 40:1 / 20:1 / 10:1. The measured canine manufacturing yield
(258.9 ± 76.1 × 10⁶ cells, PMID 29254507) affords **0.00259 : 1** against a 10¹¹ burden —
**3,862-fold below the lowest measured ratio.**

| | reports 074 / 077 | report 078 |
|---|---|---|
| arm pricing | constant per-capita rate | `capacity × E`, two regimes |
| sweep verdict | ROBUSTLY_CLOSED (20,000/20,000) | **PARAMETER_SENSITIVE (0.94050)** |
| gating quantity | per-cycle retention ≥ 0.978141 | dose **count** and in-vivo **half-life** |
| arm's role | induction | **consolidation**, after 1.22–3.59 logs of debulking |
| worst residual | 0.00267 cells | 9.34e5 cells (`systemic:chemo_resistant+antigen_negative+adherent`) |

Dose SIZE barely discriminates (median 2.566e8 closing vs 2.518e8 failing, ratio 0.98);
dose COUNT and persistence do (0.272 and 0.322).

**No condition tested closes at verified resolution.** The best case — all 26 weekly doses
plus a 7-day in-vivo half-life, everything else swept — reads 2,000/2,000 at 2,000 draws but
**19,997/20,000 at 20,000**, leaving 67,808 cells in `CNS:chemo_resistant+adherent+plastic`.
That is the rule-of-three failure of reports 072–074 and 077, caught a fourth time by the
discipline built for it. Full temporal coverage converts an escape failure into a compartment
failure rather than removing it. Effector exhaustion is still not modelled — the clearest
remaining optimism.

### Report 079 — which arm properties are necessary

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

Enumerating the five reach-deciding arm properties at one fixed rate gives **2 closing
profiles of 32**, sharing four necessary properties — antigen independence, quiescence
retention 1.0, adherent retention 1.0, CNS access 1.0 — with MOMP dependence free.

> **Zero of the nine priced arms has all four.**

In the binding state `systemic:chemo_resistant+antigen_negative+quiescent+adherent+plastic`
only two arms contribute: oncolytic 0.003825 + radiation 0.002402 = **0.006227/day** against
the 0.090/day bar — **6.92%, short 14.45×**, reproducing report 073's worst corner exactly.
That is why report 072's exhaustive subset search found 0 of 511: the four properties are a
conjunction **on one arm in the state where it is needed**, not a union across the table.

| | figure |
|---|---|
| rate a qualifying arm needs | **0.175/day** (1.944× bar), 3 seeds × 20,000 draws |
| single-seed bisection (refuted) | 0.162500/day → 19,999/20,000 on a second seed |
| scaling in adherent retention | exactly 1/retention (12 cells within 1.2%) |
| cost of CNS access 1.00 → 0.05 | 11.93× in rate |
| CXCR4 mobilisation benefit | empties the niche, then **saturates at 5.03×** |
| windowed intrathecal CNS arm | **0.13%** |

Corrects report 078's framing: the "CNS adherent compartment" constraint holds for the
burden-coupled model's worst draws, where the effector's reach was limiting; under adverse
flux rates the binding state is the five-trait systemic one.

### Report 080 — buying back two of the four necessary properties

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

Two of report 079's four necessary properties are features of the tumour STATE, not the arm,
so a transition-modifying arm can buy them: antigen loss is reversible where it is epigenetic
(new `FluxRates.antigen_reexpression_per_day`, default 0.0, so reports 072–079 are unchanged),
and niche retention is an off-rate (report 079's CXCR4 mobilisation).

| | report 079 | report 080 |
|---|---|---|
| rate a qualifying arm needs | 0.175/day (1.944× bar) | **0.110/day (1.22× bar)**, 3 seeds × 20,000 |
| closing fraction, no new arm | 0.3510 | **0.8475** |
| binding state | `systemic:` four traits | `CNS:chemo_resistant` |
| verdict | OPEN | **OPEN** |

**Super-additive:** re-expression alone buys 15.3%, mobilisation alone 9.1% (sum 24.4%),
together **48.9%** — twice the sum, because mobilisation moves a cell to where the
antigen-directed arms reach it and re-expression is what makes them work when it arrives.

The 2,000-draw bisection gave 0.0774/day, **29% low** — the fifth resolution catch here.

The windowed intrathecal arm is now worth **exactly nothing** (identical to four decimals
across a ten-fold rate range): it IS chemotherapy, and the binding state is chemo-resistant.
That supersedes report 079's explanation, which held only before the modifiers.

### Report 081 — the two CNS terms, and the end of the parameter line

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

| configuration (both report 080 modifiers active) | closing fraction |
|---|---|
| neither CNS term | 0.8475 |
| baseline CNS burden ≤1e−6, seeding realistic | **0.8715** (saturates) |
| ongoing seeding abolished, baseline ≤1e−3 | **0.9665** (saturates past ÷1000) |
| both, 2,000 draws | 1.0000 — *false* |
| **both, 20,000 draws × 3 seeds** | **19,997 / 19,995 / 19,997 → PARAMETER_SENSITIVE** |

Prophylaxis addresses only `cns_seeding_per_day`; only cytoreduction touches
`cns_seeding_fraction`. Neither alone suffices and nor does the conjunction. Sixth resolution
catch. Progression 079 → 080 → 081: need 0.175/day → 0.110/day → 0.99985 closing but still
sensitive, worst residual 2.4–4.6 cells in `CNS:chemo_resistant+adherent`.

Reproduce with `canine_onc.escape.sweep_with_cns_terms` on `CNS_SWEEP_SEED = 21`; its defaults
(fold 1.0, no cap) reproduce report 080's `sweep_with_modifiers` cell exactly, so the
zero-intervention corner is the same calculation rather than a separate one.

**The residual needs an arm, not a parameter.** The highest-value experiment identified: the
fraction of canine multicentric lymphoma burden in the CNS at diagnosis (threshold ≤1e−6) —
unperformed, not unmeasurable, since fluid flow cytometry with PARR is demonstrated in dogs
(PMID 32128847).

### Report 082 — the binding constraint is duration, not an arm

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.

Report 081's arm specification was **wrong**. The 11 failing draws of 60,000 occupy one corner
(near-maximal `adherence_on_per_day`, near-minimal `adherence_off_per_day`, a standing
resistant fraction near 0.24), and in the surviving state `CNS:chemo_resistant+adherent` the
arms already deliver **0.130512/day against a 0.090/day bar — 1.45×**. Clearing that state's
2.85e4 cells at the resulting 0.040512/day takes **253 days**; the conjunction was scored at 180.
The state was under-timed, not under-killed.

| perfect retention | 180 d | 270 d | 365 d | **408 d** | 540 d |
|---|---|---|---|---|---|
| closing (2,000 draws) | 0.8475 | 0.9975 | 1.0000 | 1.0000 | 1.0000 |
| 20,000 × 3 seeds | — | — | 19,999/20,000/19,999 | **20,000 ×3** | 20,000 ×3 |

So reports 079–081's CNS manipulations bought nothing that time does not buy. But an
*attenuating* program cannot buy time: report 072's log ceiling `per_cycle/(1−r)` divided by a
longer horizon falls as 1/T, exactly as the required rate does, making the feasible set an
interior window. Every attenuated cell tested — down to 0.999 per cycle — is
PARAMETER_SENSITIVE at 20,000 × 3 seeds (three more resolution catches).

408 days is **58 weekly cycles at zero attenuation**, and each of the four carrier arms (the
only ones that deliver in a chemo-resistant state, once the modifiers are bought — without
antigen re-expression the chemo arms do matter) has a named mechanism against it: anti-drug
antibody, engraftment decay (0.75/dose, ≤26 doses, report 078), neutralising antiviral
immunity, and cumulative normal-tissue tolerance — the last a physical ceiling, not a
parameter. Evidence *against* a mechanism does not close a route.

Reproduce with `canine_onc.escape.sweep_with_horizon`; `the_binding_constraint_is_duration()`
and `the_gap_is_one_quantity_with_four_mechanisms_against_it()` carry the figures.

### Report 083 — the sweep that decides the verdicts is exact (null result)

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE, every verdict exact.

The standing worry since report 072 — that `robustness.sweep` applies none of the resolution
discipline that caught nine errors in the flux sweeps — does not bite. `sweep` samples one
parameter and always evaluates both endpoints, so a monotone decision function is decided
exactly, for any n and any seed. The only dangerous shape is an interior band, which report 082
proved possible, so it is checked: **0 interior bands out of 8 swept route parameters** (L3–L8
and L10 one transition each, L9 nought — it closes everywhere; L1 and L2 use no Monte Carlo).
`every_route_sweep_is_monotone` keeps it that way.

### Report 084 — L6's barrier priced against a combination; the open site moves

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE; L6 stays PARTIAL.

L6 has the narrowest closing margin in the ledger (0.079 of 0.477 decades; threshold 0.225/day).
Bisecting it exposed that `cns_kinetics.BACKBONE_KILL_SWEEP` (0.090, 0.270) prices only the best
**single** agent while the flux model prices the same designed program at 0.7153/day — 2.649×
apart. Neither is adopted; the question is priced at the mechanism's own dose instead.

| pricing | result |
|---|---|
| nitrosourea + prednisolone = 0.2500/day | requires φ ≥ 0.3600 → **79.24%** of bracket → sensitive |
| whole φ bracket closes at | 0.4643/day — **3 arms** suffice (15 subsets) |
| CNS-delivered, **no φ at all** | 0.3333/day (3.70×); **0.2033/day (2.26×) excluding φ-dependent arms** |

So the hardcoded φ=0.40, the point-artifact pivot and the unpriceable glucocorticoid all stop
being load-bearing — removed from the critical path rather than corrected. The route stays
PARTIAL because arithmetic was never its reason: n=2 censored case reports, real countervailing
data (PMIDs 41495378, 10499719), and the φ-independent rate is carried by exactly report 082's
four unsustainable carrier arms. **The open site moves** from the barrier to the population
evidence and arm deliverability — the same residual report 082 reached independently.

## Report 085 — single-agent pricing across four routes (2026-12-18)

`canine_onc.escape.single_agent_pricing` inventories a substitution that decides **four of the
eight Monte-Carlo lymphoma routes**: the decision function prices one agent, or pins a second
agent's effect to zero, while the route's own `mechanism` text describes a combination.

| Route | Substitution | Combination result |
|---|---|---|
| L3 | one suppressor's 0.90 allowance | per-agent target 0.9500 → **0.7764** at n=2 |
| L6 | `BACKBONE_KILL_SWEEP[1]` (report 084) | barrier settled; open site moved to evidence |
| L8 | `BACKBONE_KILL_SWEEP[1]` | depth reduction 55.88% → **20.47%** at 408 d |
| L10 | `plasticity_floor` at `s = 0` | whole range closes at **s ≥ 0.142945** |

Designed-program kill: 0.270/day priced as a single agent versus 0.7153/day summed
(`momp_retention = 0.50`), a fold of **2.6493**.

Two corrections are inventoried against earlier readings of these routes. CXCR4 mobilisation
(report 079) was proposed for L8 and is the wrong agent class: report 069's compartment-resolved
condition `π ≤ 1 − bar(1+G)/k` has no adherent fraction in it, so share-reducing agents cannot
move the decision and depth-reducing ones (integrin/VLA-4, β1-integrin signalling) must. And L10
was read as requiring a third metabolic dependency the platform does not supply; it requires the
second one, CB-839, already priced at 0.1200/day, un-zeroed.

**Ledger effect: none.** 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN
(L4) → NOT DURABLE. Single-agent pricing is conservative for a closure claim, so no recorded
status was over-claimed by it; the correction lands on each route's named experiment, whose
threshold was set against a program nobody would give. L10 is the exception worth flagging: its
corrected arithmetic widens, rather than narrows, the disagreement with PMID 32064697's measured
canine negative on this program's own backbone pairing.

## Report 086 — L4's escape conjunction and a corrected MOMP flag (2026-12-18)

`canine_onc.escape.l4_conjunction_pricing`. L4 is a fifth instance of report 085's single-agent
pricing (`min_added_neutralisation(p, 0.0)` pins existing neutralisation to zero), but its
residual is a **conjunction** — TP53-null AND CD20-negative — because the program's
MOMP-independent killing is Fc/complement-mediated and so antigen-dependent (report 050). An arm
survives only if `momp_dependent=False` *and* `defeated_by_antigen_loss=False`.

**Flag corrected.** Prednisolone was priced `momp_dependent=False`, justified as "NR3C1 -> BIM
induction is substantially p53-independent" — a claim about p53, not about MOMP. BIM activates
BAX/BAK at the mitochondrion, which *is* MOMP. Corrected to `True`.

| reading | arms surviving the conjunction | delivered (`momp_retention -> 0`) |
|---|---|---|
| as priced | 2 (prednisolone, oncolytic) | 0.1325/day, **1.47×** bar |
| corrected | 1 (oncolytic only) | 0.0335/day, **0.37×** bar |

Even granting the old flag, the arm's priced 0.1000/day exceeds the bar and is contradicted by
report 053's measured canine negative (PMID 34125606, prednisone monotherapy MOS 50 d, 109 dogs).
L4's closure then reduces to one scalar: prednisolone ≥ 0.0645/day, bounded above at < 0.090/day
by measurement and below only through an assumed lethal-burden headroom — flipping at 0.5537 logs
and incoherent beyond 1.9543 logs.

**Deltas, all pessimistic, no verdict flipped:** program rate 0.7153 → 0.6653/day at
`momp_retention = 0.50` (unchanged at 1.00); weakest single-trait corner `CNS:chemo_resistant`
0.171501 → `CNS:adherent` 0.167662/day; `SINGLE_TRAIT_MARGIN_FLOOR` 1.7323 → 1.6936; nine-arm
residual ~8.05 → 8.41; report 085's L8 blockade 20.47% → 22.08% (still ~2.5× better than the
single agent). The tandem CD19/CD20 effector's unjustified `momp_dependent=False` is recorded and
left standing.

**Ledger effect: none.** 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN
(L4) → NOT DURABLE. L4 stays OPEN with a stronger reason: exactly one arm survives its
conjunction, delivering 0.283× the bar, and in that reading the route's entire surviving kill
rests on a single cross-disease, cross-site transfer (PMID 36600663, canine glioma, intracranial).

## Report 087 — L4's candidate arm class and the coverage ceiling (2026-12-18)

`canine_onc.escape.l4_ferroptosis_candidate`. Report 086 left L4 with one surviving arm; the
nine-arm table is the program, not the universe, so this report enumerated beyond it for an arm
that is MOMP-independent AND antigen-independent.

**Found.** Ferroptosis is non-apoptotic (PMID 24439385), bypassing BAX/BAK and so not blocked by
L4's anti-apoptotic buffer at MOMP; a small molecule needs no antigen. DLBCL is among the most
GPX4-ferroptosis-susceptible lineages in a 177-cell-line panel. Altretamine (ChEMBL CHEMBL1455,
approved 1990, oral, 0 Ro5 violations, QED 0.70) depletes GPX4 by DNMT3A-mediated silencing plus
HSC70-dependent lysosomal degradation (PMID 42393460) — a dosable agent, not a tool compound.

**And it fails, on coverage rather than potency.** GPX4 is expressed in 33/93 DLBCL cases (35.5%,
Wilson 95% CI 0.265–0.456; PMID 29463878); the rest rely on FSP1–CoQ10 or GCH1–BH4, where the arm
has no leverage.

| arm rate | covered | uncovered | closes for all |
|---|---|---|---|
| 0.0645/day | 1.00× bar | 0.283× bar | no |
| 0.5000/day | 5.84× bar | 0.283× bar | no |
| 5.0000/day | **55.8×** bar | 0.283× bar | **no** |

Required coverage 1.0000, transferred coverage 0.3548, shortfall **64.5 points**. The verdict is
rate-independent: no potency closes a coverage gap. The complement is tested — at coverage 1.0,
0.0645/day closes and 0.0644/day does not — so this is a statement about coverage, not a model
that never closes. **L2 and L7 fail by the same structure**, making this a general platform
property: a dependency-limited arm cannot close a route whose verdict quantifies over every dog.

**Canine gaps named, not filled:** no *Canis familiaris* GPX4 target in ChEMBL (human/mouse only);
one PubMed record for canine lymphoma ferroptosis, a doxorubicin-cardiotoxicity review (PMID
42893846); canine lymphoma necroptosis returns zero; the 35.5% is carried as grade `TRANSFERRED`
with `canine_value` explicitly `None` per invariant 2.

**Ledger effect: none.** 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN
(L4) → NOT DURABLE. L4's open site moved from "no agent class has the required profile" to "an
approved, orally dosable agent has it and the dependency is a minority of cases", and the
experiment it names changed from a kill-rate assay to a prevalence measurement: the GPX4-dependent
fraction of canine multicentric B-cell lymphoma, by immunohistochemistry on archived nodes.

## Report 088 — coverage union across the named ferroptosis taxonomy (2026-12-18)

`canine_onc.escape.ferroptosis_defence_union`. Report 087 named coverage union as L4's only
closing construction and did not compute it; this report does, against the **named external
taxonomy** invariant 7 requires: PMID 42510591 (Sinha, Antioxidants 2026) — the
cysteine-glutathione-GPX4 axis plus parallel FSP1-CoQ10, DHODH-CoQ10, GCH1-BH4 and NQO1-NADPH
systems.

**Model.** A cell survives if ANY intact defence axis is uninhibited, so
`coverage(S) = Π_{i∉S}(1−p_i)`. Closure needs coverage exactly 1, which holds **iff S contains
every axis**. Partial stacking never closes it.

| axis | approved agent |
|---|---|
| GPX4 | altretamine (CHEMBL1455, 1990) |
| DHODH-CoQ10 | leflunomide (CHEMBL960, 1998) / teriflunomide (CHEMBL973, 2012) |
| FSP1-CoQ10 | **none** (iFSP1/viFSP1 tool compounds) |
| GCH1-BH4 | **none** |
| NQO1-NADPH | **none** |

Coverage from both approved agents: 0.7290 / 0.5120 / 0.2685 / 0.1250 / 0.0080 at `p_intact`
0.10 / 0.20 / 0.3548 / 0.50 / 0.80. **Never 1.0.** The obstruction to L4 is neither potency nor a
canine measurement but **three axes with no approved inhibitor** — countable and falsifiable.

**Report 087 corrected.** Its 0.3548 was a single-axis coverage; the union model gives 0.6561 /
0.4096 / 0.1732 / 0.0625 at `p_other` 0.10 / 0.20 / 0.3548 / 0.50 — above 087's figure at low
prevalence, below it at high, so neither conservative nor central. 087's rate-independent
conclusion survives and is now countable.

**Not claimed exhaustive.** The same review names NRF2 transcriptional programmes, iron
sequestration, PUFA-reducing lipid remodelling and ABC transporters outside the five redox axes;
covering all five is an upper bound on a larger problem. Independence across axes is optimistic,
since the review calls the network coordinated and NRF2-driven.

**Ledger effect: none.** 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN
(L4) → NOT DURABLE.

## Report 089 — L5 and L7 under combination pricing (2026-12-18)

`canine_onc.escape.l5_l7_combination_pricing`. The two lymphoma routes reports 085–088 had not
examined. Both are instances of the single-agent pricing defect, bringing the count to **six of
eight Monte-Carlo routes** (L3, L5, L6, L7, L8, L10).

**L5 — the route's text is factually wrong.** `_decide_l5` says it "rests on one arm" and that
"every other arm priced here is division-gated". Three arms clear its own 0.0284/day requirement
individually: the tandem CD19/CD20 effector (0.1410/day), the anti-CD20 mAb (0.0990/day) and the
nitrosourea (0.0450/day). The two immune arms carry `quiescent_retention = 1.00` on the table's own
justification ("ADCC/CDC do not require division") and out-deliver the priced nitrosourea 3.1× and
2.2×. **Correcting the count makes L5 worse**: both are antigen-dependent and the nitrosourea is
chemo-resistance-dependent, so the triple state (quiescent + antigen-negative + chemo-resistant)
delivers 0.0101/day, **0.11× the bar**, failing even the persister requirement. Open site renamed
to "no persister-directed mechanism that is also antigen-independent AND
chemo-resistance-independent".

**L7 — the artifact was the pricing.** Required retained sensitivity is `bar/k`: 0.3333 at the
backbone top, **0.1353** at the nine-arm combination, 0.0845 at momp 1.00. Report 056 called the
empty closeable stratum an artifact of the point-value form; in fact `0.30 × 0.270 = 0.0810/day`
sits just under the bar while `0.30 × 0.6653 = 0.1996/day` is **2.22×** it. The constant needed no
rescuing once multiplied by the program. Stratum by κ (200/20/5/1): 0.0070/0.0592/0.1316/0.2213
under the sweep versus **1.0000/0.9630/0.7826/0.5241** under the combination.

**The heterogeneity effect inverts.** Spread helped under single-agent pricing (requirement above
the mean, only an upper tail reaches) and hurts under combination pricing (requirement below the
mean, only a lower tail misses). Report 056's framing is pricing-specific and reverses — a
correction to a recorded conclusion.

**Ledger effect: none.** L7 needs a stratum of exactly 1.0000, which holds only at the most
homogeneous κ, and κ is unmeasured (PMID 38961691 gives associations, not a distribution). Neither
decider was re-priced: changing `BACKBONE_SWEEP` would move a recorded status, which belongs in a
reported finding. 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT
DURABLE.

## Report 090 — the simulator's own defect: MOMP as a scalar (2026-12-18)

`canine_onc.escape.momp_heterogeneity`. Reports 085–089 priced routes *through*
`program_simulation`; this audits the simulator.

**The defect.** `program_simulation` resolves five traits as an explicit 32-state product, then
applies apoptotic competence as a single population-wide multiplier identical in every state. Its
docstring flags trait-frequency independence as "the only place independence is assumed"; the
retention scalar is flagged nowhere, because it does not look distributional. It is.

**Why it bites.** Survival is `exp((g − k(m))·t)`, convex in `k`, so `E[exp(−kt)] ≥ exp(−E[k]t)`.
For `antigen_negative` the net exponent **changes sign**: +0.056504/day at `m = 0.01`,
−0.335303/day at 0.50, −0.727110/day at 0.99. Any deficient fraction implies a growing
subpopulation the scalar never instantiates.

**How large.** Over all 128 state × compartment × horizon corners at fixed mean 0.50: **9 corners
flip from cured to progressing at a deficient fraction of 0.001** (variance 0.00024), 11 at 0.020,
13 at 0.500; worst gap 66.43 → 69.12 logs, monotone as convexity requires. Structural, not a
variance artefact. Worst flip: `antigen_negative+adherent` at 408 days, 1.921e-04 → **1.318e+21**
cells, ten orders beyond the presenting burden.

**Scope.** **No decider reads `momp_retention`** — `lymphoma_closure_program.py` has no reference
to it, so nothing is un-closed and no status moves, a claim held by a test that greps the decider
source. Invalidated instead is the optimism of combination figures in **twelve** analysis modules,
reports 085–089 included: 0.6653/day, L7's 2.22×, L5's 0.0101/day are mean-field rates.

**Same error class as 089's L7 inversion**, one level down — both evaluate a nonlinear function at
a mean. The arc's methodological result: **the platform's optimism lives in its averages, not its
parameters.**

**Founder occupancy (secondary).** L5's triple state holds under one cell across most of the
sweep, crossing at `mu_antigen = 7.8963e-07` only with chemo-resistance at the top of its bracket
(2.4970e-06 and 1.4417e-06 at 0.01 and 0.03, both above the sweep ceiling). Not relief: quiescence
is entered dynamically so the reachable pool is the double state at 3.2076 cells, and one cell
regrows to 1e11 in **316.8 days**, inside the 408-day horizon. L5's verdict depends on
`mu_antigen`, unmeasured in dogs.

**Ledger effect: none.** 3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4)
→ NOT DURABLE.

## Report 091 — the re-pricing, and the one route it closes (2026-12-18)

`canine_onc.escape.combination_repricing`. Reports 085 and 089 found that six of eight
Monte-Carlo routes price their condition against one agent while the program prices nine, and
both declined to move a status. This acts on it.

**Ledger: 3 CLOSED / 6 PARTIAL / 1 OPEN → 4 CLOSED / 5 PARTIAL / 1 OPEN. Verdict unchanged:
NOT DURABLE.**

**The deciding number.** At the conservative (MOMP-deficient) end the nine-arm program delivers
**0.273496/day** against verdinexor's 0.270000 — **+1.3%**, not the +146% the mean-field
0.665303/day suggests, because **six of nine arms are MOMP-dependent**. Routes needing a larger
rate are not rescued.

**L3 CLOSED.** Its test allowed *one* agent 0.90 fractional NF-κB suppression. Two mechanistically
distinct suppressors are priced — verdinexor (XPO1 → IκBα nuclear retention) and prednisolone
(GR tethering to p65) — composing to 0.99 against the worst swept requirement of 0.9500 and
*lowering* the per-agent requirement to 0.7764. Zero transitions over a 401-point grid
(`sweep_resolution_audit`), so not a boundary artefact. The **allowance** changed, not the range.
Contingent on prednisolone's GR transrepression (class-level mechanism, not a canine measurement)
and on redundancy **ρ ≤ 0.4444**.

**L5 re-priced, NOT promoted** — the load-bearing negative result. Two division-independent arms
deliver 0.2400/day against 0.0284 (**8.46×**, closing above 11.8% of the priced rate), but promotion
needed either `sweep_is_closure_test=False` — the declarative hole report 066 listed as *accepted,
not closed*, and the guard raised on the attempt — or a delivered-effector bracket that does not
exist. Open site rewritten, not closed.

**L6/L7/L8 not rescued.** Required φ and `bar/k` fall only 0.3333 → 0.3291; L8 is short by 36.2×
and needs 9.90/day. **L7 is worse than report 089 said**: 0.3291 sits *above* the assumed 0.30 mean,
so 089's 2.22× was a mean-field artefact — corrected here.

**L10 not promoted on model structure**, not requirement size: the co-inhibition term has no
glutamine component, and report 067 specified and refused to populate the missing `q`.

## Report 092 — the exhaustion accounting (2026-12-18)

`canine_onc.escape.closure_exhaustion`. Promotes nothing; a computed negative result.
**4 CLOSED / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

**Two levers, both spent.** *Rate*: 0.273496/day conservative against one agent's 0.270000, +1.3%,
six of nine arms being MOMP-dependent. *Depth*: 1.0588 logs from half-body radiotherapy (PMID
42525883) empties the dual-resistant pool (1.059 logs needed) and **nothing else** — L6's CNS seed
needs 7.000, L7's subclone 9.000–10.000, L8's adherent compartment 10.477, i.e. 6.6×–9.9× more.

**By blocker:** L4 coverage (oncolytic, the only full-coverage MOMP-independent arm, is 2.53×
short); L8 both levers (36.2× on rate, 9.4 logs on depth); L5 a missing bracket, not biology
(closes 8.46×); L6/L7 straddling ranges missing by <10% (83.10% of bracket; 9.7%); L10 report 067's
missing `q`.

**Why simulation does not finish it.** The criterion is every point of the range, not a majority of
draws. A Monte Carlo over a straddling range returns a fraction — 83.10%, 73%, 90.3% — and more
draws return it more precisely. Simulation computes the fraction; shrinking the range is a
measurement. `n_routes_blocked_by_a_modelling_gap: 0`, held to the live ledger by test.

**What each needs:** L4 an FSP1/GCH1/NQO1 inhibitor existing at all; L5 a delivered-effector
bracket; L6 the delivered CNS penetration; L7 the *distribution* of retained sensitivity; L8 a
22.08% protection-depth reduction; L10 a CB-839 dose-response growth rate in canine multicentric
disease.

## Report 093 — the unpriced-arm census (2026-12-18)

`canine_onc.escape.unpriced_arm_census`. Report 092 said its two-lever conclusion covered only
*priced* arms and did not test that. This does. **Ledger unchanged: 4 CLOSED / 5 PARTIAL / 1 OPEN
→ NOT DURABLE.**

**The ask is small:** one MOMP-independent, coverage-complete arm at ~**0.04/day** would move L4
(gap 0.0390/day over the oncolytic's 0.0255) and L6/L7 (gap 0.0265/day to reach 0.300/day).

**Six of nine MOMP-independent modalities fail coverage first** — ferroptosis, necroptosis,
pyroptosis, complement/MAC lysis, T-cell cytotoxicity, mitotic catastrophe — and a coverage gap is
rate-independent (087/088). Survivors: hyperthermia, oncolytic lysis, LMP/cathepsin.

**Hyperthermia is a measured negative.** Randomised phase III (PMID 1573308): DFS 239 vs 189 d,
p = 0.17 (0.10 adjusted), with significantly greater myocyte degeneration (p = 0.012); 42 dogs in
PMID 10598945 show no difference. **Its point-estimate depth is 1.0582 logs against radiation's
1.0588 — within 0.06%**, so the two are redundant, not additive; even additive, 2.1170 logs is
8.360 short of the deepest state. A null ratio yields no derivable depth at all.

**The second oncolytic (VSV-IFNβ-NIS, PMID 29158470) gave two transient PTCL remissions in nine
dogs** — depth, not rate — and a preprint (PMID 42779884, n = 1, newer version PMID 43122754
pending) suggests the effect is an anti-viral T-cell response, which would make it not
coverage-complete. Held loosely, not priced.

**LMP/cathepsin: zero canine lymphoma records.**

**Verdict:** no unpriced arm is available to price now. The census explicitly does **not** claim
none can exist.

## Report 094 — L4 depth coordinate measured; it refutes

Report 064 left L4 as two identifiable, unmeasured numbers, either of which closes it, and held
that no further simulation could supply either. Correct about simulation; wrong that the depth had
no canine value.

**Ingested (new to this repository):** PMID 9839202 — Kiupel, Bostock & Bergmann, *J Comp Pathol*
1998 — median survival of **untreated** dogs with malignant lymphoma, 38.5 d for mean AgNOR > 5.5
(none beyond 85 d) and 154 d for mean AgNOR < 4.0.

An untreated arm has zero kill, so `L = g·T/ln(10)` is an **equality**. Derived depth
**1.5048 logs**, consistent with the **1.9543-log** ceiling derived independently from PMID
34125606 — two canine datasets twenty-three years apart agreeing on the geometry. The low-grade
stratum returns 6.0193 logs, exceeding the ceiling, correctly flagging that the 0.090/day bar is a
high-grade figure and that stratum out of scope.

**Refutation:** L4 closes only if `L ≤ 0.7058` logs. Derived depth is 2.1321× too deep, and `φ` is
a share bounded by 1.0, so testing it there tests the whole axis: at `φ = 1.0` (report 060's
established value) the eligible conjunction reaches 0.0611/day, 67.9% of the bar, short by
0.0289/day. Report 059's ~6% closing share was carried by the unphysical small-`L` end of a
uniformly sampled box.

**Adversarial self-check, passed:** the same inversion prices prednisolone at 0.0207/day
time-averaged against the arm table's 0.100/day — 4.83× over-priced. At the deciding MOMP-deficient
corner the nine-arm program moves 0.273496 → 0.272703/day, so no CLOSED route is at risk.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) →
NOT DURABLE.** L4's reason moves from "identifiable and unmeasured, twice" to "one coordinate
refuting, one still live" (canine NK persistence half-life ≥ 5.6 h, report 062).

Module: `canine_onc.escape.l4_depth_resolution`. Report: `reports/094_*.md`.

## Report 095 — L7's efflux axis measured; five routes share one corner

**Ingested (new to this repository):** PMID 29958524 — Vajdovich et al., *Acta Vet Hung* 2018 —
33 dogs, Pgp IHC, CHOP ± L-asparaginase; OST 240 d (Pgp ≥ 35%) vs 428 d, RFP 95 d vs 232 d.

Report 094's pinned depth converts any canine median survival into a derived kill, so L7's retained
sensitivity stops being assumed. Measured at **0.9226** (OST, the endpoint the depth is defined
against), **2.80× the 0.3291 requirement**, against an assumed 0.30 that sat *below* it. Exact Beta
tail: P(a dog fails) 6.33e-01 → **3.38e-10**.

**Not promoted.** A Beta on (0, 1) never has an empty failing region; invariant 7 makes durability a
conjunction, never odds. The blocker is model form, not biology.

**Mechanistic floor:** three arms are not P-glycoprotein cargo on molecular grounds (≈150 kDa IgG,
protein/cell effector, replicating virus) and deliver **0.2655/day = 2.950× the bar**,
MOMP-independently. The efflux axis is met with a 2.95× margin — consistent with L1 CLOSED.

**The larger result:** with antigen loss the non-effluxable set collapses to the oncolytic alone at
0.283× the bar, and at the antigen-negative + quiescent + adherent corner the full nine-arm program
delivers **0.004339/day, 4.8% of the bar**. **L4, L5, L6, L7 and L8 all fail at that one corner.**
The remaining gap is a single requirement: one MOMP-independent, antigen-independent,
division-independent arm at ≥ 0.090/day would move all five.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN (L4) → NOT DURABLE.**

Module: `canine_onc.escape.l7_efflux_resolution`. Report: `reports/095_*.md`.

## Report 096 — Closing report 066's "unfixable" hole 2

Report 066 found two routes to a false CLOSED and recorded the second as having "no code fix that
preserves the method". Its premise — that the check must apply to every TRANSFERRED number — has a
gap: a legitimate transfer can name the measurement it came from, an asserted one cannot, and the
check need only bind where a transfer is load-bearing for a closure.

`Provenance` gains `transferred_value`, `transferred_from` and `stipulated_inputs` (all defaulting,
per report 040's pattern for `scope`); `RouteClosure` refuses a CLOSED verdict on a TRANSFERRED
claim supplying neither. **Guard probes: 6 refused / 2 accepted → 7 refused / 1 accepted**, no
regressions. The remaining route (declarative `sweep_is_closure_test`) is correct by design and
left alone.

**Audit of this platform's own ledger:** 250 route cells, 23 CLOSED, **exactly one on TRANSFERRED
evidence — lymphoma L3**, promoted in report 091 this session. Its ≥0.90 fractional NF-κB
suppression is measured in no species (PMID 33975179 corroborates the mechanism and
knockdown-validates IκB-dependency in neuroblastoma; no fractional value). **Not demoted:** the
granted 0.90 is *below* the 0.95 requirement, so it cannot have been reverse-engineered from it;
closure came from composing two independent suppressors to 0.99. Its two granted magnitudes are now
declared and counted.

The guard also caught a second TRANSFERRED closure outside the registry — the **designed** ledger's
L4 on PMID 36600663 (measured canine oncolytic activity in high-grade glioma, transferred to
lymphoma). That is precisely the case report 066 feared the fix would forbid, and it passed by
naming what was already true of it: `transferred_value=0.0255/day`. Every TRANSFERRED closure in the
repository now either names its source measurement or declares the magnitude it grants.

**Honest limit:** the guard makes a false closure *visible and countable*, not impossible.
`meets_bar` is unchanged.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

Module: `canine_onc.escape.transfer_provenance_guard`. Report: `reports/096_*.md`.

## Report 097 — L10's "missing rate" was an under-reading

**Citation corrected.** `l10_dependency_product` recorded PMID 40988645 as supplying
"quantitatively nothing". Section 3.2 reports three canine IC50s: **CLC 0.25 µM, Ema > 10 µM,
Nody-1 0.030 µM**.

**L10 still PARTIAL**, for two sharper reasons. An IC50 is a concentration and `s` is a fraction, so
the numbers do not supply `s` and the module refuses the conversion. And **Ema is refractory** —
IC50 above the highest tested concentration, no significant cycle or apoptosis change at 1 µM, with
the authors calling it resistance. A conjunction is decided at its worst corner, and that corner is
now **measured** rather than absent: a stronger OPEN than a missing number.

**Transfer gap recorded, not made:** large-cell *alimentary* (T-cell-like, EATL analogue) lines vs
this ledger's multicentric *B-cell* disease — crossing both anatomical form and lineage.

**Metabolomics corroborates report 067's self-criticism:** glutamine accumulates and TCA
intermediates deplete, so glutamine feeds the TCA cycle independently and needs its own term.
2-oxoglutarate unchanged while downstream intermediates fall is anaplerosis at that node — support
for the compensatory term `s` represents.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

Module: `canine_onc.escape.l10_cb839_canine_potency`. Report: `reports/097_*.md`.

## Report 098 — the arm the census could not see

**Report 093's completeness claim is refuted.** It swept nine MOMP-independent *death* modalities
and concluded "no unpriced arm class supplies the ~0.04/day ... that L4, L6 and L7 need".
Phagocytosis **removes** the target rather than killing it, so it has no row in a taxonomy of
death modalities and was never enumerated. Report 007 had already inventoried CD47/SIRPα as an
*escape*; the escape list and the arm list were never cross-walked.

**The arm is canine-measured in this ledger's disease.** PMID 27856424: engineered SIRPα variants
against canine CD47; canine macrophages from three dogs phagocytose canine CLBL-1 B-cell lymphoma
under blockade; **as a single agent, with no opsonising antibody**, CV1-hIgG4 left 50% of animals
with no evidence of disease at 200 days while every control died. Inverting the eradication gives
a net rate ≥ **0.329/day (3.66× the bar)** even at the most conservative seeding fraction — and the
control cohort's 21-day time-to-morbidity places a kinetic **floor** on that fraction, so the rate
cannot simply be talked down.

**The NSG host is the control, not the flaw, for this claim:** with no T cells the measured effect
cannot be the T-cell pathway that runs granzyme B through BID to MOMP. That is the mirror of the
census's own downgrade of the second oncolytic.

**The niche is measured and cuts both ways** (PMID 34438760, 25 dogs, canine nodal lymphoma,
Poisson log-link contrasts): macrophages in all cases and densest in high-grade B-cell disease
(1.490× low grade, 1.448× T-cell) — so the effector is resident where it must act, and CAM-DR,
which `adherent_retention` encodes, is a resistance of apoptosis this arm does not use. **But** the
high-grade excess is M2 (CD204⁺ 1.545×, CD163⁺ 1.745×) and M1 runs the other way (iNOS⁺ 1.467× in
low grade), CD204 vs iNOS Spearman −0.449.

**Blocker replaced, not removed.** From "no such arm is available to price" to one number in one
named assay: *the fraction of an M2-polarised canine macrophage's phagocytic capacity that CD47
blockade restores against canine B-cell lymphoma.* Bounded in [0,1], load-bearing, measured in no
species for this pairing, so invariant 7 keeps the route open.

**New model-form gap:** the program model has only additive kills with multiplicative retentions,
so an effector-modifying agent (liposomal MP-LPS reverses M2→M1 in vitro; phase 1 tolerance in
**healthy** dogs to 10 µg/kg) is named but cannot be priced.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

Module: `canine_onc.escape.cd47_phagocytic_arm`. Report: `reports/098_*.md`.

## Report 099 — the blocker was mis-specified; the gap is now a count

**Report 098's remaining quantity is retired.** It asked what fraction of an M2-polarised canine
macrophage's phagocytic capacity CD47 blockade restores — presupposing a suppressed capacity. Its
own source (PMID 34438760) identifies M2 by **scavenger receptors** (CD204 = SR-A, CD163 = Hb-Hp
receptor), attributes M2 polarisation **to** phagocytosis of apoptotic bodies, and reports
**tingible body macrophages in large amounts** in the deciding high-grade stratum. Engulfment of
this target in this compartment is histologically observed. The M2/outcome association is real —
it is about anti-tumour immunity (no IL-12, no antigen presentation), not about engulfment.

**What replaces it:** `k = ρ·λ·ε` — effector:target ratio × engulfment events per macrophage per
day × engulfment efficiency. Inverting report 098's in-vivo rate against a *generous* 10% ceiling
on the murine effector fraction floors `λ·ε` at **3.289/day**, which puts the canine requirement at
**2.736 macrophages per hundred tumour cells** at the rate floor, and **0.378–2.736 across the
entire admissible region** (median 1.346, zero unreachable draws).

**The compartment argument is structural:** NSG carries `Il2rg`-null, and PMID 34261794 reports
the same human lesion leaves lymphoid structure in thymus, spleen and appendix but "in neither
lymph nodes nor Peyer patches". Canine multicentric lymphoma is a disease *of lymph nodes*. The
rate was measured without the compartment it must apply in — a direction, not a magnitude (the
mouse keeps splenic red pulp).

**Still OPEN, with a precise blocker.** The deciding count *has been performed* — PMID 34438760
counted immunolabelled cells in 10 HPF per slide in 25 dogs — but the absolute medians appear only
in figures; the published numbers are Poisson log-link contrasts, i.e. ratios without densities.
**"Measured, reported graphically, not extractable here"** is neither "no measured data" nor a
closure. A tumour-cell denominator on the published counts, or the existing canine phagocytosis
assay read as events per macrophage, would settle it.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

Module: `canine_onc.escape.l8_effector_density_model`. Report: `reports/099_*.md`.

## Report 100 — the effector count cancels

**Report 099's blocker is removed by an identity, not by a measurement.** `ρ·λ` is engulfment
events per tumour cell per day; at steady state that is the tumour's cell loss rate, so
`ρ·λ = b − g` and the macrophage count cancels. Accounting on the tumour, not a model of the
effector — its one premise (macrophages clear the loss) is what tingible body macrophages are.

**Inputs, both canine:** `g = 0.090/day` (report 094 from PMID 9839202) and a growth fraction of
**84%** — PMID 33816589's Ki-67 *"recalculated excluding macrophages"*, up from 32.8%. The size of
that correction is itself a measure of how much of the counted field is effector and debris.

**Capacity = 0.330–1.170/day = 3.67×–13.0× the bar** across a swept 16–48 h cycle time.

**Cross-check from the same 13 dogs:** the measured apoptotic index (23.5–68.5%) divided by the
mass-balance flux gives an apoptotic-material persistence of 4.8–50 h, centred near half a day —
digestion inside a macrophage, not the few-hour lifetime of a free apoptotic cell. Two independent
canine measurements agree on the starry-sky picture.

**What is left:** `ε ≥ 0.077–0.273` — how engulfable CD47 blockade makes a *viable* lymphoma cell
relative to an apoptotic one. Not opaque: an apoptotic cell carries two signals (phosphatidylserine
exposure, CD47 loss) and blockade reproduces exactly the second. PMID 27856424's monotherapy
eradication puts `ε > 0`; nothing measures the magnitude.

**Scope declared, not widened:** the growth fraction is from Burkitt-like lymphoma, ~2% of nodal
canine lymphoma, and the source proposes the high apoptotic index as a feature *differentiating*
B-LL from DLBCL. Graded TRANSFERRED, `scope_fraction=0.02`. A macrophage-excluded Ki-67 in canine
DLBCL — a recalculation, not a new experiment — would lift it.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

Module: `canine_onc.escape.l8_clearance_mass_balance`. Report: `reports/100_*.md`.

## Report 101 — the remaining ratio was in the other arm

**The clean step needs no effector quantity.** PMID 27856424 ran two arms from one 100,000-cell
injection: untreated to morbidity in ~21 days, treated to extinction within the 14 treated days.
The added clearance is the difference of the two net rates, `g + r` = **1.0305–1.3046/day** across
the whole admissible region (spread 26.6% of the floor; the terms trade off against the unknown
seeding fraction). The floor alone is **11.4× the bar**.

**A ratio transfers where a rate does not.** `response_ratio = (g + r)/(b − g)` normalises out
effector abundance, throughput and compartment. Floor over the region **1.3465**; times the dog's
slowest admissible spontaneous clearance (0.330/day) = **0.4443/day = 4.94× the bar**. The upper
tail (to 39.5) comes from a vanishing denominator and is discarded, per the same
unphysical-endpoint discipline reports 094 and 098 applied.

**Report 100 corrected:** `b − g` is the clearance *performed*, not the capacity. Its conclusions
stand; the distinction matters because a ratio above 1.0 means blockade recruits spare capacity.

**At report 095's five-route corner:** 0.004339/day without the arm → **0.3598/day = 4.00× the
bar** at this repository's own immune-effector stroma retention of 0.80 (the value both the
anti-CD20 mAb and the tandem effector already carry). Clears at every retention down to 0.20;
**threshold 0.1928**. No double-count: the *added* clearance is added, because the dog's
spontaneous clearance is already inside the net growth rate that defines the bar.

**Still OPEN.** One load-bearing ASSUMED claim remains: the stroma retention of a phagocytic arm.
The corner fails only if a resident macrophage loses more than 80.7% of its engulfment to the
niche it lives in. The mechanistic case against that is an argument, not a measurement, so the
term stays swept and **no route status is changed**.

**Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN → NOT DURABLE.**

Module: `canine_onc.escape.cd47_response_ratio`. Report: `reports/101_*.md`.

## Report 102 — lymphoma L4: OPEN -> CLOSED (first route promotion since report 091)

**Ledger: 5 CLOSED (L1, L2, L3, L4, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 0 OPEN.
Verdict: NOT DURABLE (unchanged).**

L4 closes on macrophage phagocytosis under high-affinity SIRPalpha blockade of canine CD47
(PMID 27856424), the arm derived in report 098 and narrowed by reports 099-101. It is the first
candidate to pass BOTH of L4's filters:

- **p53-independence, passed vacuously.** The target is engulfed and digested; it never
  permeabilises its own mitochondria, so there is no pore for an anti-apoptotic buffer to hold
  shut. The NSG host has no T cells, so the single-agent effect cannot be the
  granzyme-B -> caspase-3 route the HSPPC arm uses.
- **antigen-independence, passed with the escape operator's sign reversed.** CD47 is the
  protective ligand the arm blocks, not a targeting ligand; a CD47-null cell is more
  phagocytosed. The load-bearing experiment gave no opsonising antibody.

Quantities: nine priced arms reach 0.0335/day at L4's corner (37.2% of bar); requirement with
MARGIN_GUARD is 0.0655/day; admissible rate 0.3289-1.5754/day across two independent
derivations; margin at the floor 5.02x; sweep ROBUSTLY_CLOSED at 2002/2002 with zero transitions
over 401 grid points.

Recorded against the closure: the grade is TRANSFERRED; PubMed holds one canine CD47 record and
it is this arm's source; the closure imports a compensating-anti-phagocytic-ligand escape routed
to L9 and L7. Report 101's stroma-retention claim stays ASSUMED and load-bearing for L8.

Guard bookkeeping: L4 is the first CLOSED cell decided against bar*(1+MARGIN_GUARD), so
`guard_consistency_audit` now splits closed cells into `closed_routes_decided_with_the_guard`
and `..._without_the_guard`. `closure_guard_audit`'s contradiction probe now selects its route
by sweep verdict rather than by the literal tag "L4", so a legitimate closure can no longer be
misreported as a guard regression.

**Scope of the promotion, so the two lymphoma objects are not confused.** This moves L4 in
`lymphoma_closure_program`, the PRICED PROGRAM whose conjunction answers the durability
question. It does NOT move L4 in `lymphoma_escapes`' per-regimen ledgers (`chop_ledger`,
`candidate_ledger`, `rabacfosadine_ledger`), because those describe actual regimens and none of
them carries a CD47 arm; the cross-disease census of 250 route cells is therefore unchanged at
23 CLOSED. Adding the arm to a regimen ledger would be a claim about that regimen, which no
source supports.

## Report 103 — lymphoma L8: PARTIAL -> CLOSED

**Ledger: 6 CLOSED (L1, L2, L3, L4, L8, L9) / 4 PARTIAL (L5, L6, L7, L10) / 0 OPEN.
Verdict: NOT DURABLE (unchanged).**

L8 closes on the compartment-resolved condition report 069 itself named: the SHIELDED stratum
must clear bar*(1+G) = 0.099/day on its own, a condition in which the adherent fraction does not
appear. Two facts from PMID 27856424's methods section do the work.

1. **The priced experiment was a DISSEMINATED model** -- 100,000 cells intravenously, which the
   source states engrafted and disseminated throughout the body, contrasted by the authors with
   the subcutaneous model used for the anti-CD20 combination. The rate was therefore measured
   against cells already in tissue, and discounting it again for being in a niche double-counts.
2. **A second arm began at day 6**, once bioluminescence had CONFIRMED dissemination, and
   significantly reduced burden. Its survival null -- which report 098 logged as a measured
   negative -- is quantified here and has no power at the deciding effect size: at the required
   retention and the rate floor, a 7-day course moves survival by 0.8-1.8 days on a 21-day
   control course (4-9%) in cohorts of 7-10. It constrains only the top corner (34-74%).

CAM-DR cannot discount the arm in any case: it raises the APOPTOTIC threshold (beta1-integrin to
PI3K/AKT, BCL-2/BCL-XL, p27) and engulfment runs no apoptotic programme in the target -- report
102's L4 argument applied unchanged, one mechanism answering both routes.

Quantities: priced drug arms reach 0.0027/day in the shielded stratum, short by 36.7x (report
069's figure, unchanged); with the phagocytic arm 0.3316/day = 3.35x the guarded requirement;
sweep ROBUSTLY_CLOSED at 2002/2002 with zero transitions over 401 grid points; retention
threshold if the double-count argument is rejected, 0.2928.

Recorded against the closure: TRANSFERRED grade (murine disseminated niche, not a canine node);
the day-6 effect size is in Fig. 4F and not extractable; report 100's canine in-node flux is a
SCALE CHECK only, because spontaneous clearance is mostly of already-dead cells while blockade
engulfs viable ones; the adherent fraction of canine nodal lymphoma is still unmeasured.

The averaged-model sweep is retired, not kept alongside the deciding one, so exactly one sweep
decides each route; its pivot arithmetic is preserved in the cell's requirement text.

## Report 104 — nine routes were about the cell, one was about the map

Reading all ten lymphoma routes by what each escape ACTS ON shows the taxonomy was never ten
independent requirements. Nine are statements about the tumour cell's phenotype — efflux, antigen,
a signalling node, the mitochondrial pore, the cell cycle, retained backbone sensitivity, the
apoptotic threshold, effector availability, a metabolic dependency. **One is a statement about
where the cell is: L6's blood-brain barrier.** An arm orthogonal to phenotype closes the nine and
leaves the geographic route standing.

L5, L7 and L10 move PARTIAL -> CLOSED against the phagocytic arm of reports 098-103. L6 does not
move and is not claimed to: the arm carries `cns_access = 0.002`, and a sanctuary route is not
answered by an agent that cannot enter the sanctuary. **The priced program now reads 9 CLOSED /
1 PARTIAL / 0 OPEN -> NOT DURABLE.**

- **L5** — engulfment has no cell-cycle gate; extinction of a two-state population requires the
  SLOWER stratum to have been cleared, so the derived rate is already persister-inclusive and
  discounting it again double-counts (report 103's error class); tingible-body macrophages engulf
  APOPTOTIC, hence non-cycling, canine lymphocytes in node (PMID 34438760). Decided against the
  GUARDED requirement 0.031214/day, paying one of report 070's two recorded corrections. Margin
  11.59x.
- **L7** — the arm is not the backbone, and the load-bearing experiment contained no backbone at
  all (CV1-hIgG4 monotherapy, no chemotherapy, no opsonin), so retained backbone sensitivity
  cannot be load-bearing for it. **Report 095 wrote the specification into this cell's own notes
  before the arm was priced**: "one MOMP-independent, antigen-independent, division-independent
  arm at >= 0.090/day". Margin 3.32x against the guarded bar.
- **L10** — the arm imposes no metabolic dependency, so rerouting does not reduce it; it covers
  the whole worst-case retained growth with 27.2% of its rate. Margin 3.68x. Report 067's missing
  glutamine term and the measured L-asparaginase + rabacfosadine negative (PMID 32064697) both
  SURVIVE the closure; the route stopped depending on the model rather than the model being fixed.

Method: unlike reports 102 and 103, the deciding sweep here is the ROUTE's own parameter with the
arm pinned at its rate FLOOR, which is the stricter test. L4 and L8 decide at a pinned corner and
had no route parameter left to sweep, which is why they swept the arm instead. Each superseded
sweep is retired, not demoted: `n_swept_parameters` stays at 8 and only `_decide_l6` still shows
a transition on a 401-point grid.

Recorded against the result: nine of ten cells now share one point of failure and the conjunction
cannot express that; one falsifier (CD47 IHC on an archived canine nodal series) moves all nine;
each closed route's own parameter is now inert, so the sweeps no longer show that it is unmeasured;
and report 102's imported compensating-ligand escape loses the PARTIAL cell it was routed to, which
`l4_phagocytic_closure.IMPORTED_ESCAPE` states as a weakening rather than absorbing.

## Report 105 — the last route had a case report where a population exists

After report 104 the conjunction fails on ONE route, so L6's evidence determines the verdict's
quality. Three things change and the status does not.

1. **A canine population replaces reliance on two dogs.** 18 dogs, seven institutions, 2001-2015,
   median survival 171 d (range 1-1942), 15 of 18 treated beyond prednisone (PMID 30022475).
   Inverted on report 094's pinned depth: 0.069737/day, 77.5% of the bar, deficit 0.020263/day.
   The cohort's longest survival inverts to 98.0% -- **which is arithmetic, not a near miss**,
   because `k = bar - ln(10)*depth/median` is below the bar for every finite median. The cohort is
   better evidence about the compartment and worse evidence for closure, at once. L6's open
   requirement sharpens to a QUANTITY and a SHAPE: 0.0203/day more compartment kill (0.0293/day
   guarded), shown with a CENSORED distribution rather than a median.
2. **Report 068's bench number is bounded from one side.** ACNU decomposes SPONTANEOUSLY at pH 7.4
   by intramolecular cyclisation, the mechanism the symmetric k_dec rests on, with no rate reported
   (PMID 3863922). A half-life exists in human CSF under perfusion, 12-66 min (PMID 9754986), and
   is usable in one direction only: a disappearance half-life bounds chemical decomposition from
   BELOW. `t_half >= 12 min` does not reach the 20.794-minute threshold. phi narrows from
   (0.19384, 0.99426) to (0.22393, 0.98961) and still straddles the required 0.33333. The route
   stays PARAMETER_SENSITIVE for a MEASURED reason rather than an unmeasured one.
3. **The program's one wiring defect is paid.** `_decide_l6` now consumes the derived bracket
   instead of a hardcoded point; the superseded systemic-kill sweep is retired. The status does
   not change (1479/2002), which is what report 068 predicted -- the point was unrepresentative,
   not wrong. What it concealed is now visible: at the bracket's pessimistic end L6's pivot is
   0.4019/day against a backbone sweep topping out at 0.270/day, so that corner is OUTSIDE the
   sweep, where the retired point put the pivot at 0.225/day. The test asserting the import's
   absence is replaced by one asserting its presence, and the audit now reads the verdict module's
   source rather than hardcoding the answer. Report 068's SECOND L6 finding -- that the derivation
   cannot price prednisolone -- is not paid and survives the fix.

Consequences elsewhere: L6 is now the only route pivoting on the backbone (L7 and L8 closed against
an arm that is not the backbone), and the binding threshold ROSE from 0.300/day to 0.401916/day,
landing within 0.04% of the eradication requirement -- recorded as a coincidence from unrelated
chains, not as an ordering.

Why it is still not closed: not because the deficit is large, but because no barrier-independent
arm here has a canine rate. Radiotherapy is the strongest candidate precisely because its
penetration is not a parameter; the cohort's authors decline to attribute outcome to modality, so
it stays unpriced.

### Report 106 — a second canine arm, priced from a controlled comparison

**No route status changed.** Lymphoma remains **9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT
DURABLE.**

`canine_onc.escape.radiotherapy_arm` prices low-dose-rate sequential half-body radiotherapy
(6 Gy) against report 104's recorded requirement for "a second antigen-independent,
MOMP-independent arm with a canine rate". Sources, both canine and both controlled: PMID 42525883
(75 treated vs 115 controls; median PFS 532 vs 296 d, median OS 752 vs 457 d, both P < .0001) and
PMID 37700548 (9 vs 9 blind-matched; **medians not reached** at 730 d vs 261/286 d; HR 0.218 and
0.173).

| Quantity | Value |
|---|---|
| Increment bracket | 0.0030–0.0085/day (3.3–9.5% of bar) |
| Course depth added | 0.97–2.70 logs |
| α_eff (inverted, effective) | 0.233–0.649/Gy |
| `sweep_effective_alpha()` | **ROBUSTLY_OPEN, 0/2002** |
| Routes promoted / demoted | none / none |

Orthogonality: **efflux and antigen YES by physics; the mitochondrial pore NO** (LDR lymphocyte
selectivity attributed to apoptotic induction). So report 104's nine-cell correlation is reduced
on two axes and unmoved on the one that matters most — L4 and L8 still share one mechanism.
Recorded in `orthogonal_arm_closure.the_single_point_of_failure()` as
`partially_decorrelated_in_report_106`, which does not retract the original requirement.

**Cannot bear on L6**: PMID 42525883 excluded dogs with central nervous involvement by design, and
neither paper states the cranial field border. The ceiling is marrow and is measured; no
marrow-sparing variant is priced.

### Report 107 — delivery into the compartment, and why it does not close L6

**No route status changed.** Lymphoma remains **9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.**
`n_swept_parameters` stays at 8; no deciding sweep was added.

`canine_onc.escape.l6_intrathecal_arm` prices intrathecal cytarabine + methotrexate from PMID
37732143 and the six-case series it reviews — seven canine dogs in all.

| Quantity | Value |
|---|---|
| Compartment kill | 0.594–2.970/day (**6.6×–33× bar**), the largest rate in this program |
| Measured compartment burden | 1,900/µL vs 0–5/µL reference = 2.580 logs |
| Per-dose depth (derived from a 25-day relapse) | 0.977 logs = 64.9% of the pinned depth |
| Doses for a 10⁶-cell compartment | 6.14 (the record reports a six-dose schedule) |
| Dogs refused by the depth guard | **5 of 7** (courses shorter than 38.5 d) |
| `sweep_backbone_rate()` (deciding, over the SYSTEMIC rate) | **PARAMETER_SENSITIVE, 1325/2002 (66.2%)** |
| Threshold systemic rate k_sys\* | **0.1046–0.1438/day = 1.16×–1.60× bar** |
| Routes promoted / demoted | none / none |

**The finding.** Adding an ongoing systemic→CNS exchange term makes the two-compartment system
**triangular**, with eigenvalues exactly `g − k_cns` and `g − k_sys`. While σ > 0 the compartment
cannot decline faster than its source; a large compartment kill buys a lower quasi-steady floor
`C* = σ·S/(k_cns − k_sys)`, not a faster decline. Emptying the compartment needs
`S < (k_cns − g)/σ` — 2.54–9.30 logs of systemic depth, 650–2,379 days at the guarded bar, against
a systemic reservoir lifetime of 2,814 days. No module modelled this before:
`program_simulation.simulate_program` partitions the CNS **once at t=0**. Same mathematics as
`l8_shielded_compartment` found across a phenotype boundary, now across a compartment boundary.

**So the binding quantity is the systemic rate.** Solving the integrated system for the rate at
which the compartment first reaches one cell gives k_sys\* = **0.1046–0.1438/day (1.16×–1.60× the
bar)**. Four decades of the unmeasured seeding rate move that by under a third; the whole measured
range of the compartment arm's own rate moves it by under 5%. **Neither arm's rate is binding and
neither is the unmeasured parameter.** Every threshold exceeds the guarded bar (0.0990/day), so the
margin guard alone does not close L6; every threshold sits below the backbone sweep top (0.270/day),
so most of the program's documented range does.

**Corrected in place.** This module's first version pinned the systemic rate at the guarded bar, got
a 2,814-day reservoir lifetime, and reported ROBUSTLY_OPEN. Both were artifacts — an unrepresentative
pin, and a quasi-steady floor evaluated at the initial burden used as a closure test. Withdrawn; the
triangular-system argument stands and is what makes the systemic rate binding.

**Consequences.** Report 105's L6 requirement (additional compartment kill) is **withdrawn as
mis-specified**. The corrected requirement is a systemic rate above k_sys\*. And **L6 is not an
independent route**: its closure is conditioned on the systemic program's
depth, which the ten-cell ledger cannot express — the same class of defect report 104 recorded for
correlated cells, in a different place. Both are carried in `_decide_l6`'s own notes.

### Report 108 — L6's requirement reduced to 11% on one named arm

**No route status changed.** Lymphoma remains **9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.**

**The reconciliation report 107 left open is settled, and was never a disagreement.**
`BACKBONE_KILL_SWEEP`'s top (0.270/day) is verdinexor **alone**, the best single agent; the same
table's seven arms sum to 0.635/day (momp_retention 0.50) and 1.030/day (1.00). Report 084 named it;
the docstring was never corrected, and now is. Neither figure had to be adopted: L6's systemic
threshold sits below several individual arms, so the contested sum is not load-bearing.

**Clearing the reservoir is only half of L6.** The compartment must also be held above the bar while
the reservoir empties. Evaluating each arm on both halves at once (`k_sys = k`, `k_cns = φ·k`):

| Arm | k_sys | φ | k_cns | holds? | closes? |
|---|---|---|---|---|---|
| tandem CD19/CD20 effector | 0.1410 | 1.000 | 0.1410 | **yes** | no (nadir 554) |
| nitrosourea | 0.1500 | 0.600 | 0.0900 | no (**= bar**) | no |
| verdinexor | 0.2700 | 0.050 | 0.0135 | no | no |
| rabacfosadine / L-asn+CB-839 / prednisolone / anti-CD20 | ≤0.150 | ≤0.40 | ≤0.040 | no | no |

**Zero of seven.** The high-access arms are the low-rate arms. L6's requirement is therefore **one
arm at k_cns ≥ ~0.147/day and k_sys ≥ 0.157/day** — the tandem effector at **1.11× its priced rate,
an 11% increase**. Not a rounding error: the nadir is 554 cells against a one-cell criterion, 2.74
logs short, and report 086's unjustified `momp_dependent=False` flag sits on exactly this arm.

**The two deliverable alternatives, each with a measured objection.** By procedure: 13–35 doses with
verdinexor, 37–103 with a nitrosourea, i.e. **0.11–0.92 expected complications** at the measured
1-in-112 rate with one herniation death on record. By summation: `l6_combination_pivot`'s 0.3333/day
would hold the compartment, but PMID 32064697 measured **antagonism** (MPFS 63 d vs 108 d) in this
program's own backbone pairing.

Also fixed: a degenerate case in report 107's `cns_nadir_cells` (`k_cns − k_sys` vanishes at access
1.0, the very arm this report turns on), resolved by taking the limit.

## Report 109 — L6's closure rests on one steroid, and that steroid is a P-gp substrate

**Route status change: none.** Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.

### New module

`canine_onc.escape.l6_glucocorticoid_access` — prices prednisolone's fractional CNS access, the
quantity L6's named closing mechanism turns on, from a measured P-glycoprotein efflux ratio.

### What moved

| Before report 109 | After report 109 |
|---|---|
| L6 blocked on an **unpriceable** parameter (report 068 finding 4) | L6 blocked on **one number with a measured bracket** and a named adverse mechanism |
| prednisolone CNS access = **0.400, ASSUMED**, no derivation | **0.2222–0.3333, TRANSFERRED** from a measured efflux ratio of 4.5 (PMID 22464980) |
| report 108: nearest arm **11.2–13.5% short** | **0.3–4.6% short** inside the declared seeding range; 108's σ default was 100× its own sweep top |
| `BACKBONE_KILL_SWEEP` defined 3× (report 108) | `LYMPHOMA_BAR_PER_DAY` defined **13×**; count pinned by test |

### The decision

- `sweep_measured_access` — the access bracket itself, static: **ROBUSTLY_CLOSED, 2002/2002** at
  the mechanism's shorter censored canine horizon (1218 d, PMID 37756055). The route is not
  blocked on whether the steroid reaches the compartment.
- `sweep_induction_factor` — **the deciding sweep.** P-gp induction as a divisor on access over
  [1.0, 2.0]: **PARAMETER_SENSITIVE, 1146/2002 (57.2%)**. Tolerance is 1.488 at the raw efflux
  edge and 2.233 at the P-gp-attributable edge; the measured class range 1.6–2.0 straddles it.

### Inventory of evidence used

| PMID | DOI | What it supplies | Species / system |
|---|---|---|---|
| 22464980 | [10.1016/j.taap.2012.03.008](https://doi.org/10.1016/j.taap.2012.03.008) | prednisolone efflux ratio 4.5, congener table, non-P-gp floor ≤1.5, induction 1.6–2.0× | human, Caco-2 |
| 19101657 | [10.1016/j.intimp.2008.11.007](https://doi.org/10.1016/j.intimp.2008.11.007) | P-gp function rising with cumulative prednisolone dose (r = 0.55 CD3⁺, 0.48 CD4⁺) | human, T lymphocytes |
| 10537053 | — | acute dexamethasone activation of P-gp at brain endothelium, PKC-dependent, no expression change | rat, GPNT line |
| 15359572 | [10.1023/b:pham.0000036911.49191.da](https://doi.org/10.1023/b:pham.0000036911.49191.da) | quantitative BBB P-gp kinetics (vinblastine Km 16 µM, Jmax ≈ 8 pmol/s/g) | mouse, in-situ perfusion |
| 37756055 | — | the two censored canine observations of the L6 mechanism (1218 d, 2583 d) | **canine** |
| 32064697 | — | the canine combination antagonism that rules out in-compartment summation | **canine** |

All sourced via PubMed.

### Explicitly refused

- Banking the 2583-day result, at which the worst corner of the joint bracket closes. A
  conjunction is evaluated against its weakest support; picking the longer of two observations
  because it yields the wanted verdict is refusal-grade.
- Reading `ARM_TABLE`'s 0.400 as the access. It lies outside the measured bracket, and a test
  (`test_report_109_does_not_fit_the_parameter_to_the_verdict`) pins that neither sweep touches it.

### Coupling recorded, not resolved

L6's binding parameter is set by P-glycoprotein — **L1's mechanism** — and canine ABCB1 carries a
null allele (ABCB1-1Δ), so the parameter is genotype-dependent. Third coupling the ten-cell
ledger cannot express, after L4/L8 (report 104) and L5/L9 (report 100).

### Still owed

- A canine prednisolone CSF:plasma ratio, before and after a course, stratified by ABCB1 genotype.
  One number; collapses the deciding sweep.
- Report 068 finding 4 against `l6_pivot_bracket` — routed around, not discharged.
- Consolidation of the thirteen definitions of `LYMPHOMA_BAR_PER_DAY`.

## Report 110 — The rate closes, the schedule does not

**Route status change: none.** Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.

### New module

`canine_onc.escape.l6_steroid_substitution` — substitutes L6's steroid for the congener the same
assay measures as least effluxed, and prices the schedule the resulting rate must be held for.

### What moved

| Before report 110 | After report 110 |
|---|---|
| deciding sweep (P-gp induction) **PARAMETER_SENSITIVE 1146/2002** | **ROBUSTLY_CLOSED 2002/2002** on the substituted agent |
| induction tolerance **1.488** vs measured ceiling 2.0 | **3.190**, clear of it |
| steroid access **0.2222–0.3333** | **0.4762–0.7143** (non-overlapping) |
| blocker: the priced parameter's drift | blocker: **one arm's canine persistence** |

### Congener selection, on the measurement

| Congener | ER | Status |
|---|---|---|
| hydrocortisone / aldosterone | ≤1.5 | at the non-P-gp floor; no priced lymphoid kill |
| prednisone | 1.8 | prodrug — the brain sees prednisolone's 4.5 |
| **dexamethasone** | **2.1** | **chosen: lowest of the high-potency systemic congeners** |
| fluticasone / beclomethasone | 2.3 / 3.3 | inhaled; no systemic indication |
| prednisolone | 4.5 | the route's current agent |
| methylprednisolone | 5.1 | worse; 6α-methyl is the P-gp determinant (PMID 9452971) |

### The schedule table

| Mechanism | k_cns | days to <1 cell |
|---|---|---|
| nitrosourea + prednisolone, worst / best | 0.1011 / 0.1233 | 1635 / 550 |
| nitrosourea + dexamethasone, worst / best | 0.1138 / 0.1614 | 766 / 261 |
| + tandem CD19/CD20 effector, worst / best | 0.2548 / 0.3024 | **111 / 88** |

Reservoir clearance at `k_sys = 0.250/day` is 158 days, so the compartment — not the reservoir —
sets the schedule.

### Inventory of new evidence

| PMID | DOI | What it supplies | Species / system |
|---|---|---|---|
| 9452971 | [10.1021/js970163u](https://doi.org/10.1021/js970163u) | 6α-methyl as the P-gp substrate determinant; the apparent disagreement reconciled in this module | rat, intestine in situ |
| 3343186 | — | measured canine chronic dexamethasone exposure: adrenal suppression from week 2, hepatic change at 8–16 weeks, topical ophthalmic | **canine** |

Sourced via PubMed. Reused from earlier reports: 22464980, 10537053, 37756055, 42480604, 41376156.

### Explicitly refused

- Reading PMID 3343186's 112 days as a systemic tolerance ceiling. A topical study that reported
  all dogs healthy bounds no systemic schedule numerically.
- Banking the three-arm 111-day schedule against the 112-day window. A one-day margin on an
  unmeasured canine seeding rate is a coincidence, not a closure.
- Reading PMID 9452971 as evidence that P-gp is irrelevant to prednisolone's brain access. That
  reading would void report 109's bracket and favour closure; it imports an intestinal result into
  a tissue whose competing passive term differs.

### Still owed

- A canine in-vivo persistence and B-cell-depletion readout for the tandem CD19/CD20 construct.
  This is now the binding blocker on L6.
- A canine dexamethasone CSF:plasma ratio.
- A measured canine glucocorticoid equipotency ratio (stipulated here, swept sixteen-fold).

### Report 110 addendum — NK arm refused on a missing parameter (negative result)

`nk_effector_arm` has the canine evidence the tandem CD19/CD20 construct lacks (PMID 38631708
first-in-dog trials with no serious adverse events; PMID 41761154 72.00% ± 2.02 killing at 20:1)
and non-MHC-restricted recognition immune to CD20-negative outgrowth. The arithmetic fits too:
3.19 logs remain in the compartment at reservoir clearance under nitrosourea plus dexamethasone,
needing a 0.12–3.68 day persistence half-life against a 1.273–30.551/day peak-kill bracket —
inside the package's existing sweep range.

**Refused anyway.** The arm is priced systemically and this package holds no canine measurement of
NK trafficking into the CNS compartment. Assigning it full access would reproduce the defect
report 086 flagged on the tandem construct. The substitution trades a persistence unknown for a
trafficking unknown. Resolvable by one canine readout: NK or CIK cell recovery from CSF after
systemic transfer.

## Report 111 — L6 is not closable on this evidence; report 110 corrected

**Route status change: none.** Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.

### New module

`canine_onc.escape.l6_schedule_closure` — decides the schedule question against an internally
derived reference, and withdraws report 110's rate closure as conditional on a bracket midpoint.

### The withdrawal

| | report 110 | report 111 |
|---|---|---|
| nitrosourea CNS access | held at `ARM_TABLE`'s 0.600 | swept across report 042's **0.194–0.994** |
| rate verdict | ROBUSTLY_CLOSED 2002/2002 | **PARAMETER_SENSITIVE 891/2002** |
| at the bracket floor | not examined | **sub-bar — never reaches one cell** |

`0.600 × 0.150 = 0.090` is the growth bar to the digit, which is why every prior analysis read as
"the steroid carries the whole decline".

### The schedule criterion

The systemic programme runs 158.3 days (`ln(1e11)/0.160`). A compartment arm finishing inside that
adds no treatment duration. Internal to the model; no toxicity ceiling, no transferred number.

| Steroid corner | required nitrosourea φ |
|---|---|
| dexamethasone, best | 0.9445 (top 6% of the bracket) |
| dexamethasone, worst | **impossible (>1.0)** |
| prednisolone, best | **impossible (>1.0)** |
| prednisolone, worst | **impossible (>1.0)** |

Joint space, 20,000 draws: reaches one cell **77.91%**, finishes inside the window **1.62%**,
sub-bar **17.36%**.

### Explicitly refused

Closing L6 by taking three individually-permitted parameter choices together — nitrosourea
penetration in the top 6% of its bracket, steroid efflux at the favourable assay edge, and no P-gp
induction over four months — because they jointly produce a closure. Fifth refusal of this kind in
the L6 line; the refusal is the result.

### Still owed

- **A canine CSF:plasma ratio for lomustine** — the single highest-leverage number in the chain.
- A check that no analysis takes a bracketed `ARM_TABLE` constant as a point value.
  `audit_route_sweeps` does not currently detect this, and it has now caused two consecutive
  corrections.

## Report 112 — The combination that closes L6, and the rate audit that stops it

**Route status change: none.** Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.

### New module

`canine_onc.escape.l6_combined_arm_audit` — runs the intrathecal arm together with the systemic
backbone for the first time, then audits the rate it depends on.

### The combination

| k_cns | σ | days to <1 cell | ITC procedures |
|---|---|---|---|
| 0.5940 | 1e-8 / 1e-6 / **1e-4** | 50.0 / 79.0 / **107.5** | 15 / 23 / **31** |
| 2.9701 | 1e-8 / 1e-6 / 1e-4 | 37.0 / 66.0 / 94.5 | 11 / 19 / 27 |

Reservoir window: **158.3 days**. Every corner is inside it.
`sweep_itc_rate_with_backbone` and `sweep_seeding_with_backbone`: both **ROBUSTLY_CLOSED
2002/2002** — against report 111's steroid route at **1.62%**.

### The three defects in the rate

| # | Defect | Check |
|---|---|---|
| 1 | annotated "after ITC **+ CNS RT**"; 5 of 7 dogs had radiotherapy | `the_rate_cannot_carry_a_closure` |
| 2 | **no tabulated case reports clearance as an endpoint** | `no_case_reports_cytologic_clearance` → True |
| 3 | window's slow end (10 d) = survival of 3 dogs euthanised for neurological deterioration | `the_ten_days_is_also_a_euthanasia_interval` |

Claim graded **CONTRADICTED**. The input is contradicted by the series that supplies it.

### Explicitly refused

- Bounding the radiotherapy confound with report 106's 0.0030–0.0085/day. That arm is 6 Gy
  half-body LDR from a trial that *excluded* CNS involvement; the confound is CNS-directed therapy
  at up to 44 Gy. Borrowing it because it is small would be using a number from the wrong target
  volume.
- Asserting that the dogs whose CSF cleared are the dogs euthanised at ten days. Not recoverable
  from the review; the coincidence is reported, the identity is not claimed.

### Correction to report 107

Its arithmetic stands in full — triangular-system result, exact integrator, threshold systemic rate
— and `cns_nadir_cells` is what report 112 integrates with, pinned by test. Qualified: the
provenance of the compartment rate, graded as derived from measurement without auditing the
measurement's endpoint.

### Still owed

- **Serial CSF cytology through a multi-dose canine intrathecal schedule, without concurrent CNS
  radiotherapy, in dogs alive at the end of the window.** This is now the single binding blocker on
  L6, and nothing in the programme substitutes for it.
- A general detector for bracketed constants used as point values, and for module constants never
  exported. Both defects were hit again while writing this report.

## Report 113 — L6: a measured kinetic ceiling replaces a confounded clearance rate

`canine_onc.escape.l6_sphase_ceiling`. **L6 stays PARTIAL; the programme stays NOT DURABLE.**

**What the module adds.** Intrathecal cytarabine and methotrexate are both S-phase specific, so
their kill rate is bounded by the rate at which cells enter S phase. That rate is measured in dogs:
PMID 10598945 gives median Tpot 3.4 d, Ts 7.23 h, LI 12.49% in 42 dogs with untreated lymphoma, so
`ln2/Tpot = 0.20387/day`, 2.27× the growth bar.

**It convicts report 107's rate independently of report 112.** The 0.5940–2.9701/day clearance
bracket is 2.91×–14.57× that ceiling. An S-phase-specific pair cannot produce it; something killing
outside S contributed, and the one non-cycle-specific modality in those cases is the radiotherapy
report 112 found by auditing the constant's annotation. Provenance and kinetics convict the same
number by unrelated routes, which is the strongest corroboration this cell has had.

**The third arm.** The ceiling alone closes up to σ = 2.54e-5/day and fails at 1e-4. A
non-cycle-specific compartment agent needs supply only 0.00924/day (10.3% of the bar).
Glucocorticoid apoptosis is transcriptional (NR3C1 → BIM), not cycle-gated, and human triple
intrathecal chemotherapy already delivers it into the compartment (PMID 11354696). Access is 1.0 by
construction. The three-arm rate is 0.30387/day and finishes in 76–119 d against the reservoir's
158.3 d at every declared seeding decade, in 11–17 procedures rather than report 112's 31.

**Reports 109–111's objections are dissolved, not overridden.** The nitrosourea penetration
midpoint, the steroid efflux edge and the no-induction assumption are all barrier-penetration
parameters. None applies to a drug placed in the CSF. This is a change of mechanism, not a
re-reading of the same parameters.

**Why it is still PARTIAL.** The deciding sweep is Tpot over its admissible range (Ts to ln2/bar,
0.301–7.702 d) and returns PARAMETER_SENSITIVE. The combination closes for Tpot ≤ 6.128 d — a
cell-loss factor ≥ 20.4% against 55.9% at the measured median — and the fraction of dogs above the
ceiling is not in hand. `sweep_seeding_at_three_arm_rate` and `sweep_backbone_at_three_arm_rate` are
both ROBUSTLY_CLOSED and are explicitly declared as *not* the deciding sweep, because electing a
robust sweep as the deciding one is choosing the sweep that produces the verdict.

**Inventory.** No enumeration or numbers were ported from another branch. The Tpot, Ts and LI
medians are from PMID 10598945; the second cohort (PMID 8647231, 55 dogs) is cited for per-dog
measurability and is not used as a value. `LYMPHOMA_BAR_PER_DAY` is imported, not redefined — the
count of independent definitions stays at 13.

**Blocking quantity, restated.** No longer a prospective trial. It is the fraction of canine
high-grade lymphomas with Tpot above 6.128 d, and 97 dogs' worth of Tpot already exists in the
literature (PMID 10598945 n=42, PMID 8647231 n=55). A retrieval, not an experiment.

**A guard that bit.** The claim was first scoped `stratum` on the per-dog result;
`Provenance.__post_init__` refused it for want of a population fraction, which is precisely what is
missing. It is scoped `population` instead — the ceiling bounds a mechanism, not a subgroup — and a
regression test pins that the guard still refuses a fraction-less stratum claim.

**Addendum — where L6's residual gap sits.** `Tpot = lambda * Ts / LI` inverts the Tpot ceiling into
a labelling-index floor: the combination fails below LI = 4.92% (λ=1), against a measured median of
12.49% in the same 42-dog cohort. PMID 10598945's own LI ≥ 20% stratum sits at Tpot ≤ 1.506 d, deep
inside the ceiling. The dogs this mechanism does not close are therefore the *slowly proliferating*
ones — which that paper found to have longer remission duration on chemotherapy alone. The residual
risk sits in the indolent tail rather than in the aggressive disease the programme targets. This
locates the gap and does not close it. Both cohorts return a bare PMID with no PMCID, so the
distributions are published but not reachable from this environment: a journal-access problem, not a
new-animal problem.

## Report 114 — L6: report 113's Tpot sweep corrected for self-consistency

`canine_onc.escape.l6_self_consistent_kinetics`. **L6 stays PARTIAL; the programme stays NOT
DURABLE.**

Report 113 swept Tpot while the integrator pinned growth to `LYMPHOMA_BAR_PER_DAY`. Since
`g = (ln2/Tpot)(1 - phi_L)`, that forces the cell-loss factor to absorb the variation, and report
113 published the absorbed quantity ("closes iff cell loss >= 20.4%") as a finding. Withdrawn, along
with the 4.92% labelling-index floor derived from it.

**The identity.** With the S-phase ceiling as the compartment arm, `k_cns - g = b*phi_L + S`: the
S-phase kill and the growth term cancel exactly. What clears the compartment is the cell-loss rate
plus the non-cycle-specific arm, not the cycle speed — a sharper statement of why the S-phase arm
alone could never carry the route.

**Both directions.** Slower disease clears systemically faster, so the reservoir window shrinks while
the compartment rate tends to the steroid term alone: report 111's criterion is *harder* for indolent
disease. On a binary reading the plane closes at 28.7% against report 113's 92.46%. But only 7 of
6,162 admissible points fail to clear the compartment at all; elsewhere the overshoot is a median of
34.4 d and at most 65.8 d, with 97.8% inside 60 days. At the measured median Tpot the combination
closes across the entire cell-loss range (ROBUSTLY_CLOSED 2002/2002). Both 92.46% and 28.7% were
misleading — the first by pinning growth, the second by reading a near-miss as a failure.

**Why still PARTIAL.** Whether a <=66-day overshoot defeats the closure needs a toxicity ceiling for
extended intrathecal glucocorticoid. Report 110 refused the one canine candidate (PMID 3343186) as
topical ophthalmic dosing, and none exists here. `sweep_tpot_self_consistent` is the corrected
deciding sweep and returns PARAMETER_SENSITIVE.

**What stands from report 113.** The S-phase ceiling from 42 dogs, its conviction of report 107's
clearance bracket, the third-arm identification, and the dissolution of reports 109-111's
penetration objections. None depends on how growth was wired.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both granted inputs are declared in `stipulated_inputs`.

## Report 115 — the fourth agent eliminates the overshoot; one transfer stops the closure

**The question report 114 left unasked.** Report 114 tolerated a bounded overshoot (median 34.4 d,
max 65.8 d) and went PARTIAL for want of a toxicity ceiling to adjudicate it. The alternative is to
*eliminate* the overshoot rather than tolerate it. Scanning the non-cycle-specific supply upward
gives a requirement of **0.16265/day** — a deficit of 0.06265/day over prednisolone alone, which is
0.696x the lymphoma bar. That number is derived before any agent is chosen.

**The agent.** According to PubMed, thiotepa is one of only three or four agents in routine
intrathecal use, named independently by PMID 12057097, PMID 15813508, PMID 9696379 (indexed under
*Alkylating Agents*) and PMID 26827696; two of them state intra-CSF therapy is efficacious chiefly
for haematopoietic neoplasms, with lymphoma among the best responders — the programme's own
histology. An alkylator forms DNA adducts in any cell-cycle phase, so it is not bound by the
`ln2/Tpot` ceiling of report 113.

**Result.** At the repository's alkylator-class rate (0.1500/day) with access 1.0, **1552/1552
in-scope points close with 0 overshoots**, against **432/1552 with glucocorticoid alone (1120
overshoots)**. The in-scope sets are identical, so the fourth agent and not the scoping does the
work. Unchanged at systemic-completion caps of 365/730/1000/3650 d. All four declared seeding
decades close. The Tpot decomposition at the four-agent rate is 666 closing, **0 compartment
overshoots**, 335 backbone failures, 0 quasi-steady floors.

**Why still PARTIAL.** The deciding sweep is now the **site transfer**: both non-cycle-specific arms
are priced from systemic canine rates and granted CSF access of 1.0. A common discount is tolerated
only to 65.1% — a margin of **1.537x**, not the 2.39x the marginal agent suggests.
`sweep_site_transfer_discount` returns PARAMETER_SENSITIVE (297/2002, 14.84%), `_status_from_sweep`
maps that to PARTIAL, and `RouteDecision.__post_init__` would refuse a CLOSED status set against it.

**The experiment that settles it.** A CSF lymphoid-kill rate for an intrathecal alkylator or
glucocorticoid in the dog — serial CSF cytology through a quadruple intrathecal schedule, inverted
the way report 107 inverted the 25-day relapse interval.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both granted inputs are declared in `stipulated_inputs`.

## Report 116 — the index case was never unconfounded; the pricing survives its first out-of-sample test

**Why.** Report 115 left the systemic-to-CSF site transfer of two compartment arms as its deciding
sweep. Rather than model on top of it, this report reads the full text of the primary source the
whole L6 arm rests on — PMID 37732143, PMC10507905 — instead of its abstract.

**Correction.** Report 113 called the index case "the one unconfounded canine ITC datum" and credited
its inverted depth (0.9772 logs, 0.6429/day, a 3.02x margin) to the *intrathecal* arm. Table 2 shows
continuous systemic glucocorticoid for all 35 days before the ITC and across the 25 days after it,
plus vincristine on day 44 and doxorubicin on day 51 — inside the interval. `had_radiotherapy = False`
stands; the attribution does not. **The 3.02x margin is withdrawn.** Fifth instance of the defect
class of report 114.

**Upgrade.** Report 112 inferred that `CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)` is the radiotherapy
cohort's. The source states it: the other five cases "received additional local treatment, including
CNS radiotherapy, which led to ... clearance of CSF lymphoid neoplastic cells between 2 and 10 days
later." All six prior cases had single-agent intrathecal cytarabine; LaRue's — cytarabine alone, no
radiotherapy — had no response and was euthanised after 3 days. Report 107's bracket is
radiotherapy-priced by the source's own words.

**The new test.** Nine reports priced L6's arms without ever checking one against an observed canine
CNS trajectory. Table 2 is one, and three predictions from constants fixed beforehand all hold:
glucocorticoid alone priced sub-bar (0.04000 vs 0.09000/day) against day-35 CNS PD; nitrosourea alone
priced at exactly the bar, which this repository says "closes nothing at any horizon", against CNS CR
at days 14-28 — **favourable**, so `NITROSOUREA_ACCESS = 0.600` is conservative; and the combination
clearing, against resolution within 24 h holding 25 days. Sign tests only: no post-ITC CSF sample
exists, so no rate is measured.

**Route resolution.** Pricing each arm on the route it is actually given by removes the
glucocorticoid's site transfer entirely — the index case dosed it systemically q24h, exactly as
`ARM_TABLE` prices it, access factor included. Injected alkylator 0.15000 + systemic glucocorticoid
0.04000 = **0.19000/day** against 0.16265/day required (**1.168x**). The injected arm's compartment
access is floored at **0.600** by `NITROSOUREA_ACCESS`, since an injection into the compartment
cannot deliver less to it than the systemic route does.

**Why still PARTIAL.** The deciding sweep is one number: injected-arm compartment access, floored at
0.600 and needing **0.8176**. `sweep_intrathecal_access` returns PARAMETER_SENSITIVE (798/2002,
39.86%); `sweep_steroid_access_at_full_injection` likewise (903/2002), and the 0.400 it varies is
recorded as underived. Report 115's class transfer is unchanged.

**Net movement.** From "a common discount on two arms, floor 65.1%" to "one arm's compartment access,
floored at 60% by this repository's own systemic constant, needing 81.8%."

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both granted inputs are declared in `stipulated_inputs`.

## Report 117 — the access was derivable, and the agent's own PK refutes the injection

**The error corrected is this repository's own.** Reports 115 and 116 swept the injected alkylator's
compartment access as a free scalar, report 116 flooring it by a delivery argument one section after
withdrawing report 113's margin for the same class of error. Access is the ratio of achieved CSF
exposure to the exposure that priced the systemic rate, and compartment pharmacokinetics derive it.
Sixth instance of report 114's defect class, committed in the module that recorded the fifth.

**The identity.** From the steady-state ratio `R = PS/(PS+Vf)` comes `PS = Vf·R/(1-R)`, so an
intrathecal bolus is cleared at `Vf/(1-R)` and has exposure `Dose·(1-R)/Vf`. The barrier permeability
and the CSF **volume** both cancel — discharging a debt carried since report 107, after two failed
searches for a canine CSF volume. PMID 1119314 measured canine CSF formation at 0.065 mL/min in dogs
of 12-17 kg, pressure-independent. Both identities verified against direct integration to 1e-12.

**The consequence is not intuitive.** An injection's worth scales with `1-R`: an agent that crosses
the barrier freely has no separate compartment to inject into. Intrathecal dosing pays for agents
*excluded* from the CSF. The magnitude probe confirms the route is worth twofold or better across
98.4% of ratios below 0.99 — where it applies.

**Thiotepa is not such an agent.** PMID 2491958 measured CSF:plasma AUC ratios of 1.01 and 0.95 for
thiotepa and tepa in a 19-child Phase I cohort, "nearly identical to simultaneous plasma
concentrations". Reports 115 and 116 chose thiotepa *because* it is used intrathecally; its own PK
says that route adds nothing. The injected arm is **contradicted, not unproven**, and
`intrathecal_auc` refuses the calculation at a ratio >= 1 rather than returning a flattering number.

**The replacement needs no grant.** At parity a *systemically* dosed thiotepa delivers full plasma
exposure to the compartment: access measured at ~1.0, against `NITROSOUREA_ACCESS = 0.600` for the
priced lomustine. Systemic thiotepa 0.15000 + systemic glucocorticoid 0.04000 = **0.19000/day**
against 0.16265 required (**1.168x**) — the same total as report 116, reached with no access grant,
no intrathecal procedure, and no 1-in-112 complication rate. Report 110's schedule question and
report 112's radiotherapy-confounded bracket leave this arm's critical path: they are questions
about injections.

**Why still PARTIAL.** The deciding parameter changes meaning rather than disappearing: thiotepa must
be at least **81.8%** as potent systemically as the priced canine lomustine.
`sweep_relative_potency` returns PARAMETER_SENSITIVE (186/2002, 9.29%).

**Net movement.** From a delivery assumption about a procedure to a potency comparison between two
systemic alkylators. Better posed, cheaper to settle, still open.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both stipulated inputs are declared in `stipulated_inputs`.

## Report 118 — radiotherapy is refused by measurement, not by missing data

**The omission.** Report 112 convicted the clearance bracket because five of six canine cases
carried CNS radiotherapy; the repository then left radiotherapy as a confound and never priced it as
an arm, despite its being barrier-independent by physics and received by the two longest-surviving
dogs (286 d with 44 Gy, 84 d with six fractions). `radiotherapy_arm` prices low-dose-rate
**half-body** RT at 6 Gy and rightly refuses it for L6 — a sound conclusion about a different
modality. There is no canine CNS-lymphoma radiotherapy literature at all.

**The refusal.** PMID 10563430: at 40 Gy plus a 20 Gy boost the RTOG measured local control of
**39%** with **79% of recurrences inside the 60 Gy region**, against **75-90%** for the same
histology outside the CNS at a lower dose — hold histology fixed, change only the compartment, and
2.1x of the control disappears. The source also states the disease has **no classic dose response**
but a threshold (30 to >50 Gy), which refuses the linear-quadratic form on its own terms.

**The model is falsified by this repository's own numbers.** The alpha reproducing exactly the
7.00-log compartment burden at 60 Gy in 2 Gy fractions is **0.2239/Gy**, which lies *below*
`radiotherapy_arm`'s whole inverted range (0.233-0.288): every value in it predicts eradication,
giving 7.29-9.00 logs. Measured, 39%. The range is read from `effective_alpha_bracket()` rather than
hard-coded from that module's prose, where it is stated in a docstring and exported as no constant.

**What the failure is.** Delivery is excluded (recurrences in-field), penetration and target by
physics, cycle-gating by interphase apoptosis. What remains is a resistant subpopulation inside a
fully dosed volume — **L7 surfacing inside L6**, a coupling the ten-cell conjunction cannot express
(report 104's recorded cost). This also supplies the account report 112 lacked for the three
irradiated dogs euthanised within ten days.

**Not refused:** consolidative radiotherapy. PMID 17947720 reports 23.4 Gy after chemotherapy-induced
CR with 2-year OS 67%. Consolidating a remission something else induced is a different claim.

**Corroborated:** report 117's systemic thiotepa arm. PMID 27132696 (IELSG32/MATRix, n=227,
randomised) raised complete remission from 23% to 49% by adding systemic thiotepa (HR 0.46) — the
right compartment, contribution isolated by randomisation. A human CR proportion, not a canine kill
rate, so report 117's deciding sweep is untouched.

**Claim grade.** CONTRADICTED and non-load-bearing: a refusal closes an avenue, it does not create
an open gap.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13.

## Report 119 — a detector for the defect class, and the repair of eight instances

**Route status changed: none. Verdict unchanged: NOT DURABLE (9 CLOSED / 1 PARTIAL / 0 OPEN).**

Reports 114–118 each recorded one instance of a single defect — a dependent, derivable or
jointly-produced quantity used as though it were free — in six distinct forms, seven occurrences,
two of them committed in the module that recorded the previous instance. `audit_route_sweeps`
detects none of them. Report 119 builds `canine_onc.escape.defect_class_audit`, which parses the
package's own source and runs three syntactic checks. It found 33 instances and an eighth occurrence
of the defect class **inside report 117's code, committed the day before the detector existed**.

### Inventory

| Added | Purpose |
| --- | --- |
| `defect_class_audit.py` | `unowned_rate_literals`, `duplicate_ownership`, `prose_only_values`, `audit_dependent_quantities`, `the_audit_found_risk_not_drift`, `is_distinctive`, `QuantityFinding` |
| `cns_kinetics.L6_PIVOT_PER_DAY` | the single owner of 0.225/day — four modules stated it in prose, three hard-coded it, one as `0.2250`, and no constant held it. With `REPORT_036_ASSUMED_PENETRATION` and `the_pivot_is_the_quotient()` recording that it is `bar / φ`. |
| `l6_measured_population.L6_DEFICIT_PER_DAY` | the single owner of 0.020263/day, with `MEASURED_POPULATION_SUPPLY_PER_DAY` and `the_deficit_is_the_difference()` |
| `unpriced_arm_census.ASSUMED_BAR_OVER_KILL_RATIO` | the 0.30 ratio, previously a bare literal in two places |

### Repaired

- **`0.0255/day`**, a canine-*measured* oncolytic rate, had **six competing owners** plus three bare
  literals, and `l4_conjunction_pricing` states L4's whole closure as `p >= bar − 0.0255`. One of
  the nine CLOSED routes therefore rested on a quantity with no single owner and no pinning test.
  Consolidated onto `antigen_independent_stack.ONCOLYTIC_MEASURED_KILL_PER_DAY`.
- **`L4_GAP_PER_DAY = 0.0645 - 0.0255`** and **`L6_L7_GAP_PER_DAY = … - 0.273496`** each hard-coded a
  subtrahend another module owns. Both are now expressions over `L4_THRESHOLD_PER_DAY`,
  `ONCOLYTIC_MEASURED_KILL_PER_DAY` and `CONSERVATIVE_PROGRAM_KILL_PER_DAY`. The values were already
  right — this removes the drift risk, not an error.
- **`l6_csf_clearance_identity`** no longer hard-codes report 116's `0.8176` into a narrative string;
  it calls `required_relative_potency()`, which computes the identical arithmetic.

### The result is negative, and that is the finding

Every flagged value was numerically **consistent wherever it appeared**. The defect class produced
drift *risk* across the package and **no actual drift**: the nine CLOSED routes and L6's PARTIAL do
not rest on an arithmetic error. A fingerprint of all 402 module-level constants taken before and
after the repair shows **no changed literal**; `program_closure_summary`, `audit_route_sweeps`
(`n_swept_parameters` 8), `audit_closure_guards` and `guard_consistency_audit` are all unchanged.
Findings fell 33 → 18, and the residue is pinned so the next instance fails a test.

## Report 120 — migration resolution: the sealed box is an upper bound

**Route status changed: none. Verdict unchanged: NOT DURABLE (9 CLOSED / 1 PARTIAL / 0 OPEN).**

Report 118 located L6's residual failure as a resistant subpopulation inside the sanctuary (L7
surfacing inside L6) and recorded that the ten-cell conjunction cannot express it. The couplings in
`coupled_escape` are scalar cap algebra with no spatial dynamics, so nothing in the package could
price it. Report 120 adds the dynamics.

### Inventory

| Added | Purpose |
| --- | --- |
| `l6_migration_resolution.py` | `two_compartment_abscissa` (closed form), `two_compartment_requirement`, `MigrationChain` (3-compartment Metzler chain, Perron root by power iteration), `sealed_box_requirement`, `fully_mixed_requirement`, `required_kill_at_detachment`, `sweep_adherent_detachment`, plus the three results and `this_does_not_close_l6` |
| `CANINE_VENTRICULAR_CSF_ML = (0.97, 2.94)` | canine ventricular CSF volume, 3D MRI, 12 dogs of 7.5–35.0 kg (PMID 28244335) — **discharges the volume debt of reports 107 and 117** |
| `ventricular_turnover_per_day()` | 13.2–40.0/day, from canine volume × canine formation (PMID 1119314) with overlapping weight cohorts |

### The three results

1. **Conservative migration can only lower the requirement** (972-point grid, max excess 1.11e-16,
   648 exact ties). `bar/(a·r)` — the form behind the 0.225/day pivot — is an **upper bound**. This
   inverts the premise `coupled_escape` rests on: coupling that *adds* cells is harder, coupling
   that *moves* them is not.
2. **Egress relieves ~1:1; ingress is neutral at the margin.** At the sealed requirement the
   sanctuary is at break-even and the systemic compartment in surplus, so leaving is gain and
   entering is free.
3. **Canine ventricular CSF turns over 13.2–40.0×/day** — 1300–4000× the egress at which relief
   begins. At that turnover the requirement falls from 0.2250 to 0.0913–0.0940/day, within 1.5–4.4%
   of the fully-mixed limit. **A CSF-suspended population is not a kinetic sanctuary.**

### Why L6 stays PARTIAL

Eradication is a conjunction over sub-populations and the **least mobile** one sets the requirement.
Adhesion exempts a cell from bulk flow, so the adherent leptomeningeal/parenchymal fraction survives
Result 3 untouched; its detachment rate δ is unmeasured and **at δ = 0 the sealed requirement stands
exactly**. Relief is slow — δ ≈ 0.03/day (23-day adherent half-life) buys 22.7%. The deciding sweep
over δ across four decades is **PARAMETER_SENSITIVE, 93/202 (46.0%)**.

**What moved:** L6's deciding parameter changes from an assumed penetration φ to the detachment rate
of adherent CNS lymphoma cells — the first time this route's open quantity has been a physical rate
rather than a stipulated share.

## Report 121 — adhesion-directed mobilisation, and L6's residue relocating a third time

**Route status changed: none. Verdict unchanged: NOT DURABLE (9 CLOSED / 1 PARTIAL / 0 OPEN).**

Report 120 made L6 turn on the detachment rate of adherent CNS lymphoma cells and showed that only
egress relieves the requirement. Report 121 prices the arm that follows — and records why the obvious
one does not work.

### The arm

| Item | Value |
| --- | --- |
| Requirement (derived) | **δ ≥ 0.01955/day**, a **35.4-day** adherent half-life, against report 117's 0.19000/day supply |
| Canine mechanism evidence | CXCR4 antagonism mobilises niche-adherent cells same-day, dose-quantified, **18 dogs** (PMID 16105977, PMID 30221450) |
| CNS axis evidence | PCNSL tumour cells consistently express CXCR4 with CXCL12 presented by cerebral endothelium and astrocytes (PMID 17641901, PMID 15967804) |
| Compartment specificity | CXCR4 among alterations separating **69 PCNSL from 969 DLBCL** (PMID 36342081) |
| Druggability | LY2510924, IC₅₀ 0.079 nM binding / 0.26 nM migration on CXCR4⁺ lymphoma cells (PMID 25504752) |
| Deciding sweep | `sweep_candidate_detachment`: **PARAMETER_SENSITIVE, 1089/2002 (54.4%)** over five decades |
| Claim grade | **TRANSFERRED**, declared direction, **not load-bearing** |

**An entry blocker buys nothing.** Report 120's result 2 prices ingress at zero at the margin, so a
VLA-4 / natalizumab-type agent — the first drug anyone would reach for — is worth nothing against an
established sanctuary. The model asks for the opposite sign of intervention.

**This is the first L6 arm that is not a kill rate.** Every `ARM_TABLE` entry is a kill rate per day;
this one changes a transport coefficient. The programme's arithmetic has no slot for that, which is
one reason eleven reports never reached it.

**The margin is not spent.** No detachment rate for CNS lymphoma is measured in any species; the
35×–213× margin transfers across cell type and compartment and is declared as such.

### The structural finding

| Report | Pressure applied | Where L6's residue went |
| --- | --- | --- |
| 118 | radiotherapy refused on measured in-field failure | L7 inside L6 |
| 120 | sealed-box pricing shown to be an upper bound | a migration coefficient |
| 121 | the detachment dichotomy | L5 inside L6 |

Three times, pressing L6 has moved its residue into a cross-route coupling the ten-cell conjunction
cannot express. **L6 is not a single route and will not close as one.** Closing it means deciding the
L5×L6 and L7×L6 couplings — which `coupled_escape` can already express but the lymphoma ledger has
never invoked — or measuring the adherent detachment rate directly.

## Report 122 — L5 × L6 and L7 × L6 decided for the first time

The lymphoma ledger had never invoked `coupled_escape`, although it has been able to express
persister-in-sanctuary and clonal-in-sanctuary couplings since report 059. Both are now decided,
and both are **OPEN**.

**Why they reduce to one question.** L5 and L7 are closed by *the same arm* — CD47/SIRPα
blockade at 0.3289/day from `cd47_phagocytic_arm.net_rate_bracket()`. Against the guarded bar
the coupled cap `beta + phi·kp` demands a compartment reach of **φ ≥ 0.30097** (β = 0), or
0.14896 at a generous β = 0.05/day.

**The arm does operate in the compartment.** Resident microglia are a measured, sufficient
effector: in-vivo tumour-cell phagocytosis rose 0.9 % → 8.7 % under anti-CD47 with peripheral
macrophage recruitment genetically ablated, with a significant survival benefit (P = 0.049)
(PMID 30602457). The axis is efficacious in patient-derived orthotopic xenografts of five brain
tumour types, and intraventricular delivery enhances activity against disseminated leptomeningeal
disease (PMID 28298418). Measured antibody CSF:serum ratios are 0.14–2.04 % (PMIDs 11697503,
15678918, 17159499) — a 14.7–126× linear shortfall that this report shows must **not** be
reported as the refusal, because a blockade arm's effect saturates in concentration.

**The refusal is a measurement.** Every arm of the orthotopic experiment reached morbidity with
no censored survivor, and the authors state the modest efficacy of the arm alone. Report 034's
rule — a finite median refutes, only censored survival closes — therefore puts the
in-compartment monotherapy rate below the bar. **This is the first of eleven consecutive L6
reports whose shortfall rests on an experiment rather than on the absence of one.** An
independently derived rate `(E:T)·Δf/τ` straddles the bar with a median of 0.1049/day against a
guarded bar of 0.0990/day, which is the arithmetic signature of a benefit without cures.

**Where the deficit is.** Not delivery and not effector density: a missing pro-phagocytic
surface signal (calreticulin / phosphatidylserine). That makes in-compartment closure a
*combination* requirement whose partner changes a surface signal and kills nothing — the fourth
thing the kill-rate-only `ARM_TABLE` cannot hold, after radiation-as-kill (118), a transport
coefficient (121) and a detachment rate (121). Report 118's radiotherapy refusal still stands
and is narrower in scope than the ledger has been treating it: calreticulin translocation needs
neither MOMP nor division.

**Ledger effect: none.** L6 stays PARTIAL, nine routes stay CLOSED, the programme stays NOT
DURABLE. What changed is the *reason*, and a stated structural consequence the ten-cell
conjunction cannot express: two of the nine CLOSED cells rest on one arm, and inside the one
compartment that is not closed, that arm is measured sub-bar.

Module: `canine_onc.escape.l6_effector_reach` (33 exports). Credit: the enumeration and the
0.3289/day rate are this platform's own (reports 098, 101); the compartment evidence is external
and transferred, with the direction declared.

## Report 123 — the priming combination priced in-compartment, and short

Report 122 located L6's in-compartment deficit in a missing pro-phagocytic surface signal and
named fractionated radiation as the first candidate partner, unpriced. That experiment exists
(PMID 40912739): fractionated RT plus anti-CD47 in orthotopic brain tumour models, with DAMP
induction and survival both measured.

**The mechanism held.** RT induced surface phosphatidylserine and calreticulin dose-dependently
and synergised with anti-CD47 for macrophage phagocytosis in vitro. **The magnitude did not.**
Inverting the measured median extensions (treatment from day 18; `k = g·[1 − (T_c − t0)/(T_t −
t0)]`, `g = L·ln10/T_c`, with `L` swept over this platform's own lethal-burden bracket) gives,
against the guarded bar of 0.0990/day:

| model | derived kill (/day) | verdict |
|---|---|---|
| BT245 (DMG PDX) | 0.05103–0.06604 | 1.50–1.94× short, ROBUSTLY_OPEN |
| SU-DIPGXVII (DMG PDX) | 0.00959–0.01241 | 7.98–10.33× short, ROBUSTLY_OPEN |
| CT-2A (syngeneic GBM) | 0.14489–0.18753 | clears 1.46–1.89×, ROBUSTLY_CLOSED |

Clearing would require 3.9e11 intracranial cells for BT245 and 1.2e40 for SU-DIPGXVII, so the
refusal is invariant over the only unmeasured input. The single clearing model is the
immunocompetent one, which also took 10 Gy rather than 6 and the weaker anti-mouse antibody —
and in which, unlike both NSG models, **each monotherapy extended survival on its own**. That
margin is most plausibly adaptive immunity, already priced under L9, and is not available to L6
without double-counting.

**Ledger effect: none.** L6 stays PARTIAL, nine routes stay CLOSED, the programme stays NOT
DURABLE. Two consecutive reports have now refused L6 on experiments that were run rather than on
absent data, and the deficit is now a quantified 1.5–10× rate gap in a named two-agent
combination in the right compartment.

Module: `canine_onc.escape.l6_primed_combination` (19 exports). The lethal-burden bracket and
implant count are reused from `cd47_phagocytic_arm`; no new constant was introduced.

## Report 124 — L6 site-resolved; the intraventricular route priced and exhausted

Report 123 named intraventricular delivery as the last unexhausted route: the one route for
which reach is vacuous, since an agent injected into the ventricle is at full CSF concentration
by construction (PMID 28298418 reports intraventricular Hu5F9-G4 enhancing activity against
disseminated leptomeningeal disease). This report prices it, and the answer partitions.

**L6 is three sub-compartments, each with canine evidence**: CSF-suspended (PMID 37732143,
1900/uL against a 5/uL ceiling), leptomeningeal adherent (same material plus report 121's
detachment dichotomy), and intravascular/intraparenchymal (PMID 36329600: 12 dogs, 7 centres,
histologically confirmed CNS intravascular lymphoma with meningeal AND parenchymal vessels
plugged by neoplastic lymphocytes and intraparenchymal lesions). This discharges the standing
platform item "site-resolve escape universes by anatomical compartment" for lymphoma L6.

**Penetration is derived, not asserted.** Residence time inverts the platform's own measured
ventricular turnover (0.60-1.82 h); depth is `x = sqrt(2*D*t_res)`. Sweeping D over two decades
gives **0.066-1.14 mm**, ROBUSTLY_OPEN against a centimetre-scale organ (0/2002 samples). The
square-root dependence is what makes the assumed D safe: ten-fold more diffusivity buys 3.2-fold
more depth. Inverted, 1 cm takes 44.5 days against a bolus lasting under two hours.

**The partition**: intraventricular delivery serves the CSF-suspended and leptomeningeal
sub-compartments at phi = 1, and misses the intraparenchymal one by 8.7x at the generous end.
Under report 120's conjunction rule that missed sub-compartment sets the requirement -- and it
is reached by the systemic route, which is exactly the configuration reports 122 and 123
measured sub-bar and 1.5-10.3x short. Dose does not help: depth is set by diffusivity and
residence time, not concentration.

Recorded as cutting the other way: a cell in a vessel **lumen** sees plasma-level antibody and
circulating phagocytes, so for that fraction phi = 1 by location and L6 may not apply at all.
Only the extravascular parenchymal deposit is in the binding claim.

**Ledger effect: none.** L6 stays PARTIAL, nine routes stay CLOSED, NOT DURABLE. The arm is
decided OPEN *per sub-compartment*, a status shape the ten-cell ledger cannot express and which
therefore changes nothing in it.

Module: `canine_onc.escape.l6_site_resolution` (20 exports).

## Report 125 — L6: the trafficking + replicating arm the platform already owned

**Module:** `canine_onc.escape.l6_viroimmunotherapy_arm` (40 exports). **Verdict: OPEN.** L6 stays
PARTIAL; the lymphoma programme stays **NOT DURABLE**.

Report 124 named a trafficking effector and a replicating oncolytic as the two arm classes evading
its √(2Dt) refusal. They are one agent — **dCelyvir** (canine MSCs carrying ICOCAV17, systemic
weekly, PMID 36600663) — already enumerated in `trafficking_checkpoint` since report 029 and never
asked the L6 question. This module asks it, reusing that module's constants and
`net_on_therapy_rate` / `eradication_rate_required` / `days_to_clear`.

**Measured, canine, intraparenchymal — the platform's first:**

| quantity | value | source |
|---|---|---|
| intraparenchymal reach φ | **3/9 = 0.3333** | anti-Ad5 IHC at necropsy, Fig. 3D |
| what `SanctuaryReach` grants a trafficking effector | 1.0 (by construction) | type-level |
| virus-positive patients | 1, 6, 10 | Fig. 3D |
| partial responders | 3, 9 | Table 1 |
| overlap | **∅ (disjoint)** | — |
| median survival from treatment | 90 d | — |
| complete responses / censored survivors | 0 / 0 | 4 natural deaths, 6 euthanasias |
| radiotherapy MST, same disease | 255–282 d | authors' own comparator |

**Four independent grounds for OPEN:** delivery (two thirds of the compartment unserved, which
under report 120's conjunction rule sets the requirement at any kill rate); attribution (the three
reached dogs all failed, the assayable responder was virus-negative); survival (finite median, zero
censored — report 034's rule); baseline (radiotherapy wins 2.83–3.13× — invariant 6).

**Two corrections to this platform's own arithmetic, both recorded:**

1. RAVNO scores bidimensionally, so 76%/86% are *area* reductions. Read volumetrically the
   responder rates are **−0.0382 and −0.0527/day**, not −0.0255 and −0.0351 — the kill was
   understated by 1.5× in the log. Shortfall narrows from 3.51–8.07× to **2.34–5.38×** and does not
   close.
2. The two rates grading CNS-tumour L9 PARTIAL come from dogs with no demonstrated virus at the
   target. Recorded via `attribution_discrepancy()` for the owning module; **no route promoted or
   demoted from here**. Lymphoma L9 is unaffected (anti-CD20 depletion, PMID 38662527).

**Negative result, recorded as required.** The report's working hypothesis — that the trafficking
effector was too weak in compartment — was refuted. `k = g + |net|` with `g` unmeasured is bounded
*below*, so this trial cannot refuse the arm on potency; the implied kill clears the guarded bar
for any doubling under 11.4–15.0 d, and a transplantable canine glioma doubles in 1–2 d (PMID
6410857). `sweep_glioma_growth()` is `ROBUSTLY_OPEN` 0/2002 over two decades **because reach fails
at every growth rate**, not because rate fails.

**Inventory:** dCelyvir enumeration and the three rate functions are `trafficking_checkpoint`'s
(report 029). The bar is imported from `l6_intrathecal_arm`, never redefined — pinned by test.
Sentinel `the_viroimmunotherapy_arm_does_not_close_l6()` is pinned to this module by test, keeping
the `*_does_not_close_l6` namespace collision-free.

## Report 126 — L6: the spatial coverage ceiling (structural result)

**Module:** `canine_onc.escape.l6_spatial_coverage_ceiling` (32 exports). **Verdict: OPEN**, for the
first time on **geometry rather than potency**. L6 stays PARTIAL; the programme stays **NOT
DURABLE**.

Convection-enhanced delivery (PMID 32812637: 17 dogs, spontaneous canine intracranial glioma, 19
infusions, shape-fitting planning + reflux-preventing catheters + real-time intraoperative MRI)
clears **every** refusal reports 122–125 raised:

| refusal | how CED clears it |
|---|---|
| report 124's √(2Dt) diffusion ceiling | advective transport; `Vd:Vi` 1.5–**4.6**–7.9, linear in infused volume (PMID 22960522); equivalent sphere radius 5.6/**8.1**/11.8 mm vs 0.066–1.14 mm — a **7.1× gain**, taking the 8.74× depth shortfall to **1.23×** |
| report 125's reach of 3/9 = 0.3333 | median target coverage **0.70** (range 0.40–0.94) |
| every prior in-compartment **rate** refusal | kill inside `Vd` is histologically **complete necrosis**, mapped to the infusion mask, sharply bounded against viable untreated tumour |

**And it is still refused, by a conversion rather than a deficiency:**

```
logs_removed = −log10(1 − T)
```

| T | logs | | T required | for |
|---|---|---|---|---|
| 0.40 | 0.22 | | 0.999 | 3 logs |
| **0.70** | **0.52** | | 0.99999 | 5 logs |
| 0.94 | 1.22 | | 1 − 4e−9 | a lethal burden (8.40–9.40 logs) |

Measured best (0.94) leaves **60×** too many cells for 3 logs and **6000×** for 5.
`sweep_target_coverage()` → `ROBUSTLY_OPEN` **0/2002** across the whole measured canine range.

**The structural result.** Reports 111–125 each refused one spatially bounded arm and wrote the
refusal as a fact about that arm. They are instances of one derivable fact: coverage saturates
towards 1 while logs need `(1 − T)` to fall through 1e−3. **Corollary: L6 cannot be closed by a
delivery arm at all** — only by an arm whose reach is not a geometry.

**Reported in full and refused with reasons:** a censored survivor (Dog 14, 92% coverage, >767 d —
report 034's form satisfied for the first time here) and a coverage signal (PFS 387/767 d at ≥92%
vs median 153 d). Three infusions reach the threshold, the authors' group is two dogs, and they
found no CED variable significantly correlated with survival; recomputed `r(T, PFS) = 0.41`, n=16.

**Hard limits:** repeats do not stack (the missed region is anatomically fixed per necropsy);
coverage is defined against a **focal mass** and does not transfer to report 124's diffuse
intravascular sub-compartment; UTEs in 13/19 infusions; OS 224 d vs radiotherapy 225–390 d fails
invariant 6.

**Inventory:** the 10 mm depth scale and diffusion bracket are `l6_site_resolution`'s (report 124);
the lethal-burden logs are `cd47_phagocytic_arm`'s. The bar is imported from `l6_intrathecal_arm`,
never redefined — pinned by test. Sentinel `the_spatial_coverage_ceiling_does_not_close_l6()` pinned
to its own module by test.

## Report 127 — L6 against a named external taxonomy: enumeration gap + the named residue

**Module:** `canine_onc.escape.l6_neuroanatomical_taxonomy` (29 exports). **Verdict: OPEN**, of a
new kind — a named mechanism with **no number**, rather than an arm whose number is short. L6 stays
PARTIAL; the programme stays **NOT DURABLE**.

**The taxonomy** (invariant 7's requirement): PMID 27511313, Sisó et al., *Vet Pathol* 54(1), 2017 —
37 dogs, necropsy, canine scheme **based on the human WHO classification**, 12 subtypes, **6**
neuroanatomical infiltration patterns. No PMC record, so the abstract names **4 of 6**; the other two
are counted and **not guessed**. Error direction: a larger residue, never smaller.

**Finding 1 — the platform's partition was short.** Report 124's three sub-compartments omit
**peripheral nerve involvement** (neurolymphomatosis), a frequent feature of PTCL — **16/37 dogs
(43.2%)**. The blood-nerve barrier is a sanctuary on the same footing as the blood-brain barrier.
**Recorded, not patched**: editing a load-bearing enumeration gets its own report.

**Finding 2 — the discriminator is CSF-surface contact, not extravascularity.** All four named
patterns are extravascular and non-focal, so those terms do not separate them:

| pattern | subtype | CSF surface | served by |
|---|---|---|---|
| meningeal | DLBCL | yes | intraventricular, φ=1 (report 124) |
| periventricular | DLBCL | yes | intraventricular, φ=1 (report 124) |
| **perivascular** | **DLBCL** | **no** (behind the glia limitans) | **nothing priced** |
| **peripheral nerve** | **PTCL** | **no** (blood-nerve barrier) | **not enumerated** |

The **intravascular** pattern leaves the sanctuary entirely, now definitionally: canine cerebral IVL
is *defined* by proliferation in vessel lumina "in the absence of a primary extravascular mass or
leukemia" (PMID 30286705, 10 dogs) → **φ = 1 by location**. Report 124 raised this; the definition
now carries it. CSF counts >64 cells/μL track the two *served* patterns — CSF cytology is not the
assay for the residue.

**Finding 3 — one candidate mechanism, canine, no rate.** PMID 29021222 (Dobson et al., *Clin Sci*
131(22), 2017): convective glymphatic influx along **pial-glial arterial basement membranes**, dog,
in vivo MRI/PET n=1 + EM n=1, authors' own framing "highly significant for the intrathecal drug
delivery into the brain". It (a) **breaks report 124's √(2Dt) model for this compartment** — transport
is convective; (b) is **coextensive with the target** — the influx route *is* the perivascular space,
which is what report 126 meant by "a reach that is not a geometry"; and (c) **has no rate** — no flux,
no depth in mm, no concentration at depth, no canine lymphoma clearance. Regional heterogeneity cuts
against it (midbrain best-equipped; the DLBCL pattern is not midbrain-restricted), and **size
selectivity for a therapeutic-sized agent is unestablished in any species**.

**Inventory:** the three-sub-compartment partition and 10 mm depth scale are `l6_site_resolution`'s
(report 124). The bar is imported from `l6_intrathecal_arm`, never redefined — pinned by test.
Sentinel `the_perivascular_residue_does_not_close_l6()` pinned to its own module by test.

## Report 128 — perivascular convection model (L6, lymphoma): PARAMETER_SENSITIVE, route unchanged

**Module:** `canine_onc.escape.l6_perivascular_convection_model` (25 exports)
**Route effect:** none. L6 remains PARTIAL; lymphoma conjunction remains NOT DURABLE
(9 CLOSED / 1 PARTIAL / 0 OPEN).

Report 127 named the L6 residue — the perivascular pattern, characteristic of DLBCL — and
refused it for having no rate in any species. This report supplies the rate and the refusal
survives, but changes kind.

**Why report 126's ceiling does not bind.** The spatial coverage ceiling's fatal clause is "the
missed region is fixed, so repeats do not stack," which holds for a catheter bolus. Periarterial
influx is driven by arterial wall motion on the cardiac cycle (PMID 30451853) and is modulable
1.6-fold, including by optogenetic smooth-muscle drive with no neural activation (PMID
37264158). A pulsatile, drivable field does not miss a fixed set, so exposure is a time average
`k_eff = f_cov * k` rather than a log-removal per pass. Report 126 itself asked for "an arm
whose reach is not a geometry — one carried to every cell by a process without a boundary";
this is that arm, so this report executes report 126's prescription rather than correcting it.
The ceiling still refuses every catheter arm.

**Transport leg.** Advective reach `x = v·t·psi` using per-animal murine pial PVS velocities
(PMID 36989300: 4.80, 10.38, 20.15, 29.98 µm/s) and canine CSF residence. The module uses the
slowest animal (4.80 µm/s), which is below mean−sigma and is a measurement rather than a
construct. Worst-case reach **10.36 mm** against the 10 mm parenchymal depth scale — a 1.036×
margin, and 9.06× over report 124's diffusive ceiling. Péclet at the slowest animal is 369, so
advection genuinely dominates. The conduit outruns the interstitial convective ceiling
(~50 µm/min, PMID 30836968) by 5.8-fold at the slowest animal.

**Effector leg.** Canine-anchored presence: CD163+ macrophages/microglia in dog perivascular
brain lesions at proportions not different from parenchymal lesions (PMID 23651736, 8 dogs).
The same population regulates CSF influx in mouse (PMID 36352225) and is CD68-co-staining
phagocytic in human (PMID 24528486). Arm rate imported from
`l6_effector_reach.arm_rate_per_day()` = 0.3289/day.

**Result.**

| sweep | verdict | closed | threshold |
|---|---|---|---|
| penetrating-PVS discount `psi` | PARAMETER_SENSITIVE | 410/2002 | `psi >= 0.9656` |
| time-averaged coverage `f_cov` | PARAMETER_SENSITIVE | 348/2002 | `f_cov >= 0.3010` |
| joint Monte Carlo (20k × 3 seeds) | does not close | 25.5–25.9% | — |

**The refusal changed kind.** Reports 125 and 126 returned ROBUSTLY_OPEN at 0/2002 — refused by
structure at every parameter value. This arm returns PARAMETER_SENSITIVE: the structure permits
closure, the evidence does not decide it. First L6 arm in eighteen reports whose gap is two
unmeasured numbers with computed thresholds rather than a missing mechanism or a geometric
ceiling.

**Post-hoc tuning declared and excluded.** The favourable construction raises joint closure to
61.7%; both of its choices were made after seeing the conservative result, so they are a
sensitivity and decide nothing.

**Discrepancy recorded, not patched.** Report 127's `csf_surface_accessible=False` for the
perivascular pattern conflates surface contact with conduit continuity; the periarterial space
is the CSF influx route in the dog (PMID 29021222).

**Inventory.** No numbers ported from another branch. Sources retrieved this session: PMID
36989300, 30836968, 30451853, 37264158, 36352225, 23651736, 24528486. PMID 29021222 and 27511313
were already in the platform from report 127.

## Report 129 — self-correction to report 128 (L6, lymphoma): threshold 8.9x too strict, route unchanged

**Module:** `canine_onc.escape.l6_perivascular_coverage_correction` (25 exports)
**Route effect:** none. L6 remains PARTIAL; lymphoma conjunction remains NOT DURABLE
(9 CLOSED / 1 PARTIAL / 0 OPEN).

Report 128 imposed a binary reach gate at the full parenchymal depth scale and then multiplied
by an independently swept coverage fraction. Those are one quantity, not two: the perivascular
target is distributed along a branching conduit, so penetration depth IS coverage. Report 128
called the full-depth requirement "conservative by construction"; it was a double count.

**Correction.** Coverage derived from depth as the shell volume fraction of a space-filling tree,
`f_cov(x, R) = 1 - ((R-x)/R)**3`. At the unchanged kill threshold `f_cov >= 0.3010`, required
penetration falls from 10.0 mm to **1.125 mm** and the binding threshold from `psi >= 0.9656` to
**`psi >= 0.1086`** -- 8.9-fold, 0.95 decades, with no measurement changed.

**psi resolved by continuity, not swept blindly.** Murray's law, symmetric bifurcation, exponent
3 gives diameter ratio 0.7937, hence velocity x0.7937 per generation for a calibre-scaled PVS
annulus (area ~ d**2) and x0.6300 for a constant gap (area ~ d**1). The arm affords **9.6** and
**4.8** bifurcations respectively at the platform's depth scale.

| sweep | verdict | closed |
|---|---|---|
| generation count (1-20) | PARAMETER_SENSITIVE | 1499/2002 |
| tissue radius (10-40 mm) | PARAMETER_SENSITIVE | 1196/2002 |
| closure grid (6 gen x 5 radii x 2 exponents) | mixed | 20/60 |

Both sweeps moved from minority-closing (report 128: 410/2002, 348/2002) to majority-closing.
Majority is not closure.

**Defect propagation: checked, none.** Every escape module referencing a depth scale or
penetration bracket was searched for a reach-gate-times-coverage conjunction. Only report 128's
decider has it. `l6_spatial_coverage_ceiling` uses coverage but never conjoins it with a depth
gate.

**No canine brain radius asserted.** PMID 31467332 (286 canine MRI scans, body weight 1.2-97.0
kg) measured brain dimensions but its numeric values were not retrievable as text; the radius is
swept, lower bound anchored at the platform's own depth scale. Report 128 is not rewritten --
its threshold stands in the record as what the double-counted model gave.

**Inventory.** No numbers ported from another branch. One source retrieved this session (PMID
31467332), cited only as the reason to sweep rather than state the radius. All other quantities
are the platform's own.

## Report 130 — retraction of report 129 (L6, lymphoma): ROBUSTLY_OPEN, route unchanged

**Module:** `canine_onc.escape.l6_conjunction_rule_restored` (14 exports)
**Retracts:** report 129 / CP-104
**Route effect:** none. L6 remains PARTIAL; lymphoma conjunction remains NOT DURABLE
(9 CLOSED / 1 PARTIAL / 0 OPEN).

Report 129 claimed report 128 double-counted penetration depth and relaxed the binding threshold
8.9-fold. The claim is withdrawn: it averaged a **spatial** reach fraction into the kill rate,
which report 120's conjunction rule forbids ("the least accessible sub-population sets the
requirement") and which report 125 had already applied to refuse an arm whose reach of 0.3333
"refuses closure at any kill rate".

**Report 128 vindicated.** Its two conditions are two quantities, not one twice: the reach gate
is the conjunction rule, and its coverage fraction is *temporal* -- "each target cuff spends some
fraction of its time perfused" -- which legitimately averages for a reachable cuff. Temporal
decorrelation does not move the penetration front.

**Consequence: a stronger refusal.** Full spatial reach reinstates `psi >= 0.9656`, and report
129's own Murray's-law resolution then refuses the arm outright:

| PVS area scaling | velocity/generation | affordable generations |
|---|---|---|
| ~ d**2 (calibre-scaled annulus) | x0.7937 | **0.152** |
| ~ d**1 (constant gap) | x0.6300 | **0.076** |

The agent cannot pass one bifurcation. Sweep over generation count: **ROBUSTLY_OPEN 0/2002**
under both exponents -- the verdict class of reports 125 and 126, not the parameter sensitivity
of 128 and 129. Report 129 over-credited the arm 8.9-fold in psi, 9.5 generations too many.

**Report 126's corollary was never broken.** It asked for "an arm whose reach is not a geometry
-- one carried to every cell by a process without a boundary". Continuity gives convection a
front, and a process with a front is a geometry. The corollary stands; the perivascular arm is
refused by it like the fifteen before it.

**Three iterations on one arm:** 128 priced it (PARAMETER_SENSITIVE), 129 mis-corrected it
(PARAMETER_SENSITIVE, looser threshold), 130 restored the rule (ROBUSTLY_OPEN). The verdict never
moved off OPEN; only the third reading refuses it for the right reason.

**Nothing deleted.** Report 129's module, report and ledger entry remain in the tree; CP-104 is
marked retracted with a pointer to report 130.

**Inventory.** No new measurement. Derived from report 120's rule, report 125's application of
it, report 126's corollary, report 128's measured inputs and report 129's Murray's-law resolution.

## Report 131 — effector-modifying term (L6, lymphoma): new machinery, route unchanged

**Module:** `canine_onc.escape.effector_modifier_term` (24 exports)
**Route effect:** none. L6 remains PARTIAL; lymphoma conjunction remains NOT DURABLE
(9 CLOSED / 1 PARTIAL / 0 OPEN).

`cd47_phagocytic_arm` recorded that "the program model cannot express effector-modifying therapy
of any kind... Every such agent is currently invisible to the simulator." Report 130 narrowed L6
to exactly that class: with convection shown to have a penetration front, the only arms left are
those needing no transport to the target -- a resident effector acted on by an agent that reaches
the effector. This module supplies the missing term.

**Form.** `k_modified = k_base * M`, multiplicative because the agent kills nothing. `k_base` is
imported from report 122; `M` is measured.

**M, from canine data.** PMID 34438760 (25 dogs, nodal lymphoma, 5 markers, 10 HPF/sample,
Poisson GLMs; all 11 B-cell cases DLBCL). Published post-hoc estimates are on the log link, so
within B-cell disease high vs low grade: CD163+ (M2) exp(+0.557) = 1.745x more, iNOS+ (M1)
exp(-0.383) = 0.682x. M1:M2 ratio in high-grade DLBCL is 0.391 of low-grade, so restoring the
low-grade profile multiplies it by **2.560x** -- the span the disease itself exhibits, not an
assumed drug effect. Spearman CD204 vs iNOS = -0.449 (p<0.05), the matrix's only negative
correlation, supports polarisation being a shift rather than independent growth.

**Agent.** Liposomal MP-LPS (PMID 37223101): detoxified TLR4 agonist, 200-fold reduced cytokine
induction, 10-fold lower pyrogenicity, in vitro M2-to-M1 reversal, enhancement of anti-CD20
activity in murine xenograft (the platform's own L9-closing arm), and phase 1 tolerance in
HEALTHY dogs to 10 ug/kg.

**Result.** Base bracket 0.0275-0.3492/day x 2.560 = 0.0705-0.894/day against the 0.0990 bar:
clears at the top, short at the floor, which needs 3.596x. Sweep over M (1-25x):
**PARAMETER_SENSITIVE 1222/2002**.

**What is different.** First L6 arm with **no penetration front** -- uptake of a blood-borne
particle at the vessel wall is not transport along a conduit, so report 126's corollary does not
refuse it structurally. The effector is resident at every cuff and canine-measured, so report
120's conjunction rule has no unreached sub-population to point at, provided uptake holds. The
binding unknown is whether a systemic liposome reaches a perivascular macrophage: unmeasured in
any species, mechanistically plausible, not priced.

**Deliverable regardless of verdict.** Repolarisation, effector-directed checkpoint relief and
cytokine support are now expressible and priceable. The combination census that ran before this
term existed could not see them and can now be re-run against them -- separate work this module
makes possible rather than performs.

**Inventory.** No numbers ported from another branch. Sources retrieved this session: PMID
34438760, 37223101. Base rate and bracket imported from report 122.

### Report 132 — `l6_perivascular_effector_composition`

Prices the two quantities report 131 called unpriceable, and corrects one wrong parameter.

- **Delivery priced.** Liposome uptake by perivascular macrophages is the mechanism of the
  standard depletion method (PMID 32245674, 31541222, 20142564); PVMs take up glymphatic
  tracer (PMID 38611644) and carry functional TLR4/MyD88. Against the MPLA macrophage EC₅₀
  (87 ng/mL formulated, 367 ng/mL unformulated; PMID 41653941) and the canine ventricular CSF
  volume the platform already owns, the intraventricular dose is 0.084–1.079 µg against a
  75–350 µg systemically tolerated total: **69.5× margin at the worst corner**.
- **Cycle time corrected.** `l6_effector_reach` records its cycle parameter as ASSUMED with
  "no canine or murine measurement of this interval in hand". PMID 36389667 bounds it at
  ≤2 h in the arm's own target class (human macrophages, B-NHL targets, CD20 antibody, CD47
  blocked) — 12× tighter — and *refutes the serialisation the parameter encodes*, showing
  single macrophages containing three targets at once. Resident bracket becomes
  **0.3304–1.0477/day**; the floor clears the guarded bar by **3.34× with no modifier**.
- **Not a transport arm.** A perivascular space exists only where a vessel has a tunica media
  and two separable basement membranes, and PVMs are bounded by the same anatomy — arterioles
  and venules >10 µm, not capillaries (PMID 32654560, 36644619; canine PMID 23651736). The
  compartment and the effector domain are co-extensive, so report 126's corollary does not
  refuse it. The claim is load-bearing with a single-counterexample falsifier.
- **Composition is measured.** PMID 36389667 polarised to M1 with LPS+IFN-γ+GM-CSF and found
  LILRB1/LILRB2 expressed at M0-like levels on M1/M2c with LILRB1 blockade still enhancing
  ADCP — so the Δf lever (TLR4) and the τ lever (LILRB1) are independent by measurement. It
  is a strict conjunction: LILRB1 blockade requires CD47 blockade *and* a CD20 antibody, both
  of which the platform already holds. 12 CLL + 2 MCL patients.
- **Verdict: OPEN.** Sweeping the in-vitro-to-in-vivo gap leaves it PARAMETER_SENSITIVE, and
  the L6 enumeration gap (peripheral nerve, 16/37 dogs) blocks closure independently of any
  arm. **L6 stays PARTIAL; lymphoma stays 9/1/0 NOT DURABLE.**

### Report 133 — `l6_peripheral_nerve_sanctuary` (and the L6 partition edit)

Closes the enumeration gap report 132 named, and makes L6 worse by doing so.

- **Partition now has four sub-compartments.** Peripheral nerve (neurolymphomatosis) added to
  `l6_site_resolution.L6_SUBCOMPARTMENTS` on five canine sources: PMID 27511313 (the named
  taxonomy's own 37-dog cohort, PTCL 16/37), plus PMID 40702997, 24419974, 30129396 and
  21900543 across **both** lineages. `enumeration_gap()` now derives its missing item, so the
  finding closes automatically and no stale literal survives.
- **It is the binding sub-compartment.** Reached by neither the intraventricular nor the
  systemic route, so under report 120's rule it displaced the merely-deep intraparenchymal
  one. `binding_subcompartment()` was corrected: accessibility dominates depth, because
  ranking by `characteristic_depth_mm` alone scores a barrier-limited compartment 0.0 and
  would have hidden it.
- **The refusal rests on experiments that were run.** Two canine cases record therapy given
  and the compartment not cleared — chemotherapy with persistent CSF pleocytosis
  (PMID 40702997) and lomustine plus irradiation "ineffective" (PMID 24419974). Report 034:
  a finite outcome refutes.
- **The deficit is the target surface signal, not the effector.** Resident endoneurial and
  epineurial subsets exist (PMID 32284604, 32322888); the resident endoneurial population is
  measured *sufficient* for antibody-directed phagocytosis under ≥95% depletion of circulating
  cells (PMID 29153611); the pool is replaced from circulating monocytes that "engraft
  efficiently" (PMID 32284604), so a modified effector crosses the barrier as a cell rather
  than as an agent — report 126's requirement met by trafficking. And the transferred rate
  bracket (0.3304–1.0477/day) clears the guarded bar at its worst corner with the required
  multiplier at **0.2996, below one**. What is missing is an opsonin that reaches the
  endoneurium of a nerve trunk, on a subtype that carries it: the barrier is non-uniform
  (fenestrated ganglionic vessels, PMID 1960538) but trunks and nerve bundles in other organs
  are sealed, and the associated subtype is PTCL against a CD20-only opsonin.
- This is the **fourth** instance of the `ARM_TABLE` defect: it prices kill rates, and this
  compartment needs an agent that marks a target and kills nothing. Not invented here.
- **Verdict: OPEN. L6 stays PARTIAL; lymphoma stays 9/1/0 NOT DURABLE.**

### Report 134 — the target-marking term (`l6_target_marking_term`)

- Supplies the term **both** unserved L6 patterns failed on in report 133: a pro-phagocytic
  **surface marking on the target**, which the `ARM_TABLE` has never been able to express. Fourth
  instance of that defect; this one is paid rather than inventoried.
- **Mechanism:** surface calreticulin translocation is an ER-stress event in cells that *do not
  die* (PMID 24480782, 27893426), so report 118's refusal of radiation as a kill arm — MOMP
  dependence, division gating — does not reach it. `l6_effector_reach` predicted exactly this;
  no kill credit is taken.
- **Why it is not a delivery arm:** a photon beam's reach is a geometry but not a *transport*
  geometry — no penetration front, no diffusion length, no convective boundary. The barriers that
  stop every delivered agent in this route are transparent to it. This is how report 126's
  corollary is answered without a transport claim.
- **Priced against canine data.** 10 × 3 Gy = 30 Gy → 75 Gy₂ BED versus the beagle sciatic-nerve
  paresis ED₅₀ of 22 Gy single dose → 264 Gy₂ (PMID 12118540): a **3.52× margin**, ROBUSTLY_CLOSED
  across α/β 1.5–4. The 3 Gy fraction sits inside the 2.5–4 Gy band demonstrated in **46 dogs**
  (PMID 16355679), and the 2 and 4 Gy points where ecto-CRT was measured bracket it — **no dose
  extrapolation**.
- **Adverse finding, recorded:** radiation up-regulates CD47 and PD-L1 via ATR across human solid
  tumour cells and that rise *prevents* phagocytosis (PMID 35687697). The arm survives only
  effector-side (anti-SIRPα on trafficking monocytes), where a rising ligand has no receptor to
  signal through. The canine reagent class that exists — high-affinity SIRPα variants antagonising
  canine CD47, axis "conserved biochemically and functionally", 100% cures with canine anti-CD20
  (PMID 27856424) — is on the **penalised**, barrier-crossing side.
- **Advance:** the cranial sub-compartments' marking requirement is now **met** — one field, and
  34 of 46 dogs have planned dose-volume coverage of exactly it.
- **Residue, two named numbers.** (1) Per-fraction marking probability must exceed **0.5792** over
  25 × 2 Gy; unmeasured in every species because all studies report MFI, not per-cent positive →
  PARAMETER_SENSITIVE 336/2002. (2) Field enclosability fails on **3 of 4** canine
  neurolymphomatosis reports, and the same parameter irradiates the marrow supplying the effector.
- **Verdict: OPEN. L6 stays PARTIAL; lymphoma stays 9/1/0 NOT DURABLE.** The deficit moved from an
  unpriceable missing term to two falsifiable numbers — one of them a single flow-cytometry gate away.

### Report 135 — marking completeness (`l6_marking_completeness`)

- **Corrects report 134's own premise.** The marking completeness was called unmeasured because
  studies report fluorescence intensity, not per-cent positive. But PMID 31807524 reports a
  **median** fluorescence intensity, and a median is a rank statistic: a 1.5–2.4× median shift
  constrains how much of the population moved. Computed instead of deferred.
- **Result 1 — the implied marked fraction never meets the requirement.** Two-population log-normal
  mixture, σ_g swept 1.2–2.5: implied **0.2548–0.5000**, saturating at 0.5 because a median says
  nothing above one half. Required **0.5386–0.5792**. Gap at the arm's best corner: **0.0386**, in
  the wrong direction. `sweep_flow_spread` → **ROBUSTLY_OPEN, 0/2002** — no spread value closes it,
  so the falsifier cannot succeed.
- **Result 2 — the disseminated stratum is REFUTED, not open.** Canine total-body tolerance is
  measured in species: 450 cGy is the "barely 'lethal' dose" (n = 39, PMID 10360586), 10 Gy is
  "uniformly lethal in dogs" (PMID 9039935). That budget buys **2 marking fractions**, demanding
  **p > 0.99998** against a ceiling of 0.50. Covers **3 of 4** canine reports. Corroborated: dogs on
  doxorubicin protocols still present with nerve disease, and the one canine in-compartment
  irradiation experiment was "ineffective" (PMID 24419974).
- **Result 3 — the enclosable stratum reduces to one unowned number.** At p = 0.50 and 25 × 2 Gy,
  the compartment clears only if its burden is below **3.36 × 10⁷** cells. Assuming the full
  systemic lethal burden instead needs **32 fractions = 64 Gy, 9 Gy over** the canine ceiling. The
  sanctuary burden is **not assigned** — that is report 129's retracted move.
- **Negative result:** phosphatidylserine, the candidate second eat-me route, is exposed by
  irradiation **and is tolerogenic**; the published working combination blocks it (PMID 19887482).
  The L6-vs-L9 distinction is kept (tolerogenic clearance still removes the cell) but no magnitude
  is taken — that PS is on vasculature, not lymphoma cells.
- **Verdict: L6 stays PARTIAL; lymphoma stays 9/1/0 NOT DURABLE.** A stratum claim is not a
  population claim (report 040). Both of report 134's residues are now decided: one bounded against
  itself, one refuted.

### Report 136 — the arm class the enumeration missed (L6, canine lymphoma)

`canine_onc.escape.l6_barrier_modulation`. Inventoried here per the AGENTS.md porting rule.

**Enumeration gap, against a NAMED external taxonomy** (invariant 7). Five arm classes, partitioned
by how the effect reaches a cell behind the barrier. Three were priced and refused by this platform
(field-deposited → reports 118/123/134/135; transported → 122–124; trafficking/replicating → 125).
**Two had never been enumerated**: barrier-modulating, and Type II ER-targeted photodynamic.
External sources for the taxonomy: PMID 41079658 (photoactivated type II ICD inducer), PMID 25140900 (the named list: Photofrin, hypericin, Foscan,
5-ALA), PMID 25941621 (ICD detection consensus).

**New canine evidence.** PMID 28912896 — low-frequency focused ultrasound + intravenous
microbubbles, 10 aged beagles (9–11 y), MRI-guided whole-hemisphere BBB opening; permeability up in
all 10 animals, mean 19 ± 11 % vs untreated hemisphere; single or 4 weekly treatments; 1 adverse
event resolved in 24 h; barrier intact and no tissue damage on follow-up MRI; prefrontal
microhaemorrhage comparable treated-vs-control. In-species, not tumour-bearing.

**Platform statements qualified** (`the_platform_statements_this_qualifies()`, quoting both
verbatim from `l6_spatial_coverage_ceiling`):
`THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK` is correct for convection and does not
transfer to a steered, repeatable focus; `L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` is correct for an
agent that traverses an intact barrier and does not reach one that modulates it.

**Decision: PARTIAL, NOT DURABLE.** Four independent refusal grounds
(`why_this_does_not_close_l6()`): delivery term not marking term (report 135's 0.50 ceiling
stands); 19 ± 11 % is not a reach of one under report 120's rule; brain not the binding peripheral
nerve compartment (report 133); cohort carries no tumour. Claim graded **TRANSFERRED**,
`load_bearing=False`, transferred_value 0.19.

**Second class recorded OPEN and unpriced.** `pdt_depth_versus_the_refused_geometries()` records
that the photodynamic class **cannot be refused on depth**: measured effect depth 2 cm in rat brain
(PMID 31441057) vs the platform's 10 mm parenchymal scale and 0.0657–1.1436 mm intraventricular
bracket — 17.5× the best refused penetration. Measured 630 nm 1/e depths from 12 patients
(PMID 15847585) are carried to show the platform would have compared the wrong quantity. Unpriced
because PMID 22193987 carries Author Correction PMID 29737376; cited as corroborating, no number
taken.

Route cell unchanged: lymphoma 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN.

### Report 137 — report 135's refutations are withdrawn (L6, canine lymphoma)

`canine_onc.escape.l6_marking_identifiability`. **Corrects report 135 / CP-110**, marked corrected
rather than deleted — the disposition report 130 used for report 129 / CP-104.

**The error.** Report 135 inferred a marked *fraction* from a published **median** ecto-CRT fold
using a two-population log-normal mixture. Its rank-statistic insight stands; the inference drawn
from it does not, in two independent ways, both found by forward-simulating the platform's own
estimator rather than by re-reading the argument.

1. **Censoring.** `implied_marked_fraction` solves an equation derived under `p < 0.5`. Above that
   the median sits inside the marked population and the fold is uninformative.
   `identifiability_monte_carlo()` recovers every fraction below 0.5 and returns **1 distinct
   value** for all true fractions 0.55–0.99. The requirement (0.5386–0.5792) lies **inside** the
   censored region.
2. **Inverted conservatism.** `overlap_raises_the_floor()` shows the implied fraction rising
   monotonically with marked-population spread (0.5013 → 0.5291 → 0.6276 → 0.7065 → 0.7614),
   against the docstring's "overlap would lower the implied fraction, never raise it". Clean
   separation gives the lowest admissible fraction — conservative for closure, anti-conservative
   for refutation.

**Withdrawn** (`withdrawn_findings()`, 3 entries): `implied_ever_meets_requirement = False`;
`sweep_flow_spread` ROBUSTLY_OPEN 0/2002 as a robustness verdict; `disseminated_stratum_is_refuted`
REFUTED → **UNIDENTIFIED**. `l6_marking_completeness` is retained unchanged with `superseded_by`
markers on the affected returns and an explicit withdrawal entry in the sweep's `contingent_on`.

**Still standing:** the canine total-body dose arithmetic (PMID 10360586, PMID 9039935), the
phosphatidylserine negative result, the rank-statistic insight.

**Decision: PARTIAL, NOT DURABLE, route unmoved.** `restratified_decision()` — withdrawing a
refutation returns a stratum to open, never to closed. Claim graded **DERIVED**,
`load_bearing=False`, two stipulated-and-unassigned inputs (marked-cell fold; marked-population
spread).

**Seventh defect form** (`the_seventh_form_of_the_defect_class()`): a parameter swept against a
quantity whose estimator is censored at the decision boundary. Enumerated, not detected — the audit
remains at 3 of 7 forms covered syntactically.

Route cell unchanged: lymphoma 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN.

### Report 138 — the Type II photodynamic class, priced in species (L6, canine lymphoma)

`canine_onc.escape.l6_photodynamic_arm`. Prices the second of the two classes report 136 found
unenumerated; the L6 arm-class enumeration is now complete against the named external taxonomy.

**In-species evidence** (`canine_photodynamic_series()`, 5 entries, each carrying its own limit):
PMID 19159117 (7 dogs, spontaneous distal-radius OSA, interstitial fibre, necrotic volume
21,305 mm³ vs tumour 6,108 mm³, MRI + histology); PMID 37715623 (5 dogs, spontaneous, G-chlorin e6
vascular-targeted, 3 complete remissions, one fistula); PMID 19379319 (6 dogs, spontaneous TCC,
5-ALA, PFI 4–34 wk in 5/6, vomiting 70%, one death); PMID 37211857 (4 dogs, orthotopic prostate,
damage depth 1–2 mm — the constraining number); PMID 15150727 (porfimer sodium distribution varies
markedly between species, so nothing is transferred).

**Escapes** (`the_two_refusals_this_class_escapes()`): the dose-budget cap, because selectivity is
pharmacological rather than dosimetric; and the surface-penetration refusal, because a placed
source is not a surface — equivalent radius 17.2 mm, **15×** `penetration_bracket_mm()`'s upper
bound.

**Still binding:** report 126's corollary (`FIFTEEN_TIMES_A_GEOMETRY_IS_STILL_A_GEOMETRY`) and
report 137's identifiability finding (`NO_MARKING_CREDIT_IS_TAKEN_HERE`; the marking floor is not
identifiable, so no marking credit and no kill rate are taken).

**Decision: PARTIAL, NOT DURABLE, route unmoved.**
`placement_refuses_the_disseminated_stratum()` — the limiting quantity moves to placement; the
binding sub-compartment is disseminated peripheral nerve (0.75 scope) where a fibre cannot be
placed; the refusal is **structural**, `no_value_of_the_treated_volume_rescues_it=True`. Claim
graded **TRANSFERRED**, `load_bearing=False`, scope `stratum` 0.25 with `scope_basis`.

**Self-application of report 137's seventh form.** `why_this_refusal_is_not_sweepable()` records
that this module's first draft contained a degenerate treated-volume sweep (inner function
returning one value for all 2002 samples) that would have read as ROBUSTLY_OPEN. Removed, not
annotated.

**Remaining open sub-class:** sonodynamic activation by focused ultrasound with sonoluminescence —
`what_the_sonodynamic_subclass_would_change()`, `canine_in_species_evidence = 0`, status OPEN,
deliberately unpriced.

Route cell unchanged: lymphoma 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN.

### Report 139 — the sonodynamic arm, modelled (L6, canine lymphoma)

`canine_onc.escape.l6_sonodynamic_arm`. Prices the sub-class report 138 left OPEN. Imports
`GUARDED_BAR_PER_DAY` from `l6_intrathecal_arm`; defines no bar of its own.

**Structural difference** (`THE_REACH_IS_A_PRODUCT_OF_TWO_NON_GEOMETRIES`): reach = pharmacological
sonosensitiser accumulation × steerable acoustic field. Neither factor is a dose budget or a
geometry, which every prior L6 refusal rested on. `THE_PERIFOCUS_EFFECT_IS_THE_STRUCTURAL_
DIFFERENCE`: necrosis in the focus area, apoptosis in the **perifocus** area, normal brain intact
(PMID 29350596) — first candidate for infiltrating cells rather than a mass. Mechanism ROS-
dependent, established by edaravone scavenger ablation.

**Evidence ladder** (`sonodynamic_evidence_ladder()`, 4 rungs, **no canine rung**): human phase I
topical ALA on cutaneous neurofibroma, 4 transfers (PMID 33470897); mouse glioma SDT+HIFU, 3
(PMID 29350596); rat 220 kHz transcranial MRgFUS, 3 (PMID 30522817); porcine safety, 4 brains per
sensitiser, 2 transfers (PMID 34235081).

**The model.** `apoptotic_index_ratio()` → 38.6×, denominator-free, **not** a median fold.
`required_apoptotic_fraction(2.0)` → 0.1796 against the 0.099/day guarded bar.
`cells_per_field_that_would_meet_the_bar()` → **237**.
`sweep_cells_per_visual_field()` → **PARAMETER_SENSITIVE, 387/2002**; clears at 150 cells/field
(1.68× margin), falls short at 1500 (6.89× shortfall). A genuine sweep — the inner test returns
both outcomes — unlike the degenerate one report 138 removed.

**Decision: PARTIAL, NOT DURABLE, route unmoved.** `the_denominator_is_unowned()` —
`is_assigned_here=False`, `threshold_is_inside_the_bracket=True`, precedents named (reports 129 and
137). `the_stratum_problem_survives_the_model()` — topical delivery does not reach a deep nerve
trunk, report 120's rule binds, 4 transfers enumerated, porcine craniotomy caveat recorded. Claim
graded **TRANSFERRED**, `load_bearing=False`, scope `stratum` 0.25, two stipulated-and-unassigned
inputs.

Route cell unchanged: lymphoma 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN.

### Report 140 — the field denominator is not recoverable (L6, canine lymphoma)

`canine_onc.escape.l6_field_denominator`. **Refutes report 139's own proposed avenue**, recorded
rather than left standing.

**The refutation** (`report_139s_proposed_avenue_is_refuted()`, verdict REFUTED): a high-power field
is not a defined area, so a per-field count does not carry a density. Named sources: PMID 2626364
(volume-corrected mitotic index, built because "[t]he microscope fields vary in size in different
microscopes"), PMID 32150458 (restated for digital pathology). The denominator belongs to the
source study's microscope, not the tissue; no other paper supplies it.

**What the search established.** `derived_field_area_mm2()` → **0.0716 mm²** from paired indices on
one material (42.6/mm², 30.5/10 HPF, PMID 12181262); `nominal_field_area_mm2()` → **0.2376 mm²**
(optics: FN 22 at 40×). `field_area_bracket_mm2()` → spread **3.32×**, with
`derived_value_is_the_neurofibroma_study_s_field = False`.
`required_nuclear_density_bracket()` → **996–3305 /mm²**, `both_ends_inside_the_plausible_sweep =
True`. `sweep_nuclear_density()` → **PARAMETER_SENSITIVE, 537/2002**, at the more favourable field
area.

**Eighth defect form** (`the_eighth_form_of_the_defect_class()`): a quantity derived from a count
per unspecified field carries non-recoverable denominator uncertainty. Cheap check —
`USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY`. Report 139 is held to it and passes. Forms enumerated 8,
covered syntactically still 3; enumerated and not detected.

**Decision: PARTIAL, NOT DURABLE, route unmoved.** Claim graded **DERIVED**, `load_bearing=False`,
two stipulated inputs, the second of which disclaims the transfer the module does not make.

Route cell unchanged: lymphoma 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN.

### Report 141 — the combination priced, and report 134's omission (L6, canine lymphoma)

`canine_onc.escape.l6_cycle_conjunction`. The first **combination** pricing in the L6 sequence, and
a correction to a prior report.

**The combination**: report 138's uncapped cycle count × report 137's marking floor (0.4922) ×
report 133's resident nerve effector (0.3304–1.0477/day). `MARKING_IS_NOT_KILLING` — the naive pass
(32 cycles leave no cell unmarked) conflates marking with clearance and ignores interval regrowth.

**The operator**: `cycle_multiplier(p, r, dt)` = `[(1−p) + p·exp(−r·dt)]·exp(g·dt)`, with `g` the
programme growth bar (cached; `program_closure_summary` recomputes the programme and cannot be
called inside a sweep).

**The finding** (`THE_INTERVAL_HANDS_BACK_WHAT_THE_CYCLE_REMOVES`): at the weekly interval canine
evidence demonstrates and the floor effector rate, the multiplier is **1.0449 > 1** — the burden
grows, and no cycle count eradicates. `largest_interval_that_shrinks()` → **6.2 d** at the floor
rate, **7.5 d** at the ceiling. Cost where it does shrink: 367 cycles/367 d (daily, floor rate);
64 cycles/224 d (3.5 d, ceiling rate) against `CANINE_DEMONSTRATED_WEEKLY_CYCLES = 4`.
`minimum_marking_fraction_at_interval(7.0, r_lo)` → **0.5188**, above report 137's floor and inside
its censored region. `sweep_marking_fraction_at_the_canine_schedule()` → **PARAMETER_SENSITIVE**,
0.3931.

**The correction** (`report_134_understated_its_requirement()`,
`THE_OMISSION_RAN_TOWARDS_CLOSURE`): `unmarked_fraction_after_course` omits interval regrowth, so
report 134's required per-fraction marking probability rises **0.5792 → 0.6154** once the growth bar
over a 25-day course is included. Understatement 0.0362, direction **towards closure**.

**Decision: PARTIAL, NOT DURABLE, route unmoved.** `every_term_moves = "away from closure"`. Claim
graded **DERIVED**, `load_bearing=False`; the independence assumption is declared conservative *for a
refusal*, which is the safety direction report 135 got backwards.

Route cell unchanged: lymphoma 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN.

### Report 142 — the marking stack refused on a shared node; report 141's cap omission

**Module:** `canine_onc.escape.l6_marking_independence` (19 exports). **Route moved:** no.
**Programme:** 9 closed / 1 partial (L6) / 0 open → NOT DURABLE.

Two findings, both self-correcting the sequence:

1. **The fraction cap report 141 omitted.** `MAX_TOLERATED_CANINE_FRACTIONS = 25`
   (`l6_target_marking_term`, a module report 141 already imports) bounds the course. Report 141
   reported the daily corner as `{'shrinks': True, 'cycles': 367}` — **14.68×** the cap. Applying
   the cap requires a per-cycle multiplier ≤ **0.4208** and raises the weekly marked-fraction
   requirement from report 141's 0.6154 to **0.8611** at the floor effector rate (0.7764 at the
   ceiling). The 1, 2 and 3.5 day intervals become infeasible at any marked fraction. This
   **inverts report 141's schedule reading**: it searched for the largest interval that still
   shrinks (6.2 d, pointing at compression); the cap selects a *longer* interval —
   **9.6 d / 14 fractions** at the floor rate, 4.2 d / 9 at the ceiling. Ninth form of the defect
   class; coverage stays 3 of 9.
2. **The combination search over marking arms is closed by mechanism.** Under independence the
   requirement needs three mechanisms at 0.5 each (0.875 ≥ 0.8611); sweeping per-arm probability
   over (0.05, 0.95) for a three-arm stack gives PARAMETER_SENSITIVE 469/2002. The premise fails:
   eIF2α phosphorylation is *required* for ecto-calreticulin exposure (PMID 25749194) and is
   suppressible at that single node (PMID 32938586, B7-H4 on doxorubicin). Radiation,
   photodynamic and sonodynamic ER stress, proteasome inhibition and anthracyclines all sit
   upstream of it, so the stack's marked fraction is bounded by the eIF2α-competent fraction
   regardless of arm count. The only demonstrated bypass — a calreticulin–vGPCR fusion carried to
   the surface (PMID 21270533, PMID 23166014) — requires stable transfection **in culture**, and
   the other node-independent marking is an exogenous opsonin, report 133's unmet term.

**The dilemma (`THE_DILEMMA`).** In-situ marking that reaches the endoneurium shares a single
suppressible node; marking independent of that node has no in-situ route to a nerve trunk. Of
**7** mechanisms enumerated, **0** are both. Neither horn is a missing measurement.

**Sources credited:** PMID 25749194, PMID 32938586, PMID 33243969 (ICD marker methodology),
PMID 21270533, PMID 23166014. Composed with the platform's own fraction cap
(`l6_target_marking_term`), report 133's resident nerve effector bracket and report 141's operator.

### Report 143 — every axis of the L6 marking operator priced to its limit

**Module:** `canine_onc.escape.l6_axis_exhaustion` (17 exports). **Route moved:** no.
**Programme:** 9 closed / 1 partial (L6) / 0 open → NOT DURABLE.

Prices all four free quantities of the operator
`[(1 − p) + p·exp(−r·dt)]·exp(g·dt)` against `multiplier^25 · B0 < 1`, at the weekly interval and
the larger lethal burden:

| axis | headroom | why it stops |
|---|---:|---|
| marking arms `p` | **0.0000** | report 142: shared eIF2α node |
| effector rate `r` | **0.0852** | finite asymptote; bracket ceiling captures **99.4%** |
| growth suppression `g` | **0.1967** | largest axis, only at complete arrest |
| sanctuary burden `B0` | **circular** | 6.29–8.88 logs of in-sanctuary debulk |

- **The effector axis is nearly spent.** A perfect effector still requires 0.7759; report 133's
  bracket ceiling already delivers 0.7764. Boosting the effector buys **0.0005**. This settles the
  question left open since report 131 — the effector was never the binding term and cannot be made
  into one, and narrowing the 3.17× bracket is not worth doing for closure.
- **Growth is the largest axis and sub-linear.** A 50% cut buys 0.0830 of the 0.1967 total, because
  the term is exponential in the interval. At `g = 0` the requirement is `1 − cap` at every
  interval.
- **Consistency check that validates the operator.** The `g = 0` limit gives **(0.5386, 0.5792)**
  over the burden sweep — *exactly* the bracket report 137 derived independently from the mixture
  estimator (`requirement_sits_inside_the_blind_spot`). Two routes agreeing on the same pair is
  evidence the operator is right. It also shows report 134's original 0.5792 was the correct limit
  of the right calculation, not an error; reports 141/142 raised it by adding regrowth and the cap,
  which the limit excludes by construction. Report 134 is retained unchanged.
- **The residue.** Every axis at its limit simultaneously leaves **0.5792**, 0.0792 above report
  137's censoring point, so the verdict is **UNDECIDABLE ON THE AVAILABLE STATISTIC** — reached
  from a second direction — and explicitly *not* impossibility. `sweep_sanctuary_burden` is
  PARAMETER_SENSITIVE at 136/2002.

**Scope limit (`what_this_exhaustion_does_not_cover`).** This exhausts the marking-plus-phagocytosis
operator only. A cytotoxic reaching the endoneurium at lethal concentration is outside it and was
refused separately by reports 111–132 on delivery grounds.

**Audit side-effect worth recording.** `audit_dependent_quantities()` went 18 → 21 findings:
`prose_only_values` now flags the (0.5386, 0.5792) pair in `l6_cycle_conjunction` and
`l6_marking_identifiability`. Report 143 makes that pair computable from owned constants
(`1 - required_cycle_multiplier(burden=b)` over `LETHAL_BURDEN_SWEEP`), so the findings became
spurious — but `_ownership()` is AST-based and cannot see computed ownership. Hard-coding the pair
to silence it would create `duplicate_ownership` drift risk, so the code is unchanged and the
residue is recorded. `no_drift_detected` stays True.

### Report 144 — bound-enforcement detector, CLOSED-route re-audit, and a near miss

**Module:** `canine_onc.escape.bound_enforcement_audit` (21 exports). **Route moved:** no.
**Programme:** 9 closed / 1 partial (L6) / 0 open → NOT DURABLE.

Builds the mechanically decidable sibling of report 142's ninth form: *a numeric bound declared and
never compared, constructed with, passed as a bound, or carried as data* — searched across the
package **and its test suite**. Syntactic coverage of the defect class rises **3 → 4 of 9**.

Live census: **16** numeric bounds declared, **15** enforced, **1** not.

**Five refinements, each forced by the detector flagging correct code:** numeric values only;
package-wide search (`DISSEMINATION_DETECTION_FLOOR_CELLS` is declared in `cd47_phagocytic_arm`,
tested in `cd47_response_ratio`); arithmetic as application by construction
(`hi = s_hi * SINGLE_AGENT_KILL_CEILING_PER_DAY`); parameter aliasing plus unit-suffix stripping
(`window > cap_days`; `_PER_MIN` is "per minute", which drops `HBRT_DOSE_RATE_CGY_PER_MIN` while
keeping `INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN`); and **the test suite as part of the search**.

**CLOSED-route re-audit: clean on this form.** The L4 ceiling is applied by construction, the L10
constant is a reported answer, and the combination engine's `SINGLE_TRAIT_MARGIN_FLOOR` is
recomputed and asserted in the suite every run. No CLOSED lymphoma route commits the ninth form.

**The near miss (`THE_NEAR_MISS`).** `SINGLE_TRAIT_MARGIN_FLOOR = 1.6936` looked like the package's
first real drift: over *every* single-trait corner the weakest is CNS:antigen_negative at 1.0990×,
not CNS:adherent at 1.6936×. It is not drift — the suite recomputes the floor over a family that
excludes antigen_negative (`not dict(c.traits)["antigen_negative"]`) and pins 0.167662/day.
`systemic:antigen_negative` at 4.2960× confirms antigen loss is weak in the CNS specifically, which
is why the antigen-independent stack handles it. Without refinement 5 this report would have
published a false drift claim and changed a correct constant — the same shape of error as report
141's, committed while building the detector for it. The constant's comment now carries its scope.

**The one genuine finding is report 139's own.** `NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2 = 100.0`
appears once, at its definition. Not a wrong number — the apoptotic indices were measured at that
fluence — but it bounds a *single* exposure, and no cumulative-fluence check exists anywhere, which
became live when reports 141 and 143 made repetition central. Left in place, gap recorded.

## Report 145 — numerical detector for censored estimators (`estimator_saturation_audit`)

`src/canine_onc/escape/estimator_saturation_audit.py` closes the seventh defect form by running the
package's own estimators rather than parsing them. 111 public single-numeric-argument functions are
probed over a 51-point grid; 7 hold a contiguous plateau over at least a quarter of their finite
outputs while varying somewhere.

**Validation.** The scan independently rediscovers report 137's censored estimator:
`implied_marked_fraction` plateaus at exactly **0.5** across **94.4%** of its probed range, which is
the censoring point report 137 derived by bisecting the mixture CDF. Two routes, same number;
asserted in the suite.

**Triage (by hand, not by the detector).** 1 known defect (the validation above); 4 legitimate
saturations (`max_sensitive_count` — an integer count; `required_depth_logs` — floors at zero below
one fold; `largest_interval_that_shrinks` — a true asymptote, report 141; `coverage_required_for_logs`
— a coverage cap); 1 intentional `log(0)` clamp outside its swept domain
(`implied_rate_from_apoptotic_index`, binding only below ~42.5 cells/field against a swept 150–1500);
1 **latent risk** (`required_compartment_rate` returns its bracket top of 3.0/day on failure, but
returns 0.192–0.213/day across its real seeding domain of 1e-8 to 1e-4 and never reaches the
endpoint — recorded as RISK, NOT DRIFT, with a test that fails if it ever does).

**One active defect found and fixed.** `tpot_closure_ceiling_days` (`l6_sphase_ceiling`) had no
domain guard and raised `a compartment arm at or below the bar holds nothing` from
`l6_combined_arm_audit` for every steroid fraction below ~0.56. It now validates `[0, 1]` and
re-raises naming the trial Tpot and combined rate. In-domain values preserved exactly: 0.6 → 4.5271 d,
0.8 → 5.2074 d, 1.0 → 6.1281 d, against a bracket top of 40. **The fix is visible in the scan** — the
function dropped off the flagged list because the out-of-domain probes now raise.

**Recorded against the author.** Three drafts of the probe, and the first draft of that fix, each
acted on a quantity without consulting the bound that governs it — report 141's error, four times,
inside the detector built to catch it. Kept in `THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED`.

**Defect-class coverage: 4 → 5 of 9** (four syntactic, one numerical). Blind to estimators with more
than one numeric argument and to plateaus narrower than a quarter of the grid. **No route moves; L6
remains PARTIAL; the programme verdict stays NOT DURABLE.**

## Report 146 — receptor-carrying effector, the third horn (`l6_receptor_carrying_effector`)

`src/canine_onc/escape/l6_receptor_carrying_effector.py`. Two findings.

**1. The dormancy gate points the wrong way.** The coupled L5×L6 cap `beta + phi*kp` has
`d(cap)/d(beta) = 1 > 0` — a larger wake rate makes closure *easier*, because a woken cell enters the
compartment where the kill applies. Verified over **405 parameter combinations, 0 violations**. The
conservative corner is `beta = 0`, and closure there is closure for every `beta >= 0`, so
`coupled_closure`'s OPEN-because-`beta`-is-unmeasured gate withholds closure pending a bonus. Pricing
the lower bound `phi*kp` costs nothing in rigour and removes one of the coupled route's two unmeasured
bases **without measuring it**. This half rests on no transfer.

**2. Report 142's dilemma has a third horn.** Both of report 142's horns (endogenous eIF2α-dependent
marking; exogenous opsonin with no route to a nerve trunk) supply recognition **to the target**, as a
molecule that must arrive. A genetically encoded receptor supplies the **effector** instead — and
report 133's own third term already measures that monocyte-derived macrophages engraft into the
resident PNS pool, so *the agent never crosses, the cell does*. It is therefore **not a delivery arm**
and report 126's corollary does not refuse it. `named_recognition_routes()` → **1 route that is both
node-independent and in situ, where report 142 counted 0**. No module in the package's 150 had
mentioned a receptor-carrying phagocytic effector: the enumeration had a hole, not a refused entry.

Phagocytosis is the matched kill for a dormant pool — `cd47_phagocytic_arm` already carries
`momp_dependent=False` ("engulfed and destroyed in a phagolysosome"), and engulfment needs no S-phase,
no MOMP and no caspase cascade, which is exactly why a division-gated cytotoxic cannot serve as `kp`
against dormancy at all.

**The requirement.** At `beta = 0` with a resident effector (`phi = 1.0`, the `trafficking` flag
`SanctuaryReach` already carries) the cap is `kp` itself, so `kp >= 0.099/day`. Against the
compartment's own 0.3304–1.0477/day bracket that is a **retained-efficiency requirement of 29.96% at
the floor, 9.45% at the ceiling**. For contrast a non-trafficking small molecule needs 0.4421/day at
report 105's pessimistic φ. `sweep_receptor_efficiency()` → **PARAMETER_SENSITIVE, 31.17%**.

**Canine grounding and where it stops.** Canine CD20 CAR-T: >70% transduction, antigen-specific
cytotoxicity against canine B-cell lymphoma, no activity on CD20-negative targets (PMID 32329214,
PMID 34408098). Human CAR macrophages: antigen-specific phagocytosis, tumour clearance, survival
benefit in two xenografts (PMID 32361713). **No canine CAR-macrophage exists** — the receptor is
canine in a T cell, the macrophage platform is human, and both transfer directions (species, and
effector lineage) are named in the provenance.

**No route moves. L6 remains PARTIAL; the programme verdict stays NOT DURABLE.** The binding gap is
that no receptor-directed phagocytic rate has been measured on this platform's footing in any
species, so 29.96% is a requirement and not a value.

## Report 147 — the diseased-nerve permeability hypothesis, refuted (`l6_diseased_nerve_permeability`)

`src/canine_onc/escape/l6_diseased_nerve_permeability.py`. A negative result, grade **CONTRADICTED**.

**The hypothesis.** Report 133's term 2 credits a *systemically transferred* antibody for
antibody-initiated endoneurial demyelination (PMID 29153611, *Immunization, Passive*,
*Blood-Nerve Barrier*), while term 6 says an opsonin cannot reach the endoneurium. If term 6 was
evaluated on a healthy nerve, an anti-CD20 opsonin would reach a lymphoma-infiltrated one, the
antibody-directed bracket 0.3304–1.0477/day would apply to its own mechanism with **no efficiency
transfer**, and the arm would close on existing numbers.

**The contradiction is real and the human evidence supports the hypothesis**: PMID 32492544 reports
that involved nerves "usually" show contrast enhancement, PMID 30741017 a gadolinium-enhanced
diagnosis.

**The canine evidence refutes it. PMID 40702997 — the canine case this platform already cites —
reports "CT and MRI revealed no relevant abnormalities" in an animal whose necropsy showed "marked
intraspinal-subdural and intraneural, as well as intra-ganglionic, infiltration by large
lymphocytes".** PMID 24419974 reports swollen nerves, no enhancement, and an ineffective
lomustine-plus-irradiation course. Human 2/2 supporting; **canine 0/2**. Invariant 2 makes canine the
reference, so the transfer is refused.

**Not overclaimed:** neither canine report states gadolinium was given and failed to enhance, so this
is absence of reported enhancement rather than a negative contrast study; scoped as a **stratum** of
the evidence base, not of the population (report 040).

**Products of the refutation.** (1) Report 133's term 6 is **CONFIRMED on a stronger basis** — it now
rests on canine in-life imaging of the disease as well as on PMID 1960538's vascular anatomy. (2) A
**second canine therapeutic failure** in this compartment is inventoried (PMID 24419974) alongside
PMID 41495378: two independent canine failures, no canine success. (3) PMID 32492544's three-phase
extrusion is egress, which report 120 proved can only lower the requirement — but it relocates part of
the burden, and the least accessible sub-population still sets it. (4) Report 146's receptor-carrying
effector is promoted from one option to **the only remaining route**, raising the value of its 29.96%
requirement without meeting it.

**No route moves. L6 remains PARTIAL; the programme verdict stays NOT DURABLE.**

## Report 148 — the deficit is the brake, not the signal (`l6_brake_not_signal`)

`src/canine_onc/escape/l6_brake_not_signal.py`. **A self-correction of CP-121 (report 146).**

**The error.** Report 146 described the 0.3304–1.0477/day phagocytic bracket as "the antibody-directed
rate" and asked a receptor-carrying effector to retain 29.96% of it. But
`l6_effector_reach.MICROGLIAL_PHAGOCYTIC_INDEX` records its own provenance as *"PMID 30602457,
orthotopic T387 glioma, 250 ug Hu5F9-G4 i.p. three times weekly"* — **anti-CD47 monotherapy, no
opsonin**. The substitution report 146 priced does not occur, so **the 29.96% requirement is retired
as misconceived, not revised.** The package already carried the fact: `cd47_phagocytic_arm`'s
docstring states the load-bearing experiment "gave **no** opsonising antibody."

**Report 133's term 5 is refuted by the platform's own canine data.** PMID 27856424 — recorded there
as *"not a transfer candidate looking for a canine analogue. It is canine work"* — used high-affinity
SIRPα variants against **canine** CD47, with **canine** macrophages from three dogs phagocytosing
**canine** CLBL-1 DLBCL, and in vivo left **50% of treated animals with no evidence of disease at 200
days (P = 0.002)** while every control progressed. Viable canine lymphoma, **no opsonin, no PS
exposure**, censored survival shape. The target surface signal is not the deficit.

**The deficit is the agent.** `cd47_phagocytic_arm` carries **`cns_access = 0.002`** — CV1-hIgG4 is an
Fc fusion and reaches the compartment at the antibody ratio. Report 133's terms 5 and 6 both say
"opsonin"; read against the arm's actual reference condition they collapse into one term about a
**CD47/SIRPα antagonist** that does not arrive.

**The corrected third horn.** Report 146's structure survives with its payload replaced: what belongs
on the effector is **disruption of SIRPα** (brake release, which is the deficit), not a CAR
(recognition, which is not). Because the bracket already measures brake release with endogenous
signals, an effector whose brake is released genetically operates under **the same mechanism the
bracket measures** — so **no efficiency transfer remains to price**.

**What remains:** ε, the relative engulfability of a viable versus an apoptotic cell (required
**0.0769–0.2727**, owned by `l8_clearance_mass_balance`, "demonstrably above zero", magnitude
unmeasured — and this report refuses to manufacture it from a disease-free fraction in an NSG host);
and that **no engrafting SIRPα-disrupted effector has been demonstrated in any species**, which is
distinguished from "not demonstrated in dogs".

**Method note:** this module's own first draft declared `CD47_ARM_CNS_ACCESS = 0.002` while claiming
to read it — the duplicate-ownership defect `defect_class_audit` tracks. It now reads from the
constructed arm and verifies rate-invariance across four rates.

**No route moves. L6 remains PARTIAL; the programme verdict stays NOT DURABLE.**

## Report 149 — receptor-occupancy check on report 148's substitution (`l6_receptor_occupancy_equivalence`)

`src/canine_onc/escape/l6_receptor_occupancy_equivalence.py`. Checks the assertion report 148 made,
that SIRPα disruption and CD47 blockade are "two sides of one receptor–ligand pair".

**The model invents nothing.** CD47–SIRPα binds 1:1, so the inhibitory complex count has the closed
form `C = ((T+S+Kd) − sqrt((T+S+Kd)² − 4TS))/2`, the exact root of its quadratic — verified
algebraically in the suite. The only physical input is 1:1 stoichiometry.

**The identity holds.** `C` is symmetric in the two densities (108 combinations, 0 violations), so the
inhibitory signal depends on how many complexes remain and not on which partner was removed. Report
148's substitution is coherent.

**And the asymmetry is favourable.** Inverting the model, equal fractional removals are equivalent only
at equal densities (exactly one-for-one at ratio 1: 50/50, 90/90, 99/99). Away from that the scarcer
partner limits the count, so with CD47 in excess — the regime tumour CD47 overexpression puts the arm
in — a small knockdown reproduces a large blockade: at tenfold excess **26.2% knockdown matches a 90%
blockade**, at hundredfold **1.0%**.

**It is a sign test, not a magnitude.** All 18 table cells are favourable iff ratio > 1 (asserted in
the suite). The direction needs **neither absolute density nor Kd** — both cancel, demonstrated across
Kd spanning four orders of magnitude — only the sign of one comparison, measurable on canine CLBL-1 and
canine monocyte-derived macrophages, the cells PMID 27856424 already used. That is a far weaker
requirement than ε, the gap report 148 left.

**The sweep is published as uninformative.** `sweep_density_ratio()` → PARAMETER_SENSITIVE at **0.5005**,
which is the measure of the chosen log-symmetric bracket above 1. Reported with that label rather than
quoted as evidence, because a correct number computed against the wrong question is the defect class
report 148 corrected.

**Six named failure modes:** cis interaction, clustering avidity, cooperativity, SIRPα's other ligands
(the substitution is *not* conservative on specificity), receptor turnover, and phagocytic commitment
being a threshold rather than a linear readout.

**No route moves. L6 remains PARTIAL; the programme verdict stays NOT DURABLE.**

## Report 150 — The activating ligand is lineage-restricted (CP-125)

**Module:** `canine_onc.escape.l6_haematopoietic_activating_ligand` (21 exports).
**Route:** L6 (lymphoma), in-compartment engulfment arm. **Moved:** no — still PARTIAL.

**Finding (scope correction).** The premise blocking the arm,
`l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL`, is quoted from PMID 30602457 — orthotopic T387
**glioma**, non-haematopoietic. PMID 28424516 (Chen et al., *Nature* 2017) reports the
haematopoietic/non-haematopoietic efficiency difference under SIRPα-CD47 blockade and names its
cause: **SLAMF7** (CRACC/CS1/CD319), constitutive, homotypic, on macrophage **and** target,
signalling via integrin **Mac-1** and **ITAMs**, SAP-independent. The deficit is lineage-specific.

**Verified, not asserted.** `slamf7_is_absent_from_the_platform()` word-boundary scans all **153**
modules for four synonyms: **zero hits**. The platform had never named the receptor governing the
route it was holding open.

**Three consequences.**
1. Recognition routes that are node-independent **and** in-situ: **1 → 2**
   (`recognition_routes_after_slamf7()`, extending report 146's census 3 → 4). The new route is the
   only one needing **no construct** — report 146's third horn needs a CAR-macrophage that does not
   exist in dogs. Report 142's eIF2α shared-node refusal cannot reach a constitutive ligand.
2. The 0.3304–1.0477/day resident bracket was measured on glioma — the *inefficient* lineage — so
   its transfer into a lymphoma route runs toward **understatement**. Margin at the floor:
   **3.3374×** the guarded bar at a lineage factor of 1.0, so the factor is a margin, not a
   requirement. `sweep_lineage_factor()` → ROBUSTLY_CLOSED, 1.0, 2002 samples, **self-labelled
   uninformative** (its worst corner already closes).
3. Nerve-arm terms: **6 of 7 supplied, 1 open** — release of the SIRPα brake inside the compartment.
   Terms 5 (target signal) and 6 (opsonin delivery, now moot) both resolve.

**Claim:** TRANSFERRED, load-bearing, scope `population`, transfer direction named both ways
(mouse/human haematopoietic → canine lymphoma at the level of *lineage assignment*; and glioma →
lymphoma, the transfer this claim **withdraws**). The claim is deliberately narrow: it is about the
**scope of a quoted deficit**, not about canine SLAMF7 expression, which is not established.

**Not established / not supplied:** canine SLAMF7 (PMID 28424516 is mouse + human; no canine
SLAMF7 literature exists); the lineage fold-change; Mac-1 on canine endoneurial macrophages; and
**ε itself**. PMID 27856424's canine arm is consistent with a constitutive activating ligand and did
not test SLAM family receptors.

**Inventory / credit.** Sources of record for this module: PMID 28424516 (the lineage difference and
SLAMF7), PMID 30602457 (the quoted deficit and its glioma reference — already owned by
`l6_effector_reach`), PMID 27856424 (the canine arm — already owned by `cd47_phagocytic_arm`).
No number is re-declared: `GUARDED_BAR_PER_DAY` is imported from `l6_intrathecal_arm`,
`RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY` and `named_recognition_routes` from
`l6_receptor_carrying_effector`, and `cns_access` is read through
`l6_brake_not_signal.cd47_arm_cns_access()`.

## Report 151 — The brake can be carried in (CP-126)

**Module:** `canine_onc.escape.l6_carried_blockade` (28 exports).
**Route:** L6 (lymphoma), term 7 — brake release in-compartment. **Moved:** no — still PARTIAL.

**Finding (inadmissible refusal).** `cd47_arm.cns_access = 0.002` is a concentration ratio for a
caninised anti-CD20 mAb, multiplied linearly into a phagocytic rate. The platform's own
`THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM` forbids exactly this for a blockade agent and
states "the refusal must not come from there". Saturable conversion gives `θ = aR/(1+aR)`;
`required_blocked_fraction()` = `GUARDED_BAR_PER_DAY / 0.3304` = **0.299637**, met at **R ≥ 213.9**
(half occupancy at R = 500, 90% at R = 4500).

**Second mechanism (carried blockade).** `f_carried = θ_plasma · m/(m+λ)`, `λ = 86400·k_off` — the
exact Laplace transform of exponential residence times, verified in test against a 400,000-step
midpoint integral. The monocyte loads at full plasma concentration in circulation and engrafts
(PMID 32284604): the agent does not cross, the cell does. Checked against report 126's corollary —
`is_this_arm_a_delivery_geometry: False`, `does_it_improve_the_delivery_coefficient: False`,
`construct_required: None`.

**Negative result, recorded.** `the_carried_route_is_the_minor_contributor()`: the carried route
dominates only **8.35%** of closures, because λ (0.086–864/day) outruns m (0.01–1/day). What rescues
the term is the saturable conversion of the existing coefficient, not the new mechanism.

**Sweeps, all PARAMETER_SENSITIVE:** R 0.6234, k_off 0.3457, m 0.2193; joint MC 0.6536 of 20,000.
The two carried-route sweeps are held at `CARRIED_ROUTE_PROBE_RATIO = 150`, below the 213.9 at which
the local route closes unaided, so they can refuse — report 150's rule applied to this module's own
sweeps (an earlier draft at R = 1e4 returned ROBUSTLY_CLOSED and measured nothing).

**Claim:** DERIVED, load-bearing, scope `population`, **3 stipulated inputs** (linear
rate-versus-blockade map; `max()` composite rather than independent combination; three swept
brackets). Statement contains "does not close the route".

**Inventory / credit.** No number re-declared: `GUARDED_BAR_PER_DAY` from `l6_intrathecal_arm`,
`RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY` from `l6_receptor_carrying_effector`, `occupancy()` from
`l6_effector_reach`, `cns_access` via `l6_brake_not_signal.cd47_arm_cns_access()`. A test asserts by
AST that this module owns neither 0.3304 nor 0.299637. Governance after this report is unchanged:
21 dependent-quantity findings, 13 duplicate owners, 7 prose-only, 1 unowned, 17 bounds with 1
unenforced, guards True/True, sweeps 8.

## Report 152 — The blockade constant was in the source all along (CP-127)

**Module:** `canine_onc.escape.l6_measured_blockade_constant` (22 exports).
**Route:** L6 (lymphoma), term 7. **Moved:** no — still PARTIAL.
**Corrects:** CP-126 (carried route) and a bracket caveat in CP-125.

**Finding.** The canine blockade constants were in PMID 27856424 (PMC5454476) throughout: IC₅₀
**2.92 nM** (405.2 ng/mL) against 50 nM canine SIRPα tetramers; EC₅₀ **741 pM** (56.33 ng/mL);
Hu5F9-G4 unable to antagonise canine CD47 at 10 µg/mL; in vivo 250 µg CV1-hIgG4 daily per mouse.
Reports 134–151 asserted the absence; it was inherited language, never checked.

**Requirement, now a concentration:** 1.24927 nM in compartment → **624.63 nM plasma** = **213.9×**
the IC₅₀ (the same threshold report 151 derived as `R`), 47.48–86.68 µg/mL. IC₅₀ used rather than Kᵢ,
conservative by Cheng-Prusoff direction; `K_L` unreported so `Kᵢ` not computed.

**Source discrepancy, recorded not resolved.** 56.33/0.741 → 76.019 kDa; 405.2/2.92 → 138.767 kDa;
ratio 1.8254. `the_source_conversions_disagree()` returns `resolved_here: False`. The mass bracket
carries no verdict.

**Correction 1 (CP-126).** Report 151's carried route is withdrawn for CV1: it binds CD47 on the
**target**, not SIRPα on the **effector**, so there is nothing for the monocyte to load. Survives for
an anti-SIRPα agent. Already measured as the minor contributor (8.35% of closures).

**Correction 2 (CP-125's bracket).** PMID 30602457 dosed Hu5F9-G4, inactive on canine CD47. The
bracket now carries two scope caveats — lineage (report 150) and reagent (this report) — both toward
understatement, but it is no longer readable as the rate CV1 would produce in a dog.

**Claim:** MEASURED (the constants are canine measurements), load-bearing, scope `population`. The
note separates the measured constants from the derived requirement, which rests on the transferred
0.002 coefficient. Statement ends "That is not closure."

**Deliberate absence:** no PK model, asserted by test. **Remaining unmeasured quantities: 1** —
canine plasma concentration of CV1-hIgG4 at a tolerated dose.

**Inventory / credit.** `required_blocked_fraction` imported from `l6_carried_blockade`,
`cns_access` via `l6_brake_not_signal.cd47_arm_cns_access()`. The four canine constants are declared
here, newly, with the source quoted at each; they have no prior owner in the package.

## Report 153 — The dose is routine, and the sink is the toxicity (CP-128)

**Module:** `canine_onc.escape.l6_dose_to_compartment` (30 exports).
**Route:** L6 (lymphoma), term 7. **Moved:** no — still PARTIAL.

**Finding 1 (the PK objection falls).** Report 152's refusal to compute a dose was too broad: the
quantity needed is a distribution volume, bounded by physiology (50–150 mL/kg for any IgG/Fc fusion),
not scaled from the murine dose. Sink-free dose for the 624.63 nM target: **2.37–13.00 mg/kg**.

**Finding 2 (the sink is the toxicity).** `sink_nM = RBC × copies / N_A` = **41.5–747.2 nM**, raising
the loading dose **2.1907×** to 28.48 mg/kg at the demanding corner. Free drug 214× over the IC₅₀
leaves erythrocyte CD47 at **99.53%** occupancy — the mechanism of the anemia PMID 27856424 reports.
`separable_by_schedule/route/formulation: False` — one binding equilibrium, two readings.

**Finding 3 (loading, not recurring).** Maintenance is 0.83–1.11%/day (6.2–8.3 nM/day against a
743.77 nM loading component) at a swept 90–120 day red-cell lifespan — the pharmacology behind
priming-then-maintenance schedules. No canine priming schedule exists.

**Sweep honesty** (`the_only_sweep_that_can_refuse()`): volume and sink sweeps are **ROBUSTLY_CLOSED
and declared uninformative** — the full dose distribution (p05 3.88, median 7.39, p95 14.20, max
24.84 mg/kg) sits below the stipulated 30 mg/kg ceiling, so they measure the stipulation. Only
`sweep_penetration_coefficient` can refuse: **PARAMETER_SENSITIVE, 0.6893**, over 1e-4 to 1e-2 with
the transferred 0.002 inside the bracket.

**Claim:** DERIVED, load-bearing, scope `population`, **4 stipulated inputs** (distribution volume as
a physiological constraint; erythrocyte count and copy number; the 30 mg/kg ceiling; red-cell
lifespan). Statement ends "does not close the route".

**Self-reported error:** a 1000-fold unit mistake (g/L as mg/L) in the first draft, caught by both
sweeps returning ROBUSTLY_OPEN, now pinned by a unit test.

**Inventory / credit.** No number re-declared: the two-species quadratic `inhibitory_complexes` is
imported from `l6_receptor_occupancy_equivalence`, the IC₅₀ and the concentration requirements from
`l6_measured_blockade_constant`, and the molecular-weight bracket is computed via that module's
`implied_molecular_weight_kda` rather than restated. Governance after this report: 21 findings, 13
duplicate owners, 7 prose-only, 1 unowned, 17 bounds / 1 unenforced, guards True/True, sweeps 8.

## Report 154 — A refuted hypothesis, and a claim repeated three times (CP-129)

**Module:** `canine_onc.escape.l6_effector_side_brake_release` (13 exports).
**Route:** L6 (lymphoma), term 7. **Moved:** no — still PARTIAL.
**Corrects:** CP-125, CP-126, CP-127 (the same false claim in all three).

**Negative result.** Hypothesis: endoneurial macrophages lack SIRPα, so term 7 is constitutively
satisfied as term 5 proved to be (report 150). **Refuted** — PMID 21401967 reports macrophages and
microglia express both CD47 and SIRPα and that antibody blockade augments myelin phagocytosis;
PMID 31883525 confirms macrophages but not Schwann cells express it in vivo. Three brake layers
enumerated in `BRAKE_LAYERS_IN_NERVE` (PMID 21401967, PMID 37872624).

**Factual correction.** Reports 148, 151 and 152 asserted "no construct in any species" for the
effector-side route. PMID 31883525 — *Deletion of SIRPα promotes phagocytic clearance of myelin debris
in Wallerian degeneration, axon regeneration, and recovery from nerve injury* — demonstrates it
**in vivo, in the peripheral nerve, with a functional readout**. Written once in report 148 and
copied forward twice without checking; the same failure mode report 152 found for the blockade
constant. **`defect_class_audit` tracks duplicated numbers; nothing tracks duplicated assertions.**

**Corrected in place.** Four live instances across `l6_haematopoietic_activating_ligand` and
`l6_carried_blockade` now carry pointers; `the_remaining_term_is_the_brake()` returns
`effector_side_mechanism_demonstrated_in_vivo: True`, `effector_side_vehicle_exists: False` in place
of the false `effector_side_construct_exists: False`, and the test pins the new keys.

**Disjoint blockers.** Delivered route: penetration coefficient + erythrocyte-sink tolerability
(report 153). Effector route: a vehicle for canine monocytes. `blockers_are_disjoint: True` — neither
refutes the other, which is the reason to hold the arm open.

**Claim:** TRANSFERRED, load-bearing, scope `population`, **both transfer legs named** (murine nerve
macrophage → canine endoneurial macrophage; myelin-debris clearance → lymphoma-cell engulfment).
`rate_assigned: None`. Statement ends "The route does not move."

**Inventory / credit.** Sources of record: PMID 31883525 (in-vivo knockout phenotype), PMID 21401967
(expression and antibody blockade), PMID 37872624 (additional CD47-dependent layers). The module
computes nothing and declares no numeric constant, so it adds no defect-class finding.

## Report 155 — Penetration is a molecular property, and the sink caps it (CP-130)

**Module:** `canine_onc.escape.l6_molecular_penetration` (31 exports).
**Route:** L6 (lymphoma), delivered-antagonist route. **Moved:** no — still PARTIAL.
**Fixes:** a precision bug in `defect_class_audit`.

**Negative result that vindicates an existing choice.** Hypothesis: the blood-nerve barrier is
leakier than the blood-brain barrier, so the nerve arm's CNS-derived coefficient is a report-150-class
scope error. **Refuted** — PMID 8202551 measured both barriers in the same rats by the same method,
and blood-nerve IgG PS (0.079 × 10⁻⁶ mL·g⁻¹·s⁻¹) lies inside the blood-brain range for IgG and
albumin (0.028–0.151 × 10⁻⁶). The import is sound; its justification is now on the record. The module
states explicitly that this settles the **ratio** between barriers, not the magnitude of either.

**Penetration is a design variable.** Same rats: insulin 329× albumin at the blood-nerve barrier by
receptor-mediated transport, NGF 16.1×, transferrin 25.5×. PMID 8627316: putrescine-conjugated **IgG**
111–349× native IgG at nerve and brain.

**The structural finding.** Applying that multiplier to report 153's dose model yields only a
2.75–4.79× dose reduction — 40–73× of the benefit absorbed by the erythrocyte CD47 sink, because the
required total is `free × (1 + sink/(free + IC50))` and the amplifier approaches 256.9 as free falls.
**The arm is sink-limited, not barrier-limited.** Report 153 showed sink and anemia are one binding
event; that identity also caps what delivery engineering can buy. Falsifiable: if improving
penetration widens the therapeutic index, this is wrong.

**Threshold, not sweep.** `minimum_penetration_that_clears_the_ceiling()` = 4.551 × 10⁻⁴ (endpoints
guarded); stored 0.002 clears by 4.39×, which is why report 153's sweep refused only in its low tail.
`no_sweep_here_can_refuse()` declares **both** of this module's sweeps uninformative — the clearance
sweep needs a 487.8-fold penalty to refuse, and widening its bracket to reach that is report 150's
own named defect. MC: median 3.17, p95 8.52, max 17.35 mg/kg.

**Claim:** TRANSFERRED, load-bearing, scope `population`, **both transfer legs named** (rat blood-nerve
PS for generic IgG → canine endoneurial penetration of a CD47-blocking Fc fusion; influx clearance →
steady-state concentration ratio), 4 stipulated inputs. `rate_assigned: None`.

**Detector repair.** `round(x, 8)` is absolute precision and collided 0.101e-6 with 1e-7, reporting a
permeability and a per-division rate as one quantity. `_key()` now keys on eight significant figures.
Also fixed a duplicate `0.002` this module introduced; it reads `cd47_arm_cns_access()` instead.
Census back to 21 findings / 13 duplicate owners / 7 prose-only / 1 unowned; bounds 19 with 1
unenforced (`PENETRATION_COEFFICIENT_CAP` added and proved to bind).

**Inventory / credit.** Sources of record: PMID 8202551 (both barriers, five molecules), PMID 8627316
(polyamine modification of IgG), PMID 8028478 (glycation shortens plasma half-life), PMID 1549585
(the method and normal-nerve albumin PS).

### Report 156 — the anaemia is an occupancy, and the marrow can absorb it

`canine_onc.escape.l6_erythroid_reserve` (19 exports, 11 tests). Lymphoma L6, delivered anti-CD47
arm. **Route unchanged: PARTIAL. Programme verdict unchanged: NOT DURABLE.** No rate assigned.

**Withdraws a prediction of report 155 (CP-130 → CP-131).** Report 155 claimed penetration
engineering could not widen the anti-CD47 therapeutic index "because the dose and the anaemia are
both set by erythrocyte CD47". The dose is set by the sink's molar quantity (747.24 nM); the anaemia
is set by its fractional occupancy — the quantity report 153's `sink_occupancy_at_target` already
named. Over the measured 1 → 349× permeability range the dose falls 4.789× while occupancy falls
0.9953 → 0.6584 → 0.3800 (2.619×). Both axes improve.

**Theorem:** with `free = c·K_D` and `c = 0.42783` (which reproduces report 151's blocked fraction
0.29964), `total → c·sink = 319.69 nM`. Across a 500-fold K_D span the total dose moves 1.0953×, so
affinity cannot lower the molar dose either — only the occupancy. Dose is sink-floored; toxicity is
not.

**Erythroid mass balance:** `M_ss/M_base = min(1, R/(1 + S·θ))`, no anaemia while `θ ≤ (R−1)/S`.
`S` calibrated by inversion from PMID 27856424's "moderate anemia" at full blockade — a **stipulated
quantitative reading of a cross-species adjective**, swept 0.65–0.85; reserve swept 2–6. Result:
**2 of 4 corners fully compensate at the 111× floor, 4 of 4 at the 349× ceiling**; worst corner holds
0.843. 20 000 interior draws → 92.47% fully compensated, median 1.000, p05 0.979, min 0.854; median
clearance 0.0306/day, max 0.0669/day.

**`sweep_occupancy_under_calibration()` → PARAMETER_SENSITIVE, closed fraction 0.4186** over 2002
samples — the first informative sweep on this arm since report 153, and the thing report 155 lacked
and said it lacked (both of report 155's sweeps were declared uninformative under report 150's rule).

Report 153's second blocker on the delivered arm is removed **conditionally**.
`blockers_remaining_on_the_delivered_route: 1` — report 155's binary, unresolved question of whether
a polyamine-modified anti-CD47 Fc fusion still binds canine CD47. Report 126's corollary
`L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` stands untouched.

### Detector fix — the guard audit gave different answers on different interpreters

Found by CI, not by a report: the `test (3.10)` job failed while `test (3.12)` passed on the same
commit, with seven assertions disagreeing about whether **L4 applies the margin guard**.

`guard_consistency.route_guard_use()` classifies a line as prose if it falls inside a string
literal, by tokenising the source and collecting `tokenize.STRING` spans. **PEP 701 (Python 3.12)
stopped emitting a single `STRING` token for an f-string and split it into
`FSTRING_START` / `FSTRING_MIDDLE` / `FSTRING_END`.** The two `MARGIN_GUARD` mentions in
`_decide_l4` are both f-string text, so on 3.12+ they were counted as **executable code** and on
3.10/3.11 as prose. The audit's answer depended on the interpreter — and so, transitively, did
`closed_routes_decided_without_the_guard`, a governance output.

Both of the interpreters were wrong, for different reasons:

- 3.12+ said L4 applies the guard, for the wrong reason — it was reading prose.
- 3.10 said L4 does not apply the guard, which is also false: `_decide_l4` sets
  `status=_status_from_sweep(res)` with `res = sweep_phagocytic_l4_closure()`, whose closure
  predicate `l4_closes_at` applies `LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)` at
  `l4_phagocytic_closure.py:175`. The detector was **line-local**, so a guard applied through a
  helper was invisible.

Three fixes, all pinned by tests:

1. `_string_lines()` collects every string-bearing token type, with `getattr` fallbacks so the set
   is correct on interpreters that predate PEP 701. Verified **byte-identical audit output on
   Python 3.11 and 3.13**.
2. The search follows the **deciding expression** — the `status=` argument of the route's
   `RouteDecision` and the local assignments feeding it — to `GUARD_CALL_DEPTH = 3`, and resolves
   functions **passed as arguments** as well as called, because closure predicates reach `sweep()`
   as the `closes=` argument. L4 now resolves to its real guard site.
3. It does **not** search the whole call graph. Doing so answers "is a guard token reachable from
   here", which **saturates**: at depth 4 it marks six of ten routes guarded, **L6 included**, which
   would have silently reversed the finding recorded in `the_correction_to_report_070()`.
   Reachability is not application. A test pins L6 unguarded.

Net effect on the ledger: **none.** `routes_applying_the_guard` is `("L4","L5","L7","L8","L10")` and
`closed_routes_decided_without_the_guard` is `("L1","L2","L3","L9")` on both interpreters, which is
what the tests already pinned. The defect was in the detector's reliability, not in its verdict —
but it had been giving a version-dependent answer for the fifty-odd reports since report 071, and
nothing in the suite could see it because every local run used one interpreter.

New: `GUARD_CALL_DEPTH`, `ROUTES_APPLYING_THE_GUARD_ONLY_THROUGH_A_CALLEE`,
`RouteGuardUse.transitive_via`, `RouteGuardUse.applies_guard_only_through_a_callee`,
`guard_consistency_audit()["routes_applying_the_guard_directly"]`,
`["routes_applying_the_guard_only_through_a_callee"]`, `["guard_call_depth_searched"]`,
`["how_each_transitive_route_reaches_the_guard"]`.

### Withdrawn claim — "the chemo arms matter without antigen re-expression"

The second half of the same CI divergence, and a separate defect. `horizon_attenuation`
claimed, in a docstring, a returned string and a test, that attenuating the five
chemo-resistance-dependent arms changes the closing fraction when report 080's transition
modifiers are off — "the two columns differ (0.1000 vs 0.1083 at 120 draws)" — and therefore that
the chemo arms' irrelevance is *bought* by the modifiers rather than being a property of the arm
table.

`identical` was computed as **float equality between two Monte Carlo fractions**, so the test
`assert not bare["identical"]` was pinning the last draw of one seed. Reseeded over 20 seeds at
2000 draws, the paired difference is **−0.000250 ± 0.001058**, negative in 9 seeds and exactly
zero in 4. **The sign is not consistent.** The quoted pair no longer reproduces on either
interpreter the package is tested on (3.11 gives 0.1000/0.1000, 3.13 gives 0.1083/0.1167), because
the comparison also moves with the linear-algebra backend version — numpy 2.4.6 / scipy 1.17.1
versus 2.5.3 / 1.18.1 is enough to flip it.

**The claim is withdrawn.** What replaces it:

- `identical` now means *indistinguishable at this sweep's resolution*, which is one draw
  (`resolution_one_draw`), with the raw comparison kept as `exactly_equal` and the signed gap as
  `difference`.
- `chemo_arm_irrelevance_across_seeds()` reports the paired, reseeded statistic:
  `mean_paired_difference`, `stdev_paired_difference`, `n_seeds_exactly_zero`,
  `n_seeds_negative`, `sign_is_consistent`, `indistinguishable_from_zero` and
  `effect_bounded_below`.
- The test now asserts indistinguishability and sign inconsistency, and that the withdrawn claim
  is recorded in the module rather than deleted.

**This does not establish the converse.** The mechanism argument — that in the antigen-negative
state the antigen-independent chemo arms should deliver — may well be right. What is now on record
is that this sweep cannot resolve a difference, which bounds any real effect below its resolution
rather than setting it to zero. Separating the two would need a deterministic evaluation at the
deciding state, not more draws.

### Report 157 — the required penetration was already on the books, and measurement straddles it

`canine_onc.escape.l6_penetration_threshold` (19 exports, 7 tests). Lymphoma L6.
**Route unchanged: PARTIAL. Programme verdict unchanged: NOT DURABLE.** No rate assigned.

**An identity three reports missed.** Report 146's "required receptor efficiency at the pessimistic
corner" (0.299637), report 151's "implied blocked fraction" (0.29964) and report 156's `c/(1+c)` are
one quantity: `GUARDED_BAR_PER_DAY / 0.3304` — the penetration fraction this compartment requires.
Report 146 concluded the arm needed a receptor-directed phagocytic rate measured "on this platform's
footing … in any species", which is true of a *receptor efficiency* and not of the same requirement
written as a *penetration fraction*, whose determinants are measured. Proved by computation at six
decimals, the precision report 146 publishes.

Report 147 retired report 146's figure "as misconceived" and was right to — an efficiency ratio
priced an opsonin-to-CAR substitution against a reference rate measured with no opsonin. That
retires the **interpretation, not the arithmetic**: the same quotient is the penetration fraction a
*delivered* agent must achieve, a different arm from the genetically brake-released effector report
147 concerns. Both statements are current. A fourth module, `l6_brake_not_signal`, kept the figure as
a hard-coded literal in a returned dict until this report replaced it with the computation; a test
now fails if any module in the package writes the figure down again.

The value is deliberately **not a literal anywhere in the new module**. The platform's own
dependent-quantity detector caught the first draft stating it in three docstrings, and the prose was
rewritten rather than the pinned census loosened.

**Report 155's blocker is reframed, not closed.** Reports 155 and 156 closed on "whether a
polyamine-modified anti-CD47 Fc fusion still binds canine CD47", treated as an unanswerable binary.
PMID 11833458: cationization "causes the conversion of superficial carboxyl groups … into extended
primary amino groups", so loss of binding needs a carboxylate hit *inside the interface* — a
stoichiometric question. PMID 10537059: cationized anti-tetanus Fab'2 "does not alter … affinity for
tetanus toxin" and crossed a barrier model "without any modification of affinity". PMID 11833458 also
records that affinity *can* be compromised. Both directions are stored in
`CATIONIZATION_AFFINITY_EVIDENCE`. Retention is achievable and demonstrated, not guaranteed.

**Measurement straddles the requirement.** Delivered penetration over the measured polyamine bracket
is 0.2220–0.6980, containing 0.299637, crossing at **149.82×**.
`sweep_delivered_penetration()` → **PARAMETER_SENSITIVE 0.7512**, guarded so it raises if the
threshold ever leaves the bracket rather than running vacuous.

**Corners.** Phagocytic arm alone over two measured brackets: **3 of 4** corners clear, closing
fraction **0.9656**. Adding the nitrosourea arm the route is already graded against (penetration
0.2239–0.9896, backbone 0.09–0.27/day): **15 of 16** corners, closing fraction **0.99995**.

**The surviving corner is the finding.** 111× × 0.3304/day × 0.2239 × 0.09/day → **0.093502/day**,
which is **1.0389× the bare bar and 0.9445× the guarded bar**. It clears the bar and fails the
margin. `MARGIN_GUARD` exists to refuse a closure resting on a 3.9% margin, so it refuses this one.
A backbone of 0.11455/day would close it; the sweep floor is 0.09.

**Not closure.** 0.99995 is PARAMETER_SENSITIVE; ROBUSTLY_CLOSED requires unanimity. These fractions
are shares of a swept log-uniform box, **not probabilities of durability**. What changed is the shape
of the residue: from "an undeliverable molecule" (reports 111–126), through "an unanswerable binary"
(155–156), to **one corner of a box of four measured brackets missing a 10% margin by 5.5%**, with
two named exits that both lie inside measured ranges.

Load-bearing assumption: **that the two arms' rates add**. If a nitrosourea-damaged cell is a worse
phagocytic target, the sixteen-corner result is withdrawn and the four-corner one stands.

### Report 158 — the backbone floor is a stratum, not a convention (negative result)

`canine_onc.escape.l6_backbone_floor_is_a_stratum` (16 exports, 5 tests). Lymphoma L6.
**Route unchanged: PARTIAL. Programme verdict unchanged: NOT DURABLE.** No rate assigned.

**Hypothesis tested and REFUTED.** Report 157's surviving corner rests on a backbone floor of
0.09/day that is *numerically equal to the growth bar* — the degenerate net-zero case — in a sweep
documented as running "the bar to the best SINGLE agent" while the same arm table sums to
0.635–1.030/day. That looked like a convention, and a gap resting on a convention is an artifact.

**It is a measurement.** PMID 17338160: lomustine (a nitrosourea, this route's class) with
L-asparaginase and prednisone in 31 relapsed/refractory dogs, 87% overall response — **4 of 31 did
not respond**. A dog whose burden does not fall has net kill at most zero and so gross kill at most
the bar. The floor is the **measured non-responder stratum, 12.90%**, and report 120's rule makes it
decisive. Report 157's corner is a real sub-population.

**The median dog is not in it.** From the same paper's 21-day median time to response, the implied
gross backbone kill is **0.12301/day** (50% volume), **0.14095/day** (30% diameter) or
**0.18902/day** (50% diameter) — all three clear the 0.11455/day the corner needs, which matters
because the abstract does not state its criterion. A responder may take up to **28.2 days** on the
most conservative reading before the corner reopens.
`sweep_time_to_response()` → **PARAMETER_SENSITIVE 0.4701** over 7–120 days, a bracket set by the
protocol's dosing interval and its 63-day median time to progression, guarded against going vacuous.

**Net effect: nothing in the verdict, something in its standing.** The refusal now rests on a measured
non-response rate rather than on the shape of a bracket. No simulation makes those four dogs respond.
For a median-rate dog the combined arm closes at every corner; for the 12.9% it does not, and the
programme grades on the latter.

**The median-dog figure does not raise the floor** — it bounds a three-agent combination where the
sweep prices one agent, and is used only to show the corner is atypical. Non-response means *at most*
the bar, so the true floor may be lower, widening the corner rather than narrowing it.

### Report 159 — the permeability bracket is cross-regional, and eradication takes its minimum

Closes the second of the two exits report 157 named (report 158 closed the first).

**Inventory of ported quantities.** Nothing is ported from another branch. Imported, not restated:
the 111–349-fold multiplier bracket (report 155, `l6_molecular_penetration`), the penetration
coefficient and the surviving corner (report 157, `l6_penetration_threshold`), the resident
phagocytic bracket 0.3304–1.0477/day (report 133, `l6_receptor_carrying_effector`), the guarded bar
(`l6_intrathecal_arm`), the growth bar (`lymphoma_closure_program`). Rules applied: report 120's
least-accessible sub-population, report 124's distributed CNS geometry (PMID 36329600), report 150's
uninformative-sweep test.

**New measured figures**, read directly off PMID 8627316: polyamine-SOD raised the blood-**nerve**
barrier's PS product 21.1-fold and the blood-**brain** barrier's 17.6-fold (thalamus) to 23.6-fold
(caudate-putamen). The nerve figure sits *inside* the brain's regional range, which is the paper's own
evidence that its spread is regional rather than barrier-type. Owned by
`l6_regional_minimum.PUT_SOD_BNB_FOLD` and `PUT_SOD_BBB_REGIONAL_FOLD`.

**Structural result.** Residual burden `Σᵢ Nᵢ·exp(−(φᵢk − g)t)` is dominated at long horizon by the
smallest φᵢ, so a closure test over a spatially varying penetration must take the **minimum**, not a
mean. Both means clear the guarded bar while the worst region's burden grows at 0.01665/day; a mean
keeps clearing until more than 84% of the burden sits in the unreachable region.

**New mechanical detector.** `regional_averaging_audit()` scans the package for a mean, midpoint or
average of a penetration-like quantity, discriminating a mean the package *computes* from a mean a
source *reports* (the latter is a measurement, not a defect), and treating silence as no disclaimer.
Result: 4 sites, 3 read from a source, 1 computed here and declared non-load-bearing, **0 undeclared**.
Existing practice is correct; the detector guards it.

**Route status: L6 unchanged, PARTIAL. Programme verdict: NOT DURABLE.** No rate assigned, no route
moved. `report-159` tag; claim graded DERIVED, scope stratum.

### Report 160 — the chemotherapy arm is also a priming arm

Attacks report 157's surviving corner from a direction reports 158 and 159 share nothing with, and is
the first L6 result that holds at the **unfavourable end of every measured bracket it uses**.

**Inventory of ported quantities.** Nothing ported from another branch. Imported, not restated: the
corner and its additivity assumption (report 157, `l6_penetration_threshold`), the resident phagocytic
bracket (report 133), the polyamine multiplier bracket (report 155), the measured penetration bracket
(report 068 via `l6_measured_population`), the guarded bar (`l6_intrathecal_arm`). Report 152 priced
the radiotherapy priming partner (PMID 40912739) and refused it on its derived kill; report 122
identified the missing pro-phagocytic signal and named the partner class.

**New measured figures**, read off PMID 32198351 (von Roemeling et al., Nat Commun 11:1508, 2020):
alkylator-induced phagocytosis increase of ~15% in MGMT-proficient U138 and 70% in MGMT-deficient
U251 (`ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET`); 10-20% for CD47 blockade alone
(`CD47_MONOTHERAPY_PHAGOCYTOSIS_INCREASE_BRACKET`); calreticulin translocation peaking at 72 h
(`CALRETICULIN_PEAK_HOURS`). The mechanism chain and its three interruption tests are inventoried in
`PRIMING_MECHANISM_CHAIN`.

**Structural content.** (a) Bliss independence sums kills and cannot represent one arm raising
another's per-cell efficiency, so the quantity was absent from the model rather than small in it.
(b) Both source papers' "greater than either monotherapy" comparison is what additivity itself
predicts, so **no Bliss excess is claimed** and the additive convention stands. (c) The index-to-rate
transfer coefficient is bounded below at 1 by the kinetics of a fixed-time index
(`index_to_rate_elasticity`), so τ = 1 is the harshest value the evidence permits.

**Report 150's rule applied reflexively.** Once priming is admitted, every measured bracket lies
wholly above its threshold, so no sweep over a measurement could refuse. The sweep is therefore over
the stipulation — the primed fraction of the compartment — whose threshold is **0.4997** at the
MGMT-proficient end and **0.1071** at the MGMT-deficient end. Its log-uniform sweep is
PARAMETER_SENSITIVE at 0.1543 while the uniform Monte Carlo clears 0.99955;
`the_result_is_prior_sensitive_in_one_quantity()` records that the disagreement is wholly the prior
and that the threshold is what gets published.

**The predicate mismatch, named and not acted on.** L6 is decided by `sweep_measured_penetration`,
whose `_phi_closes` is a single-arm test (chemotherapy alone, bare bar, no guard). Report 157's
sixteen-corner enumeration now has no refusing corner while the route's status is set by a predicate
no combination result can reach. `the_deciding_predicate_is_a_single_arm_test()` states this and
states what a justified change would require — respecting report 126's corollary and report 135's
marking ceiling, and applying `MARGIN_GUARD`, which the present predicate does not.

**Route status: L6 unchanged, PARTIAL. Programme verdict: NOT DURABLE.** No rate assigned, no route
moved. `report-160` tag; claim graded TRANSFERRED with four stipulated inputs.

### Report 161 — the priming term is a duty cycle, and it stratifies

A correction to report 160 from the platform's own prior work, not new evidence.

**Inventory of ported quantities.** Nothing from another branch. Imported, not restated: report 160's
thresholds, magnitudes and kinetic floor; report 158's three-week interval from PMID 17338160; report
141's cycle operator, weekly multiplier (1.0449) and shrinking-interval bracket (6.2-7.5 days); report
120's least-accessible rule; report 137's floor-not-ceiling correction; report 126's corollary. New
constants: `MEASURED_DOSING_INTERVAL_DAYS` (21.0), `REPORT_141_SHRINKING_INTERVAL_DAYS`,
`PRIMED_WINDOW_SWEEP_DAYS`.

**The result.** A 72-hour calreticulin window in the measured 21-day interval is a duty cycle of
0.142857. MGMT-deficient needs 0.1071 and clears (1.33x); MGMT-proficient needs 0.4997 and refuses
(short 3.50x, requiring 6.00 days). Report 120's rule makes the MGMT-proficient stratum governing, so
report 160's corner closure is **stratified, not general**.

**Two corrections to report 160.** (a) Its conclusion that only a predicate choice stood between L6
and closure is WITHDRAWN -- the binding constraint is biological again. (b) Its citation of report
135's marking ceiling is corrected: reports 137 and 141 had already inverted it to a floor. Report
160's module text and its report file are both amended; `l6_barrier_modulation`'s surviving citation
is inventoried rather than rewritten, since its conclusion is indifferent to the inference's
direction.

**A near-coincidence, deliberately not inflated.** Report 141's pulsed-MARKING interval floor (6.2 d)
and this module's pulsed-EFFICIENCY interval (6.004 d) agree within 3.17%, but both use the same bar
and effector bracket, so `the_two_mechanisms_land_on_one_interval()` records that the agreement is
NOT independent corroboration while noting that the mechanisms priced differ.

**Sweeps.** `sweep_dosing_interval` runs at the GOVERNING stratum over 3-60 days: PARAMETER_SENSITIVE
at 0.2238. `schedule_monte_carlo` over 20,000 joint draws: 0.6071 overall, 0.4481 at or beyond the
measured interval.

**Route status: L6 unchanged, PARTIAL. Programme verdict: NOT DURABLE.** No rate assigned, no route
moved. `report-161` tag; claim graded DERIVED, scope stratum.

### Report 162 — the accumulating quantity is effector activation, not target marking

Prices the single term report 161 named as unpriced and pointing toward closure.

**Inventory of ported quantities.** Nothing from another branch. Imported, not restated: report 161's
duty-cycle operator, thresholds and the measured 21-day interval; report 160's magnitudes, mechanism
and interruption tests; report 133's resident effector bracket; report 120's least-accessible rule.
Report 159's regional minimum is explicitly left untouched and named as such in the limitations.

**New figures**, from PMID 32198351: Iba1+ activated cells increased while F4/80+ total did not;
sequential beat concurrent in two syngeneic models; priming days 7-9, combination days 11/13/15,
antibody every 72 h; no apoptosis below 500 uM and no HMGB1 release at 50-100 uM. Plus PMID 27767434
for metronomic alkylator use in dogs, recorded as schedule-free and non-load-bearing.

**Structural content.** (a) Accumulation decomposes into recruitment (REFUSED by measurement) and
activation (supported in direction). (b) Target marking cannot carry memory because an eaten cell
takes its marking with it, so the governing decay constant is on the effector, which is a different
number from report 161's 72-hour window. (c) The model `dA/dt = u(1-A)E - lam A` has report 161 as its
**memoryless limit**, verified numerically to 0.35% -- making this a refinement rather than a
competing calculation. (d) Under continuous exposure it settles at u/(u+lam), never at 1.

**The requirement surface.** MGMT-proficient needs decay half-life 6.72 d at 0.25 d induction, 9.83 d
at 1 d, 22.16 d at 3 d (ratios 26.9x down to 7.4x); MGMT-deficient needs 0.47-2.93 d and is met
throughout. `sweep_decay_half_life` runs at the GOVERNING stratum over 0.1-90 d: PARAMETER_SENSITIVE
at 0.3317.

**Route status: L6 unchanged, PARTIAL. Programme verdict: NOT DURABLE.** No rate assigned, no route
moved. What changed is the character of the residue: fifty-one reports treated it as a delivery or
marking problem, and it is now neither -- it is the persistence of an activated state in a resident
pool, with a computed threshold of roughly a week, measured in no species. `report-162` tag; claim
graded TRANSFERRED with four stipulated inputs.

### Report 163 — the persistence residue is bounded by resident-myeloid biology

`canine_onc.escape.l6_effector_persistence_ceiling` (24 exports, 6 tests). Prices the single quantity
report 162 reduced route L6's residue to.

**Cellular ceiling.** PMID 28076784 (Askew et al., *Cell Rep* 18:391–405, 2017; mouse two-photon
imaging of identified microglia): resident death 1.23%/day, division 0.79%/day, population renewal
~96 days, human proliferation index ~2%. Implied half-lives 56.35 d, 87.74 d, 34.66 d against report
162's worst-case requirement of 22.16 d. **No cellular channel refuses**; smallest headroom 1.56×.

**Observational floor.** PMID 29643512 (microglial epigenetic reprogramming ≥180 d in vivo), PMID
39043180 (transplantable tissue-macrophage states to 90 d), PMID 24192057 (human monocytes to 90 d,
less pronounced at 1 y), PMID 30794653 (bovine circulating cells to 90 d). For the nearest
observation to be compatible with failing, its 180-day residual would have to be below 0.36% of the
initial increment.

**The dilution term is removed by report 162's own refusal.** A pool held at constant number by local
coupled proliferation and apoptosis replaces a dying cell from its own activated fraction, so
replacement is neutral in expectation; dilution needs influx, and influx is what the unchanged F4/80+
count refuses. This also reconciles a ≥180-day state with a ~96-day population renewal without
requiring mitotic inheritance.

**Robustness.** `sweep_state_half_life` → PARAMETER_SENSITIVE, 0.6254 over 1–365 days (a bracket that
can refuse at the floor). `persistence_monte_carlo` → 0.5042 of 20 000 samples meet the governing
stratum over a prior whose floor is below the requirement; the unanimous sub-range above the cellular
ceiling is published as an explicit restatement of `no_cellular_channel_refuses`.

**Clean check.** `the_steady_state_pool_size_leaves_report_133_untouched`: turnover at 0.0123/day is
3.7% of the slowest rate in report 133's `RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY`, and the pool's number
is steady, so that bracket is unaffected.

**Counter-finding, carried open.** PMID 30794653 found resident bovine alveolar macrophages **not**
trained while circulating cells were — the only large-animal study here separating a resident pool
from a circulating one, separating them against this argument.

**Verdict.** Report 161's schedule refusal of the governing MGMT-proficient stratum no longer binds.
Route L6 does **not** move: PARTIAL. Programme 9 closed / L6 partial / 0 open → **NOT DURABLE**. The
governing objection becomes report 159's regional minimum in space, which no report has yet combined
with a time average.

### Report 164 — spatial minimum × time average, and a correction to report 163

`canine_onc.escape.l6_space_time_composition` (19 exports, 6 tests). Discharges the composition
report 162 item 7 deferred, and **corrects report 163**.

**Correction.** Report 163 listed report 159's regional minimum as the first standing objection to
the priming arm. Withdrawn: report 157's surviving corner takes every measured bracket at its
pessimistic end and the permeability multiplier is one of them, so the corner's multiplier is already
111× — report 159's worst region. `corner_pessimism_audit` verifies all four of the corner's brackets
(permeability multiplier, resident phagocytic rate, nitrosourea penetration, backbone kill) sit at
fraction 0.0000 of their range. Report 163's `what_the_persistence_ceiling_does_not_show` item 1 is
amended in place to point here, following report 161's precedent with report 160.

**The real coupling.** One permeability sets both the delivered kill and the rate at which the drug
induces the effector's activated state, so the worst region's induction half-time is **3.1441×** the
best region's and the penalties multiply in the same direction. Composed correctly, a one-day
reference induction half-time gives worst-region mean activation **0.6015** against a requirement of
**0.4997** — clears with 1.20× headroom at the cellular-ceiling persistence.

**Threshold, replacing report 162 item 3's "unmeasured".** Max best-region induction half-time:
1.54 d (cellular ceiling), 2.44 d (180-day observation at a 10% residual), 4.08 d (90 d), 8.18 d
(180 d).

**The caution was right about the shape.** Averaging the exposure and applying the result to the worst
region overstates activation by 1.11× / 1.23× / 1.40× at 0.5 / 1.0 / 2.0 d reference induction —
growing as induction slows, favouring closure every time.

**Robustness.** `sweep_reference_induction_half_time` → PARAMETER_SENSITIVE, 0.5185 over 0.1–20 d at
the worst region. `space_time_monte_carlo` → 0.3175 of 20 000 samples; 0.6788 of the sub-range above
the cellular ceiling, which *does* refuse (unlike report 163's) because the induction prior extends
past the threshold.

**Verdict.** Route L6 does not move: PARTIAL. Programme 9 closed / L6 partial / 0 open → **NOT
DURABLE**. Two objections stand where report 163 named three; the readout mismatch is now binding.

**Platform fix.** `largest_reference_induction_half_time` is a bisection of the same shape report 145
triages against `required_compartment_rate` as a LATENT RISK, but guarded at both endpoints (lower
returns `None`, upper raises), so `saturation_scan` does not flag it — mirroring report 145's own
domain-guard fix to `tpot_closure_ceiling_days`. The saturation census stays at 7 findings. The
unguarded sibling is left alone, because changing it would alter a function another route's closure
chain reads.

### Report 165 — the trained readout is phagocytosis; the opsonin axis is the residual

`canine_onc.escape.l6_opsonin_axis_transfer` (22 exports, 6 tests). Attacks the objection report 164
left binding.

**Report 163's readout objection narrows.** Four studies measure engulfment rather than cytokines:
PMID 34740960 (murine BMDM, agonist washed out, rested 3 d, enhanced phagocytosis, protection ≥7 d,
**adoptive transfer** into naive mice reproduces it, Dectin-1/TLR-2 independent, and the paper argues
phagocytosis is a *better* metric than cytokine output); PMID 36297197 (channel catfish, H3K4/H3K27
redistribution mapped by KEGG to phagocytosis and **phagosome** gene sets, phagocytosis raised,
protection at one month — the epigenetic-to-phagocytic bridge in one experiment); PMID 31883447
(caprine monocytes, enhanced phagocytic ability); PMID 38279580 (systemic β-glucan, histone
modification in **alveolar macrophages** plus enhanced efferocytosis). Status: **NARROWED, NOT
DISCHARGED** — the phagocytic observations run 7–30 d against report 163's six months.

**Report 163's site objection narrows too.** PMID 38279580 trains the same resident mucosal pool
PMID 30794653 found untrained, removing the reading that resident pools cannot be trained. Different
species, agonist and readout, so neither refutes the other. **NARROWED, NOT DISCHARGED**.

**The replacement question is harder.** 0 of 4 observations are on the required axis
(CD47-blockade-licensed, calreticulin/LRP1-driven engulfment of an antibody-opsonised tumour cell).
With σ the receptor-independent fraction of the enhancement, the governing stratum needs σ ≥ 0.6144
(0.25 d induction), 0.6800 (0.5 d), **0.8308** (1.0 d), and is **unreachable** at 2.0 d or slower;
the permissive stratum needs 0.1316–0.3128. Joint frontier: infeasible at σ 0.5, 0.178 d at 0.6,
0.569 d at 0.7, 0.900 d at 0.8, 1.223 d at 0.9, **1.5425 d at 1.0** — report 164's threshold
recovered exactly as the σ = 1 corner (relative difference 0.0).

**Robustness.** `sweep_shared_machinery_fraction` → PARAMETER_SENSITIVE, 0.0869 over 0.1–1.0.
`axis_transfer_monte_carlo` → governing stratum met in 0.1731, permissive in 0.7207; the governing
stratum is the minority outcome and the module declines to call the fraction a probability.

**Verdict.** Route L6: PARTIAL. Programme 9 closed / L6 partial / 0 open → **NOT DURABLE**. The
residue is two coupled unmeasured quantities with a joint feasible region whose edge the governing
stratum sits near. One assay would settle σ: the same trained preparation against an
antibody-opsonised target ± CD47 blockade, compared against its microbial-target enhancement.

### Report 166 — engulfment stage structure derives σ (L6, lymphoma)

`canine_onc.escape.l6_engulfment_stage_model` (35 exports, 8 tests). Replaces report 165's named
assay with a derivation.

**Mechanism.** Engulfment resolves into a basal actin-driven stage and a myosin-IIA execution stage
(PMID 18332220, human phagocytes against IgG-opsonised targets — the required axis, not a microbial
transfer). CD47 brakes only the second: synaptic NMM IIA 3.8-fold down, phosphotyrosine 3.2-fold
down, phospho-paxillin 3.0-fold down, **F-actin statistically unchanged**, receptor-proximal
phosphorylation moved only 1.1-fold (FcγR) to 1.5-fold (Cbl). `distal_brake_audit()` verifies the
separation mechanically.

**Derivation.** Under a single-stage enhancement model `f_a = 1 + ε·s_a`, so ε cancels in report
165's definition and **σ = s_required / s_measured** — a ratio of stage shares, not a free
coefficient on (0, 1]. The blebbistatin equivalence (CD47 and blebbistatin suppress synaptic NMM IIA
and phagocytosis to the same extent; blebbistatin acts on the ATPase, K_i ≈ 5 µM matching
K_i-ATPase) selects the localisation × activation reading, suppression **12.16**.

**Result.** Brake-intact myosin share **0.0896–0.1792** against a governing-stratum requirement of
0.6144–0.8308 — short by **3.43–6.86×**. Permissive stratum met at 3 of 5 induction half-times, at
the favourable end only. The compartment has no relief arm: CD47-axis CNS access **0.002**, and
report 133's bracket was measured with the brake intact (PMID 29153611). Relief would buy
**4.05–6.08×**.

**Bimodality, reported not averaged.** The basal branch gives σ 0.8208–0.9104 and would meet the
requirement; the branches are exact complements and disagree in direction. The discriminating
quantity is named: the fold enhancement of a trained phagocyte against a myosin-dependent versus a
myosin-independent target, in the same cells.

**Effect on report 165.** Its sweep floor (0.1) sat *above* the governing branch, so the sweep could
not see it; its ceiling (1.0) is wrong in principle because a ratio of shares reaches **3.0** once
the trained axis uses the motor. The PARAMETER_SENSITIVE verdict stands; the range does not.

**A point for the arm.** The execution stage is **not saturated** (+50% myosin → ~50% more
phagocytosis, R² = 0.99 across knockdown and overexpression), refusing the shared-stage
sub-additivity worry — but headroom in the motor is useless where the brake keeps the motor off.

**Verdict.** Route not moved. L6 PARTIAL; programme NOT DURABLE (9 / L6 / 0). Recorded as a
first-class negative result (CP-142). Credit: all engulfment numbers from PMID 18332220, transferred
from human phagocytes to canine resident microglia.

### Report 167 — brake relief has access but not capacity (L6, lymphoma)

`canine_onc.escape.l6_brake_relief_ceiling` (22 exports, 6 tests). Supplies report 166's missing arm
and finds the residue unmoved.

**The arm exists and reaches the compartment.** The brake's output is a phosphatase — PMID 39291933
(CHI3L1 → SHP-1/SHP-2 → inhibition of NMM IIa accumulation and phosphorylation, via CD47-SIRPα, in a
tumour setting) and PMID 41217108 (SIRPA → SHP-1/-2 → MYH9 dephosphorylation) confirm the chain
independently of PMID 18332220. Phosphatase inhibition is a small-molecule problem, and SHP099 has
demonstrated *in vivo* activity in **orthotopic** glioma models (PMID 40128633). Report 126's
delivery corollary does not apply: this is brake relief, not opsonin delivery.

**Relief is graded by measured components.** Rungs at residual suppression 12.16 / 3.80 / 3.20 / 1.00
give myosin shares 0.0896–0.1792, 0.2395–0.4113, 0.2722–0.4535, 0.5448–0.7264. The increment is
derived once against the full suppression; partial relief divides the residual.

**The ceiling refuses it.** Full relief is the ladder's limit, so its share is a ceiling no arm
exceeds. At the governing corner it is **0.5448** against an easiest governing requirement of
**0.6144** — short by **1.1277×**. Supplying the arm narrows report 166's 3.43–6.86× shortfall to
1.13× and then stops. **Zero** governing rows possible at the pessimistic end; two at the favourable
end (79.6% and 91.1% relief). This is a capacity refusal, which survives the arrival of the arm.

**Robustness.** `sweep_residual_suppression()` → ROBUSTLY_OPEN at 0.0000 over the *complete physical
range* of the intervention (residual 1.0–12.16), so unanimity is a statement about capacity, not range
— report 150's rule in mirror image. Monte Carlo (20 000): governing 0.0679, permissive 0.9546,
fraction whose *ceiling* reaches at all 0.6640.

**What survives.** The permissive stratum (all five half-times at 17–61% relief). And the basal
branch, untouched — the brake acts on the motor, not the actin stage. The stage attribution is now the
only remaining route to a closed arm on the governing stratum.

**Verdict.** Route not moved. L6 PARTIAL; programme NOT DURABLE (9 / L6 / 0). Recorded as a
first-class negative result (CP-143). Credit: PMID 18332220, 39291933, 41217108, 40128633; all values
transferred from human and mouse systems to canine resident microglia.

### Report 168 — the trained axis is CD47-null (L6, lymphoma)

`canine_onc.escape.l6_axis_share_identity` (20 exports, 7 tests). Corrects report 166's placeholder.

**A hypothesis refused in-system.** The geometric escape from report 167's ceiling — that small
microbial targets are myosin-poor — is refused by PMID 18332220's own bead arm: against 2.1 µm rigid
IgG-opsonised beads, "blebbistatin inhibited phagocytosis of CD47-null beads to a level similar as
hCD47 beads", with a K_i consistent with NMM IIA ATPase inhibition. A small rigid particle is as
myosin-dependent as a red cell.

**The correction.** Microbial targets carry no mammalian CD47, so the trained axis is unbraked and its
myosin share is the measured **0.5448–0.7264**, not report 166's placeholder 1.0. The myosin branch
rises 1.38–1.84× to **0.1645–0.2467** — still 2.49× short of the governing stratum's easiest 0.6144,
with **0 of 5** governing rows met (four of five permissive rows, up from three).

**The identity.** The basal rate is myosin-independent, so the brake changes only the total; hence
**σ_basal = f exactly**, the CD47-blockade fold. Verified to machine precision (worst error 8.9 × 10⁻¹⁶
over 41 points). σ_basal = **2.0–3.0**, clearing every row of the grid including the **two governing
rows report 165 called unreachable** by sweeping σ on (0, 1].

**A bound already enforced.** `StageShares` refuses a fold at or above the total suppression — a brake
cannot release more than it suppresses. Across that range σ_myosin → 1 (0.1645 at f=2, 0.6579 at f=8,
0.9992 at f=12.15), reaching the governing requirement only near f=7.6. The deficit is attributable to
the measured fold being small relative to the suppression. `sweep_the_blockade_fold()` →
PARAMETER_SENSITIVE 0.2757.

**Monte Carlo.** 20 000 draws: governing 0.4995, **myosin-branch 0.0000**, median σ 0.2466. Within each
branch the fold barely moves the verdict — the answer is the branch, not the fold.

**Verdict.** Route not moved. L6 PARTIAL; programme NOT DURABLE (9 / L6 / 0). CP-144 (corrects CP-142,
extends CP-143). Credit: PMID 18332220, 34740960; transferred from human phagocytes to canine resident
microglia.

### Report 169 — attribution by saturation structure (L6, lymphoma)

`canine_onc.escape.l6_attribution_by_saturation` (18 exports, 5 tests). Corrects report 168.

**A third attribution.** Report 168 assumed the stages are additive and separately enhanceable. Since
actin is the substrate myosin contracts, a scaffold enhancement scales both and gives **σ = 1 exactly**
— 3 of 5 governing rows, strictly between report 168's two. σ = f is the *additive limit*, not the
general answer. Attributions: myosin 0.1645–0.2467 (0/5), scaffold 1.0 (3/5), basal 2.0–3.0 (5/5).

**The discriminator is measured.** A trained enhancement is a capacity increase (PMID 34740960), and
capacity accelerates the *unsaturated* stage. PMID 18332220 measured both: F-actin enrichment tracks
initial contact rather than outcome and is unchanged across a 2–3× output change (**saturated**);
myosin titrates twice — abundance 0.5–1.5× at R² = 0.99 with no plateau, and ATPase activity via
blebbistatin at a matching K_i (**unsaturated**). A metabolic increase is an *activity* input, so the
second titration governs. **The absorbing stage is the braked one.**

**The weighting ties.** The declared counting rule gives myosin 0.4918, scaffold 0.4918, basal 0.0164
— it does *not* select one. The scaffold attribution inherits myosin's titrations because it needs only
one stage to convert. So the structure **eliminates the most favourable branch** and leaves the arm
between refusal (0 rows) and bare sufficiency (3 rows), with the leaders disagreeing about the
governing stratum. Governing fraction falls 0.6672 → 0.5080.

**Governing limit.** F-actin *localisation* invariance is not actin *throughput* invariance; only
recruitment was measured.

**Verdict.** Route not moved. L6 PARTIAL; programme NOT DURABLE (9 / L6 / 0). CP-145 (corrects CP-144).
Credit: PMID 18332220, 34740960; transferred from human phagocytes to canine resident microglia.

### Report 170 — `l6_margin_conjunction` (CP-146, corrects CP-145)

Evaluates the route report 169 proposed instead of leaving it proposed, and withdraws report 169's
framing of it. Closure of the 5.55% margin shortfall by the trained-priming arm requires three terms
together: the scaffold attribution (σ = 1) **UNRESOLVED**, a reference induction half-time of at most
**1.5425 d** **UNRESOLVED**, and a decay half-life at report 163's cellular ceiling **MET** with
1.5643-fold headroom over the binding row. The first term *is* the attribution binary, so the
conjunction contains it rather than replacing it, and report 169's "much smaller" claim is withdrawn.

Findings: report 164's space-time composition (1.5425 d) binds before the requirement grid's σ = 1
crossing (2.0 d); **0.741688** of report 162's declared (0.1, 4.0) d log-range satisfies the
constraint; the canonical 24-hour priming exposure (PMID 34740960) reaches 0.3620 of maximum at the
binding half-time, which is consistent with the condition without pinning the rate. Therefore the
kinetic term is **not** binding, and the conjunction reduces to the attribution binary.

Contribution is **negative by design**: a line of inquiry is eliminated — no further narrowing of the
priming arm can come from the kinetic side. Route unchanged: **PARTIAL**; programme **NOT DURABLE**.

Inventory: 14 exports, 7 tests. Sources credited — reports 162, 163, 164, 169 of this branch, and
PMID 34740960 for the priming exposure window.

### Report 171 — `l6_relief_axis_equaliser` (CP-147, corrects CP-143)

Asked whether the attribution binary could be made irrelevant rather than resolved, and found a defect
in report 167 that reports 168–170 were written on top of. Report 167 compared
`myosin_share_at_relief(f, 1.0)` — a **stage share** — against `required_shared_fraction`, the grid slot
for **σ**, a *ratio* of stage shares between axes. That divides by an implicit denominator of 1.0, the
fully-myosin-dependent trained axis report 168 withdrew one report later and propagated forward but not
backward. Numerator and correct denominator are bit-identical (0.5448028674), so corrected σ = 1.0 and
report 167's 1.127679-fold shortfall and "refused by capacity not access" verdict do not survive.

The corrected ceiling is **σ = 1 by identity** — full relief *is* the unbraked state — which is the
finding: a capacity ceiling cannot be read off a quantity that is 1 by construction. A withdrawal marker
now sits on `the_ceiling_at_the_governing_corner()` with report 167's numbers preserved.

At full relief every attribution gives σ = 1, so the myosin (0.1645–0.2467) and scaffold (1.0) readings
agree and the binary stops mattering; σ = 1 meets exactly the three rows report 170's kinetic term
permits (arithmetic, not corroboration). The arm is re-priced in **depth**: residual suppression
≤ **1.4475–1.7446** of 12.16, i.e. **77.7–85.2%** of the log-range. No named single arm reaches it
(deepest single-arm σ = 0.6243 vs 0.8308 required). Monte Carlo clears 0.1811 over the full relief
range, 0.3977 beyond both single arms, **0.0000** at the single-arm rungs.

Route unchanged: **PARTIAL**; programme **NOT DURABLE**. Binding question is now pharmacological depth.

Inventory: 15 exports, 6 tests. Sources credited — reports 167, 168, 169, 170 of this branch, and
PMID 18332220 for the stage suppression measurements.

### Report 172 — `kind_agreement_audit` (CP-148, corrects CP-147 and CP-143)

Builds the grid-slot type-agreement detector report 171 named and did not do, and the detector
immediately showed report 171's own fix was partial. Kinds (`STAGE_SHARE`, `AXIS_RATIO`, `FOLD`,
`TIME_DAYS`, `RATE_PER_DAY`, `POPULATION_FRACTION`) are assigned from this package's naming conventions,
since every quantity here is a dimensionless float or a per-day rate and dimensional analysis cannot
separate a stage share from a ratio of stage shares. The detector parses each escape module, tracks the
kind of locally bound names through `min`/`max`/`sorted` over generators, and types both operands of
every comparison.

Control: it reproduces the hand-found defect (`the_ceiling_at_the_governing_corner`, STAGE_SHARE vs
AXIS_RATIO). Scan: **6 findings, all AXIS_RATIO vs STAGE_SHARE, all in `l6_brake_relief_ceiling.py`,
all adjudicated KNOWN DEFECT**. Report 171 marked one; five were live.

Consequences: report 167's `sweep_residual_suppression` published **ROBUSTLY_OPEN at 0.0** and corrects
to **PARAMETER_SENSITIVE at 0.3347**; its Monte Carlo governing fraction 0.0679 → 0.4089 and permissive
0.9546 → 1.0000. Report 167's reading of report 150's mirror rule rested on the defective predicate.
Corrected companions are `corrected_relief_robustness` and `corrected_relief_monte_carlo` in
`l6_relief_axis_equaliser`; report 167's functions are preserved with withdrawal markers.

The relief-depth requirement from report 171 (residual ≤ 1.4475–1.7446 of 12.16) is **unchanged**.
Route unchanged: **PARTIAL**; programme **NOT DURABLE**. Limits: convention-driven not dimensional, no
interprocedural inference, blind to bare-literal comparisons.

Inventory: 13 exports, 7 tests, plus 3 corrected companions added to `l6_relief_axis_equaliser`.

### Report 173 — `kind_agreement_audit` extended (CP-149, extends CP-148)

Closes the two reach gaps report 172 named, and reports a **negative result**. Constant resolution now
types both operands of comparisons against the **238** module-level constants whose names carry a kind:
findings go 6 → **6**, nothing new. Literal scanning now reports kind-bearing quantities compared against
bare numeric literals, excluding generic bounds: **3** comparisons package-wide, **0** of the defect
shape, all three adjudicated LEGITIMATE (a rate against a per-day threshold, two fractions against
threshold fractions). **The defect class is bounded at six** — the instances in
`l6_brake_relief_ceiling.py` are the complete set within reach, not the visible ones.

A hypothesis was refuted in the process: L6's decision predicate is
`phi >= required_penetration(BACKBONE_KILL_SWEEP[1])`, not a hard-coded `phi >= 0.3333`, so the decision
point is same-kind and clean. A footgun was also fixed: report 172's summary function was named
identically to its module and shadowed the submodule once re-exported; it is now
`kind_agreement_summary`.

Reach still unverified and named in `what_reach_remains_unverified()`: both-operands-untyped
comparisons, cross-function comparisons (no interprocedural inference), generic-bound comparisons,
name-free comprehensions and chained comparisons, and undeclared kind pairs.

Route unchanged: **PARTIAL**; programme **NOT DURABLE**. Report 171's relief-depth requirement stands.

### Report 174 — `l6_engagement_depth` (CP-150, extends CP-147)

Answers the pharmacological question report 171 left open, by simulation rather than by naming an assay.

**Capacity floor: settled, and absent.** If only the activation component (3.2×) of report 166's
12.16-fold total were phosphatase-driven, residual suppression could not fall below the 3.8×
localisation component — above the 1.4475 requirement, refusing the arm. PMID 39291933 reports SHP-1/-2
stimulation inhibits "the accumulation **and** phosphorylation" of NMM IIA, so both components are
phosphatase-downstream and the asymptote is 1.

**Dose–response: a two-site product.** PMID 41217108 reports two MYH9 tyrosines (head and tail) are
essential, so the pro-phagocytic state is a product of two occupancies. Model:
`residual(θ) = (1 + ρ(1−θ))ⁿ`, with **ρ fixed by the measured total, not fitted** (ρ = 2.4871 at n = 2).

**Requirement.** Two-site: θ = **0.8710–0.9183**, i.e. 6.75–11.24 × IC50. Single-site: 0.9333–0.9599
(13.99–23.94×). Against ChEMBL CHEMBL3864 (human PTPN11; 2064 records at pChEMBL ≥ 6, **454 at ≥ 8**,
most potent returned 1.5 nM): **10.1–16.9 nM** free compartment concentration at best-in-class, 67.5–112.4
nM at the 10 nM cut. Monte Carlo (n = 20000) median 39.5 nM, 89.5% of draws below 100 nM, 100% below 1 µM.

**What it buys:** the ask moves from a fraction of a log-range of relief, which no experiment reports, to
a free concentration in nanomolar, which brain-penetration work does. **What it does not:** no canine CNS
free concentration is established for any SHP2 inhibitor; potency is human transfer input; the site count
rests on one study and is swept.

Route unchanged: **PARTIAL**; programme **NOT DURABLE**. Inventory: 20 exports, 6 tests.

### Report 175 — `l6_chemotype_penetration` (CP-151, extends CP-150)

Carries report 174's free-brain requirement back to free plasma via the chemotype's own physical
chemistry. **Caveat first: all eight ChEMBL CHEMBL3864 inhibitors are flagged `out_of_domain` by the
predicting model, two also low-confidence; the claim is graded `ASSUMED`.**

Finding: the allosteric SHP2 spiro-amines are **weak** bases — logD 0.99–2.87 (median 2.23), most-basic
pKa 7.41–8.30 (median 7.66), every pKa within one unit of physiological pH. Neutral fraction at pH 7.4
is 0.112–0.496 versus 0.0025 for a strong base at pKa 10, about **142-fold** more membrane-crossing
species, so the classic strong-base penalty on passive flux does not apply.

`Kp,uu` cannot be predicted from structure and is swept 0.02–1.0. Required **free plasma**: 506–843 nM at
the strong-efflux corner down to 10–17 nM at no net efflux — every corner an ordinary oral exposure. The
analysis stops at free plasma deliberately. **A nuance the table hides:** sampling potency (1.5–10 nM)
and efflux jointly gives median 233 nM but **14% of draws above 1 µM**.

Conclusion: with report 171's refusal withdrawn and report 174's floor absent, **no step from inhibitor
to brake relief is refused by a ceiling** — which is the absence of a blocking ceiling, **not** closure.
What remains missing is named precisely: a canine `Kp,uu` for a potent SHP2 inhibitor, and a canine
measurement of the synaptic brake whose 12.16-fold magnitude is inherited from human cells.

Route unchanged: **PARTIAL**; programme **NOT DURABLE**. Inventory: 15 exports, 6 tests.

## Report 176 — `l6_brake_axis_conservation` (CP-152)

Audits the three human numbers the brake-relief arm is priced in, using canine
sequence (canine data, not a transfer). Reuses `canine_onc.orthology`'s stated
boundary — mapping is not interchangeability — and supplies the residue-level
layer that note defers to.

**Inputs and their provenance.** 17 UniProt sequences vendored at
`data/vendored/brake_axis_sequences/brake_axis.fasta` (human/canine PTPN11, MYH9,
SIRPA, CD47, PTPN6; all canine annotations of each gene). SHP099 contact set
computed from PDB `5EHR` ligand `5OD` at 4.5 Å, with chains A and B agreeing
independently. SIRPα ITIMs from UniProt `P78324` feature annotations.

**Conservation gradient (identity, canine vs human).** SHP099 contact set 17/17 =
100 % · SHP2 whole protein 99.3 % · MYH9 98.3 % · SHP-1 96.0 % · SIRPα
cytoplasmic tail 89.1 % · SIRPα IgV 79.2 % · CD47 IgV 64.2 %. Every
ligand-binding row sits below every intracellular row.

**Licences.** Potency (IC50) GRANTED; exponent `n = 2` REFUSED; 12.16-fold total
suppression REFUSED. The last refusal is mechanistic, not an absence of data: the
quantity's determinant is the least conserved element in the axis.

**Effect of the refusals.** Sampling `n` ∈ {1,2,3} and a stipulated ×0.5–×2.0 band
on the suppression, 4000 draws: × IC50 p05 8.14, median 11.27, p95 32.65, against
report 174's two-site upper 11.24. The median is unmoved; the upper tail widens
2.90×.

**Self-check.** Report 150's rule applied to this report's own band: it cannot
refuse (48.97 nM p95 vs a 1000 nM ceiling), so it measures the chosen range.
Reported by `report_150_check_on_the_stipulated_band()`, not left to prose.

**Route effect: none.** `decide_brake_axis_conservation()` returns
`arm_closes: False`, `route_moved: False`. L6 stays PARTIAL.

## Report 177 — `l6_interface_resolution` (CP-153)

Corrects CP-152's statistic. Interface residues and salt bridges computed from
three crystal forms of the human CD47–SIRPα complex (`2JJS` 1.85 Å, `2JJT` 2.3 Å,
`4CMM` 1.92 Å) at 4.5 Å / 4.0 Å, reusing `l6_brake_axis_conservation`'s vendored
sequences and banded aligner.

**Interface vs domain.** CD47 76.2 % vs 64.2 %; SIRPα 63.6 % vs 79.2 %. The
domain proxy erred in both directions and relocates the divergent partner from
CD47 to SIRPα. Both figures agree across every canine annotation.

**Human calibration.** SIRPα's binding face is polymorphic: the crystal allele
differs from the reference at 2/22 interface positions, and dog matches the
crystal allele at position 96. Dog differs from both human alleles at 7/22.

**Salt bridges.** 8 total — 6 preserved, 1 lost symmetrically (SIRPα E84→G with
CD47 K24→I), 1 AMBIGUOUS (Asp-Asp → Asp contraction, sampled both ways).

**Predicted shift, and what it refuses.** Brake fold p05 0.005 / median 0.144 /
p95 0.639; only 11.5 % of draws fall inside report 176's ±2× band, so
`the_model_can_refuse` is true and the consequence is **not** bounded. A verdict
written before the model ran was contradicted and rewritten.

**Self-reported model defect.** `the_model_can_only_move_one_way()` — losses are
priced, gains are not, and 31 of 43 interface residues are invisible to the
model; the predicted direction is partly structural, and the bias favours the arm.

**Route effect: none.** `transfer_now_licensed: False`, `arm_closes: False`,
`route_moved: False`. L6 stays PARTIAL.

### Report 178 — the estimator is the wrong one (L6, barrier side)

Module: `canine_onc.escape.l6_one_sided_bound_estimator` (15 exports, 8 tests).
Ledger entry CP-154, correcting CP-105.

L6 is PARTIAL for one reason: `measured_phi_bracket()` straddles
`required_penetration(BACKBONE_KILL_SWEEP[1])` = 0.3333. Its low end comes from a
single number — a 12-minute CSF half-life, which is the **minimum** of the 0.2–1.1 h
range reported in PMID 9754986.

`l6_measured_population` states the correct semantics ("bounds the chemical
half-life FROM BELOW and never from above", line 216) and then reports
`chemical t_half >= 12 min` (line 221). Under the stated additive model every
observation is an independent lower bound on one quantity, so the constraints
intersect at the **maximum**, 66 min. Taking the minimum discards two thirds of
the constraint. `MEASURED_CSF_HALF_LIFE_MINUTES` already holds both endpoints, so
the defect is the selection rule, not a missing number or a unit slip.

| bracket | φ low end | verdict | closed fraction |
|---|---|---|---|
| live (minimum estimator) | 0.2239 | PARAMETER_SENSITIVE | 0.7388 |
| licensed (maximum estimator) | 0.6134 | ROBUSTLY_CLOSED | 1.0000 |

Margin: the largest observation would have to be overstated **3.17×** before the
conclusion changed.

**Not wired, deliberately.** The bracket feeds `l6_penetration_threshold`,
`l6_measured_population`, `l6_space_time_composition`, `lymphoma_closure_program`
and `escape/__init__`, and sets the programme's headline verdict. Rewiring is a
structural act and is not folded into the report that found the defect.
`decide_one_sided_bound()` returns `route_rewired: False`, `route_moved: False`.
**L6 remains PARTIAL; the programme remains NOT DURABLE.** *(Corrected by report
179: the censored-survival requirement and the 0.0203/day deficit are separate
requirements but NOT conjuncts of the status, which derives from the barrier sweep
alone. Wired as the code stands, the correction WOULD close the route.)*

Also recorded: `kind_agreement_audit` types durations by dimension only, so it is
blind to unit mismatches within the time dimension (6 of 77 duration constants
carry a non-day suffix). `the_chain_is_unit_consistent()` states this module's
hours→minutes conversion explicitly rather than relying on that detector.

### Report 179 — the status states more than it enforces (L6, decision wiring)

Module: `canine_onc.escape.l6_status_under_determination` (11 exports, 7 tests).
Ledger entry CP-155, correcting CP-154.

**Corrects report 178.** That report called the censored-survival requirement and
the 0.0203/day deficit "separate conjuncts". They are separate *requirements* but
not *conjuncts of the status*. `_decide_l6` sets
`status=_status_from_sweep(sweep_measured_penetration())`, and
`RouteDecision.__post_init__` enforces that a closure sweep agrees with the
status. There is no second predicate. Wired as the code stands, report 178's
estimator correction would flip L6 to CLOSED and the programme verdict to DURABLE
through one swept parameter. The estimator finding itself stands; the correction
makes the refusal to wire **stronger**.

| L6 requirement | enforced by the status? |
|---|---|
| barrier: φ ≥ required penetration at the backbone top | **yes — it is the status** |
| 0.0203/day of additional compartment kill from a named arm | no |
| a censored survival distribution rather than a median | no |

Two independent estimates of the CNS compartment kill rate:

| path | /day | × bar | evidence class |
|---|---|---|---|
| empirical, 18-dog canine cohort | 0.069737 | 0.775 | MEASURED canine |
| model, live estimator | 0.060460 | 0.672 | TRANSFERRED human + model |
| model, corrected estimator | 0.165631 | **1.840** | TRANSFERRED human + model |

**They cannot adjudicate each other.** The cohort's dogs did not receive the
modelled regimen (15 of 18 treated beyond prednisone across surgery, chemotherapy
and radiotherapy; the authors decline to attribute outcome to modality), so a
comparison across two regimens cannot test φ. The near-agreement at the live
estimator is not corroboration and the 2.38× gap at the corrected estimator is not
refutation — report 150's rule applied to a comparison rather than a bracket.

Under a conjunctive status L6 would read **PARTIAL even on the corrected
estimator**, because the magnitude and shape conjuncts are unmet. Enforcement is
not wired, the estimator correction is not wired, and **L6 remains PARTIAL with
the programme NOT DURABLE**.

L1 and L2 close with no sweep; this is *not* an instance of the defect. Both close
by irrelevance, and a structural argument has no parameter to sweep.

### Report 180 — one drug's penetration times another drug's potency (L6, predicate)

Module: `canine_onc.escape.l6_predicate_composition` (18 exports, 7 tests).
Ledger entry CP-156, correcting CP-154 and CP-155.

Answers the question report 179 deferred: is the predicate that would close L6 a
coherent quantity? **No.** `_phi_closes` tests the *nitrosourea's* CNS penetration
against `bar / 0.270`, where 0.270/day is *verdinexor* alone (that constant's own
docstring, since report 108). The nitrosourea is priced at 0.150/day in the same
table; verdinexor's `cns_access` is 0.05. `l6_schedule_closure` already pairs the
nitrosourea's penetration with its own 0.150/day.

| pairing | k_sys | required φ | corrected φ = 0.613447 |
|---|---|---|---|
| × verdinexor's rate — **as wired** | 0.270 | 0.3333 | clears by 84.0% |
| × the nitrosourea's own rate | 0.150 | 0.6000 | clears by **2.2%** |
| matched pair, guarded bar | 0.150 | 0.6600 | **fails by 7.1%** |
| matched pair, duration criterion | 0.150 | **1.280–1.421** | **impossible** |

**The more coherent the predicate, the further L6 sits from closure.** Report 178's
correction closes the route only under the mispaired predicate: the estimator gain
(2.74×) and the requirement increase (1.80×) nearly cancel, leaving the same shape
as report 157's surviving corner — over the bare bar, under the guard.

`ARM_TABLE`'s nitrosourea `cns_access = 0.60` sits close to 0.613447 but is
**explicitly refused as corroboration**: it is a midpoint pick inside report 042's
five-fold bracket, so its closeness measures the choice of bracket (report 150's
rule).

The two-dog evidence (PMID 37756055) was re-checked against the full text, since
the abstract's `>` attaches only to the first figure. The repo's "censored" label
**holds**: Case 1 censored at 2583 d without neurological symptoms; Case 2 died at
1218 d of bladder transitional cell carcinoma and end-stage renal disease with no
neurological relapse to day 1107 — a competing-risk death. Two dogs, zero
CNS-lymphoma events, 3801 dog-days. The regimen was **four toxicity-limited
infusions then no chemotherapy for years**, which is an eradication statement
rather than a rate statement; pricing it is named and not attempted.

Nothing is rewired. **L6 remains PARTIAL; the programme remains NOT DURABLE.**

### Report 181 — the finite course was an eradication (L6, canine deduction)

Module: `canine_onc.escape.l6_finite_course_eradication` (18 exports, 8 tests).
Ledger entry CP-157.

> **Corrected by report 182 (CP-158).** The Beta(3, 1) posterior and its 36.8% floor
> used a denominator this report never stated — PMID 37756055's successes, and no
> treated failure from any other report. Across defensible inclusion rules the floor
> is **0.153–0.368**. The eradication *deduction* below is unaffected: it depends on
> no denominator.

Prices what report 180 named and left. A single surviving cell reaches lethal burden
in **215–240 days** at the programme's bar; both dogs went **~2430** and **~1100**
days off all therapy with no CNS relapse. A residual cell would need compartment
growth of at most 0.0080–0.0197/day, while the 18-dog cohort's 171-day median on the
pinned 1.5048-log depth requires **at least 0.020263/day** — below which the
inversion returns a negative kill. **All four corners are incompatible**, so the
burden was driven below one cell.

This is the first step in the chain resting on two canine datasets with **no
cross-species transfer**, and it is a *count* claim rather than a rate claim.

The reproduction check is separate and weaker. The priced arms give compartment kill
0.130/day (net +0.040/day), delivering +2.293 and +1.807 logs over the observed
courses. Against `FLUX_SWEEP_RANGES["cns_seeding_fraction"] = (1e-6, 1e-3)` the
requirement runs 0.89–4.89 logs, so the priced course reproduces eradication only
where the share is ≤ 2.51e-05 — and at the least favourable corner only below
8.20e-07, **beneath the sweep floor**. The two dogs therefore constrain a parameter
the programme sweeps blindly. Report 150's check passes: the test can refuse, and
across the upper two decades it does.

Two eradications in two attempts give **Beta(3, 1)**, 5th percentile **0.368**:
at least 36.8% of dogs eradicated at 95% credibility, graded `MEASURED` with
`scope="stratum"`, `scope_fraction=0.3684`.

**A stratum is not a population.** Report 120's rule leaves up to 63% unaccounted
for. **L6 remains PARTIAL; the programme remains NOT DURABLE.** What changed is the
character of the gap — from "no barrier-independent arm has a canine rate" to a
canine mechanism with the censored shape report 034 demands, a bounded stratum, and
one swept parameter carrying the remaining sensitivity.

### Report 182 — the denominator was never stated (L6, correction to CP-157)

Module: `canine_onc.escape.l6_denominator_and_taxonomy` (15 exports, 7 tests).
Ledger entry CP-158, correcting CP-157.

Report 181's eradication deduction stands — it is canine on both sides and no
denominator enters it. Its *posterior* does not. "Two eradications in two attempts"
counted one paper and no other paper's treated failures. Four treated case reports
are enumerated here (PMID 37756055 ×2 eradicated; 41495378, 40702997, 37265807
failures, five dogs in all), and the 95% lower bound on the eradicated stratum runs:

| inclusion rule | s/n | posterior | 5th pct |
|---|---|---|---|
| nimustine, primary intent (report 181's) | 2/2 | Beta(3, 1) | **0.368** |
| + same-class nitrosourea salvage failure (lomustine) | 2/3 | Beta(3, 2) | **0.249** |
| + every treated failure found | 2/5 | Beta(3, 4) | **0.153** |

A **2.4-fold span** on a rule report 181 never stated, having silently taken the most
favourable one. Report 150's rule in another guise: a denominator that counted only
the successes could not have produced a low floor. **No rule closes the complement**,
so L6's status does not turn on the choice. The enumeration is explicitly *cases
found*, not *cases existing* — a PubMed sweep, not a systematic review.

Two further findings, both adverse:

**A named external taxonomy now exists and L6 does not resolve it.** Invariant 7
allows a completeness claim only against such a taxonomy; Fonti et al. give one — 45
canine nervous-system lymphomas in **nine pathological patterns** (PMID 36899719),
among them extradural spinal, forebrain meningeal and lymphomatosis cerebri. L6
carries **one cell** decided by **one penetration parameter**. Intravascular lymphoma
puts the cells *inside the lumen*, on the blood side of the barrier (PMID 36329600,
twelve dogs); neurolymphomatosis sits behind a blood-nerve barrier (PMID 40702997);
extradural masses are outside the blood-brain barrier entirely. Some patterns need
*less* penetration than L6 models and some need a *different* barrier, so the error is
unsigned and cannot be resolved without re-enumeration — not done here.

**Barrier efflux is treatment-induced.** P-gp and BCRP were negative before
anticancer drug administration and positive after, in capillary endothelium "such as
in brain capillaries acting as the blood-brain barrier", in three recurrent canine
lymphomas (PMID 33518631). L6 holds penetration constant, so a four-infusion course
may not deliver four equal pulses — the same direction as report 178's falling CSF
half-lives across repeated perfusion. No rate exists; the direction is recorded,
the magnitude is not.

`route_moved: False`. **L6 remains PARTIAL; the programme remains NOT DURABLE.** All
three findings move L6 further from closure, which is the honest direction.

### Report 183 — the file was never vendored (infrastructure defect, fixed)

No route touched; `route_moved` not applicable. Report
`reports/183_the_file_was_never_vendored.md`. No ledger entry: this is a defect fix,
not a computational prediction.

CI failed on **eight consecutive commits** (`8a662fb` … `89a7f50`) on both Python 3.10
and 3.12, with **18 failures** — ten from report 176, eight from report 177 — all
`FileNotFoundError: data/raw/brake_axis_sequences/brake_axis.fasta`. The local suite
was green on all five runs in that window (1503, 1510, 1517, 1525, 1532 passed, 0
FAILED). Ruff passed throughout; nothing else failed.

Report 176's module docstring said the sequences were "vendored" at `data/raw/...`.
`.gitignore` line 7 is `data/raw/*`, so they never were: downloaded into the working
tree, read by the tests, called vendored, never committed. One failing test is named
`test_report_176_vendored_sequences_match_their_pinned_lengths`.

**Why five green runs missed it.** *Present on disk* and *tracked in the repository*
are different predicates. Every local check tested the first; CI builds its checkout
from tracked files and tests the second. A test that reads a file it assumes is there
cannot detect that the file is untracked — structurally the same defect as reports
150 and 182 found in the biology: **a check that could not have refused**.

**Fix.** The FASTA now lives at `data/vendored/brake_axis_sequences/brake_axis.fasta`,
outside the three gitignored `data/` subdirectories and tracked, following the
`data/clinical/*.csv` precedent. Before committing, the 17 entries were verified:
lengths match UniProt for every human anchor (PTPN11 593, MYH9 1960, SIRPA 504, CD47
323, PTPN6 595), and P78324 and Q08722 were re-fetched from `rest.uniprot.org` and
compared **byte-for-byte** — identical. `_sequence_file()` prefers the tracked path,
keeps the download path as a fallback, and raises an explanatory error naming both
candidates. Provenance recorded in `data/sources.csv` as
`brake_axis_uniprot_sequences`, access `open` (UniProt is openly licensed, so
invariant 5 is satisfied).

**Guard.** `test_report_183_vendored_sequences_are_tracked_in_the_repository` asserts
the file is tracked via `git ls-files`, not merely present, and pins the loader's
first candidate path. It was confirmed to **refuse**: it failed while the moved file
was unstaged and passed once staged.

**Named and not built:** a general detector sweeping every path literal in `src/` and
`tests/` against `git check-ignore`.

No biological finding changed. Reports 176 and 177 computed what they said they
computed on real, verified inputs; the defect was in distribution, not in the science.
`program_closure_summary()` is unchanged: **9 closed, L6 partial, 0 open, NOT
DURABLE**.

### Report 184 — a detector must not be its own evidence (infrastructure detector)

Module: `canine_onc.escape.path_tracking_audit` (15 exports, 4 tests). No ledger entry:
a defect detector is not a computational prediction. No route touched;
`route_moved: False`.

Report 183 named the general detector for its defect class and did not build it. This
is that detector, and building it found two things report 183 did not say.

**A literal-only scan would have called the class closed.** The original defect was a
string literal (`"data/raw/brake_axis_sequences/brake_axis.fasta"`). Report 183's own
fix rewrote it as a component tuple, `("data", "raw", ...)` joined by `Path(*parts)`,
kept deliberately as a secondary fallback — a form a slash-matching scan cannot see.
The audit reports `ignored_among_literals: 0`,
`a_literal_only_scan_would_report_the_class_closed: True`, and
`but_a_gitignored_reference_remains: True`. The reference a literal-only detector would
have missed was introduced by the fix it was built to verify. Both forms are now
scanned, and findings are triaged: a gitignored path is a **KNOWN DEFECT** when it is
the only source and a **LEGITIMATE FALLBACK** when a tracked candidate precedes it.

**The detector was reporting itself.** The first working version scanned 49 references
and flagged 16; two flagged literals were in the audit module, which necessarily writes
the path it audits. That inverted the central finding rather than merely adding noise.
`_source_files()` now excludes this module. The same trap caught the refusal test one
level out — its synthetic offender path read as a live defect until `synthetic_*`
fixtures were excluded under invariant 1's naming convention.

**Thirteen of the sixteen initial findings were not paths**: pytest node ids, glob
patterns, cross-branch provenance tags. After tightening: **26 references scanned, 1
finding (the legitimate fallback), 0 known defects.**

**Checked for refusal, not assumed.** Reordering the loader's candidates to put the
gitignored path first gives `KNOWN DEFECT: 1` and `no_known_defect_remains: False`;
as shipped, 0 and True. Reverted and the tree verified clean against HEAD.

The ignore test is computed from `.gitignore` directly rather than shelled out to
`git`, because an audit that cannot run without a working `git` is one that silently
stops running; only the `dir/*` and `!negation` forms this repository uses are
interpreted. The claim is `Grade.DERIVED` and **`load_bearing=False`**, with a test
enforcing that it can never become load-bearing for a route: this is software
verification, not biological evidence.

`program_closure_summary()` is unchanged: **9 closed, L6 partial, 0 open, NOT
DURABLE**.

### Report 185 — L6 models one pattern of nine (L6, enumeration against a named taxonomy)

> **Corrected by report 186 (CP-160).** This report called Fonti the only named taxonomy
> available. `l6_neuroanatomical_taxonomy` already carried Siso et al. (PMID 27511313),
> and already held two of this report's other claims. The per-pattern counts and the
> occlusion correction survive; the novelty framing does not.

Module: `canine_onc.escape.l6_pattern_resolved_sanctuary` (14 exports, 4 tests).
Ledger entry CP-159, completing CP-158's open item. `route_moved: False`.

Report 182 found the named external taxonomy invariant 7 requires and showed L6's single
cell does not resolve it, naming the re-enumeration without doing it. This does it, from
the full text (PMID 36899719, PMC10000237) rather than the abstract's three patterns.

The nine patterns, verbatim: intraparenchymal mass, lymphomatosis cerebri, intravascular
lymphoma, meningeal mass, leptomeningeal lymphomatosis, extradural,
intradural-extramedullary, intramedullary, neurolymphomatosis.

| pattern | canine n | denominator | share | barrier to cross |
|---|---:|---:|---:|---|
| intraparenchymal mass | 6 | 22 intracranial | 27.3% | **blood-brain barrier** |
| lymphomatosis cerebri | 1 | 22 intracranial | 4.5% | **blood-brain barrier** |
| **intravascular lymphoma** | **10** | 22 intracranial | **45.5%** | none: vessel lumen |
| meningeal mass | — | — | — | blood-CSF |
| leptomeningeal lymphomatosis | — | — | — | blood-CSF |
| extradural | — | — | — | none: outside the dura |
| intradural-extramedullary | — | — | — | blood-CSF |
| intramedullary | — | — | — | blood-spinal cord |
| **neurolymphomatosis** | **13** | 45 canine NSL | **28.9%** | blood-nerve |

**L6's deciding parameter applies to 7 of 22 canine intracranial cases — 31.8%.** The
largest single intracranial pattern and the largest pattern overall both have delivery
physics the programme has never modelled. Five patterns have no separate canine count in
the source and none is invented.

**This is not closure for the 45%, and the code refuses to let it be read as one.**
Report 120's rule gives the requirement to the least accessible sub-population, so
`splitting_the_cell_can_close_the_route` is `False` and a test enforces it; six of nine
patterns have an unresolved requirement. And intravascular lymphoma trades a permeability
barrier for a *perfusion* barrier: the source reports progressive occlusion with
thrombosis, hemorrhage and infarction consistently associated with the canine cases, and
a thrombosed vessel delivers no drug to the cells occluding it. `which_dominates` is
`"unknown"` and `the_favourable_side_is_not_taken` is `True` — the discipline report 182
imposed on report 181's denominator, applied here.

**What changed:** the programme spent seventy-odd reports tuning a blood-brain-barrier
penetration fraction, and against the one named taxonomy available that parameter was
never the binding constraint for most canine cases. More useful than another decimal
place on phi, and worse news for the programme, which is the honest direction.

`program_closure_summary()` is unchanged: **9 closed, L6 partial, 0 open, NOT DURABLE**.

### Report 186 — the taxonomy was already there (L6, correction to CP-159)

> **Corrected by report 187.** The binding sub-compartment is **peripheral nerve**, not the perivascular residue; report 186 quoted three superseded conclusions from `l6_neuroanatomical_taxonomy`.

Module: `canine_onc.escape.l6_taxonomy_reconciliation` (10 exports, 3 tests). Ledger entry
CP-160, correcting CP-159. `route_moved: False`.

Reports 182 and 185 said a named external taxonomy for canine nervous-system lymphoma
"is now available" and called Fonti "the one named taxonomy available". Both are false.
`l6_neuroanatomical_taxonomy` has carried Siso et al., *Vet Pathol* 54(1):53-60, 2017
(PMID 27511313) — 37 dogs, 12 lymphoma subtypes, six anatomically based patterns, four
named in the retrievable abstract: meningeal, perivascular, periventricular and
**peripheral nerve**. I did not check for an existing taxonomy module before building a
second one, which is the reuse rule AGENTS.md states.

Audit of report 185's five claims:

| claim | status |
|---|---|
| a named external taxonomy now exists | **already held** (Siso) |
| intravascular cells are outside the barrier | **already held** (`THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY`) |
| peripheral nerve is unmodelled by L6 | **already held**, verbatim |
| per-pattern canine counts | **new** |
| occlusion undercuts phi = 1 | **new, and corrects the existing claim** |

**The surviving correction.** The existing claim reasons "a cell in a vessel lumen sees
plasma-level drug, so phi = 1 by location". The location premise holds; the delivery
conclusion does not follow. Fonti reports that progressive occlusion of those vessels
"leads to thrombosis, hemorrhage, and infarction", consistently associated with the canine
cases, and **a thrombosed vessel is not perfused**. Against the guarded bar 0.099/day, the
case regimen's plasma-side rate of 0.250/day requires at least **39.6%** of affected
vessels to remain patent. No canine measurement of that fraction exists, so the largest
canine intracranial pattern is no longer safely outside the sanctuary either — the open
set grew rather than shrank.

**The binding pattern was already located and report 185 did not move it:** the
**perivascular** residue report 126 predicted — extravascular, non-focal, behind the glia
limitans, serving arm class "none priced", characteristic of DLBCL, with the glymphatic
route coextensive with it and measured in the dog (PMID 29021222) but **no rate attached**.

Fonti's nine and Siso's six are mapped only where the sources' own wording supports it
(meningeal↔meningeal+leptomeningeal, peripheral nerve↔neurolymphomatosis); six Fonti
patterns and two Siso patterns are left **unmapped rather than forced**.

`program_closure_summary()` is unchanged: **9 closed, L6 partial, 0 open, NOT DURABLE**.

## Report 187 — a stale claim acquires the authority of a passing test

**Module:** `canine_onc.escape.stale_claim_audit` (15 exports, 5 tests). **Route moved:** no.

Corrects report 186. Three of `l6_neuroanatomical_taxonomy`'s conclusions were quoted as
current and all three were stale:

| Quoted | Superseded by | Actually true |
|---|---|---|
| peripheral nerve "absent from the platform's L6 partition entirely" | `l6_peripheral_nerve_sanctuary` | enumerated; **the binding sub-compartment**, having displaced the intraparenchymal one |
| peripheral nerve `a_rate_exists=False` | `l6_peripheral_nerve_sanctuary` | transferred bracket 0.3304–1.0477/day, clears the guarded bar at its worst corner |
| perivascular "none priced" | `l6_perivascular_effector_composition` | priced; 69.5-fold worst-case delivery margin, Monte Carlo unanimous across three seeds |

**The structural cause:** nothing revises an earlier module's assertions when later work
supplies what they said was missing. Two of the three are **dataclass fields**, and
`serving_arm_class="none priced"` propagated into `l6_taxonomy_reconciliation` and is
**pinned by a test** — a dated claim with the authority of a passing suite.

**Detector:** `ast` scan of string constants across 187 modules, 6 tracked L6 subjects, 13
findings (11 STALE candidates, 2 STILL TRUE). Verdict vocabulary `STALE` /
`CROSS-REFERENCED` / `CORROBORATED` / `STILL TRUE`. Two exclusions fire: a negated negative
asserts presence (`l6_effector_side_brake_release`), and a sibling sharing a conclusion
does not supersede it. All 11 candidates carry hand verdicts from a fixed vocabulary
(`CONFIRMED STALE` 6, `SIBLING ON THE SAME OPEN PROBLEM` 2, `HEADING ARTEFACT` 2,
`INCIDENTAL MENTION` 1); coverage asserts each matches exactly one entry.

**Where L6 stands:** binding sub-compartment **peripheral nerve (neurolymphomatosis)**,
OPEN, and not on the rate side. Two terms missing — a target surface signal to engage, and
opsonin delivery to the endoneurium. The second was **tested and confirmed blocked** by
`l6_diseased_nerve_permeability` (PMID 40702997: marked intraneural infiltration at
necropsy, no abnormality on imaging in life). L6 remains PARTIAL; programme NOT DURABLE.

**Inventory note:** `l6_neuroanatomical_taxonomy` carries Siso et al., *Vet Pathol*
54(1):53–60, 2017 (PMID 27511313). Nothing is rewritten here.

## Report 188 — the marking dilemma rested on a false premise

**Module:** `canine_onc.escape.l6_mechanoptotic_marking_arm` (12 exports, 4 tests).
**Route moved:** no. **Corrects:** report 142's mechanistic premise, and report 187's stale
claim that no marking term exists.

Report 142 refused the L6 marking stack (`usable_mechanisms = ()`) because every ICD
modality was said to route through one suppressible node, eIF2alpha. Three mechanistically
distinct routes to a surface eat-me signal exist:

| Node | Signal | eIF2alpha | Caspases | Reach | Evidence |
|---|---|---|---|---|---|
| ER stress / ICD | ecto-calreticulin | yes | no | field | horn 1's node |
| Ca2+/TMEM16F scrambling | surface PS | **no** | **no** | **field** | PMID 21107324, 26417084, 31995754, 34589605 |
| CD47-engagement (Cdc42/WASP) | surface PS | **no** | **no** | delivered | PMID 12351399 |

The second escapes **both horns**: field-delivered (horn 1's own reach test) and
node-independent, needing nothing across the blood-nerve barrier. Low-frequency ultrasound
drives Ca2+ entry via Piezo1 and is tumour-selective for microtubule disruption
(PMID 34589605). Its readout, Annexin V flow cytometry, is **uncensored**, unlike the
ecto-calreticulin median that made 0.5792 undecidable.

**It does not close L6.** The achievable scrambled fraction is swept across its whole
physical range: ROBUSTLY_OPEN at the pessimistic corner for both the binding requirement
(0.8611) and the irreducible one (0.5792) -- unreachable at any fraction -- and
PARAMETER_SENSITIVE at the favourable corner (0.034 / 0.1224). No unanimity anywhere. The
SIRPalpha brake release is not credited; fluence feasibility is UNDETERMINED.

**Defect fixed:** `NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2` is now enforced as a refusal
condition -- bound enforcement unenforced **1 -> 0**. **Defect recorded:** census
21 -> 22, prose-only 7 -> 8, this module's own docstring value.

### Report 189 — the refusal was my own arithmetic (`l6_marking_window_correction`)

**Report 188's `ROBUSTLY_OPEN` verdict is withdrawn.** Two errors in its pricing:

1. `effective_marked_fraction = scrambled x duty x engagement` multiplied an engagement
   factor onto `0.8611`, but `l6_axis_exhaustion`'s operator
   `needed(r) = (1 - cap*exp(-g*dt)) / (1 - exp(-r*dt))` has the effector's clearance
   fraction as its denominator -- engagement is already inside. `0.5792` is the `r -> inf`
   limit, so discounting *it* by engagement is incoherent.
2. The duty cycle belongs inside the clearance exponent, `(1 - exp(-r*d*dt))`: reversible
   surface PS shortens the window the effector can act in. Growth runs the whole interval;
   clearance only `d*dt`.

The corrected operator makes the obstruction a **named threshold**:

| Corner | feasible above duty | required scrambled fraction | best interval |
|---|---|---|---|
| floor rate 0.3304/day (**binding**) | **0.3075** | **0.8558** | 8.4 d |
| ceiling rate 1.0477/day | 0.0970 | 0.7093 | 3.2 d |

All four Monte Carlo corners PARAMETER_SENSITIVE (0.0355 / 0.0090 / 0.0794 / 0.0544),
`unanimity_anywhere: False`. **A duty cycle below 0.31 refutes the arm outright at the
binding rate** -- a falsification test report 188's pricing had destroyed by making the arm
unreachable at every fraction.

The 9.6-day interval optimum reproduces `l6_marking_independence`'s already-reported value:
a check on the correction, not a finding.

**It does not close L6.** `route_moved: False`, `route_status: PARTIAL`,
`programme_verdict: NOT DURABLE`. Fluence feasibility UNDETERMINED; canine evidence 0.
Report 188's mechanistic finding (three nodes, two eIF2alpha-independent, one
field-delivered) survives untouched, and report 142's `usable_mechanisms = ()` stays
withdrawn as a mechanistic claim.

**Detector drift recorded, not dodged:** census 22 -> 23 and prose-only 8 -> 9 (this module's
docstring quotes 0.5792 while explaining why discounting it by engagement is incoherent --
quoting a value to correct its use is still quoting it); saturation scan 7 -> 8 with a matching
hand triage of `minimum_feasible_duty_cycle` as an **INTENTIONAL CLAMP** (a 1/2000 duty grid,
binding two orders of magnitude above the resident bracket); typed constants 243 -> 244
(`INTERVAL_SEARCH_DAYS`). No detector was retuned to make a count match.

### Report 190 — the number was on the page (`l6_measured_marking_fraction`)

**Reports 188 and 189 swept a quantity their own source measures.** PMID 34589605 reports the
Annexin V-positive fraction for seven conditions in two human tumour cell lines:

| Condition | Annexin V+ | control |
|---|---|---|
| MDA-MB-231, 33 kHz US alone | 0.13 | 0.06 |
| MDA-MB-231, paclitaxel 10 nM + US | 0.17 | 0.13 |
| MDA-MB-231, nocodazole 50 nM + US | 0.20 | 0.10 |
| A375p melanoma, US alone | 0.14 | 0.06 |
| **A375p, nocodazole 50 nM + US** | **0.24** | 0.12 |
| **MDA-MB-231, RhoA V14 transfection + US** | **0.52** | 0.18 |
| MDA-MB-231, Piezo1 KD + US (control) | 0.10 | 0.10 |

Against report 189's requirement of 0.8558 (binding rate) and 0.7093 (ceiling rate), the
measured maximum clears **neither**: short by 1.65x and 1.36x, and the 0.52 corner needs a
transfection with no in-situ route to a nerve trunk. Without one the maximum is 0.24, short by
3.57x and 2.96x. **Arm status: REFUTED ON MEASURED DATA.**

**Report 188's "defect fixed" was a defect introduced.** The enforced ceiling,
`NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2 = 100.0`, is a maximum tolerated **light** fluence
from a photodynamic trial (PMID 33470897), applied to a mechanical, non-sensitised 33 kHz
acoustic arm. This is the unit-within-dimension blind spot `l6_one_sided_bound_estimator` named
at report 178; no detector was ever built for it, and `kind_agreement_audit`'s dimensional
vocabulary cannot see it.

Priced in the right unit class against a measured non-thermal rat sciatic nerve envelope
(PMID 27102358: 1 MHz, 20% duty, 250/500/750 mW/cm2 SATA, 5 min every other day, 12 weeks,
needle thermometry showing no temperature change at any intensity), the arm's 7.7 mW/cm2 at
33 kHz sits at a **mechanical index ratio of 0.97 to the lowest beneficial nerve dose** and
0.56 to the highest tolerated one, with sessions 24x longer. Intensity alone would have called
it 32-fold safe; the index says otherwise, because MI goes as sqrt(I)/sqrt(f) and this arm is
30-fold lower in frequency. **Fluence feasibility: PLAUSIBLE ON THE MECHANICAL INDEX, UNTESTED
ON DURATION** -- settled by fixing a unit error, not by acquiring data.

**It does not close L6.** `route_moved: False`, `route_status: PARTIAL`,
`programme_verdict: NOT DURABLE`. The one remaining lead is that the RhoA corner shows the
ceiling is contractility-limited rather than intrinsic; no contractility agonist with
endoneurial access is priced, and none is invented.

### Report 191 — the requirement was charging the compartment for the whole animal (`l6_sanctuary_burden_scope`)

`required_cycle_multiplier()` defaults to `LETHAL_BURDEN_SWEEP[1]` = 2.5e9, the **whole-animal**
presenting burden, so the governing marking requirement is computed at a **seeding share of
1.0**. The platform declares that share elsewhere as
`FLUX_SWEEP_RANGES["cns_seeding_fraction"] = (1e-6, 1e-3)` -- three to six orders of magnitude
lower -- and `l6_finite_course_eradication.cns_burden_at_presentation` consumes it.

| Quantity | share 1.0 | share 1e-3 | share 1e-6 |
|---|---|---|---|
| compartment burden (cells) | 2.5e9 | 2.5e6 | 2.5e3 |
| per-cycle cap | 0.4208 | 0.5547 | 0.7313 |
| requirement, floor rate (**binding**) | **0.8558** @ 8.4 d | **0.7819** @ 6.8 d | 0.6603 @ 5.0 d |
| requirement, ceiling rate | 0.7093 @ 3.2 d | 0.6004 @ 2.6 d | 0.4438 @ 2.0 d |
| irreducible `1 - cap` | **0.5792** | **0.4453** | 0.2687 |

`THE_BURDEN_AXIS_IS_CIRCULAR` is not withdrawn: it dismisses **debulking by treatment**, which
needs the answer as its input. The burden at presentation is natural history and needs no arm.

**An UNDECIDABLE verdict was an artefact.** `l6_axis_exhaustion` returned UNDECIDABLE ON THE
AVAILABLE STATISTIC because 0.5792 sits inside report 137's censored region above 0.5. Rescoped,
the irreducible requirement is below the censoring point at every share in the declared range.
Decidable is not closed -- that corner grants a perfect effector and complete growth arrest at
once.

**The arm stays refuted.** Monte Carlo over the declared range, log-uniform, 2002 samples: the
binding corner (floor rate, deliverable fraction 0.24) is **ROBUSTLY_OPEN 0/2002**; floor rate
with the transfection-only 0.52 is also 0/2002; only ceiling rate with 0.52 moves
(PARAMETER_SENSITIVE, 0.4341). `unanimous_in_the_closing_direction: False`.

Report 190's refutation survives with the margin reduced from 1.65x to 1.50x at the binding
corner. **`route_moved: False`, `route_status: PARTIAL`, `programme_verdict: NOT DURABLE`.**

### Report 192 — the composition is sufficient where the disease is focal (`l6_marking_composition`)

The combination reports 188-191 never computed. Of report 188's three marking nodes, two are
field-delivered: radiation via eIF2alpha/calreticulin, and 33 kHz ultrasound via Ca2+/TMEM16F.
CD47 engagement is excluded -- it needs an antibody across a blood-nerve barrier
`l6_diseased_nerve_permeability` found intact on the canine evidence.

Report 137 established the radiation node's ecto-calreticulin statistic yields a **floor**, not a
ceiling, rising with overlap. Report 190 measured the ultrasound node at **0.24** deliverable.

| spread | radiation floor | worst correlation | independent |
|---|---|---|---|
| 1.0 | 0.5013 | 0.5013 | **0.6210** |
| 1.8 | 0.6276 | 0.6276 | **0.7170** |
| 3.5 | 0.7614 | 0.7614 | **0.8187** |

Monte Carlo over the declared seeding range (log-uniform, 2002 samples per corner) gives **three
ROBUSTLY_CLOSED corners** -- the first robust closure of any corner in this sequence. Every one is
at the **ceiling** effector rate and in the **field-enclosable** stratum. The binding corner
(floor rate, non-enclosable) is **ROBUSTLY_OPEN 0/2002**.

**Why it does not close the route.** Radiation reach is a field, and a field is focal.
`FIELD_ENCLOSABLE_CANINE_REPORTS = 1`: of four canine neurolymphomatosis reports exactly one
describes involvement a single field could enclose (PMID 21900543, femoral nerve alone); the
others are spinal nerve roots and ganglia (PMID 40702997), radial nerves with caudal brachial
plexus and C8 spinal nerve (PMID 24419974), and "peripheral nerve bundles infiltrated in various
organs" (PMID 30129396). In the non-enclosable stratum the composition collapses to the
ultrasound node alone at 0.24, which report 190 refuted. Report 120's least-accessible rule makes
that stratum binding; its share is Beta(4, 2), mean 0.667, 95th percentile 0.924.

This is a **named structural reason** for L6's standing PARTIAL status rather than a missing
measurement: the one node that marks enough is focal, and the disease is characteristically not.
Report 126's `L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` predicted exactly this.

**`route_moved: False`, `route_status: PARTIAL`, `programme_verdict: NOT DURABLE`.**

## Report 193 — `l6_nonfocal_field`

**L6 remains PARTIAL. Nothing is promoted. Report 192's structural refusal is withdrawn.**

Report 192 refused L6 because "radiation reach is a field and a field is focal". A non-focal field
exists: total-body irradiation. The dose constants were already owned by `l6_marking_completeness`
(report 134) and the graft that makes them survivable by `l6_mobilisation_arm` (report 121).

**The defect.** `CANINE_TBI_BARELY_LETHAL_GY = 4.5` is enforced as the ceiling on any whole-body
field. PMID 10360586 reports it as the dose at which almost 60% of DLA-identical marrow grafts were
*rejected* in 39 dogs, and calls it "a relatively nontoxic but otherwise suboptimal dose"; the same
abstract gives 920 cGy as the dose needed for comparable engraftment without antibody. A
graft-rejection threshold was enforced as a host-tolerance ceiling — an **endpoint-class** defect,
sibling to report 190's unit-class defect, and invisible to all three dimensional censuses.

**The corrected budget, in species.** PMID 16105977: nine dogs at 920 cGy TBI with AMD3100-mobilised
grafts (4 autologous, 5 DLA-identical allogeneic); neutrophils at a median of 9 and 8 days,
platelets at 25 and 26, normal marrow function at one year, 97-100% donor chimerism at a median of
53 weeks. PMID 9039935: 10 Gy, uniformly lethal without rescue, survived with marrow by 6 of 9.

| budget | dose | fractions | endpoint |
|---|---|---|---|
| no graft | 4.5 Gy | 2 | 60% of 39 grafts rejected; dose called nontoxic |
| with graft | 9.2 Gy | 4 | engraftment, normal marrow at 1 y, 9 dogs |
| lethal unrescued | 10.0 Gy | 5 | survived with marrow, 6/9 persistent chimeras |

**And it does not move the route.** The eradication criterion inverts to `p = 1 - burden^(-1/n)`.
Going from 2 to 4 fractions relieves the required per-fraction marking probability from 0.99998 to
0.99553 — 0.00445. Of 27 corners (3 budgets x 3 seeding shares x 3 overlaps), **1 closes**, at the
10 Gy budget, 5 fractions, seeding share 1e-6, widest overlap and independence — the favourable end
of every axis, where report 120's rule puts the binding corner at the other end of all five. **No
corner closes at worst correlation.** Monte Carlo, 8 corners x 2002 samples: 7 ROBUSTLY_OPEN, 1
PARAMETER_SENSITIVE, 0 ROBUSTLY_CLOSED.

**Where the obstruction is now.** The per-fraction marking probability itself. At the binding corner
the composed nodes leave a residue of 0.379 where 0.0252 is tolerable — 15.1-fold too large, about
ten further nodes at the measured ultrasound strength, which is not a programme.

**Falsification.** Per-cent surface-calreticulin-positive canine lymphoma cells after a 2 Gy
fraction: above 0.975 closes the disseminated stratum at 4 fractions and a seeding share of 1e-3;
below 0.94 refutes it at 5. Report 192's structural framing had foreclosed this test.

Inventory: imports `CANINE_TBI_BARELY_LETHAL_GY`, `CANINE_TBI_CONDITIONING_GY`,
`CANINE_TBI_UNIFORMLY_LETHAL_GY`, `CANINE_TBI_GRAFT_FAILURE_COHORT` from `l6_marking_completeness`;
`MAX_TOLERATED_CANINE_FRACTION_GY` and `required_per_fraction_marking_probability` from
`l6_target_marking_term`; `overlap_raises_the_floor` from `l6_marking_identifiability`;
`composed_marked_fraction` from `l6_marking_composition`; the measured node from
`l6_measured_marking_fraction`; `FLUX_SWEEP_RANGES` from `reversible_antigen_loss`;
`LETHAL_BURDEN_SWEEP` from `cd47_phagocytic_arm`. Nothing is re-derived.

## Report 194 — `l6_marking_schedule`

**L6 remains PARTIAL. Nothing is promoted. Report 193's framing is corrected.**

**The criterion.** Report 193 priced everything against `(1-p)^n·burden < 1`. Report 141's docstring
had already rejected that: "A first pass at this treats a marked cell as a dead cell … That
conflates two steps." On report 141's operator `N -> N·[(1-p) + p·exp(-r·dt)]·exp(g·dt)` the
threshold is **0.3059** at a daily interval and the floor effector rate, not 0.9749 — a 3.19-fold
difference favouring the arm. Report 193's endpoint-class defect and corrected 9.2–10 Gy budget
stand; its headline does not.

**The composition reverses report 141's refusal.** Report 141 found the weekly multiplier at the
floor rate to be 1.0449 (grows) for a single node at report 137's 0.49 floor. With report 192's
composition: **0.5895** at worst correlation, **0.4926** independent. The weekly schedule shrinks.

**The dose cap reinstates it.** The composition needs radiation, capped by report 193 at 4–5
fractions. Two phases follow. At the binding floor rate the capped phase removes 0.26–1.54 logs and
the uncapped phase — ultrasound alone at its measured 0.24 — has a multiplier above one at every
interval (1.0203 daily, 1.4716 weekly). The compartment recovers. At the ceiling rate a daily
interval finishes, which is why the rate is load-bearing.

**The requirement, by interval, at the floor rate:** 0.3059 (1 d), 0.3407 (2 d), 0.3763 (3 d),
0.5188 (7 d), against a measured 0.24 — a **1.27-fold** shortfall at best, the smallest in the
sequence.

**The candidate uncapped node.** Report 190 showed the acoustic node is saturated (MI ratio 0.966 to
the lowest beneficial nerve dose). Piezo1 agonism substitutes pharmacologically: PMID 38311578
reports the sonophoresis effect imitated by Yoda1, abolished by GsMTx-4 and by Piezo1 knockdown,
with a patient-derived xenograft in vivo; PMID 39107572 systemic Yoda1 in ApoE-null mice; PMID
37214705 Yoda1 + TRAIL in glioblastoma, with TMZ-resistant lines *more* susceptible. No acoustic
cap, no field geometry, no illumination depth.

**Its own escape route, priced.** PIEZO1 is recurrently mutated in **17% of 53 PTCL** (PMID
33546774) and in AITL (PMID 37969960). In that stratum the node contributes nothing and the daily
multiplier is **1.0942** — pure growth at the bar. Report 120's rule makes it the stratum that sets
the requirement. Human T-lineage transferred to canine B-lineage disease; carried as a stratum.

**Monte Carlo**, 2002 samples per corner over the node fraction 0.24–0.52: floor rate 0.7013 /
0.5500 / 0.4216 / 0.0035 (all PARAMETER_SENSITIVE), ceiling rate 1.0000 / 1.0000 (ROBUSTLY_CLOSED) /
0.9530 / 0.1429. Nothing closes at the binding rate; 0.7013 is the sequence's best result there.

Inventory: imports `cycle_multiplier`, `_growth_bar_per_day`, `_resident_rate_bracket` and
`decide_cycle_conjunction` from `l6_cycle_conjunction`; `available_per_fraction`,
`SEEDING_SHARE_GRID` and `required_at_compartment_burden` from `l6_nonfocal_field`;
`decide_measured_marking_fraction` from `l6_measured_marking_fraction`; `LETHAL_BURDEN_SWEEP` from
`cd47_phagocytic_arm`. Report 141's 1.0449 and report 193's 0.9749 are read from their owning
functions, never retyped, which kept the defect census at its pinned 24/13/10/1.

## Report 195 — `l6_piezo1_exposure` (L6, lymphoma)

**Inventory.** New module, 21 exports, 4 tests. No enumeration or numbers
ported from another branch; every value is a ChEMBL v34 record retrieved in
this session, cited by ChEMBL activity id in the module's constants.

**Result.** Report 194's candidate uncapped marking node — systemic Piezo1
agonism with Yoda1 (CHEMBL4303374) — is **refuted on measured
physicochemistry**. Kinetic solubility 1220 nM (CHEMBL5510519) against a best
EC50 of 500 nM gives a 2.44-fold total margin before protein binding; across a
swept plasma free fraction of 0.001–0.01 the free ceiling is 1.22–12.2 nM,
short by **41.0–409.8×**. Three sweeps of 2002 samples are all
**ROBUSTLY_OPEN at 0.0000**. Liver-microsome half-lives are 5.55 min (human)
and under 5 min (mouse).

Because the molecule cannot reach its own EC50 free in plasma, the blood–nerve
barrier — the unknown report 194 named — **never becomes the binding step**.

**Claim grade MEASURED, scope `individual`.** The first MEASURED claim in the
L6 marking sequence: the refusal rests on recorded assay values, not on a
model.

**What survives.** The chemotype. 22 scaffold analogues in ChEMBL, one
(CHEMBL6102677) at 77.3% calcium influx against the parent's 30.7% in the same
2 h mouse assay, a deuterated analogue (CHEMBL6151272) blocking the metabolic
soft spot, and polar analogues spanning alogp 4.59→3.14 and TPSA 51.56→95.26.
ChEMBL holds no solubility, stability, in vivo exposure, barrier or canine
datum for any of them.

**Route status.** `route_moved: False`. L6 remains **PARTIAL**;
`program_closure_summary()` returns 9 closed, `('L6',)` partial, `()` open,
verdict **NOT DURABLE**. Report 194's 0.3059 requirement is unchanged — only
its stated limit is corrected.

**Method defect recorded.** Second occurrence in four reports of a quantity
recorded as missing that was already measured and not looked up (after report
190). Noted in `LIMITATIONS.md`; no detector built.

**Detector change.** Declaring the two measured half-lives took report 144's
`enforcement_census()` from 21 to 23 numeric bounds: a bare trailing `_MIN`
(minutes) was read as the bound word MIN. **Refinement 6** strips it, matching
`_PER_MIN` first so rates are unaffected; the census returns to **21 declared,
0 unenforced**, and `the_refinements()` now returns 6. The narrowing's cost — a
floor spelled `X_MIN` is no longer audited — is stated in report 195 and
`LIMITATIONS.md`; no such constant exists in the package.

## Report 196 — `l6_uncapped_class_taxonomy` (L6, lymphoma)

**Inventory.** New module, 25 exports, 4 tests. No enumeration or numbers ported from another
branch. Report 175's `KPUU_SWEEP` is imported unchanged; report 194's threshold and report 190's
measured marked fraction are read from their own functions, not retyped.

**Completeness.** This is the first module in the L6 marking sequence to claim anything against a
**named external taxonomy**, as invariant 7 requires: *Galluzzi et al., Consensus guidelines for
the definition, detection and interpretation of immunogenic cell death, J Immunother Cancer 2020,
PMID 32209603*. Report 194's implicit claim that Piezo1 agonism is *the* uncapped node named no
taxonomy and is withdrawn.

**Result.** The class has at least a second member — cardiac glycosides (PMID 22814852) — and it
fails at a different step. Digoxin (`CHEMBL1751`) **passes** the plasma exposure gate that refuted
Yoda1: 14 dogs tolerated serum to 12.5 ng/mL (16.01 nM) with no ECG toxicity (PMID 7241379),
against a 28.2 nM K562 IC50 — a **1.76-fold** total margin where Yoda1 was 41–410-fold out. It then
fails at the barrier: the blood–nerve barrier expresses **P-glycoprotein restrictedly in ≥90% of
endoneurial microvessels** of four normal human sural nerves (PMID 31119823), and digoxin's
penetration is P-gp-limited by genetic demonstration (PMID 9108099). Across **15 corners** of free
fraction × Kp,uu, **none** meets the requirement; three sweeps are **ROBUSTLY_OPEN at 0.0000**.

**The structural gain.** The requirement on an uncapped marking node is a **four-term conjunction**
(uncapped mechanism / plasma exposure / not a P-gp substrate / a measured marked fraction). No
candidate the sequence has priced satisfies more than two, and term 4 is unmeasured for every
pharmacological candidate in any species. The obvious exit from term 3 — a biologic, which is not
effluxed — was already priced and found OPEN on four grounds by report 125 (dCelyvir), and term 4
binds it too.

**Claim grade TRANSFERRED, scope `stratum` 0.75.** Transfer direction stated: human and mouse
potency, human barrier composition and mouse transporter genetics into a canine compartment whose
own transporter expression is unmeasured.

**Route status.** `route_moved: False`. L6 remains **PARTIAL**; `program_closure_summary()` returns
9 closed, `('L6',)` partial, `()` open, verdict **NOT DURABLE**.

## Report 197 — `l6_effector_rate_factorisation` (L6, lymphoma)

**Inventory.** New module, 18 exports, 4 tests. Every value is read from its owner — report 133's
product and cycle bound, report 129's E:T bracket and phagocytic-index table, report 141's operator
and growth bar, report 190's measured marked fraction. None is retyped; nothing is ported from
another branch.

**Result.** Report 133's resident effector rate is a **product**, not a rate, and its floor is the
joint-worst corner of two factors of different kinds: an inter-tumour worst case (E:T, from a 30–50%
TAM fraction) multiplied by a **genetic knockout** (the Ccr2-null arm of PMID 30602457, peripheral
monocyte recruitment ablated). That product describes a low-TAM tumour in a CCR2-null host, and all
86 prior L6 reports quoted their refusals at it.

The compartment has been measured and does the opposite: the cytokine-activated human blood–nerve
barrier induces **de novo CCL2 — the CCR2 ligand** — plus CXCL9/11, CCL20, ICAM-1, E- and
P-selectin and VCAM-1, and supports a **>3-fold** rise in mononuclear leukocyte adhesion and
migration under capillary-mimicking flow in healthy controls as well as patients, cut 59% by
anti-αM-integrin and 64.2% by anti-ICAM-1 (PMID 22552879).

Inverting report 141's operator for `r` instead of `p`: report 190's **measured** marked fraction of
0.24 requires **0.4441/day**, the 13.5% point of report 133's bracket. At the recruitment-competent
arm that is met across **100%** of the measured E:T bracket (**ROBUSTLY_CLOSED**, the first
robustly-closed result at a *floor-relevant* corner in the sequence — report 194's were at the
ceiling rate), and even the uncorrected arm meets it across 74.2%.

**Not promoted.** The margin at the corrected arm's worst E:T is 1.0110×, falling to **0.9002×**
under the margin guard — which **L6 does not apply**. A result that flips on a 10% guard is not a
closure, and both factors remain transferred into a compartment where report 133 states no
phagocytic index exists in any species.

**Recommended, not performed:** apply the margin guard to L6. It is the conservative act, and it
moves five other routes' published arithmetic, so it belongs in its own report.

**New defect class — arm class.** One arm of a multi-arm experiment enforced as a bound when the arm
encodes a manipulation the subject does not have. Sibling to report 190's unit class and report
193's endpoint class; invisible to all three dimensional censuses. No detector built. Recorded
beside it: a product of independently bracketed factors read at a joint worst corner whose
constituent conditions never co-occur, which `corner_pessimism_audit` does not check for.

**Route status.** `route_moved: False`. L6 remains **PARTIAL**; `program_closure_summary()` returns
9 closed, `('L6',)` partial, `()` open, verdict **NOT DURABLE**.

## Report 198 — `l6_tau_lever_orthology`

**Inventory.** `CycleBound` and both its readings (`conservative_days`, `sequential_days`) are report
132's (`l6_perivascular_effector_composition`), which also identified LILRB1 as the `tau` lever and
stated the strict conjunction of its proposed arm. The effector-to-target bracket and
`MICROGLIAL_PHAGOCYTIC_INDEX` are report 129's (`l6_effector_reach`). `required_resident_rate` and the
recruitment-arm correction are report 197's (`l6_effector_rate_factorisation`). The measured marked
fraction is report 190's. `GUARDED_BAR_PER_DAY` is read from `l6_peripheral_nerve_sanctuary`. Nothing
is retyped and no numbers are ported from another branch; the Ensembl queries were made for this
report.

**Result.** The two cycle readings differ by exactly 2.0000×. Across the full 16-corner grid (reading
× recruitment arm × E:T end × bar), **all 8 sequential corners clear** — the double-worst (CCR2-null
arm, worst E:T, margin-guarded bar) at **1.3248×** — while only 5 of 8 conservative corners clear and
report 197's best sits at 1.0110×. The faster reading is licensed by serial engulfment, which PMID
36389667 reports "occurred in particular when rituximab was combined with CD47 and anti-LILRB1
antibodies". The platform's provenance string for that bound names only rituximab and CD47 blockade:
a triple-combination figure cited as a double-combination result. Ensembl returns 134 homology
relations for human LILRB1 across 43 species with **zero one-to-one orthologs** and 20 human
within-species paralogs; **no canid appears** in a table containing giant panda, American black bear,
polar bear and American mink; and the four dog genes homologous to mouse `Pirb` are the same four
homologous to mouse `Lilrb3` — family-level, not gene-level. Sweeping `tau` across the gap:
`heterozygous__unguarded` ROBUSTLY_CLOSED, the other three PARAMETER_SENSITIVE.

**Route status.** **L6 remains OPEN**; `route_moved: False`; `program_closure_summary()` unchanged at
9 closed / `('L6',)` partial / `()` open → NOT DURABLE. Report 133's conservative choice is
**vindicated**, and now for a stated reason: it discards exactly the advantage a canine programme
cannot have. Report 132's perivascular arm must drop its LILRB1 member or name which of four dog
genes carries the function — recorded, not rewritten. Report 197's margins stand unchanged. New
defect class **target orthology**, named and not detected.

## Report 199 — `l6_conjunctive_enforcement` (decision-core change)

**Inventory.** The under-determination, the two-path analysis and the specification of what
enforcement would require are report 179's (`l6_status_under_determination`). The estimator defect and
the corrected bracket are report 178's (`l6_one_sided_bound_estimator`); nothing here rewires it. The
magnitude conjunct's value is report 105's cohort inversion, its unavailability by delivery report
126's corollary and by reports 197 and 198; the shape conjunct is report 034's rule. No numbers are
ported from another branch.

**What changed in the core.** Three units in `lymphoma_closure_program`: `ClosureConjunct` (a conjunct
of a stated requirement — met requires named evidence, unmet requires a stated remedy);
`_status_from_conjunction` (a **monotone-downward** gate — any unmet conjunct turns ROBUSTLY_CLOSED
into PARTIAL, an OPEN sweep stays OPEN, and with no conjuncts the gate is the identity); and
`RouteDecision.closure_conjuncts` (the status must equal the sweep gated by the conjunction, and a
CLOSED status with any unmet conjunct raises). Monotonicity is verified exhaustively in the suite over
every conjunct pattern and all three statuses.

**Result.** L6 declares its magnitude and shape conjuncts, both UNMET, and its status is **unchanged
at PARTIAL** on the same sweep at the same closed fraction of 0.7388 — now earned rather than
assumed. The counterfactual is the finding: report 178's estimator correction takes the barrier sweep
to ROBUSTLY_CLOSED at 1.0000, which under the old wiring mapped to CLOSED and **would have flipped the
programme verdict from NOT DURABLE to DURABLE**; with the conjunction wired it yields PARTIAL and the
verdict does not move. That correction is now safe to wire and is recommended as the next act.
`per_route_conjunct_exposure()` finds **seven routes CLOSED on a single closure sweep each with zero
declared conjuncts** (L3, L4, L5, L7, L8, L9, L10); L1 and L2 close by irrelevance with no sweep,
which report 179 ruled out as an instance. Those seven are **recorded and deliberately not
adjudicated**.

**Route status.** **L6 remains PARTIAL**; `route_moved: False`; `program_closure_summary()` unchanged
at 9 closed / `('L6',)` partial / `()` open → NOT DURABLE. The repository's nine-of-ten closure claim
is **weaker** after this report than before it.

## Report 200 — `l6_barrier_conjunct_closure` (two owner corrections)

**Inventory.** The estimator derivation, the clearance control and the 66-min bound are report 178's
(`l6_one_sided_bound_estimator`). The composition defect and the matched comparison are report 180's
(`l6_predicate_composition`), which credits `l6_schedule_closure` for doing it correctly first. The
conjunctive gate is report 199's. The effector-rate margin is report 197's. The nitrosourea's
0.150/day is read from `program_simulation.ARM_TABLE`, not retyped. No numbers are ported from
another branch.

**What changed in the owners.** `measured_phi_bracket()` now uses the tightest lower bound (66 min) at
both ends, giving 0.6134–0.9896; the minimum-of-lower-bounds reading is retired. `_phi_closes()` now
compares against the nitrosourea's own rate, giving a requirement of 0.600; the verdinexor-top
predicate is retired. `the_measured_half_life_is_a_one_sided_bound()` had two statements withdrawn and
its `bound_reaches_the_threshold` flag corrected — report 068's 20.79 min threshold **is** reached by
the corrected bound. `what_the_live_decision_would_become()` in report 178's module now computes the
retired reading explicitly and records that the correction is wired.

**Result.** Neither correction is safe alone: the estimator alone closes the predicate report 180
refuted, and the arm match alone raises the requirement from 0.333 to 0.600 and so moves the conjunct
further out of reach on the retired estimator. Together the barrier sweep is **ROBUSTLY_CLOSED across
the whole bracket** and L6's **barrier conjunct is MET** — the first of its three met in ninety
reports — at a pessimistic-end margin of **1.0224×**. Against the margin-guarded bar the requirement
is 0.660 and the pessimistic end **fails at 0.9295×**. With report 197's effector rate at 1.0110× /
0.9002×, **both of L6's priced sub-requirements clear unguarded by under 2.3% and both fail guarded**,
so the guard convention alone decides them.

**Route status.** **L6 remains PARTIAL** — barrier MET, magnitude UNMET, shape UNMET;
`route_moved: False`; `program_closure_summary()` unchanged at 9 closed / `('L6',)` partial / `()`
open → NOT DURABLE. Without report 199's gate this commit would have read CLOSED and DURABLE. The
status machinery still decides L6 on a CNS sweep while the binding sub-compartment is peripheral
nerve: report 180's remaining finding, not fixed here.

### Report 200 — scoping note

The estimator correction is wired into `corrected_phi_bracket()` and L6's deciding sweep **only**.
Propagating it to the shared `measured_phi_bracket()` was tried and reverted: the pessimistic end
rises 2.74-fold, nine modules read that bracket as a pessimistic corner, and **96 test-pinned
conclusions moved**, clearing corners that reports 157–176 published as failing. That is the defect
report 199's gate exists to prevent, so the shared bracket still returns the retired reading, marked
superseded, until each consumer is adjudicated. Report 105's convention holds: exactly one sweep
decides L6, and it uses the corrected bracket. Per-consumer adjudication is named and not performed.

### Report 201 — `l6_refutation_not_requirement` (restatement of a decision rule)

**Status unchanged: 9 closed, L6 PARTIAL, 0 open, NOT DURABLE.**

Report 034's Result 1 is a refutation rule — *a reported finite MST is positive evidence of an open
route, not an absence of evidence*. Report 105 wrote it into L6's closure requirement as its converse
("report 034 permits only a censored shape to close"), a demand for canine survival data as a
condition of closure. Two independent grounds show the converse cannot stand: invariant 7 permits
real data **or** a rigorous model, and **not one of the nine closed routes rests on canine survival
data** (L1/L2 structural irrelevance, L3 composed NF-κB suppression, L4/L5/L7/L8/L9 rates under the
margin guard, L10 no metabolic dependency).

**Decision-core change.** `RefutationTest` added to `lymphoma_closure_program` beside
`ClosureConjunct`; `_status_from_conjunction` gained a `refutations` argument and returns `"OPEN"`
when any is triggered, before conjunct logic; `RouteDecision.refutation_tests` added with a guard
raising on any non-OPEN status while a refutation is triggered. The gate stays monotone downward.

**L6.** The `shape` conjunct was removed and re-stated as the untriggered refutation test
`finite_median_on_the_modelled_regimen`. It is untriggered because the only canine CNS population
anchor did not receive the modelled regimen (report 179's non-adjudication finding;
`the_paths_cannot_adjudicate()` gives `the_regimens_differ = True`). L6 now carries two conjuncts —
`barrier` (met, report 200) and `magnitude` (unmet) — and one untriggered refutation test.

**The bar became stricter in one direction.** A canine cohort on the modelled regimen reporting a
finite median now **refutes** L6 rather than leaving it PARTIAL.

**Inventory.** `the_converse_propagated()` scans the escape package and reports 16 converse-citation
sites in 8 modules; all 16 are left as written and are inventoried in LIMITATIONS. The
`frames_a_requirement` classifier flagged all 16 and therefore discriminates nothing — recorded as a
failed detector. Reports 034 and 200 carry superseding banners.

### Report 202 — `l6_margin_guard_application` (consistency correction; L6 moves away from closure)

**Status unchanged: 9 closed, L6 PARTIAL, 0 open, NOT DURABLE — but L6 is further from closure.**

Report 197 refused L6's resident-effector arm at a 1.0110× margin — "this programme does not close
on 1.1%" — which is not a bound anywhere in the package: no constant holds it, no predicate tests
it, no audit pins it. Meanwhile L6's deciding sweep ran against the **bare** growth bar while L4, L5,
L7, L8 and L10 ran against `bar*(1+MARGIN_GUARD)`, and report 200 met L6's barrier conjunct on that
bare bar while recording inside the conjunct that the guarded requirement is failed at 0.9295×.

**The act.** `_decide_l6` now computes the guarded bar in its own code and passes it to
`sweep_measured_penetration(bar=...)`, which gained the parameter. `guard_consistency_audit` detects
the route from the predicate: the guard set is now `('L4','L5','L6','L7','L8','L10')` and the
bare-bar set is `('L1','L2','L3','L9')`.

**Consequences, all downward.** Deciding sweep ROBUSTLY_CLOSED → PARAMETER_SENSITIVE (closed
fraction 1.0000 → 0.8447); barrier conjunct MET (1.0224×) → **UNMET** (0.9295×); unmet conjuncts
1 → 2; requirement 0.600 → 0.660 with the corrected bracket's pessimistic end of 0.613447 falling
7.05% short; guarded magnitude deficit 0.0203 → 0.0293/day. L6 status and the programme verdict are
unchanged.

**Report 197's deferral reason was false.** It deferred because the change "moves five other routes'
published arithmetic". `the_deferral_reason_was_false()` recomputes all ten route decisions: the five
previously guarded routes report the same status on the same sweep verdict. Only L6's predicate,
L6's barrier conjunct and the audit's pin changed. Deferred five reports on a cost that was not
there.

**Second over-specification found.** L6's magnitude conjunct demanded "a named arm carrying a canine
rate", while the CD47 arm closing L4, L5, L7, L8 and L10 is `Grade.TRANSFERRED`. The conjunct now
reads "graded at or above TRANSFERRED" and remains unmet on magnitude. This is report 201's finding
in a second place: a route-level requirement stricter than invariant 7.

**Which form.** Two forms of the guard are in use — L8 multiplies the bar, L10 divides it. L6's
predicate tests a penetration against `bar / systemic`, a threshold to exceed, so it multiplies.

**Side effect.** Report 070's claim that "L6, L8 and L10 all test against `bar*(1+MARGIN_GUARD)`" was
false when made and is true of L6 as of report 202. Both facts are in
`the_correction_to_report_070()` with `made_true_by_report: 202`. Reports 070, 197 and 200 carry
superseding banners.

### Report 203 — `l6_second_effector_composition` (requirement reduced; route unchanged)

**Status unchanged: 9 closed, L6 PARTIAL, 0 open, NOT DURABLE.**

Report 202 left L6's magnitude conjunct short by a margin small enough to compose against. This
report composes report 197's recruitment-competent phagocytic arm with the one arm class that is both
mechanistically independent of it and not a delivery arm: a marking-independent canine cellular
effector.

**The shape of the composition.** NK and CIK recognition is missing-self and non-MHC-restricted, so
the second effector acts on the whole compartment population rather than on the marked fraction.
Report 141's operator gains a factor rather than a larger `r`:
`[(1-p) + p*exp(-r*dt)] * exp(-q*dt) * exp(g*dt)`. A marking-independent rate `q` is algebraically a
reduction in net growth. Report 142 priced that axis as marked-fraction headroom (0.1967); this
result sits inside that headroom and agrees with it.

**The number.** At the measured marked fraction of 0.24, report 197's worst-corner `r` of
0.448998/day and the guarded bar, `q = 0.008182/day` — 8.26% of the guarded bar, or 5.57% kill per
weekly cycle. Against the lowest canine cytotoxicity figure (61.5%, CIK at 10:1, PMID 42526683) the
required endoneurial engagement is **1.33%** at a daily infusion, **9.05%** at the canine trial's own
weekly interval (PMID 38631708) and **17.60%** fortnightly. A longer interval is the harder end, so
the fortnightly corner is the pessimistic one and decides the sweep.

**Two named hazards answered.** Report 197's joint-corner hazard does not apply: both arms are
mononuclear leukocytes crossing the same cytokine-activated blood-nerve barrier, so pricing the reach
floor at the phagocytic arm's worst E:T reads one physiological state twice rather than multiplying
unrelated worst cases (PMID 22552879; traffic shown receptor-driven by 59.0% anti-αM-integrin and
64.2% anti-ICAM-1 reductions). Report 126's corollary does not reach a circulating cellular effector,
which has no geometry — the same exemption report 197's own correction depends on.

**Where it lands.** The Monte Carlo closes 96.17% of the jointly swept space with a median required
reach of zero (91.7% of samples need no second effector). That is not unanimity:
`sweep_endoneurial_reach()` is PARAMETER_SENSITIVE at 0.2572 because the engagement fraction is
unmeasured in any species and swept across its whole range. **The fraction is left unowned**; the
3-fold trafficking increase is a fold on an unstated baseline and is not used as a reach.

**What moved.** The residual requirement goes from "0.0293/day of additional compartment kill from an
arm that cannot be a delivery arm, which nothing supplies" to "between 1.33% and 17.60% per-cycle
endoneurial engagement by an effector whose canine in-vitro cytotoxicity is already 61.5–98.0%". One
experiment rather than a programme. The barrier conjunct report 202 withdrew is untouched.

## Report 204 — the access "bracket" was two barrier models, and the genotype lever priced

**Route:** L6 (sanctuary), lymphoma. **Verdict unchanged: PARTIAL, two unmet conjuncts, the
program is NOT DURABLE.** `program_closure_summary()` read live: 9 closed, `partial = ('L6',)`,
`open = ()`.

**Inventory.** New module `l6_barrier_model_disambiguation` (17 exports). Sources credited: the
access bracket, efflux ratios, induction range and censored canine horizons are
`l6_glucocorticoid_access`'s (PMIDs 22464980, 19101657, 10537053, 15359572, 37756055); the
corrected nitrosourea access is report 200's, via `l6_measured_population.corrected_phi_bracket`;
the kinetics are report 107's exchange model via `l6_intrathecal_arm`; the ABCB1-1Δ genotype
frequencies are PMIDs 36037240, 18795852 and 31743433, newly cited.

**Finding 1.** `AccessBracket`'s `raw_access` and `attributable_access` were reported as the low
and high ends of one bracket. They multiply to the access instead: writing the measured asymmetry
as `A_total = A_nonpgp * A_pgp` makes `attributable_access` exactly `1/A_pgp`, a *factor of* the
raw access. Using it as the access asserts `A_nonpgp = 1`, which the assay's own non-transported
controls deny. The one coherent reading on which it is right — that the non-P-gp asymmetry is a
monolayer artefact — is a declared transfer assumption about the assay, now named as the second
barrier model. So the verdict turns on **which model of the barrier is adopted**, not on which
edge of one assay is read. **New defect form:** *a multiplicative factor of a product reported as
a bracket end on that product* — the fifth in the report-150 family.

**Finding 2.** Report 200's corrected nitrosourea access had not reached this consumer. Passing
its pessimistic end through the owner's own bisection (extended with a `nitrosourea_access`
parameter rather than reimplemented) raises the tolerance at the governing 1218-day horizon from
**1.4885** to **1.7210**: from 0.9303× the measured induction floor to 1.0756×. The owner's
`raw_edge_fails` key flips from `True` to `False`. The tolerance still fails the measured ceiling
at 0.8605×, so the conservative model moved from **determinately failing** to **straddling** —
the kind of uncertainty changed, the verdict did not.

**Finding 3, recorded against the temptation.** `MEASURED_INDUCTION_FACTOR` is the inhaled
congeners' range transferred to prednisolone (report 197's arm-class defect, third occurrence).
Removing the transfer does not close the route: it replaces a measured range with an unmeasured
factor that must then be swept over a wider span, and the sweep fails above 1.7210. And PMID
10537053 makes a protein-fitted factor a *lower* bound on functional drift, so the true factor
may exceed the measured ceiling. Both cut against closure.

**Finding 4 — negative result.** The ABCB1-1Δ null allele was recorded by
`l6_glucocorticoid_access` as "recorded, not resolved": a dog with no functional P-gp has no
efflux to induce. Priced here and **refused at population scope**. The phenotype is autosomal
recessive, so the stratum is homozygotes: under Hardy-Weinberg about **4×10⁻⁶** of a general
clinical population (allele frequency 0.2%, 286 dogs) against 4.67% of a breed-ascertained
testing population (21.6%, 599 samples). The referral denominator is not canine lymphoma, and
the allele's reported association with HPA-axis suppression cuts against a
glucocorticoid-containing regimen. Closed off and flagged so it is not re-attempted.

**Self-audit.** This report's own `sweep_induction_under_the_composite_model` spans 1.6–2.0 where
the owner's spans 1.0–2.0, so it cannot admit the no-induction case the owner included on
purpose — report 150's family, form two, recorded against this module's own sweep. Both spans and
both fractions (0.3082 and 0.5724) are reported; neither is unanimous, so the narrowing changes
no verdict.

**What moved.** L6's remaining barrier evidence stops resting on a bracket that was never a
bracket, and the conservative model stops failing the measured induction floor outright. One
personalised-medicine lever is priced and removed from the board. Nothing closes.

## Report 205 — the deciding sweep measures a quantity that cannot change the verdict

**Route:** L6 (sanctuary), lymphoma. **Verdict unchanged: PARTIAL, the program is NOT DURABLE.**
`program_closure_summary()` read live: 9 closed, `partial = ('L6',)`, `open = ()`. A negative
result about the program's own history.

**Inventory.** New module `l6_non_binding_sweep` (14 exports). Sources credited: the arm table and
its flags are `program_simulation`'s (report 041 for the tandem effector's pessimistic floor,
report 037 for the glucocorticoid allocation, report 042 for the nitrosourea's CNS phi); the
corrected penetration bracket is report 200's via `l6_measured_population`; the cohort inversion
and its anchor are `cns_kinetics`'s (PMID 30022475); the delivery-arm exemption for a circulating
cellular effector is report 203's; the MOMP-independence predicate is `l4_conjunction_pricing`'s.

**Finding 1 — regimen-class transfer (new defect form).** The magnitude conjunct inverts PMID
30022475, a seven-institution retrospective of 18 dogs in which **two received no treatment at
all** and one received prednisone alone, across five modality combinations, whose authors state
the modalities cannot be disentangled. Inverting its median gives that mixture's achieved kill,
imported as the program's modelled regimen's deficit. Sits beside report 197's arm-class transfer
and report 193's endpoint-class error. The cohort is NOT discarded — it is the route's only canine
anchor — and report 201's refutation still applies to it for its own regimen.

**Finding 2 — two estimators of one quantity.** Mass balance (pessimistic φ × the arm's own rate)
gives **0.092017/day**; cohort inversion gives **0.069737/day**. They disagree by **31.9%**, in
the direction the cohort's composition predicts. The conjunction treats them as two independent
requirements, so one shortfall is counted twice.

**Finding 3 — the deciding sweep is non-binding (headline).** Of the 7 arms in the program's
table, exactly **one** clears the margin-guarded bar of 0.0990/day in the CNS compartment AND is
admissible where apoptosis resistance is live: the **tandem CD19/CD20 effector at 0.1410/day,
1.4242× the bar**, from a figure the table already records as a pessimistic floor. With it
admitted the swept quantity can be set to **zero** and the compartment still clears. The sweep
returns ROBUSTLY_CLOSED at 1.0 — which is evidence it measures the wrong quantity, **not** a
closure, and is guarded as such in five places.

**Finding 4 — cross-route conjunction constraint.** Summing L6's two named arms would clear the
guarded bar (0.1142/day at measured steroid access, 0.1031/day at the measured induction ceiling).
It is inadmissible: both arms are `momp_dependent` and `defeated_by_chemo_resistance`, and
`l4_conjunction_pricing` prices L4 only on MOMP-independent arms. The intersection of L6's
mechanism with L4's admissible set is **empty**, so the two closures could not hold in the same
animal. This is why L6 cannot be closed by adding chemotherapy, and why report 203 sought a
MOMP-independent cellular effector.

**What moved.** L6's openness is **relocated, not discharged**. In the compartment the deciding
sweep prices, the requirement is already met by an arm in the table; the route's remaining
openness lives entirely in the peripheral-nerve stratum, where report 203 left the reach fraction
unowned. Report 180's finding — a CNS sweep deciding a route that binds elsewhere — is shown to
have cost ninety-five reports of work on a non-binding quantity, and is still unfixed.

## Report 206 — in-situ expansion, the gap two modules declared and neither priced

**Route:** L6 (sanctuary), lymphoma. **Verdict unchanged: PARTIAL, the program is NOT DURABLE.**
`program_closure_summary()` read live: 9 closed, `partial = ('L6',)`, `open = ()`.

**Inventory.** New module `l6_in_situ_expansion` (17 exports), reusing report 205's
`guarded_bar_per_day` rather than restating the guarded bar. Sources credited: the expansion fold
and manufactured dose are PMID 29254507 (Canter et al., J Immunother Cancer 2017) via
`effector_burden_coupling`; the compartment burden and growth bar are `l6_intrathecal_arm`'s; the
lowest measured canine effector-to-target ratio and the reach factorisation are report 203's
(PMID 42526683); the delivery-arm exemption extends report 203's.

**Why a delivery arm cannot close the stratum.** Reaching the lowest measured canine E:T requires
3.50%–38.6% of the infused dose to be present in the endoneurium. At realistic localisation
fractions (10⁻²–10⁻⁴) that is **39-fold to 3,863-fold the measured manufacturing yield**. An
earlier pass of the derivation got the opposite answer from a mis-specified denominator (dividing
the whole dose by the sanctuary burden, giving 25.89:1); that is recorded in LIMITATIONS as the
same error class report 205 is about.

**The declared gap.** `effector_burden_coupling`: "a product that expands in the host would be
under-priced here." `cell_therapy`: "adding it would RAISE early kill and shorten the window."
Neither prices it; `l6_axis_exhaustion`'s four operator axes do not include one. Both quotations
are asserted against the live docstrings by test.

**The structural result.** For an expanding effector the delivered seed enters inside a logarithm:
`t = ln(ET·B/seed)/(rho_e - g)`. Each decade of worse delivery costs a constant **20.7 days**; a
hundred-fold worse delivery costs **41.4 days and nothing else**. A 10⁻⁶ delivery fraction — 259
seeded cells — still reaches 10:1 in **115.6 days**, inside the 1218-day governing horizon. This
is why the arm is not a delivery arm under report 126's corollary: its requirement is a rate
comparison, not a geometric intersection, so no fixed region is missed on every pass.

**The rate comparison.** Measured 14-day canine NK expansion 19.0 ± 8.6 fold → **0.210317/day**
against a margin-guarded compartment growth of **0.099000/day**, net **0.111317/day**. The race
ties at a fold of **3.9988**, which is 1.74 SD below the measured mean. The fold had been carried
in `effector_burden_coupling`'s prose and owned by no constant; this module owns it.

**Why nothing closes.** On the repository's own mean ± 2 SD span the bottom of the range (fold
1.8) loses the race at any seed, so `sweep_expansion_fold()` is **PARAMETER_SENSITIVE at 0.7388**
and the joint Monte Carlo reaches stoichiometry in **95.5%** of samples — neither unanimous. The
lognormal matched to the same mean and SD clears 99.97% with its whole central interval above the
tie, and is reported but **deliberately not used as the span**, because choosing the span that
clears is reports 150 and 189's defect.

**What moved.** L6's peripheral-nerve stratum goes from "a delivery requirement 39–3,863× beyond
manufacture" to "a rate comparison the measured canine expansion wins by 2.1×, resting on one
declared ex-vivo-to-in-vivo transfer". The arm is **priced, not demonstrated**: no canine product
is shown to expand in vivo at that rate.

## Report 207 — `l6_expansion_duration_requirement` (self-correction to report 206)

**Route:** L6 (sanctuary), lymphoma. **Verdict unchanged: L6 PARTIAL, program NOT DURABLE**
(read live from `program_closure_summary()`: 9 closed, `partial = ('L6',)`, `open = ()`).

A two-sided self-correction to report 206, whose sides run in opposite directions.

**Correction 1 (favours the arm).** Report 206 computed the time to reach the lowest canine-
measured effector-to-target ratio while crediting no killing during expansion. Re-priced with the
repository's own effector-limited law `dT/dt = g·T − c·E₀·exp(ρ_e·t)` and
`effector_burden_coupling`'s derived `CAPACITY_SWEEP_PER_DAY = (0.0245, 1.476)`, clearance falls
on days 27/47/68/88/109 (pessimistic capacity) and 3/13/31/52/72 (optimistic) at delivered
fractions 10⁻²…10⁻⁶, against report 206's 32.8/53.5/74.2/94.9/115.6. Shorter at **all ten**
corners. The duration requirement is **3–109 days of sustained expansion**, every corner inside
the governing 1218-day horizon. Because the capacity is a declared lower bound, these are
**upper** bounds on the requirement.

**Correction 2 (against the arm).** Report 206 swept the in-vivo expansion *rate* over a
dispersion belonging to the manufactured *dose* — a **quantity-class transfer**, fourth in the
family after endpoint-class (193), arm-class (197) and regimen-class (205). The span's low end
(1.8-fold) describes a manufacturing failure. The span is **annotated, not withdrawn**: removing
it leaves the rate with no owned dispersion at all.

**Countervailing finding.** According to PubMed, PMID 42905522
([DOI](https://doi.org/10.1172/JCI193053), Lupo et al., *J Clin Invest* 2026) reports that CAR NK
therapeutics have limited in vivo persistence. Murine xenograft, different platform, no canine
number: direction-only evidence that bears on the one requirement report 206 left unstated and
**cannot decide the route**. Recorded because it cuts against this session's own arm.
`PERSISTENCE_SWEEP_DAYS = (1.0, 1000.0)` is confirmed a declared sweep, not a measured bracket —
the repository owns no cellular-product persistence figure.

**Sweep.** `sweep_expansion_duration()` is ROBUSTLY_CLOSED at 1.0000 over the capacity bracket at
the 10⁻⁶ delivery corner. **Explicitly not a closure**, guarded in the docstring, four
`contingent_on` entries, the limits, the claim note and a dedicated test. It shows only that the
capacity is not the deciding quantity; the transferred expansion fold is.

**Inventory.** 14 exports. Credits `effector_burden_coupling` (capacity sweep, manufactured dose),
`l6_in_situ_expansion` (report 206: expansion fold, rate, stoichiometry), `l6_non_binding_sweep`
(report 205: `guarded_bar_per_day`), `l6_intrathecal_arm` (`CNS_BURDEN_CELLS`). Declares
`GOVERNING_HORIZON_DAYS = 1218.0`, the repository's first owner of that horizon (PMID 37756055);
four modules carry it as a bare literal and the consolidation is named, not performed (report 207
imports report 206, so the reverse import would cycle). 11 tests.

## Report 208 — `l6_deciding_predicate_audit` (predicate correction)

**Route:** L6 (sanctuary), lymphoma. **Verdict unchanged: L6 PARTIAL, program NOT DURABLE**
(read live: 9 closed, `partial = ('L6',)`, `open = ()`). **The deciding predicate of
`_decide_l6` is changed by this report.**

Reports 120, 126, 133, 180 and 205 each found that `_decide_l6` decides on a systemic-to-CNS
penetration sweep while the binding sub-compartment is peripheral nerve. None fixed it. Report 208
performs what can be performed and establishes that the rest cannot be.

**Finding 1.** The contradiction is between a *structured field* and a deciding predicate, which
is why five reports of prose did not fail a test. `L6_SUBCOMPARTMENTS` records the peripheral-nerve
stratum as `reached_intraventricularly=False` **and** `reached_systemically=False` — the only one
of the four strata reached by neither — while the deciding sweep prices the systemic route, which
serves the one stratum whose systemic flag is True and whose intravascular part report 126 showed
is not a sanctuary at all (φ = 1 by location, PMID 30286705).

**Finding 2.** Report 180's prescription is **unexecutable**: no stratum-resolved nitrosourea
penetration exists for the endoneurium, and PMID 8627316's blood-nerve 21.1-fold sits *strictly
inside* the blood-brain 17.6–23.6-fold regional range, so substituting one for the other licenses
neither a harder nor an easier requirement. Transferring it would be a **molecule-class transfer**
(32 kDa polyamine-SOD, paracellular → small lipophilic nitrosourea, transcellular), fifth in the
family after endpoint (193), arm (197), regimen (205), quantity (207). Named, declined.

**Finding 3.** L6's four live requirements form a **disjunction over two arms**, not one
conjunction: chemotherapeutic (`barrier`, `magnitude`) versus cellular effector (report 203's
1.33%–17.60% engagement fraction, report 207's 3–109 day duration). `ClosureConjunct` has no arm
field, so declaring all four would demand both arms work. The defect is **latent, not live**, only
because all four requirements are unowned and both arms fail.

**Predicate change.** One conjunct added — `binding_stratum_served`, the route's only arm-agnostic
requirement, with `met` **computed from `l6_site_resolution`'s booleans** rather than asserted
(reads False). `barrier` restated to record that it prices the systemically-reached stratum, not
the binding one. `magnitude` restated to carry report 205's regimen-class baseline defect. Neither
merged: report 205's finding is that their *pairing* is wrong. Conjuncts now
`('barrier', 'magnitude', 'binding_stratum_served')`, all three unmet, status PARTIAL.

**Detector.** `conjunct_staleness_scan()` extends `stale_claim_audit` from negative-existence
strings to conjuncts. L6 now reads 0 behind — **the only route whose deciding predicate is
current**. The other nine cite reports 98 to 152 behind, which turns report 199's per-route
conjunct adjudication into a measurement. The scan reports and does not decide; its precision is
low and only L6's finding was verified by hand.

**Sweep.** `sweep_the_binding_stratum_share()` is ROBUSTLY_OPEN at 0.0000 across four decades of
burden share — **by construction**, to make report 120's rule machine-checked. No share closes an
unserved stratum, so L6's openness is not an artefact of a small sub-population.

**Inventory.** 18 exports, 9 tests. Nothing numeric is new: figures imported from
`l6_regional_minimum` (159, PMID 8627316), `l6_second_effector_composition` (203),
`l6_non_binding_sweep` (205), `l6_expansion_duration_requirement` (207), with the stratum table
from `l6_site_resolution` and the named external taxonomy (PMID 27511313) from
`l6_neuroanatomical_taxonomy` (126). `lymphoma_closure_program` now imports
`binding_subcompartment`; no import cycle (`l6_site_resolution` does not import the program).

## Report 209 — `l6_combination_space` (the joint space)

**Route:** L6 (sanctuary), lymphoma. **Verdict unchanged: L6 PARTIAL, program NOT DURABLE.**
Answers the standing exhaustive-combination question with numbers.

**Result 1 — egress substitutes for kill, and saturates.** The `magnitude` conjunct's 0.0293/day
deficit is supplied by no arm class as kill (report 126's corollary; resident effector at
0.9002×). Bisecting report 121's own chain gives the detachment rate that supplies the whole
deficit: **δ\* = 0.016142/day, a 42.9-day adherent half-life — 82.5% of report 121's standalone
threshold**, because the relief is concave (four decades of detachment buy a 1.91-fold reduction).
So the combination buys about one sixth. The margin to canine measured mobilisation *grew* to
43×–258× only because the threshold fell; it is still transferred across cell type (CD34+ HSC →
lymphoma cell) and compartment (marrow → CNS adherent niche), and **a larger margin does not
repair a transfer**. Priced, not spent. The chain is applied only to the same-compartment
conjunct; extending it to the nerve stratum would be a **compartment-class transfer**, sixth in
the family.

**Result 2 — joint Monte Carlo, 200,000 draws.** `barrier` met in 0.8477, `magnitude` by
additional kill in **0.0000** (structural), by spontaneous egress in 0.1580,
`binding_stratum_served` in 0.4392, **all three jointly 0.0586** against a product of marginals of
0.0588 — so the conjuncts are **independent to within sampling error** and no correlation rescues
or worsens the route. **`magnitude` binds**, and it is the only conjunct met through no named
mechanism. The deciding sweep prices `barrier`, which closes in the *largest* share of its space —
**report 208's finding arriving from a second direction**, from the parameter space rather than
the stratum table.

**0.0586 is NOT a probability that L6 closes** (invariant 7): two of three sampled spaces are
declared sweeps, one declared in this very module, so the share measures the declarations.

**Inventory.** 16 exports, 7 tests. Credits `l6_mobilisation_arm` (report 121: chain, standalone
threshold, canine mobilisation half-lives), report 120 (egress-relief rule),
`l6_barrier_conjunct_closure` (200) as guarded by 202, `l6_second_effector_composition` (203:
engagement bracket and requirement), report 126 (delivery-arm corollary). Kind census 265 → 267
for two new per-day constants.

### Report 210 — `l6_arm_access_resolution`

Resolves `program_simulation.ARM_TABLE`'s per-arm `cns_access` **scalar** against
`l6_site_resolution.L6_SUBCOMPARTMENTS`'s **four strata**. The 0.298198/day compartment aggregate
that clears the bar 3.3133× resolves to **0.000000/day of representable delivered kill** in the
binding stratum (peripheral nerve), with **47.28%** of it carried by the one arm whose transport
mode — cellular trafficking — the stratum table has no column for. `ArmAccess` refuses to store a
number in that slot: a priced zero and an unstatable quantity are structurally distinct.

Also finds that `l6_regional_minimum.regional_averaging_audit()` is **name-based** and therefore
blind to this aggregation; its `True` is narrowed, not withdrawn. In the binding stratum the
requirement `0.141 * r + delta >= 0.099` makes engagement and egress **super-additive by 1.40×**
(0.0732 joint against a 0.0522 union of marginals, 200,000 draws) — the first super-additivity in
this programme, against report 209's independence in the aggregate — and still leaves 92.68% of
the swept space short.

**L6 unchanged: PARTIAL, three unmet conjuncts, `route_moved = False`.**

**Credit.** The four-stratum table and the binding-stratum ranking are report 132's
(`l6_peripheral_nerve_sanctuary`); the minimum-region rule is reports 120 and 159's; the
substituting detachment rate and the compartment-class defect form are report 209's
(`l6_combination_space`); the delivered-rate predicate is `l6_combination_pivot`'s; the arm table
is `program_simulation`'s. Report 203's refusal of the single endoneurial-trafficking paper is
why the engagement fraction has no bracket.

**Report 210, addendum.** `the_defect_is_confined_to_l6()` checks all nine closed lymphoma route
deciders for any dependence on `cns_access` or on the nine non-L6 modules that mention it: none
has one, so the defect unseats no closure. Structurally, L6 is the only route whose closure
predicate crosses a compartment boundary. `the_endoneurium_is_not_reached_by_trafficking_evidence()`
records a **refuted** hypothesis — that canine necropsy evidence of intraneural lymphoma entails a
transbarrier trafficking route — refuted by PMID 32468322's perineural/circumdural pathomechanism
and, independently, by `l6_site_resolution`'s own
`THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART`.

### Report 211 — `l6_bidirectional_seeding`

Declares and tests the **triangularity assumption** that carries `l6_intrathecal_arm`'s central
structural conclusion: that the sanctuary cannot re-export. No constant, sweep or test in
`canine_onc` had declared it and no module carried a back-seeding term. Relaxing it gives an exact
factorisation, `σ·ρ* = (k_cns − g)(k_sys − g)`, checked against `program_simulation.two_by_two_expm`.
Over every declared corner above the bar `ρ*` runs 453.6 to 5.18e7/day — a **109.07-fold** margin at
the worst corner over report 121's fastest owned egress rate (4.1589/day), a 3.17-minute residence
time. At `k_sys = g` the critical rate is zero, but the triangular model already returns zero
decline there, so the relaxation adds nothing. **The assumption holds; no closure is disturbed.**
`sweep_back_seeding_rate()` is ROBUSTLY_CLOSED at 1.0, meaning the *assumption* survives — not the
compartment.

**L6 unchanged: PARTIAL, three unmet conjuncts, `route_moved = False`.**

**Credit.** The two-compartment system, its triangularity, `SEEDING_RATE_SWEEP_PER_DAY`,
`compartment_kill_bracket` and `A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE` are report 113's
(`l6_intrathecal_arm`); the closed-form 2×2 exponential is `program_simulation`'s; the drugged
egress scale is report 121's (`l6_mobilisation_arm`); the directional reading of PMID 32468322
comes from report 210's refutation, read for what it asks rather than what it answers.

### Report 212 — `l6_pinned_transport_coefficients`

Finds that `l6_migration_resolution`'s chain **pins** two coefficients its own limitations list says
are swept — `ingress_per_day = 1.0` and `attachment_per_day = 1.0` — and that no sweep over either
exists anywhere in the package. The ingress pin is 5× above the top of the range report 120's
neutrality result was computed over, and that result was computed in a **two**-compartment model with
no attachment term, while the pin is used in a **three**-compartment generator. Re-solving report
121's threshold jointly gives **0.716× to 6.371×** the pinned value with **one corner unmeetable**,
and the fold ingress buys rises monotonically with attachment (1.0785× → 8.5471× at the pin →
unbounded) — so the two **interact**, which no one-at-a-time sweep can see, and the pin is the
meetable attachment value least favourable to its own neutrality result.

Reports 121, 209 and 210's numbers inherit the pin and are **widened, not withdrawn**. Report 120's
neutrality result is **not withdrawn** either. Sixth form of report 150's defect family: no bracket
at all, where the module's own prose promises one. Confined to L6; no closed route affected.

**L6 unchanged: PARTIAL, three unmet conjuncts, `route_moved = False`.**

**Credit.** `MigrationChain`, `_measured_chain`, the neutrality result, the least-mobile rule and the
honest limitations list that made this finding possible are report 120's; the threshold solver is
report 121's (reproduced here and checked to agree at the pinned corner); the substituting rate is
report 209's.

**Report 212, addendum.** Exposed two detector defects, both recorded rather than repaired: (a) a
second false-positive mode in `audit_dependent_quantities`, which keys on value and so reads an
element of a recorded range (`INGRESS_NEUTRALITY_WAS_SHOWN_OVER`'s 0.001) as duplicate ownership —
count repinned 13 → 14, constant unchanged, since editing a record to dodge a detector would falsify
the record; and (b) a third bite of report 208's staleness false-positive mode, this time on report
209's own fix, which repinned `reports_behind <= 1` directly beneath a comment stating the absolute
value was not pinned. Repinned to the ordinal invariant.

### Report 213 — the antigen-independence rule was stated and L9 was exempted (`l9_antigen_independent_substitution`)

The first module in the package for a route other than L3, L4, L5, L6, L7, L8 or L10, and the
first finding this programme has made about an L9 closure.

Report 051 ("The governing ledger closes L9; the CDC closure of L4/L7 is tested and rejected")
stated the rule *"An antigen-dependent arm cannot close a route whose escaping cell can simply
drop the antigen"*, convicted L4 and L7, and exempted L9 four paragraphs later on the ground that
its closure *"does not depend on how the killing is apportioned between ADCC and CDC"* — an
**OBJECTION-CLASS transfer**, the seventh of the transfer-class family and the first about an
argument rather than a quantity: apportionment is about *how* the antibody kills, the rule is
about *whether the target is present*, and the same report says *"a CD20-negative cell forfeits
that arm's contribution"*.

A scan of all ten deciders: **L9 is the only route citing antigen-dependent machinery and no
antigen-agnostic arm.** The exemption then propagated through `sweep_orthogonal_closure`'s gate,
which refuses routes with *"L1–L4, L8 and L9 are already closed"*.

**The substitution.** The CD47/SIRPα phagocytic arm asks nothing of CD20 and supplies
0.328941–0.822352/day against the 0.180/day no-relief ceiling (1.8274×–4.5686×). Under the
programme's own Bliss additivity the CD20-negative subclone is the binding one at 0.328941/day,
clearing by **+0.148941/day**. The precedent is exact: L4 was convicted by this rule in report 051
and re-closed phagocytically in report 102.

**The ladder.** `orthogonal_arm_closure` records the correlated-failure cost as a binary — "nine
cells move together". It is not one. φ* = requirement / arm rate gives L5 0.086266, L10 0.271964,
L7 0.300966, **L9 0.547211** at the arm's rate floor, so the routes fall in a known order and L9
falls first, as the only route needing a **majority** engageable. Because every threshold divides
by the same arm rate, `φ*ᵢ/φ*ⱼ = reqᵢ/reqⱼ` identically, so **the order is invariant to the arm's
rate** (verified to machine precision, identical at both ends of the bracket).

**Swept for the first time:** the engageable fraction, a third axis unswept for all six phagocytic
closures. PARAMETER_SENSITIVE at both ends. Reported as a shared gap, not an L9 deficiency.

**L9's ledger status is unchanged and `_decide_l9` is untouched.** What changes is the mechanism
L9 is honestly priced on and the correlated-failure set, now six routes rather than five.
`program_closure_summary()` still reads 9 closed / L6 PARTIAL / 0 open, **NOT DURABLE**.

Three defects recorded and not repaired: `clonal_immune_closure`'s unconditional relief guard fires
before the coupling it exists to test (which is why it is still unwired); `program_simulation` has
no CD47/SIRPα arm at all, while `state_kill_per_day` already drops antigen-dependent arms for an
antigen-negative cell; and `ARM_TABLE` collapses CD20 and CD19 loss into one boolean, pricing the
tandem binder as defeated by an escape it was engineered against (pessimistic, so no closure is
inflated).

Twenty exports; limits in `what_the_substitution_does_not_establish()` (ten).

### Report 212 addendum — `the_substitution_is_complete_at_half_the_corners`

Report 209's 0.016142/day leptomeningeal detachment rate, priced against the detachment threshold
at all twelve corners of report 212's grid: share **0.825518 at the pinned corner (does not
clear)**, spanning **0.129568–1.152506** over the grid, clearing at **6 of 12** corners and at none
with attachment ≥ 1.0/day. The pin sits in the half where the substitution does not cover the
threshold. No route status moves — `the_dichotomy()["closes_l6"]` is False at the pin and off it —
and the licence to read the 0.8255 share as a near miss is withdrawn.

### Report 214 — the efflux closure is an argument over seven arms (`l1_efflux_scope_resolution`)

`_decide_l1` closes L1 by irrelevance on rabacfosadine, stating the requirement as "met: the
program's backbone arm is not effluxable at all". The rule that licenses an irrelevance closure
lives in `efflux_irrelevance` and is a claim over **every** agent — "no P-glycoprotein substrate at
all" — under explicit allow-list discipline. **Lymphoma is not in that allow-list** (seven
diseases, zero mentions, the predicate returns False), so the one disease whose L1 the programme
closes is decided by hand, outside the module for the question.

Resolved per arm: **5 of 7 covered, 2 absent** (nitrosourea, L-asparaginase + CB-839, carrying
26.21% of gross kill). Two rows are canine MEASURED — rabacfosadine (PMID 19417014) and
**prednisolone (PMID 24975508, GL-40 canine lymphoid: P-gp overexpression conferred doxorubicin
and vincristine resistance but not prednisolone)**, a datum already in `efflux_irrelevance`'s prose
for *multiple myeloma's* exclusion and **uncited by lymphoma's own L1**. The XPO1 row is
TRANSFERRED on two citations new to the package (PMID 42130064, PMID 29340049), both running in the
direction that the arm survives efflux. Two rows are DERIVED by class (an IgG and a cell are not
substrates of a small-molecule pump).

**Nothing is withdrawn.** Rabacfosadine alone is 1.5152× the guarded bar, so L1 closes on magnitude
even where irrelevance cannot be claimed; efflux may remove up to 90.3883% of gross kill before the
remainder stops clearing it. What is withdrawn is reading a one-arm statement as a program
statement.

Two structural findings: **L1 and L2 are the only deciders with a hardcoded status** and no
`sweep_result`; and **`conjunct_staleness_scan` covers nine of ten routes**, dropping L1 because its
predicate cites no report — the unscanned set is exactly the uncited set.

The residue, stated as limit 11: **the route is named MDR and is decided on one pump.** Whether
PMEG-DP is exported by MRP/ABCC or BCRP/ABCG2 is addressed nowhere, and a charged phosphorylated
nucleotide is the substrate class MRP transporters carry.

Seventeen exports; limits in `what_the_scope_resolution_does_not_establish()` (eleven).

### Report 215 — the premise report 210 did not test (`l6_blood_nerve_barrier_traversal`)

Report 210 refuted "lymphoma cells are inside the canine endoneurium, therefore a lymphoid
trafficking route exists" on the ground that the documented pathomechanism is perineural and
circumdural contiguous spread (PMID 32468322). That refutation is about **the tumour's** route and
leaves **an immune cell's** untested. This module reaches that premise.

Three canine series, all new to the package, place **B lymphocytes, T lymphocytes and macrophages**
inside canine endoneurium, nerve roots and dorsal root ganglia, immunophenotyped, with intra-fibre
targets: **PMID 27743643, PMID 12102209, PMID 12243475**. Existence in the target species is
`ESTABLISHED, conditionally`; magnitude is `UNMEASURED in any species, for any intervention`.

**Conjoined with report 147 the requirement gets HARDER.** Report 147 already refused, on canine
grounds, the transfer that a lymphoma-infiltrated nerve has a disrupted barrier — PMID 40702997's
nerve imaged as normal in life while massively infiltrated at necropsy. All three new series are
immune-mediated neuropathy, in which the barrier is breached **by the autoimmune process**. So the
route is traversable in the dog *when inflammation opens it*, and the disease does not supply the
inflammation: **an induced opening is a precondition for a trafficking arm, not an enhancement of
it**, and `l6_barrier_modulation`'s canine anchor is a **brain** result (PMID 28912896, ten aged
beagles, 19 ± 11%) — a different barrier, a different site and a different quantity, short of the
0.702128 requirement by **3.6954×** at the mean and **2.3404×** at +1 SD even on a transfer this
module refuses.

What is upgraded is the **species of a conditional claim**: report 133's endoneurial-access datum
(PMID 29153611) is a rat autoimmune-neuritis passive-transfer model. The cell-class transfer report
210 named is **shortened** — malignant-clone-to-effector becomes autoreactive-infiltrate-to-
engineered-construct — and still declined, now on the merits rather than for a failed premise.

`binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the programme stays **NOT DURABLE**.
Eighteen exports; limits in `what_the_traversal_evidence_does_not_establish()` (twelve).

### Report 216 — the tracer route asymmetry (`l6_tracer_route_asymmetry`)

Report 215 named what to look for: a canine, quantitative, graded blood–nerve barrier opening with
a readout of what crosses. Three canine tracer studies supply one, all new to the package, and all
three run **against** the route.

**PMID 8235811** (dog spinal nerve root, intravenous *and* subarachnoid protein tracers):
subarachnoid tracer crossed the root sheath into the endoneurial space; **intravenous tracer did
not appear there**. **PMID 12168661** (dog L7 dorsal root ganglion, one-hour clip at four
strengths): endoneurial leakage rose markedly from 15 gram-force through gap junctions and
fenestrae, **and the thick perineurium held at 60 gram-force**. **PMID 14656677** (dog L7 nerve
root, 7.5 gram-force for one and three weeks): barrier breakdown, oedema beyond the compressed
segment, active Wallerian degeneration, macrophage and mast cell infiltration.

Three findings. (1) `binding_subcompartment().reached_systemically` was `False` on absence of
evidence plus report 208's predicate-versus-field contradiction; it is now `False` on a canine
measurement, read at the part of the compartment with the **weakest** barrier, so the step to the
sealed distal endoneurium is a compartment-class transfer that runs **a fortiori**. The value is
unchanged; the grounds are not. (2) The only canine-measured opening is a **lesion** — its
therapeutic-timescale readout is Wallerian degeneration, over exactly report 207's 3-to-109-day
window. The perineurium stayed intact to tracer at four times the leakage threshold, **but this
module's first draft wrongly read the two seals as in series for a cell and withdrew the claim**:
PMID 32142802 assigns leukocyte influx to the endoneurial microvessels and interstitial flux to
the perineurium, and the vasa nervorum pierce the perineurium, so a blood-borne cell meets one
seal. The withdrawal *strengthens* finding (1), because that one seal is the endothelium PMID
8235811 measured impermeable to intravenous tracer. (3) The barrier is measured
**asymmetric**, so report 208's finding that `_decide_l6` prices the systemic direction now has a
canine measurement behind it: the predicate faces the direction the data refuse. The CSF direction
is **not** credited — that is the averaging report 129 was retracted for, and reports 107 and 126
bar the arms that would use it.

`sweep_systemic_baseline_engagement()` is **ROBUSTLY_OPEN at closed fraction 0.0** over 2002
log-uniform samples, with both stipulations declared. The one thing running the other way is
generality: PMID 14656677's breach is **non-autoimmune**, so report 215's conditional broadens from
autoimmune inflammation to barrier breach of any cause — a wider conditional on an unchanged,
unmeasured magnitude. Net direction: **HARDER**.

`binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the programme stays **NOT
DURABLE**. Seventeen exports; limits in `what_the_tracer_evidence_does_not_establish()` (twelve).

### Report 217 — trafficking is not permeability (`l6_trafficking_is_not_permeability`)

Reports 215 and 216 both ended on *an induced barrier opening is a precondition for a trafficking
arm*, with report 216 adding that the only canine-measured opening is a nerve lesion. **That
governing statement is withdrawn here.** Mononuclear leukocytes cross the blood–nerve barrier
paracellularly through **intact** electron-dense endoneurial microvascular junctions
(**PMID 27460017**, electron microscopy of AIDP patient sural nerve, plus in vivo CD11b blockade at
5 mg/kg after onset in sm-EAN), and the cytokine activation that raises that traffic more than
three-fold leaves **junctional adhesion molecule-A unchanged** (**PMID 22552879** — owned by report
197 since for its fold-change and its 59% / 64.2% blockade reductions, and unread for this). Entry
is **adhesion-receptor-driven**, so the absent barrier-modulation arm is **not** the binding
obstacle, and report 216's tracer asymmetry is explained rather than contradicted: a 67 kDa solute
needs an open junction and a cell does not.

**PMID 42851660** adds a requirement nothing prices: MHC class II on endoneurial endothelial cells
is *essential for disease onset* in sm-EAN (conditional knockout), implying a TCR-driven directional
cue. A CD19/CD20-directed construct does not obviously carry it, so report 215's shortened
cell-class transfer splits into **two transfers of unequal cost**.

Inverting report 203's p95 required reach (2.20%) through report 197's fold (3.0) leaves a required
**baseline** per-cycle engagement of **0.73%** (worst sampled corner 5.68%; report 210's figure
23.40%) — all unmeasured in every species. And the route's own defect decides the sweep: against
report 203's requirement it is **PARAMETER_SENSITIVE at 0.2877**, against report 210's it is
**ROBUSTLY_OPEN at 0.0**. *The conjunct's robustness depends on which of its own two requirement
figures is used*, which report 216 recorded as limit 9 and this module makes executable.

Direction of the finding: **EASIER** — the first of the 213–217 sequence that runs that way. None of
the three mechanism results is canine and the transfer runs favourable, so the claim is declared
`load_bearing=False`.

`binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the programme stays **NOT DURABLE**.
Seventeen exports; limits in `what_the_mechanism_does_not_establish()` (thirteen).

### Report 218 — the requirement reconciliation (`l6_requirement_reconciliation`)

Report 216 recorded, as its limit 9, that `binding_stratum_served` carries two requirement figures
in different units; report 217 showed the choice between them flips the robustness verdict and
declined to choose. **This report pays that debt.**

The figures are **one formula at two compositions**. Report 210's `REQUIRED_NERVE_ENGAGEMENT` is,
by its own comment, `guarded_bar / kill_per_day` for the tandem CD19/CD20 effector acting **alone**
— a continuous rate-scaling fraction with no cycle conversion and no cytotoxicity divisor. Report
203's `reach_required` is the **per-cycle** fraction a *second* effector must engage so that,
composed with report 197's arm, only the **residual** is covered. Three differences: composition,
currency, arm.

**Report 203's 36 composition corners run from 0.008315266882387626 to 0.5438826274373161 — the
whole bracket lies below report 210's 0.7021276595744682.** They are not in tension; they are
ordered, exactly as composition predicts. The 84.44× gap decomposes into a composition factor of
12.0992 and a currency factor (report 210's figure on report 203's daily, CIK-10:1 basis is
0.153264), with a residual of 18.43 reported rather than absorbed because the cycle conversion is
nonlinear.

**Which governs: the minimum.** The conjunct's own statement names the chemotherapeutic and
cellular-effector requirements as "two arms of a DISJUNCTION that ClosureConjunct cannot express",
and a disjunction is satisfied by its easiest disjunct. **Report 120's rule does not say otherwise:
it is a rule about the TARGET (the least accessible sub-population), and applying it across ARMS
would make every route's requirement the worst arm's.** Report 120 still governs the choice of
stratum.

Declared cost: the governing figure rests on report 197's arm, itself at **0.9002×** of the guarded
requirement at its worst E:T. Fourth finding: **`ARM_TABLE` gives the tandem effector `cns_access`
= 1.0 while the site record says `reached_systemically = False`** — report 208's contradiction at
its maximum, for the exact arm report 210 called inexpressible. Not repaired; repairing it is report
210's per-stratum `cns_access`, now needing a direction and a transport mode too.

The deciding sweep's closed fraction rises **0.0534 → 0.7073**, both still PARAMETER_SENSITIVE. The
conjunct stays **UNMET** because its `met` is computed from structured booleans, not from this
comparison. L6 stays **PARTIAL**, the programme stays **NOT DURABLE**. Grade **DERIVED**; 21
exports; limits in `what_the_requirement_reconciliation_does_not_establish()` (eleven).

### Report 219 — the binding stratum's boolean is ill-typed, and the gap is one cell of sixteen

`l6_access_is_mode_resolved` builds report 210's named-not-built repair with the two axes reports
216 and 217 added: reach into L6 is a **sixteen-cell** function of **(stratum × direction ×
transport mode)** — four strata read from `L6_SUBCOMPARTMENTS`, two directions (because report 216
measured the canine blood–nerve barrier **asymmetric**, PMID 8235811), two modes (because report 217
showed a solute partitions and a leukocyte transmigrates across **intact** junctions, PMID 27460017).
Every cell names an owner; no cell carries a numeric value.

**The typing finding.** A boolean holds two states; the table needs **five**. The binding stratum's
`reached_systemically = False` resolves into a canine-**MEASURED** nil for a solute and
**`EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED`** for a trafficking leukocyte — existence from report
215's three canine series (PMIDs 27743643, 12102209, 12243475), mechanism from report 217, magnitude
from nobody. The boolean was reporting an **unpriced** route as a **measured nil**.

**Report 218's contradiction dissolves.** `cns_access = 1.0` is true of the CSF-facing cells; the
`False` is true of the nerve/from-blood/**solute** cell. Two true statements about different cells,
read as two answers because the table had been collapsed to a scalar. Report 208's
predicate-versus-field defect at its maximum, with the general form of its repair. **Neither number
was about the deciding cell.**

**The gap, named.** Fifteen cells are settled; the conjunct turns on (peripheral nerve, from blood,
cellular diapedesis), which report 218's governing composition would serve at **0.83% per cycle**
(0.008315266882387626, read from its owner). The deciding sweep re-run on the resolved cell is
**PARAMETER_SENSITIVE at 0.707293**, identical to report 218's — a consistency check, not new
evidence.

**Negative result (first-class).** The physiological decomposition of that magnitude —
`Q_nerve × C_effector × E_extraction / N_target` — has **three unowned inputs**, one of them the
denominator **report 140 searched for and formally refused** (a per-field count is a property of the
microscope, not the tissue; `USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY`). A product of three swept
unknowns at a joint corner is report 197's named defect class, so the model **can be written and
cannot be believed**. The *avenue* closes, not the cell: one measured engagement fraction, in any
species, with a stated direction, serves it without any of the three.

**A correction carried.** An earlier "zero PubMed hits" statement about canine peripheral-nerve blood
flow is withdrawn and weakened: records exist (PMIDs 7884244, 17969427) and none carries a flow rate.
The absence is of a **quantity**, not a literature.

Report 187's stale-claim scan fired on this module's own docstring (two candidates: *peripheral
nerve*, *blood–nerve barrier*). Both are **hand-triaged** — SIBLING ON THE SAME OPEN PROBLEM and
INCIDENTAL MENTION — rather than edited out, since tuning a candidate away is what that audit
exists to prevent. Coverage: 13 candidates, 13 entries, 0 unmatched, 0 assertions rewritten.

Grade **DERIVED**; 20 exports; limits in `what_the_mode_resolution_does_not_establish()` (twelve).
`binding_stratum_served` stays **UNMET** — `met` reads structured booleans and resolving what they
mean does not change what they return. L6 stays **PARTIAL**; the programme stays **NOT DURABLE**.
Direction of the finding: **NEITHER**.

### Report 220 — the barrier conjunct's 7.05% shortfall was an assumed ceiling, and the quantity is measured

`l6_measured_brain_equilibration` answers the one lever L6's `barrier` conjunct names for itself.
Inverting its requirement into a time: the conjunct is met **iff** the brain equilibration time
constant is **≤ 49.05 min**. The owned bound is **60 min**, documented by `cns_kinetics` as
**ASSUMED** — and after report 178 it was the bracket's only remaining width and the one quantity in
the chain with no measurement behind it.

**The measurement.** PMID 810575 (Blasberg, Patlak & Fenstermacher, 1975), ventriculocisternal
perfusion in rhesus caudate nucleus: BCNU's brain **ECF–transcapillary exchange half-time is 0.8
min** (thiotepa 1.0), against **> 2 h** for hydroxyurea and methotrexate in the same preparation.
The slow controls rule out an assay floor (150-fold demonstrated range). The units are already the
package's own: `t½ = ln2·V/PS` ⇒ `τ = 1.154 min`.

**Argued by margin.** Breaking factor **42.5×**. A declared **tenfold adverse penalty** is applied
before sweeping; the bracket becomes **0.8919–0.9880** and the penalised pessimistic end clears
0.660 with 4.25× to spare. Sweep: **ROBUSTLY_CLOSED at 1.0** over 2002 samples. Three transfers are
named — species (not argued tight), agent (**conservative**: BCNU's figure bounds the more
lipophilic lomustine) and **direction of flux** (efflux measured, influx bounded; the one that could
run adverse, needing ~40-fold asymmetry to decide, declared as the module's single non-measured
load-bearing step).

**It does not close L6.** Report 208 scoped this conjunct to the intravascular/intraparenchymal
stratum, not the binding peripheral-nerve stratum whose barrier report 216 measured adversely.
Meeting it takes the unmet count from three to two; `_status_from_conjunction` is monotone downward,
so no barrier sweep can promote the route.

**And it is not wired, on purpose.** The route's bracket still returns 0.613447 and its sweep is
still PARAMETER_SENSITIVE at 0.8447. Wiring moves **6 test assertions** and **21 recorded
conclusions** across the 33 modules naming an unmet conjunct — a one-parameter re-blessing of
twenty-one findings, which is what report 199's gate exists to stop. Precedent: 178 found, 200 wired
after the predicate was fixed. **The wiring is the next act and it is an adjudication.**

Grade **TRANSFERRED** (favourable direction, all three transfers named, `transferred_value` 0.8,
`transferred_from` PMID 810575); 24 exports; limits in
`what_the_measured_equilibration_does_not_establish()` (thirteen). L6 stays **PARTIAL**; the
programme stays **NOT DURABLE**. Direction of the finding: **EASIER** — the second in this sequence.

### Report 221 — `l6_barrier_conjunct_wiring` (18 + 4 exports, 14 limits)

**The wiring, performed.** `_decide_l6`'s deciding sweep moved onto report 220's measured brain
equilibration time and the `barrier` conjunct moved `False → True` — against report 202's
**unchanged** guarded bar (0.099/day). Live state: sweep **ROBUSTLY_CLOSED at 1.0** (2002 samples),
conjuncts `barrier` **True** / `magnitude` False / `binding_stratum_served` False, route
**PARTIAL**, programme **NOT DURABLE**, `conjunction_holds` False.

**The result worth having.** Until now, every demonstration that a robustly-closed sweep cannot
promote a route with an unmet conjunct came from `audit_closure_guards`, which *constructs* a
decision to probe the refusal. The package had never carried a ROBUSTLY_CLOSED L6 sweep in live
code. It does now, and L6 is still PARTIAL: `_status_from_conjunction`'s monotone-downward gate
operating on a **live** met conjunct. Invariant 7 is enforced by construction here, not by
discipline.

**The adjudication.** `barrier_conjunct_mentions()` classifies every mention in the package:
**40 mentions, 11 modules** — 10 identifiers, 17 non-status, **13 status claims**. All 13 hand-
adjudicated with computed coverage (13/13, 0 unmatched, 0 ambiguous): **9 CORRECTED IN PLACE,
3 STANDS AS HISTORY, 1 STANDS AS CURRENT**. The collision guard fired once more during
registration (`why_this_does_not_close_l6`, owned by `l6_barrier_modulation`) — its 15th real
catch, in report 220.

**Two self-corrections, both recorded rather than quietly fixed.**
1. *Report 220's inventory* — "21 conclusions across 33 modules" was a grep's output, matching
   any line holding both *unmet* and *barrier*, including every such line of a module whose
   **name** contains "barrier". Neither figure counts anything;
   `report_220s_inventory_was_wrong()` publishes the replacement. The measurement and the 42.5×
   breaking factor are unaffected.
2. *This report's own census* — its scope was source prose. The suite held **12 stale assertions
   across 7 tests** plus **1 stale recorded constant** that **2 further tests** compare against;
   nine failing tests, found by **running the suite and by nothing else**, one of them surfacing
   only on a second run because a failed assertion masks those after it.
   `the_census_did_not_cover_the_test_suite()` computes the gap, and states plainly that the
   suite mentions the conjunct **less** often than the package (29 vs 40) — so the defect is
   **scope, not volume** — and that widening the census to `tests/` would still miss 7 of the 9,
   which never write the words on the stale line.

**A cost booked as a cost.** `ROUTE_SWEEP_TRANSITIONS['_decide_l6']` 1 → 0. Every route now sits
at zero, so `audit_route_sweeps` detects a boundary artefact **nowhere**. Report 202's act was
made recomputable instead of merely annotated: `l6_sweep_after_as_of_report_202` re-runs the
retired estimator against the bar report 202 raised and is still PARAMETER_SENSITIVE, beside a
live key reading ROBUSTLY_CLOSED.

Grade **DERIVED** (a wiring act, not a measurement), scope `stratum` 1.0, one stipulated input
inherited from report 220's flux-symmetry stipulation, tagged `self-correction`. L6 stays
**PARTIAL** on `magnitude` and `binding_stratum_served`. Direction of the finding: **NEITHER**.

### Report 222 — `l6_estimator_adjudication` (20 exports, 12 limits)

**The adjudication reports 205 and 208 declined.** L6's `barrier` and `magnitude` conjuncts are
**one inequality at two estimators** — computed on both sides, both reduce to **φ ≥ 0.66**, equal to
machine precision. The cohort rate plus the deficit `magnitude` asks for equals the guarded bar by
construction, so "meeting magnitude" and "reaching the guarded bar" are the same event. The forward
estimator (arm rate × report 220's measured penetration) reaches it at **1.3514×**, a surplus of
0.034784/day against the 0.029263/day asked.

**Why the backward estimator loses.** L6's own refutation test declares PMID 30022475's cohort
unable to adjudicate the modelled regimen by report 179's finding — which is why that test does not
fire on its finite median — and the `magnitude` conjunct then priced the route from that same
median. One cohort, two uses, opposite assumptions. Which goes is not a free choice: report 179's
reasoning is what keeps a finite median in a non-matching cohort from forcing L6 OPEN under report
034's Result 1, so **the requirement goes and the falsifier stays**. The defect lives between a
`refutation_test` and a `ClosureConjunct` of the *same* `RouteDecision` — one field pair over from
report 208's defect, and no detector compares those two objects either.

**A negative result, which is why the simulation was run.** Three of the eighteen dogs received
nothing beyond prednisone and their ranks are unreported. A log-normal fitted to the published
median and maximum, with the three placed at the shortest / at random / at the longest ranks, gives
treated-only medians of 232 / 171 / 125 days and guarded deficits of **0.0239 / 0.0292 / 0.0367 per
day**. **Every corner still shows a deficit**; the adverse corner widens it by 26%. The random
corner reproduces the live figure to better than a part in five hundred — the simulation's own
check. The fit's leftover statistic is a second result: the expected minimum of eighteen draws is
15.06 days against a published 1 day, a **15-fold misfit**, so the one-day survival is not a draw
from any family consistent with the other two statistics.

**And the estimator refuses a member of its own cohort.** `invert_median` refuses any survival below
**38.5 days** (`ln10·depth/bar`); the published range begins at **1 day**.

**What licensed an act two reports refused.** When 205 and 208 declined, the forward estimator's
pessimistic end was **0.0920/day, below** the guarded bar — merging would have discarded a reading
and changed nothing. It is now **0.1338/day**. Report 220's measurement is the new fact. Nothing is
relaxed: the inequality, the bar, `MARGIN_GUARD`, report 208's scope restriction and the refutation
test are unchanged; a duplicate is removed. Scope safety rests on PMID 30022475's **central**-nervous-
system inclusion criterion against a **peripheral** binding sub-compartment, declared as the weaker
thing it is because the paper reports no site distribution.

**Also corrected in place.** `l6_margin_guard_application.the_grade_bar_was_over_specified_too`
carried `the_conjunct_is_still_unmet: True` as a **hardcoded literal** — report 202's own true
finding, which became false with nothing reading it. It is now live, with
`the_conjunct_was_still_unmet_as_of_report_202` preserving the finding beside it, the same treatment
report 221 gave that module's sweep key.

Grade **DERIVED**, scope `stratum` 1.0, two stipulated inputs, tags `negative-result` and
`monte-carlo`. L6 conjuncts now **barrier True / magnitude True / binding_stratum_served False**;
route **PARTIAL**; programme **NOT DURABLE**. After this report the whole of L6's openness sits on
**one cell of report 219's sixteen**. Direction: **EASIER on one conjunct, NEITHER on the route.**

### Report 223 — `l6_endoneurial_migration_refutation` (21 exports, 11 limits)

**Report 219's strongest unexplored avenue, tested and refuted.** The `UNTESTED` cell — a
CSF-delivered cellular effector migrating into *distal* endoneurium — fails, and not for want of
data.

**The mechanism is the finding: a fascicle is a guide, not a compass.** Contact guidance makes the
walk one-dimensional, which this model *grants* because confinement raises arrival along the axis.
It does not supply **polarity**. Only a gradient does, and a diffusive chemokine gradient spans
`√(D/k)` = **0.36–3.53 mm** across half-lives from 15 min to 24 h, against a path of **150–250 mm**
— short by **42-fold**. The walk is undirected over more than 98% of its length.

**The arithmetic, at the corner favourable to the route.** The most generous *measured* leucocyte
motility (12 µm/min, 5 min persistence — lymph node, not dense connective tissue) gives
D = 0.5184 mm²/day and a 21-day RMS displacement of **4.67 mm**. Against 150 mm that is 32.1 σ and
ln(arrival) ≈ **−517**, against the **−4.79** report 218's governing 0.8315%/cycle demands: short by
**108× in the logarithm**, 300× at 250 mm. Meeting it needs D = 93.4 mm²/day — 180× — i.e. a cell
speed of **46.5 µm/min even granting an unbroken hour of persistence**, above any leucocyte ever
measured (neutrophils peak ~20–30). The sweep over the owned path-length bracket is **ROBUSTLY_OPEN
at 0.0**: the route fails at every point of its own parameter.

**Why the long path governs — the target, not the arm.** Report 120's rule applied as report 218
established it must be. The canine anatomy is heterogeneous: root-and-ganglion predominant in PMID
40702997 (reachable), but a single **femoral nerve** in PMID 21900543 and **nerve bundles in various
organs** in PMID 30129396 (not). The named taxonomy (PMID 27511313, 37 dogs, six patterns) records
peripheral nerve involvement as frequent without resolving proximal from distal, so **no
`stratum_fraction` is claimed**. A route that serves the proximal pattern and not the distal ones
does not serve the stratum.

**The pivot, named not hidden.** The refutation covers migration and diffusion, **not convection**.
A proximo-distal endoneurial bulk flow above **0.298 mm/h** carries a delivered cell the whole way
within one cycle and withdraws the refutation. That velocity is **unowned**, no value is asserted,
and it is deliberately not swept between invented bounds (report 197's defect class).

**Two side findings recorded rather than smoothed.** (i) The access table is **not** rewired, because
`ReachState` has no state for *refuted for two of three transport terms with the third unowned* —
report 219's own five-states-against-two lesson, one state short. (ii) The module caused
`duplicate_ownership` to go **14 → 15**, a **false positive** pairing a cm²/s diffusivity with a
per-division probability on a shared `1e-06` literal: the unit-within-dimension blindness report 178
named. The constant was **not** rewritten to hide it.

Grade **DERIVED**, scope `stratum` 1.0, three stipulated inputs (the last being convective flow
below the pivot, *not established*), tags `negative-result`, `avenue-closed`, `mechanism`. L6 stays
**PARTIAL** on `binding_stratum_served`; the programme stays **NOT DURABLE**. What remains of L6 is
now exactly two named things: the from-blood cellular cell's unowned magnitude, and this convective
velocity. Direction: **HARDER**.

Report 223's second side finding, added after the full suite ran: `kind_agreement_audit.constant_kinds`
types three of `l6_endoneurial_migration_refutation`'s constants and gets two of them wrong —
`CHEMOKINE_HALF_LIFE_HOURS` as `TIME_DAYS` (a time in HOURS: right dimension, wrong unit, which is
report 178's class exactly) and `CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY` as `RATE_PER_DAY` (an area per
time is not a rate; the pattern table matches the `_PER_DAY` suffix and cannot see the `mm^2`
numerator). The pinned count moves 284 -> 287. Unlike the `duplicate_ownership` false positive, this
one fails SILENTLY: `TIME_DAYS` and `RATE_PER_DAY` are a declared incompatible pair, so the mistype
suppresses a finding rather than adding one, and a future comparison of the diffusivity against a
genuine per-day rate would be reported as clean. Neither constant was renamed; the gap is in the
pattern table. Inventoried in `the_kind_inference_mistypes_two_of_these_constants()`.

Report 224 (l6_perfusion_owned_arrival, 33 exports, 11 limits) revisits report 219's refusal of the
physiological decomposition for L6's from-blood cellular cell. It is a CORRECTION OF FACT, inventoried
here: report 219 recorded three of four inputs as unowned, and two of them are canine measurements it
mislocated by searching for "canine endoneurial blood flow". PMID 7899983 (Hoy et al., Spine 1994)
measured spinal nerve-root regional blood flow with radioactive microspheres in eight Labradors at
4.4 +/- 0.5 mL/min/100 g (cord 10.4 +/- 1.0; root plasma volume 1.29 +/- 0.17 mL/100 g) and separately
concluded, from significantly greater albumin permeability, that the spinal nerve roots lie OUTSIDE
the blood-brain barrier. PMID 2607738 measured canine blood volume at 89.8 +/- 6.8 mL/kg (51Cr/59Fe
ratio) and 98.9 +/- 10.6 mL/kg (Evans blue) in the same dogs. PMID 3380903's distal canine saphenous
figure (0.06-0.16 mL/min/g DRY weight) is recorded and deliberately not converted, because its source
states no dry-to-wet ratio. Report 219's input table is corrected in place, with the original reason
preserved under why_it_was_recorded_unowned, and its refusal annotated superseded_at_report_224 while
its STANDARD is explicitly not withdrawn. Ownership 1-of-4 -> 3-of-4; the nerve's mass cancels and the
unowned degrees of freedom fall from three to ONE composite, E_extraction * tau_eff / N_target. At the
sphere-packing ceiling on target density (geometry, not a per-field count, so report 140's refusal is
not reopened), with distal perfusion taken two-fold adverse and diameter swept 6-20 um, the required
E * tau_eff is a median of 1.22 effector-days per target (p05 0.24, p95 10.26) and is impossible at the
identity ceiling in 0.70% of 20,000 draws -- so the refused denominator does not bind alone. Two guards
are recorded rather than left implicit: the module's own ROBUSTLY_CLOSED sweep tests ATTAINABILITY and
not closure and is wired into no RouteDecision, and KEPLER_PACKING_FRACTION is mistyped
POPULATION_FRACTION (count 287 -> 288), the third mistype in two reports and the first that is
semantic rather than dimensional, since both quantities are dimensionless. Nothing moves:
binding_stratum_served stays UNMET, L6 stays PARTIAL, the programme stays NOT DURABLE.

Report 224's full-suite run added two findings to its inventory. bound_enforcement_audit caught
SAPHENOUS_DRY_WEIGHT_FLOW_ML_PER_MIN_PER_G declared and never carried -- the first unenforced bound
since report 188 -- and it is fixed structurally by returning it from
the_measured_root_is_outside_the_barrier(), not by a rename (census 21 -> 24 declared, unenforced back
to 0). saturation_scan flagged required_extraction_days_per_target_cell at a plateau fraction of
0.7059; the function does not plateau, being strictly linear in body mass from 9.1e-17 to 9.1e-05, and
the flag is about the scan's ABSOLUTE 1e-9 plateau tolerance, beneath which that estimator's entire
range lies. Triaged LEGITIMATE (saturation_scan and triage_table both 10 -> 11); the estimator was NOT
rescaled to clear the detector. Across reports 223 and 224 this makes four detector misfires sharing
one cause: duplicate_ownership keys on a bare value, constant_kinds on a bare name (twice), and
saturation_scan on an absolute difference, and none carries the quantity's scale, dimension or
meaning. Two are false positives and two are latent false negatives. Inventoried in
the_four_misfires_share_one_cause(); nothing was tuned away.

A fifth finding against report 224's module was a TRUE POSITIVE. defect_class_audit's
unowned_rate_literals reported a bare 0.7059 -- the saturation scan's plateau fraction, transcribed
into the_fourth_detector_keys_on_an_absolute_scale_too itself. The figure is now read from the live
scan and the count is back to 1. Of five findings this module drew, four were about the detectors'
keys and one was about the code, and the one was fixed rather than triaged.

Report 225 (l6_served_is_not_reached, 12 exports, 6 limits) is a SAFETY FIX and is inventoried here
as one. binding_stratum_served, L6's one unmet conjunct, asked whether the binding stratum was SERVED
and computed `reached_intraventricularly or reached_systemically` -- delivery, not clearance. Report
224's measured canine nerve perfusion (PMID 7899983) makes the recorded delivery value false as a
delivery claim, and a probe verified that correcting that single boolean flipped binding_stratum_served
to met, L6 to CLOSED, the unmet set to empty and program_closure_summary() to DURABLE, with no guard,
audit or test in the way. The evidence cited for the boolean -- SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_
COMPARTMENT, two canine cases of therapy given and the compartment not cleared (PMIDs 40702997,
24419974, both with necropsy confirmation of residual disease) -- was always evidence about CLEARING.
SubCompartment now carries cleared_intraventricularly and cleared_systemically (True = evidence of
clearance, False = evidence against, None = no evidence held, which is an admission and not a weaker
False), __post_init__ refuses a compartment cleared by a route that does not reach it, is_served reads
the clearance booleans, and _decide_l6 reads is_served. The guarantee is structural: no change to any
delivery boolean can reach the conjunct, and a regression test patches each and both. The conjunct is
UNMET before and after, on better grounds -- not cleared rather than not reached, resting on two
experiments that were run. Deliberately NOT done: correcting reached_systemically itself (nine modules
and thirty-two test assertions read it), assigning clearance to the other three strata, widening the
two-case refutation to cellular effectors, building the arm dimension (fifth naming, first time it
costs a correctness guarantee), and adding the gate-semantics audit that would have caught this class.
No verdict moves: L6 stays PARTIAL, the programme stays NOT DURABLE.


Report 226 (l6_stratum_identity_is_declared, 12 exports, 7 limits) went to perform the one act report
225 deferred -- correcting reached_systemically on the peripheral-nerve stratum -- and REFUSES it, on
two grounds. First, report 224's own module states that its perfusion measurement says "nothing about
distal endoneurium, which has its own blood-nerve barrier": the measured root is the CSF-facing part,
and under report 120's rule the sealed part sets the requirement, so crediting the root is the
averaging report 129 was retracted for. Report 225's sentence above -- that report 224 "makes the
recorded delivery value false as a delivery claim" -- is therefore WITHDRAWN as an overstatement of
report 224; report 225's repair did not rest on it (a conjunct asking SERVED and computing REACHED is
a defect whatever the boolean's value) and stands unchanged. Second, ReachState's own docstring records
that this stratum's governing cell is EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED and that "a boolean holds
two of these": the honest value is neither True nor False, so flipping it would replace one misstatement
with another.

Going to make the correction exposed a second defect of report 225's shape, one level down.
binding_subcompartment() ranked accessibility by "not reached by either route" with depth as a tie-break
-- a proxy. Patching the nerve stratum's reached_systemically IN THE PARTITION and letting the selector
re-derive silently moves the binding sub-compartment to intravascular/intraparenchymal, and with it the
deciding cell of the sixteen-cell access table, because _nerve_stratum_name reads
binding_subcompartment().name. Every requirement reports 203, 218 and 224 computed -- the 0.8315%
per-cycle governing figure, the 1.22 effector-days composite -- is about the nerve and would have been
read against a different compartment with nerve-specific prose attached. This is report 133's defect
returning through a different door: 133 fixed a ranking that scored a barrier-limited compartment 0.0
on depth, and its replacement ranked on delivery booleans. Report 225's probe could not see it because
its method -- "replace the binding sub-compartment with one whose reached_systemically is True" --
replaces the compartment the selector has already chosen and so holds the selector fixed by
construction; 225's headline survives either way, because under the old met expression the swapped-in
compartment was itself reached_systemically=True.

The repair: SubCompartment declares access_limit in ACCESS_LIMITS = ("barrier", "depth", "none"),
worst first, with a MANDATORY access_limit_basis for every limit but "none", and binding_subcompartment
ranks on access_rank with depth breaking ties inside one limit. The nerve is barrier (report 216's
asymmetric canine blood-nerve barrier, report 223's refutation of CSF->distal endoneurium, PMID
30129396's bundles in various organs reached by no intrathecal route); the parenchymal stratum is depth
(the agent enters per PMID 36329600; the CSF-side limit is a 0.066-1.14 mm diffusion length against a
centimetre-scale compartment). A limit is a property of anatomy and not of an arm, so no delivery
correction can reorder the partition, and report 224 SUPPORTS the barrier limit rather than undermining
it: the compartment is measurably perfused and still not cleared. Stability is demonstrated, not
asserted, by the_binding_stratum_is_stable_under_the_correction(), with a test sweeping all four
combinations of the two delivery booleans. Report 225's clearance evidence moved out of a source
comment into a mandatory clearance_evidence field; and the intravascular/intraparenchymal stratum now
carries reports 122 and 123 as the clearance evidence they always were (cleared_systemically=False,
TRANSFERRED mouse->dog, direction stated), so a future reordering meets a False on evidence rather
than a None on absence. which_strata_carry_clearance_evidence() now reads each stratum's own record
instead of restating it, which is why its "the only one" wording could go stale. NO ROUTE MOVES: L6
stays PARTIAL on the same unmet conjunct, the programme stays NOT DURABLE, and L6's two unowned
quantities are still exactly the two reports 223 and 224 named.

Report 227 (l6_a_protein_tracer_is_not_a_solute, 21 exports, 8 limits) retypes a LOAD-BEARING cell
of the sixteen-cell access table on NEW CANINE EVIDENCE. The cell (peripheral nerve, from blood,
solute partition/diffusion) read NOT_REACHED, canine-MEASURED, on PMID 8235811 -- an intravenous
PROTEIN tracer absent from dog endoneurial space -- and the module stated it as "For a solute it is
canine-MEASURED". A 40-70 kDa protein crosses an endothelium paracellularly or not at all; a tight
junction that excludes it does not type an 854 Da lipophilic transcellular permeant. This is the
FIRST DEMONSTRATED INSTANCE of report 208's molecule-class transfer on a cell that types a route.

The refutation is canine and histological, not transferred: PMID 1850399 (Hamilton et al., J Am Vet
Med Assoc 198(4):635-8, 1991) reports that a Golden Retriever with mycosis fungoides -- a cutaneous
T-cell lymphoma, so a lymphoid malignancy on a vincristine-containing protocol -- given 16 weekly
vincristine injections developed peripheral neuropathy with EMG denervation, depressed motor nerve
conduction velocity and SEVERE NERVE FIBRE DEGENERATION on COMMON PERONEAL NERVE BIOPSY, reversing
after 2.5 months off drug. The common peroneal is a distal limb nerve behind the blood-nerve
barrier -- the sub-compartment report 223 computed unreachable from CSF and report 224 priced at
1.22 effector-days. A drug cannot degenerate axons it does not reach.

The magnitude at the same barrier is measured in rat (PMID 38331886, Hu et al., Fluids Barriers CNS
21(1):13, 2024): paclitaxel Kp,uu at sciatic nerve and DRG is approximately 4.4, read by its source
as ACTIVE INFLUX at the blood-nerve and blood-DRG barriers, against 0.00074-0.12 at the blood-brain
and blood-spinal-cord barriers for paclitaxel, vincristine, methotrexate and nilotinib -- a
peripheral-to-central exposure ratio of 37 to 5946 fold. Vincristine remains efflux-dominated at
the blood-nerve barrier but with PNS exposure "substantially higher" than CNS. Because Kp,uu is a
ratio of UNBOUND concentrations on both sides, the unowned canine plasma free fraction cancels and
NO FACTOR IS SWEPT -- deliberately, since a sweep over an unowned free fraction until a corner
cleared would be report 197's defect. Two numbers in that source (0.55, 0.41) are label-ambiguous
between the tissue and intracellular ratios and are recorded UNUSED rather than read in the
direction that would suit.

Report 126's corollary L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM requires an arm "whose reach is not a
geometry". A carrier-mediated influx transporter on the compartment's own capillary endothelium is
exactly that -- a perfusion-limited process at every capillary of a compartment whose perfusion
report 224 owns. The corollary is NOT refuted in general; this is its third scoped exemption, after
report 203's circulating cellular effector and 206's self-amplifying one, and the first for a
solute. Canine taxane administrability is owned (MTD 120 mg/m^2 IV nanoparticulate in 3 normal dogs,
PMID 22072863, with C_max 319-4531 ng/mL, AUC 285-1316 ng*h/mL, t1/2 9.9-203.4 h carried as ranges;
MTD 90 mg/m^2 oral with the P-gp inhibitor encequidar in 19 tumour-bearing dogs, PMID 40010801).
ACTIVITY IS NOT OWNED: neither study reports lymphoma response, and no kill rate is derived from a
dose ceiling.

The direction of the error is recorded plainly: the mistyping made L6 look MORE sealed than the
evidence supports -- conservatism in the wrong direction. Both constants this report adds to the
kind table are typed WRONG: CANINE_TAXANE_HALF_LIFE_HOURS -> TIME_DAYS (right dimension, wrong
unit; report 178's gap, fourth instance; a false NEGATIVE because TIME_DAYS/RATE_PER_DAY are a
declared incompatible pair) and THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION -> POPULATION_FRACTION, a new
shape in which a PROSE STRING is given a kind because `_fraction` matched the last word of a
sentence used as a constant name -- no dimensionless-kind table fixes that; the inference must
check that a constant holds a number. Neither was renamed. The staleness triage gained the verdict
QUOTED TO BE REFUTED, because a module written to refute a superseded claim must quote it and the
scan cannot tell an assertion from its quotation; coverage is restored at 14/14.

NO ROUTE CLOSES. The deciding cell is the CELLULAR one and is untouched; the conjunct asks for
CLEARANCE and arrival is not clearance. What changed: the solute route into the binding stratum is
PRICEABLE FOR THE FIRST TIME, having been barred a priori by a mistyped cell and by report 126's
corollary. The one quantity now needed is a canine lymphoma kill rate for a taxane arm against the
0.099/day guarded bar. L6 stays PARTIAL, the programme stays NOT DURABLE.

## Report 228 — no dog failed only in the nerve

Report 227 left one question: why did lomustine with irradiation fail in PMID 24419974? Reading the
whole canine neurolymphomatosis literature in full -- five canine papers, two excluded with reasons
from the seven PubMed indexes -- answers it only in the negative. The literature holds **two treated
dogs**. PMID 24419974's regimen failed against bulk disease in liver, pancreas, kidneys *and* a
large caudal thoracic mass: it failed EVERYWHERE, and a regimen that fails everywhere discriminates
nothing, because there is no compartment in which it worked. PMID 40702997's regimen is NOT NAMED by
its report and its CSF pleocytosis went from marked to MILD -- an improvement in the one compartment
measured. **Zero compartment-specific failures.** A sanctuary is DIFFERENTIAL failure, and the
observation that would establish one here has never been made in a dog.

The absence is uninformative twice over. Underpowered: at two treated dogs, a sanctuary acting in
half of all treated animals is missed a quarter of the time; 9/5/3/2 treated dogs are needed for 95%
confidence at stipulated per-dog rates of 0.3/0.5/0.7/0.9 (no rate is owned; the table spans the
range to show the conclusion is rate-independent). And ascertained on death: every report is
necropsy-confirmed, so a dog whose nerve compartment CLEARED generates no report at all. The
literature is conditioned on the outcome. Underpowering is fixed by more cases; ascertainment is
not.

`cleared_systemically` stays False -- PMID 24419974 is a real negative outcome and the boolean
records it -- and only the recorded EVIDENCE is narrowed, to what the two cases actually support.
Narrowing a refusal is not promoting it. The stratum's existence is untouched (five independent
canine reports across both lineages plus a 37-dog necropsy cohort); its CHARACTER is now explicitly
**UNDETERMINED**, with three live readings the census cannot separate: a true sanctuary, an
inadequate regimen, or an L5/L8 route expressed in a particular anatomy. `constants_with_an_
inferable_kind` moved 290 -> 292 and for the first time in three reports both new types are CORRECT;
one is a two-tuple bracket typed with a scalar kind, which is the latent gap report 227 named rather
than a new mistype.

NO ROUTE CLOSES, AND NONE OPENS. UNDETERMINED is not CLOSED: absence of a sanctuary demonstration is
not a demonstration of service. `binding_stratum_served` stays unmet, L6 stays PARTIAL, the
programme stays NOT DURABLE. The study the route needs is the one PMID 27511313 asks for in its own
last line -- a prospective cohort with per-compartment response assessment in treated dogs. Nothing
computational substitutes for it: the missing thing is an observation, not a magnitude.

## Report 229 — the intracellular step is owned for the wrong cell

Report 227 recorded 0.55 and 0.41 from PMID 38331886 as label-ambiguous, declined to use them,
and said only the source's figures or an author correction could settle the reading. **That is
withdrawn.** The same paper settles it in prose one paragraph earlier: "the entry of these two
drugs into SN parenchymal cells was limited, reflected by K_p,uu,cell,SN < 1". The reading is
INTRACELLULAR; report 227 had the full text and did not read far enough. The caution was right,
only the stated resolution condition was wrong, and report 227's field is kept verbatim and
labelled rather than edited away.

Resolving it runs ADVERSE to the route, twice. First, tubulin is intracellular, so the
enrichment is the PRODUCT of two barriers in series: 4.4 (active influx at the blood-nerve
barrier) x 0.55 (a 1.8-fold loss at the parenchymal cell membrane) = **2.42**, not the 4.4
report 227 reported. At the dorsal root ganglion the product is 6.16 -- a 2.5-fold spread
between two PNS sub-sites that report 226's partition does not distinguish, because it names
"peripheral nerve". Second, and decisively, K_p,uu,cell,SN was measured on NERVE PARENCHYMAL
CELLS, and the source itself attributes the between-tissue spread to neuron number and
beta-tubulin expression. The target of a lymphoma arm in the endoneurium is an infiltrating
lymphoma cell, which shares the interstitium with Schwann cells and nothing else. That is
**cell-type class**, the EIGHTH transfer class (endpoint 193, arm 197, regimen 205, quantity
207, molecule 208, compartment 209, objection 213, cell type 229) -- report 227's instance was
molecule-class on a cell that TYPES a route; this is the same failure on the quantity that
would PRICE one. All eight were found by reading and none has a detector.

A third finding from the same reading, independent of both: the source states that active
efflux dominated vincristine's transport at the blood-DRG and blood-nerve barriers, with
K_p,uu,cell,SN = 0.41. **Vincristine is in the CHOP backbone this programme prices.** The two
microtubule agents behave oppositely at the same barrier despite a shared target. That is a
named mechanism for why the backbone's own microtubule arm does not serve this stratum, and it
is a statement about the ARM and not the anatomy -- it neither makes the stratum a sanctuary
nor resolves report 228's UNDETERMINED. It does say the agent worth pricing here is the
influx-dominated one, which is not the one in the protocol.

Report 228's limit 5 is answered negatively: reports 122 and 123 are prospective murine
orthotopic experiments with a planned endpoint, not a death-conditioned case series, so the
ascertainment weakness does not transfer. Run and found nothing; recorded as a negative result.

NO ROUTE CLOSES AND NONE OPENS. The solute route is still unpriced and the REASON CHANGED:
report 227 said the missing quantity was a canine lymphoma kill rate for a taxane arm; it is
instead the intracellular factor, owned for the wrong cell type and owned in no species for the
right one. What would own it is an unbound intracellular-to-interstitial ratio for a taxane in
a canine lymphoma cell -- CLBL-1 or CL-1. binding_stratum_served stays unmet, L6 stays PARTIAL,
the programme stays NOT DURABLE.

## Report 230 — access is robustly sufficient, and that is the problem

This report attempted to CLOSE binding_stratum_served by simulation over the quantities report
229 found unowned, and failed. No exposure-response model was fitted: all seven ARM_TABLE arms are
priced by class allocation, measured depletion rate or bracketed transfer, never from an IC50
through a PD model, and the package already calls reading a potency as a rate "a units error
dressed as evidence". What was used is a PARAMETER-FREE inequality -- for any monotone
non-decreasing exposure-response, phi_nerve >= 1 implies k_nerve >= k_systemic -- which removes all
three unowned quantities from the argument and assumes less than the linearity
required_penetration already makes. required_penetration is deliberately not used to scale a
SURPLUS, because linear scaling is conservative only in the deficit regime it was written for.

Sweeping the unowned intracellular factor over the full cross-cell-type span PMID 38331886 measures
(0.41 to 11.0) returns ROBUSTLY_CLOSED at closed_fraction 1.0, with a breakeven of 0.2273 lying
1.8-fold below the lowest value that source measured for any drug in any tissue. **Access to the
binding stratum is robust.** That inverts the route's explanation: a sanctuary reading requires
that the arm not reach the compartment, and it reaches it with a surplus, so PMID 24419974's
failure is likelier pharmacodynamic or niche-mediated -- L5 or L8 -- than geometric. Weight moves
off the first branch of report 228's three-way onto the other two, on an owned quantity rather than
on an absence. The three-way is not resolved, and relocating the stratum would not close it: L5 and
L8 are closed WITH SCOPE and neither scope has been shown to reach the endoneurium.

NO ROUTE CLOSES, AND THE ARCHITECTURE IS WHY. binding_stratum_served reads the CLEARANCE booleans
because report 225 rewired it there after verifying that correcting one DELIVERY boolean would flip
L6 to CLOSED and the whole programme to DURABLE -- "a correction of fact would have manufactured a
durability verdict, which invariant 7 forbids". Everything this report establishes is delivery and
exposure, so the conjunct is wired so that exactly this class of finding cannot move it. That
wiring is correct: access being sufficient is not evidence the compartment was cleared. The
attempt's refusal is recorded rather than worked around.

Two arithmetic findings fall out. required_penetration at the backbone floor is exactly 1.0 because
the floor and the UNGUARDED bar are the same number; against the GUARDED bar it is 1.1, so no
penetration suffices there. And the two helpers disagree on which bar applies -- required_penetration
defaults to 0.090/day while guard_consistency_audit lists L6 as applying the 10% guard -- which
nothing in the package compares. Over the backbone sweep the nerve clears the guarded bar on 90.16%
of samples and fails only where the systemic programme fails everywhere, so the nerve is not the
binding constraint; the systemic floor is. The 90.16% is a sensitivity and NOT a probability of
durability. L6 stays PARTIAL, the programme stays NOT DURABLE.

## Report 231 — the gate has been applied once

After five consecutive reports failed to close L6's last conjunct, this one stopped attacking the
conjunct and audited the GATE. An AST pass over lymphoma_closure_program's own _decide_* functions,
cross-checked against decide_all_routes(), finds three classes. L1 and L2 are closed by
IRRELEVANCE -- L1's backbone moiety is not a P-gp substrate at all, L2 asks whether losing CD20
confers any advantage against an antigen-independent kill -- so there is no magnitude to bound and
no gate is proposed. L3, L4, L5, L7, L8, L9 and L10 are closed by a SWEEP, the same kind of
magnitude argument L6 is subject to, and carry ZERO ClosureConjunct objects between them. L6 alone
is passed through _status_from_conjunction, and that gate is what produces its PARTIAL.

**Eight routes rest on a magnitude argument, exactly one has been gated, and it is precisely the
one route that is not CLOSED.** The nine-closed headline therefore reports audit resolution at
least as much as evidence. The claim is bounded both ways: the split is UNTESTED at the resolution
that produced it, not shown to be wrong.

_status_from_conjunction is monotone downward, verified by exercising it (CLOSED + one unmet ->
PARTIAL; OPEN + all met -> OPEN) with objects named synthetic_*. So gating the other seven can only
lower them: the audit this report calls for can make the programme LESS durable and cannot make it
more, which is why proposing it is not an attempt to manufacture a verdict. And the verdict is
already NOT DURABLE on a conjunction holding one PARTIAL, which no other adjudication can lift.
**NOT DURABLE is robust under this audit; nine closed is not.**

The package said a version of this about itself first: binding_stratum_served's own comment records
that the evidence closing L4, L5, L7, L8 and L10 is Grade.TRANSFERRED and that demanding a
canine-measured rate at L6 "would hold L6 to a standard five of the nine closed routes do not
meet". Report 231 confirms that structurally and finds the asymmetry is WIDER: the issue is not
grade, it is that no conjunct gate was ever applied to those routes at all.

NO ROUTE MOVES AND NO CONJUNCT IS DECLARED. Seven candidates are proposed, one per ungated route,
each with its adjudicating evidence and each marked declared=False -- declaring a requirement
without evidence would invent a gap, and under a monotone-downward gate an invented conjunct
silently costs a route standing it may deserve. The remedy direction is to RAISE the seven to L6's
standard, never to lower L6 to theirs, which would be promoting an open route. Report 231 does not
justify L6's gate either: the gate may be right and the siblings under-audited, or L6's third
conjunct may itself be miscalibrated, and this audit cannot distinguish those. L6 stays PARTIAL,
the programme stays NOT DURABLE.

## Report 232 — two arm registries

**Report 231 is partly retracted here.** It claimed the nine-closed split reports audit resolution
as much as evidence, and said it had not justified L6's gate. ORTHOGONALITY_TABLE asks whether the
phagocytic arm USES the machinery each escape acts on -- True means VULNERABLE -- and report 231's
author read it backwards. Exactly one row is True and it is L6: the arm carries cns_access = 0.002,
priced at the caninised anti-CD20 mAb's measured barrier penetration, and L6_IS_NOT_CLOSED states
it "cannot answer a route about a compartment it does not enter", concluding "The route remains
PARTIAL". The gate sits on L6 because L6 is the one route the rescuing arm cannot reach -- the
taxonomy working, not audit asymmetry. Report 231's structural counts stand; its inference is
withdrawn. Second self-correction in three reports.

What survives is a real bookkeeping defect. **The arm that closes L5, L7 and L10 is absent from
program_simulation.ARM_TABLE**, living instead in cd47_phagocytic_arm at a net clearance floor of
0.3289/day -- 1.22x the best tabled arm and ABOVE the whole BACKBONE_KILL_SWEEP ceiling of 0.270.
The two registries are disjoint; no arm is in both; no single place lists the programme's arms.
Every ARM_TABLE-derived computation silently omits it, the backbone sweep cannot represent it even
at its best endpoint, and **report 230's own sweep therefore described a seven-arm backbone** --
this author's error, two reports ago.

The gap hides the parameter that explains both halves of the verdict: cns_access = 0.002 is why the
arm closes nine axes outside a sanctuary and fails the tenth inside one. With the arm absent,
state_kill_per_day can express neither the full rate nor the 500-fold discount. Adding it would
reprice every route and every disease and is named rather than done.

NO ROUTE MOVES AND NONE OPENS. An arm missing from a simulation table is bookkeeping; the three
closures rest on the arm's own bracket. L6 stays PARTIAL, the programme stays NOT DURABLE.

## Report 233 — the refusal is sourced to a forbidden model

Report 232 named the next act: find an arm whose reach is not a geometry. The anatomical lead was
run first and **recorded as a negative**. The blood-nerve barrier is not uniform within report
226's "peripheral nerve" stratum -- ganglionic endoneurial capillaries are fenestrated with open
interendothelial junctions while nerve-trunk capillaries are not (PMID 1960538, rat; corroborated
by PMIDs 1755289, 1802126, 7310468). It cannot close L6 for a structural reason: report 120's
least-accessible-sub-population rule and report 159's minimum-region form mean that splitting the
stratum RELOCATES the binding sub-site, and `binding_subcompartment()` selects the worst
`access_rank`, so the split preserves `access_limit="barrier"` at the new minimum. Finding one open
site does not answer a minimum-over-sites requirement.

The audit then turned on the MODEL the refusal is computed in.
`l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM` forbids `phi * kill` for a
blockade arm, estimates the artefact at 60-130x, and ends "this module does not patch the type --
it records that **the refusal must not come from there**". Four live consumers compute that product
anyway, the last of them being `orthogonal_arm_closure.L6_IS_NOT_CLOSED`, which refuses the route on
`cns_access = 0.002`, and report 232 pinned that coefficient as THE blocking quantity. A stated
prohibition with no enforcement, governing the one route that is not closed -- report 232's defect
class one layer deeper.

**The K_D the package flagged as unmeasured is in the arm's own source paper.** PMID 27856424 --
already named by `cd47_phagocytic_arm` as the arm's source -- reports CV1-hIgG4 antagonising
**canine** CD47 against labelled **canine** SIRPalpha with an **IC50 of 2.92 nM (405.2 ng/mL)** and
binding it with an **EC50 of 741 pM (56.33 ng/mL)**, Hu5F9-G4 giving no appreciable blockade at
10 ug/mL. Canine target, canine competitor, same construct, same paper: not a transfer, invariant 2
not engaged. Inventoried here as the source of every affinity and dose figure in the new module.

Instantiating the sanctioned occupancy model: the required retention of 0.30097 inverts to
**174.457 ng/mL in the endoneurium**, i.e. **87.229 ug/mL systemically**, met at the paper's own
**250 ug/mouse/day** dose for any volume of distribution below a breakeven of **2.866 mL**. The
reference occupancy is >= 0.9763 across the whole adversarial span, so treating it as saturated is
a consequence rather than an assumption. The linear model prices the arm at 0.000658/day,
**150.483-fold short**; the occupancy model gives **0.5524 at plasma volume, 1.8-fold ABOVE the
requirement**. The prohibition's own "60-130x" is confirmed and sharpened to 150.5x here.

The sweep over the one unowned quantity is reported as it came out: **PARAMETER_SENSITIVE at
0.6533** over plasma-volume-to-extracellular-fluid, **0.3816** over an adversarial span reaching
total body water. The breakeven lies INSIDE the admissible span. Daily dosing accumulates above
single-dose exposure and would help; the canine half-life is unowned, so that direction is named
and NOT banked (report 197's defect). The source's two unit pairs imply 138.767 and 76.019 kDa, a
1.825-fold disagreement; every figure is computed in mass units, which the inconsistency does not
touch.

**IT DOES NOT CLOSE L6, AND ALL THREE REASONS ARE ADMISSIBLE.** `binding_stratum_served` reads the
CLEARANCE booleans by report 225's deliberate wiring and this is a delivery finding;
`THE_DEFICIT_IS_A_SURFACE_SIGNAL` records that blockade still needs a prophagocytic accelerator,
which nothing here supplies; and `ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY` records a finite median
with no censored survivor, refused by report 034's rule.

Report 232's blocking quantity is **corrected**: the blocker is not access. Its structural count --
the two registries are disjoint and the arm closing L5, L7 and L10 is absent from `ARM_TABLE` --
is a fact about the code and stands. L6's conclusion was right and its stated reason was not. Third
self-correction in four reports.

L6 STAYS PARTIAL ON ONE UNMET CONJUNCT. THE PROGRAMME STAYS NOT DURABLE.

## Report 234 — the second horn rests on the forbidden model

Report 233 found L6's refusal rests on three admissible grounds once the forbidden linear model is
set aside. This report answers exactly one of them, and does it by auditing the sharpest statement
the package has made about L6.

`l6_marking_independence` states L6's refusal as a **two-horn dilemma** -- "in-situ marking that
reaches the endoneurium shares a single suppressible node, and marking independent of that node
cannot be delivered there" -- and names the second horn's subject as "an exogenous opsonin",
report 133's unmet term. **"Cannot be delivered there" is `cns_access = 0.002`**, carried on the
`caninized anti-CD20 mAb` row of `ARM_TABLE` (verified identical to the blockade arm's) and applied
through the linear `phi * kill` product the package forbids. An opsonin is a **saturating binder**:
antibody-dependent phagocytosis tracks fractional antigen occupancy, because what the Fc receptors
read is surface IgG density per cell. The prohibition's reasoning -- "the drug arrives dilute but
the target is still occupied" -- applies verbatim; its premise is the binder's saturation, not its
mechanism.

**The first horn is untouched.** The eIF2alpha ceiling stands entirely and no kill credit is taken
against it; an exogenous opsonin is eIF2alpha-independent by construction, which is why the module
put it on the second horn. What changes is that the second horn stops being a refusal and becomes a
sweep. A dilemma with one horn open is not a dilemma, and neither horn becomes passable.

**The accelerator the deficit names already has a priced row.** `PROPHAGOCYTIC_PARTNERS` lists
three partners and prices none, because "a priming partner changes a SURFACE SIGNAL and kills
nothing, so it has no row in an ARM_TABLE whose every entry is a kill rate per day". An opsonising
antibody is the one candidate that defeats that reason -- it kills (PMID 38662527, the basis of the
0.099/day row) **and** supplies the Fc signal -- and it is absent from the list.

**The mechanism is a conjunction and the operator is a sum.** PMID 27856424 measures monomeric CV1
as "not sufficient to induce phagocytosis by itself" and CV1 and 1E4 alone as "unable to elicit
significant phagocytosis", with the combination significantly greater than either. Retention is
therefore a PRODUCT of occupancy ratios: CD47 side 0.5532594 at plasma volume, required total
0.3009661, so the CD20 side must supply **0.5439873**, i.e. a systemic free concentration exceeding
the canine CD20 K_D by **594.27-fold**. `cns_delivered_rate` instead sums, giving 0.000856/day --
**115.7-fold short**. With both single-agent effects measured at not significant, that sum is
qualitatively wrong rather than pessimistic, and wrong in the direction that refuses L6.

**The model error compounds per antibody arm**: 150.5x for one arm (report 233), **131,742x** for a
two-antibody conjunction (linear 4e-06 against occupancy 0.5270 at a 10,000-fold multiple). The arm
count of the very combination the deficit calls for is what makes the artefact largest.

The sweep over the one unowned quantity -- the CD20 concentration-to-K_D multiple, which the source
gives only in a supplementary panel and which is therefore NOT taken -- is **PARAMETER_SENSITIVE at
0.5619** over 10 to 1e5, with the breakeven INSIDE the span. A refusal is replaced by a
parameter-sensitive sweep: a weaker object than a closure.

**Scope-corrects `l6_priming_term`.** Its additivity defence presupposes "two independent arms that
EACH KILL SOMETHING"; for this pair both single agents are measured inert and the combination cured
10 of 10, so Bliss independence predicts approximately zero and the comparison DOES distinguish.
Scope, not fact: no arithmetic is disturbed, no Bliss excess is claimed, and the zero-Bliss stance
remains right for the DAMP partner it was written about.

Inventoried source: **PMID 27856424** for the combination result (no gross tumour by day 21; 17/20
single-agent animals progressed by day 60; **10/10 alive and disease-free at day 68**, a CENSORED
shape satisfying report 034 -- but SUBCUTANEOUS, not in-compartment) and for both single agents'
in-vitro inertness.

**ONE OF REPORT 233'S THREE GROUNDS IS ANSWERED.** Ground 1 (clearance wiring) is untouched and
correctly so; ground 3 (no in-compartment censored rate) is untouched. L6 STAYS PARTIAL ON ONE
UNMET CONJUNCT. THE PROGRAMME STAYS NOT DURABLE.

**Self-correction of report 233, applied in the same commit.** `l6_measured_blockade_constant`
(report 152) already owns every constant report 233 declared -- CANINE_BLOCKADE_IC50_NM (2.92),
IC50_MASS_NG_PER_ML (405.2), CANINE_BINDING_EC50_NM (0.741), EC50_MASS_NG_PER_ML (56.33),
MURINE_DAILY_DOSE_UG (250.0) -- already records the 1.8254-fold molar-mass discrepancy, already
gives the Cheng-Prusoff argument, and already converts the IC50 through C/(C+IC50). Its opening
line is "Eighteen reports asserted the absence of a number that was in the paper they all cite";
report 233's first draft was the NINETEENTH. Withdrawn: that the constant was unowned, and that the
discrepancy was recorded here. Standing: the prohibition-enforcement defect, the unwired diagnostic
(report 220's class), the 2.866 mL breakeven and the 150.483-fold artefact. Repair: all five
constants are now aliases reading from report 152's owner, with every value byte-identical.

Two guards missed it. The registration collision guard compares __all__ NAMES, not VALUES, so two
different names for one measured quantity did not collide; and defect_class_audit's
duplicate_ownership count stayed at 15, because it does not compare numeric values across modules. A
value-based duplicate-ownership detector is named and not built. One guard DID fire correctly:
l6_refutation_not_requirement's converse detector caught this report's author adding two sites that
carried report 034's refutation test as its converse. Both were rewritten in the refutation form,
the count returned to 16, and nothing was repinned.

## Report 235 -- the opsonin's canine affinity is measured, and the schedule decides

Report 234 left the CD20 factor of L6's conjunction swept over an invented span (a multiple of 10
to 1e5, PARAMETER_SENSITIVE at 0.5619) and recorded that the affinity "is given only in a
supplementary panel. No number is taken." It was reading PMID 27856424, the CD47 paper. **A canine
anti-CD20 dissociation constant is published as a primary result**: PMID 40577406 measures
4E1-7-B_f against canine CD20 at **4.2 +/- 2.6 nM** by flow cytometry, an obinutuzumab biosimilar
at 17.42 +/- 1.76 nM in the same assay, and reports that rituximab's K_D **could not be
calculated** because the binding is too weak -- which is the mechanistic content of the
repository's standing categorical claim about rituximab and canine CD20.

Two further canine quantities came from the arm's **own characterisation paper**, never cited in
234 reports: PMID 25764941 built 1E4-cIgGB and reports a **14-day in-vivo half-life in a healthy
dog** and efficient depletion across **5-30 mg/kg**.

With the measured constants the requirement becomes a statement about SCHEDULE. At the administered
canine protocol (PMID 38662527: 20 then 10 mg/kg, 160 doses in 42 dogs), the owned canine blood
volume (PMID 2607738) and the owned half-life, the steady-state TROUGH requires a K_D of
**5.4836 nM weekly** and **1.2423 nM three-weekly**. The measured 4.2 nM **meets the weekly
requirement by 1.306x and misses the three-weekly one by 3.381x**, and both intervals have already
been given to dogs (weekly in cohorts 3 and 6; three-weekly in cohorts 2, 4 and 5).

The decision then moves to the **distribution volume, which nobody has measured**. The weekly
requirement holds for any volume below 64.48 mL/kg = 1.306x plasma, which is inside the range a
therapeutic IgG ordinarily occupies. Sweep over the MEASURED canine affinity span [4.2, 17.42] nM:
weekly PARAMETER_SENSITIVE at 0.1843, three-weekly ROBUSTLY_OPEN at 0.0. Monte Carlo over affinity,
haematocrit, distribution-volume multiple and molar mass: weekly 0.0174 across the span and 0.1725
at the single measured affinity; three-weekly 0.0. **The measured span is harsher than report 234's
invented one** -- replacing an invented bound with a measured one made the answer worse.

The dose lever is bounded and its whole weekly span lies inside doses given to dogs: 7.66 mg/kg at
plasma volume, 11.49 at 1.5x, 15.32 at 2.0x, 22.98 at 3.0x, all inside 5-30 mg/kg. The three-weekly
column reads 33.81 to 101.43 mg/kg and leaves that span at once.

**THE DEFICIT HAS MOVED ARMS.** The opsonin now has a canine affinity, dose, two intervals, a
half-life, a pharmacodynamic readout and a 160-dose safety denominator. CV1-hIgG4 still has a
murine dose into an assumed murine volume and **no canine pharmacokinetics of any kind** -- report
233's named and unowned quantity. The conjunction's binding term is now the BLOCKADE side.

**Two of report 233's three grounds are one ground.** `THE_DEFICIT_IS_A_SURFACE_SIGNAL` and
`ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY` both cite PMID 30602457; the second is the first's survival
readout, in the authors' own words "the modest efficacy of anti-CD47 treatment ALONE". They were
counted twice. The second refuses blockade MONOTHERAPY, and the programme now proposes the pair.
**That is the withdrawal of a reason, not the supply of evidence: the absence of a refutation is
not a closure.**

**Named defect class: ungraded refutation.** `Provenance.__post_init__` refuses a TRANSFERRED claim
that does not state which way the transfer pushes the quantity. `ClosureConjunct` has five fields
and **none can hold a grade** -- a structural census, total, count zero. That is how a murine host
carrying a human tumour in brain parenchyma survived 113 reports as an unexamined ground against a
canine peripheral nerve. The type is NOT patched here; the detector is named and not built, because
the field that would make it answerable does not exist.

**A negative result arrived with the favourable one.** PMID 41742528 reports 4E1-7-B_f plus CHOP in
13 dogs: 13/13 complete response, median PFS 340 days, median OS 458 days. FINITE medians, so under
report 034's first result they refute the regimen they were measured on -- a systemic
opsonin-plus-CHOP regimen the programme already prices as sub-bar. Under report 205's regimen-class
rule they do not reach the in-compartment pair: no CD47 arm, no compartment measured.

**Completeness against a named external taxonomy.** PMID 40577406 counts the field: five
anti-canine CD20 clones exist (1E4, 6C8, NCD1.2, 3N1, 4E1-7-B_f); three are functionally
characterised; ADCP -- the function this route spends the antibody for -- is reported for 1E4 and
6C8. The repository prices one of the five, and it is one of the two with the right function.

**L6 STAYS PARTIAL ON ONE UNMET CONJUNCT, `binding_stratum_served`, WHICH REPORT 225 WIRED TO THE
CLEARANCE BOOLEANS DELIBERATELY. THE PROGRAMME STAYS NOT DURABLE.**

---

## Report 236 — the schedule report 153 could not compute, and the Fc that forbids spending it

`canine_onc.escape.l6_the_schedule_and_the_fc_that_forbids_it` supplies report 153's **fifth and
last named residue**: *"No schedule is computed. Sustaining a concentration needs a dosing interval
set by the half-life, which is unmeasured in dog for this agent."* Report 235's measured 14-day
canine antibody half-life (1E4-cIgGB, PMID 25764941) is the input that was missing.

**The reuse check paid for itself.** Report 235's first named next act — "own a canine
pharmacokinetic profile for CV1-hIgG4" — was **already performed 82 reports earlier** by
`l6_dose_to_compartment`, which owns the free-drug target, the erythrocyte CD47 sink, the molar-mass
bracket and a physiological volume sweep. That act is **withdrawn as worded**; the corrected act is
to own a half-life for a construct whose Fc is *canine*. This is report 233's duplication class,
caught before any code was written by the check AGENTS.md requires.

**The schedule does not break.** Loading 2.531 (favourable) to 28.483 (unfavourable) mg/kg;
maintenance 0.993 / 6.590 at 7 d, 2.393 / 15.410 at 14 d, 4.369 / 27.385 at 21 d. **Every figure is
under report 153's stipulated 30 mg/kg ceiling, at every interval, in both corners.** The interval
sweep over 1–60 d is `closed_fraction` 0.9266, **PARAMETER_SENSITIVE** (n = 2002).

**Elimination, not the erythrocyte sink, dominates the recurring burden** — ratio 4.47× to 157.9×,
minimum over all six cells 4.47×. Report 153 predicted this qualitatively; the interval supplies the
magnitude. The toxicity argument (loading-phase erythrocyte occupancy) is untouched.

**What breaks is the construct.** An Fc fusion's half-life is set by FcRn recycling, which is
species-matched. The 14-day figure is 1E4-cIgGB's (**canine IgGB** Fc). The blockade arm is priced
from CV1-hIgG4 (**human IgG4** Fc). Three of three canine therapeutic anti-CD20s caninised the
constant region (1E4-cIgGB, 4E1-7-B, 4E1-7-B_f); zero of one SIRPα constructs did. PMID 38662527
states the reason: *"its use would be limited in dogs given the likely rapid generation of
neutralizing antibodies as has been observed when humanized antibodies are used in dogs."* So the
schedule prices **a caninised-Fc SIRPα variant that has not been built** — a named engineering act
with three same-species precedents. This scopes the CONSTRUCT, not the mechanism; CD47/SIRPα
blockade in a dog is untouched. A PubMed search for canine SIRPα/CD47 fusion proteins returns
**exactly one** record (27856424): the canine literature for this arm is one paper.

**A second-estimator discrepancy is recorded and deliberately not adjudicated.** The required free
plasma concentration is priced at **624.63 nM** by reports 151–153 (blocked-fraction space, via the
0.002 reach coefficient) and at **1421.20 nM** by reports 233–235 (occupancy-retention space) — a
**2.275-fold** disagreement, report 222's defect class. Both are internally consistent; they answer
different questions. Every dose in this report uses the **owner's** figure.

**Detector drift:** `constants_with_an_inferable_kind` 295 → 296, from
`BLOCKADE_DOSING_INTERVALS_DAYS → TIME_DAYS` holding `(7, 14, 21)` — the **fifth** instance of
report 227's latent gap and the first three-tuple. All other pins unchanged.

**L6 STAYS PARTIAL ON THE SAME UNMET CONJUNCT, `binding_stratum_served`. THE PROGRAMME STAYS NOT
DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

---

## Report 237 — the assay that would own L6's extraction fraction saturates below the requirement

`canine_onc.escape.l6_the_assay_that_would_own_it_saturates_first` attacks the **single** remaining
degree of freedom in L6's from-blood cellular cell. Report 224 reduced that cell to one composite,
`E_extraction × τ_eff / N_target`, and left the extraction fraction unowned — recorded as
"unmeasured in nerve in any species" and, correctly, **refused as un-sweepable** after reports 129
and 137 were retracted for supplying unowned numbers. The package's record of the one candidate
datum (PMID 22552879's >3-fold traffic rise) said it was "a fold on a baseline the paper does not
state as a fraction." That reading is right; the paper states something else that suffices.

**The assay's geometry is fully stated and internally consistent.** 500,000 cells/mL, a
5.0 × 0.25 mm gasket, 4.5 mL/hour, 1 mm/s ("an estimated flow rate in capillaries"), 30 minutes, a
650 × 870 µm frame, three fields averaged. Those did not have to cohere and do: 1 mm/s through
1.25 mm² is 1.25 µL/s = 4.5 mL/hour exactly. **The conversion the package lacked:** 1.125 × 10⁶
cells are delivered, and one field sees its lateral strip — **195,750 cells** — so a count per field
divided by 195,750 is the per-pass extraction. The absolute counts are in **Figure 14D** and not in
the retrievable text, so **no value is asserted**; the geometry bounds it instead.

**The target diameter was swept where it is measured.** PMID 25044888 (high content imaging, **6
lymphoma-free and 5 lymphomatous dogs**) reports cell area **80.3 µm²** and nuclear area
**40.2 µm²** in lymphoma, i.e. equivalent diameters **10.11** and **7.15 µm**. Report 224 sweeps
(6.0, 20.0) µm and density goes as d⁻³, so that sweep moves the requirement **37-fold**. **6.0 µm
is below the nucleus of the mean canine lymphocyte in either cohort.** Reading the measurement cuts
the required extraction **4.79-fold**, from 54.29% to **11.34%**.

**The two bounds meet.** Closure requires **11.34%** per-pass extraction at the measured diameter
and the packing-density ceiling; a monolayer of cells of that footprint caps what the assay can
display at **3.26%** (6,387 cells in a field over which 195,750 pass). The experiment that would own
the quantity **saturates 3.48-fold below the requirement**. On the **basal** barrier the disease
actually presents — report 215 established it does not supply the assay's cytokine activation — the
ceiling is at most 3.26%/3 = **1.09%** and the shortfall widens to **10.43-fold**. The fold is
reported as a floor, so the quotient stays an upper bound.

**The deciding unknown moves.** Requirement and ceiling cross at **28.76%** of the sphere-packing
ceiling, so the quantity that now decides this cell is the **endoneurial target density** — report
140's refusal, bounded by report 224 only by geometry. Density sweep: `closed_fraction` **0.8601**,
PARAMETER_SENSITIVE (n = 2002). A 20,000-draw Monte Carlo over the *measured* cell-area distribution
crossed with the density: **86.3%** displayable, median required extraction 0.116%. **The extraction
fraction is not drawn** — it is held at the geometric ceiling, because drawing it would be inventing
it.

**Three defects found in this report's own construction**, all repaired: a **3-D** Kepler constant
used for a **2-D** monolayer bound (report 178's unbuilt detector, 22.5% error); a declared floor
that was never enforced, repaired by *using* it, which produced the basal bound above; and three
constants (0.590, 0.642, 3.0) duplicating ones `l6_effector_rate_factorisation` already owns, now
imported. `duplicate_ownership` is back to 15 and `unenforced` back to 0.

**Detector drift:** `constants_with_an_inferable_kind` 296 → 297, from
`HEXAGONAL_MONOLAYER_PACKING_FRACTION → POPULATION_FRACTION`. Unlike reports 228, 234, 235 and 236
— each a right kind on an unchecked tuple — **this inferred kind is false**: a dimensionless
geometric fraction is not a population fraction. First wrong-kind instance in the package; the cause
is that `KIND_PATTERNS` has no dimensionless-geometry kind, the extension reports 224 and 229 named.
The constant is correctly named and is **not** renamed to dodge the heuristic.

**L6 STAYS PARTIAL ON THE SAME UNMET CONJUNCT, `binding_stratum_served`, WHICH REPORT 225 WIRED TO
THE CLEARANCE BOOLEANS. THE PROGRAMME STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 238 — the endoneurial target density is a fibre measurement, not a cell count

Module: `canine_onc.escape.l6_the_target_density_is_a_fibre_count` (32 exports). Inventoried here
per AGENTS.md. Morphometry ported with credit from **PMID 26254046** (Varsegova et al.,
*Strategies Trauma Limb Reconstr* 2015, PMC4570886) — the **control arm** of a canine
tibial-lengthening study: 5 dogs, ~400 fibres per site, 25 endoneurial fields. Target size from
report 237 (PMID 25044888). Blockade folds remain owned by `l6_effector_rate_factorisation`.

Report 237 left L6's deciding unknown as a **density** — the endoneurial target density, stipulated
at 28.76% of report 224's Kepler packing ceiling (the crossover at which the required extraction
meets the BNB assay ceiling). This report asks what kind of quantity that is.

**The identity.** The packing ceiling bounds cells in an *empty* box; the endoneurium is packed with
myelinated fibres. Space is conserved, so a cell occupying endoneurial volume displaces fibre:

> density fraction of the packing ceiling ≡ fraction of endoneurial fibre volume displaced

Both sides dimensionless, same volume, **no fibre count required** — which matters because the
source paper reports densities only as percentage differences.

**The measured inputs cohere.** Fibre Ø = axon Ø + 2 × myelin to **0.01 µm** (peroneal 6.46 vs 6.47)
and **exactly** (tibial 6.75). Three independently reported columns closing on an identity is the
strongest available internal check on a transcribed table.

**The geometry.** Canine lymphoma cell 10.11 µm against a 6.46-6.75 µm fibre: ratio **1.498-1.565**.
Its **nucleus alone** (7.15 µm) is **1.06-1.11×** a whole fibre — the deformability objection does
not reach the nucleus. Hexagonally close-packed fibres leave a largest interstice of 0.1547·d =
**0.999-1.044 µm**, so the cell is **9.7×-10.1×** too large for the biggest gap and must displace
**2.24-2.45** fibre profiles by area. Hexagonal packing is the densest arrangement and leaves the
smallest gaps, so the stipulation is adverse to this report's own conclusion.

**The prediction.** Required displaced fibre areal fraction **28.76%** against an intact baseline of
**1.64-1.92%**: a **15.0×-17.5×** multiple, obtainable from PMID 27511313's 37-dog archival cohort
with **no new animals**. Below the threshold the measurement route to `binding_stratum_served`
reopens; at or above it, no cellular effector can serve the stratum at any expressible extraction.
**One correction to the obvious experiment:** neurolymphomatosis *enlarges* the nerve, so tumour can
be added without fibres degenerating and a degeneration *count* understates the tumour fraction. The
readout must be the endoneurial **area fraction occupied by myelinated fibres**. That error runs
**against** the route, which is why it is stated rather than left implicit.

**Monte Carlo (20,000 draws, measured distributions only, nothing invented):** the cell fits an
interstice in **0.0** of draws; the nucleus exceeds a whole fibre in **96.3%** (the 3.7% come from
the tibial SD's upper tail and are reported, not suppressed); cell/fibre median 1.534, p05 1.359,
p95 1.690. `sweep_the_fibre_areal_loss()` **PARAMETER_SENSITIVE** at **0.8182** (n = 2002),
contingent on two stipulations; it does not close independently.

**Negative result recorded alongside: the typed-constant gap is not latent.** Reports 227, 228, 234,
235 and 236 each called it "latent, one instance". `the_typed_constant_census()` measures it: of
**300** typed constants, **268** resolve, and only **155 hold a scalar** — 85 tuples, 8 dicts and
**20 prose strings**. **113 of 268 (42.2%) hold no number at all.** Two of this report's own three
new typed constants are prose typed `POPULATION_FRACTION` — a **category error**, distinct from the
four right-kind/unchecked-shape instances and from report 237's single wrong-kind one; the third,
`INTACT_DEGENERATED_FIBRE_FRACTION`, is right in kind and the first **dict** in that family. The
census states that **it is not the detector**; report 227's check remains unbuilt.

**Detector drift:** `constants_with_an_inferable_kind` 297 → **300** (the three above). Every other
detector at baseline: `duplicate_ownership` 15, `prose_only_values` 11, `unowned_rate_literals` 1,
`no_drift_detected` True, `numeric_bounds_declared` 24 / `unenforced` 0, `kind_agreement_scan` 6,
`the_converse_propagated` 16. `escape.__all__` 3615, 0 duplicates, 0 unresolved.

**L6 STAYS PARTIAL ON THE SAME UNMET CONJUNCT, `binding_stratum_served`, WHICH REPORT 225 WIRED TO
THE CLEARANCE BOOLEANS. NAMING A MEASURABLE QUANTITY IS NOT MEASURING IT. THE PROGRAMME STAYS NOT
DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 239 — the check report 227 named, built, returning a zero

Module: `canine_onc.escape.typed_constant_shape_audit` (17 exports, no typed constants of its own).
Inventoried here per AGENTS.md. `classify_name`/`KIND_PATTERNS` are imported from
`kind_agreement_audit` (report 172) and `_parsed_modules` from `defect_class_audit` — nothing copied.

Reports 227, 228, 234, 235 and 236 each added one instance of the same gap — the kind inference
assigns a numeric kind by substring without checking that the constant holds a number — and each
called it latent. Report 237 added the first wrong-kind instance. Report 238 measured the blast
radius (42.2% of resolvable typed constants hold no scalar) and said explicitly that the census was
not the detector. **This report is the detector.**

**Method.** AST, no import, resolved to a **fixed point**: aliases, subscripts, arithmetic over other
constants, the transparent builtins, and the standard `math` module with its two pair-returning
functions named explicitly. **Nothing is left undecidable** — the UNRESOLVED bucket is 0, which is
what makes the other zero mean something. It reproduces the namespace census's prose set exactly (the
same 20 names), a cross-check between two methods with different failure modes.

**The fixed point is not a detail.** A first version without it reported **103** bare references as
UNRESOLVED, almost all `GUARDED_BAR_PER_DAY = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)` — plainly
a scalar, undecidable only to a resolver that will not look through a name. That version was
discarded: an admission the resolver could have avoided is noise, not honesty, and this repository's
`False`-versus-`None` distinction only has force when a `None` is a real absence of evidence.

**Census.** 300 distinct typed constant names over **317 definitions** (17 collapsed by bare-name
keying, which is what `constant_kinds()` does): 176 scalar, 95 sequence, 9 mapping, **20 prose**, 0
undecidable. **124 of 300 (41.3%) hold no scalar.**

**Result: a zero.** Exactly two bare references reach a position read as numeric, both benign — `+`
with a sequence operand is concatenation (`l6_nonfocal_field`), and `==` between containers is an
identity test (`l6_one_sided_bound_estimator`). **`defects` = 0.** The cause is a property of the
code, not of the inference: the package subscripts its tuples, and `_kind_with_constants` already
types `CONSTANT[0]` correctly. Nothing but a standing check keeps that true, which is why the check
is wired into the suite. What the zero does **not** retire: 20 English sentences are still typed with
numeric kinds. Withholding the kind would move `kind_agreement_audit`'s pinned census and was
deliberately not done in the same report that built the check.

**The one real defect found.** 19 uppercase constant names are defined in more than one module; most
are deliberate re-declarations `duplicate_ownership` already counts. Two disagree in **shape**:
`PRESENTING_BURDEN_CELLS`, and `REQUIRED_HALF_LIFE_MINUTES` — `math.log(2.0) * 60.0 / 2.0` in
`l6_measured_population` (**20.79441541679836**) against `required_half_life_minutes()` in
`l6_pivot_bracket` (**20.794415416798355**), a relative difference of 1.7e-16. **No arithmetic in
this package is sensitive to it**; it is reported because a scan keyed by bare name silently picks
one, and a constant with two definitions is a constant with no owner. Sharper: the fixed point
resolves that name only because one definition is decidable arithmetic — the shape is right, and the
mechanism that made it right is the defect.

**Detector state: every pin at baseline, none repinned.** `duplicate_ownership` 15,
`prose_only_values` 11, `unowned_rate_literals` 1, `no_drift_detected` True,
`numeric_bounds_declared` 24 / `unenforced` 0, `kind_agreement_scan` 6,
`constants_with_an_inferable_kind` 300, `the_converse_propagated` 16. `escape.__all__` 3632, 0
duplicates, 0 unresolved.

**THIS REPORT CLOSES NOTHING AND TOUCHES NO ROUTE. NO AUDIT OF NAMING CONVENTIONS TOUCHES A
CLEARANCE BOOLEAN. L6 STAYS PARTIAL ON `binding_stratum_served`; THE PROGRAMME STAYS NOT DURABLE:
9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 240 — the regimen report 228 called unnamed is named, and it separated two compartments

Module: `canine_onc.escape.l6_the_regimen_was_named_and_it_separated_two_compartments` (22 exports).
Inventoried here per AGENTS.md. **This report CORRECTS report 228's case table** and the
`clearance_evidence` of `l6_site_resolution`'s binding stratum. Source read in full:
**PMID 40702997** (Müller et al., *J Vet Intern Med* 39(4):e70189, 2025, PMC12287653).

**The correction.** Report 228 recorded that case's regimen as "chemotherapy, agent and schedule NOT
NAMED by the report", which under report 205's regimen-class rule made it evidence about no
identifiable arm, and on that basis reported `no_dog_failed_only_in_the_nerve = True`. Its own
docstring says the cases were "read in full rather than by abstract fragment". That one was read from
the abstract, which names no agent. The full text names four — cytarabine 150 mg/m² SC q12h × 48 h;
prednisolone 40 → 30 → 20 mg/m² PO q24h; vincristine 0.7 mg/m² IV at day 7; lomustine 60 mg/m² at day
14 — and states they "were chosen based on their documented ability of crossing the blood-brain
barrier in dogs". Toxicity was VCOG grade II then I diarrhoea with no cytopenic event, so dose
intensity held.

**The separation, within one animal, over 21 days.** CSF: **837 → 22** nucleated cells/µL (38.0-fold)
and **14 843.8 → 1840.3** mg/L protein (8.1-fold). Nerve, concurrently: new facial paralysis, new
Horner's syndrome, segmental reflexes lost in three limbs, euthanasia, and severe-to-complete
subdural, intraneural and intra-ganglionic infiltration at C6, C7, L2, L3, L6 plus diffuse left
brachial plexus at necropsy. The lymphoma was **primary to the PNS** — spleen and abdominal nodes
histologically free of neoplastic cells — so there was **no systemic disease to confound it**. That
meets `THE_SANCTUARY_OBSERVATION_HAS_A_SHAPE`, which report 228 itself stated before reading its
census. `compartment_specific_failure` False → **True**;
`n_with_compartment_specific_failure` 0 → **1**; `no_dog_failed_only_in_the_nerve` True → **False**.
**Report 228's reading of PMID 24419974 — failed everywhere, discriminates nothing — stands untouched
and is why a second case was needed at all.**

**Arithmetic.** CSF net decline **0.17328/day**; gross **≥0.26328/day** adding back the 0.090 growth
bar (a one-way bound); **2.659×** the guarded bar and **97.5%** of `BACKBONE_KILL_SWEEP`'s upper end,
which had no canine CSF measurement behind it until now. Nerve net rate **≥0, bounded not measured** —
clinical progression is not a rate. Differential **≥0.17328/day = 1.750× the guarded bar**, a bound at
both ends.

**A check the package gains.** `ARM_TABLE` prices two of the four agents (nitrosourea 0.150/0.6,
prednisolone 0.100/0.4); the additive CNS-delivered model predicts **0.130/day** against a measured
net of 0.173 and a derived gross of ≥0.263 — **under-predicting by 1.33× and 2.02× on two of four
agents**. Report 234's named act of making `cns_delivered_rate` a conjunction would lower the
prediction further, i.e. **away from the only canine measurement there is**. Recorded, not adjudicated.

**Where the deficit moves.** The dorsal root ganglion — which per PMID 12168661 has fenestrated
vessels and **no blood-nerve barrier**, the sub-compartment a barrier argument predicts should have
been served — was severely infiltrated at death. **A barrier alone does not explain the failure**, so
the deficit moves from delivery to the kill rate achievable in situ (report 133's quantity, which
exists in no species). Reports 126 (extravascular, non-focal) and 238 (packed between fibres) point
the same way: a CSF cell is in suspension, an endoneurial cell is in a solid sheet, and the same
plasma concentration does not buy the same per-cell exposure. Consistent with, not demonstrated by.

**Detector drift:** `constants_with_an_inferable_kind` 300 → **301** (`INTERVAL_DAYS` → TIME_DAYS, a
correct kind on a scalar — the first addition since report 227 that exercises no part of that gap);
report 239's shape census 317 → 318 definitions, 300 → 301 names, SCALAR 176 → 177, non-scalar
unchanged at 124, defects still **0**; and report 238's namespace census 300 → 301 typed, 268 → 269
resolvable, scalar 155 → 156, with **non_numeric unchanged at 113**, so the share it exists to report
moves 42.16% → 42.01% and its finding is untouched. Every other pin at baseline. `escape.__all__` 3654, 0
duplicates, 0 unresolved.

**THIS CUTS AGAINST CLOSURE. It is evidence the stratum IS a sanctuary, and a real sanctuary is
harder to serve, not easier. It also costs the programme report 228's open reading that this might be
an L5 or L8 route in a particular anatomy, both of which are CLOSED here. `cleared_systemically`
STAYS FALSE, `binding_stratum_served` STAYS UNMET, L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE:
9 CLOSED, 1 PARTIAL, 0 OPEN. A better-grounded False is still a False.**

## Report 241 — the deciding gate is stricter than the bar, and that is not what holds L6

Module: `canine_onc.escape.gate_semantics_audit` (15 exports, no typed constants). Inventoried here
per AGENTS.md. This is **report 225's named-and-unbuilt gate-semantics audit**, distinct from report
231's gate-**parity** audit, which asked whether L6's requirements match its siblings'. This asks
whether the gate asks for the same *kind* of thing invariant 7 asks for.

**Half one: the gate is stricter than the bar.** Invariant 7's bar is *real data OR a rigorous
model*, implemented in `evidence.meets_bar`; `Grade.closes` is true for MEASURED, TRANSFERRED **and
DERIVED**. Every closure decision in the package runs a `Claim` through it except one.
`binding_stratum_served` reads `SubCompartment.is_served`, i.e. two bare `bool | None` fields — and
**`SubCompartment` has 11 fields, 0 of which can hold a grade**. Its only justification is
`clearance_evidence`, a prose string nothing types. So the predicate that decides the programme
verdict is **the one closure decision in the package that is ungraded**, a DERIVED claim cannot reach
it at any quality, and only a completed clearance *outcome* sets it True. That is report 235's
"ungraded refutation" class on the decisive gate, and it is the structural reason a computational
programme has not moved this conjunct: **the conjunct does not accept computation as a kind of
evidence.**

**Half two, and the one that matters: loosening it would close nothing.** Under a bar-conformant
reading the conjunct needs bar-meeting evidence for a demonstrated endoneurial reach, which reduces to
two quantities the package owns **neither** of — report 203's engagement fraction (1.33%–17.60% per
cycle) and report 207's sustained expansion (3–109 days). The routes to owning them are each closed
off by this programme's own later work: report 237's assay saturates **3.48×–10.43×** short, report
238's deciding fibre areal fraction (28.76% threshold) **has not been measured**, and report 240
*strengthened* the systemic refusal. **L6 is PARTIAL under both readings.**

**What it retires:** the reasonable suspicion — raised by report 231's parity finding and natural
after forty reports — that L6's PARTIAL is an artefact of its wiring. It is not.
**What it leaves:** a field, not a flip. `SubCompartment` and `ClosureConjunct` both need somewhere to
put a grade before any gate here can tell a rigorous model from an assertion; that is report 235's
named-and-unbuilt provenance field, a *precondition* for a bar-conformant gate rather than a route to
one.

**Why nothing was rewired,** in order of force: it would change no verdict; report 225 verified that
correcting the delivery boolean alone flipped the programme to DURABLE, so any loosening sits one edit
from that hazard and the edit would be made by the author who wants the route closed; and a gate that
accepts DERIVED needs the graded field first. Legitimate rewiring requires the field, a bar-meeting
claim, and a report that is **not also the one claiming the closure**.

**It does not condemn the gate.** Stricter-than-necessary is conservative and report 225 made it so
deliberately. The bar-conformant column is this report's construction, not a running alternative. And
it says nothing about report 231's seven ungated lymphoma routes, whose closures might **not** survive
a gate — the direction that would cost the programme rather than help it.

**Detector state: every pin at baseline, none repinned.** `duplicate_ownership` 15,
`prose_only_values` 11, `unowned_rate_literals` 1, `no_drift_detected` True, bounds 24 / unenforced 0,
`kind_agreement_scan` 6, `constants_with_an_inferable_kind` 301, `the_converse_propagated` 16, shape
census 318 definitions / 301 names / 124 non-scalar / 0 defects. `escape.__all__` 3669.

**NOTHING WAS REWIRED AND NOTHING CLOSED. L6 STAYS PARTIAL ON `binding_stratum_served` UNDER EITHER
READING OF IT. THE PROGRAMME STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 242 — the citations hold, and the binding stratum is not indolent

Two modules, inventoried here per AGENTS.md, answering the question report 240 raised: was its
abstract-only misreading a one-off, or the tip of a reading problem across 392 cited sources?

**`canine_onc.escape.citation_fidelity_audit`** (19 exports, no typed constants). The cheap,
complete half. **All 392 PMIDs cited in `canine_onc.escape` resolve to real records**; across
the 261 sites written in the anchored form `PMID N (Author, Journal YEAR)` there are **zero**
year disagreements and **zero** journal disagreements. That is the main result and it is
negative: invariant 1's fabrication risk, for this class, is not realised. **One real defect**
— `l6_viroimmunotherapy_arm` attributed PMID 36600663 to "Rodriguez et al."; the record's first
author is **Cloquell**. Both sites corrected in the same report, so the live defect count is
zero. Twelve further author differences are orthographic variants (Vázquez/Vazquez,
Müller/Muller, Sisó/Siso, Høy/Hoy, LaRue/Larue) and are reported as non-defects. The check runs
offline against `data/pubmed_record_fixture.json`; a cited PMID absent from the fixture is the
`MISSING_FROM_FIXTURE` finding, which is the failure mode that will actually fire in future.
Three faults in the detector's own first version are recorded in its docstring: `ø` has no NFKD
decomposition so a correctly attributed name was flagged in a load-bearing module; the verdict
was misnamed `DIACRITIC_FOLDING` when it also catches capitalisation; and its own first
constant name tripped `kind_agreement_audit` into typing a prose string as a FOLD quantity.

**`canine_onc.escape.l6_the_stratum_has_a_grade_distribution`** (19 exports). The expensive,
targeted half: one source read in full. PMID 36899719 (Fonti et al., *Animals* 13(5):862, 2023)
is already L6's **named external taxonomy** and its canine neurolymphomatosis count of 13/45 is
carried correctly — the citation was sound, and **its Table 2 had never been read**. That table
grades every one of the 13 canine neurolymphomatosis cases: **6/13 WHO high grade, 1 medium,
6 low; 9/13 large-nucleated**. None of that is in the results prose. The transcription is
checked **five ways** against the distributions the prose does state (n = 13, primary 8,
phenotype 7 B / 6 T, compartment 7/4/2, denominator 45) — all agree, zero disagreements.

**What it retires:** the untested hope that the binding stratum is an indolent compartment and
therefore cheaper than systemic disease. It is not. And report 120's worst-case rule makes the
mix irrelevant: with six high-grade cases present, the requirement stands at the **full**
systemic bar. A 20 000-draw sweep of the unmeasured grade-to-rate ratio over two decades gives a
mix-weighted fraction of the bar of 0.4670–0.9997 (floor 0.461538 = 6/13) and a worst-case
fraction of **1.0 in every draw** — structural, not a simulation result.

**Partial payment on report 226:** the measured canine compartment split is 7 sciatic plexus and
branches / 4 spinal roots, nerves and ganglia / 2 trigeminal. The source bins roots, nerves and
ganglia together, so it separates plexus from root-and-ganglion but **not ganglion from root** —
report 240's distinction. Debt reduced, not paid.

**What neither module does.** PMID 36899719 is a neuropathology archive: **no case carries a
regimen, a dose or an outcome**, so none can be scored as a compartment-specific therapeutic
failure (report 228's `CaseRecord` refuses that with `treated=False`, correctly, for all
thirteen) and none supplies clearance evidence. Report 240's single case remains the only one.
The 8/13 primary fraction here is **not** comparable with report 228's
`CANINE_NEURAL_INVOLVEMENT_PRIMARY_FRACTION = 0.04`: different numerators over different
denominators from differently selected populations, and
`the_two_fractions_are_not_comparable()` records that in the package.

**Detector state: every pin at baseline, none repinned.** `duplicate_ownership` 15,
`prose_only_values` 11, `unowned_rate_literals` 1, `kind_agreement_scan` 6,
`constants_with_an_inferable_kind` 301, `the_converse_propagated` 16, shape census
318 / 301 / 124 / 0 defects, report 238 census 301 / 269 / 113. `escape.__all__` **3707**.

**NOTHING CLOSED. L6 STAYS PARTIAL ON `binding_stratum_served`. THE PROGRAMME STAYS NOT
DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN. THIS IS THE THIRD CONSECUTIVE REPORT IN WHICH NEW READING
HAS MADE L6 HARDER RATHER THAN EASIER.**

## Report 243 — the deciding gate now reads a grade

Module: `canine_onc.escape.l6_the_gate_now_reads_a_grade` (13 exports). Inventoried here per
AGENTS.md. This **repairs the defect report 241 reported**, under the condition report 241 itself
set: the field, a bar-meeting claim, and a report that is not also the one claiming the closure.
Report 242 is the intervening report.

**The defect.** `binding_stratum_served`, the single unmet conjunct holding the programme at NOT
DURABLE, read `SubCompartment.is_served` — two bare `bool | None` fields on a dataclass with
eleven fields and none that could hold a grade. Invariant 7's bar admits MEASURED, TRANSFERRED
and DERIVED; this gate admitted none of them, so **a rigorous model could not reach the deciding
gate at any quality** and only a completed clearance outcome could set it. That is the structural
reason forty-two reports of computational work could not move this conjunct.

**The repair.** `SubCompartment` gains `clearance_grade_intraventricular` and
`clearance_grade_systemic` — one grade per route, because the routes are graded independently.
`__post_init__` refuses a clearance value without a grade and refuses a grade on a value the
record does not hold (`None` is an admission and an admission cannot carry a grade); both
refusals are demonstrated. `is_served_under_the_bar` conjoins value with grade, and
`binding_stratum_served` reads it from this report on.

**The grades were transcribed, not judged.** All three were already named *in prose* in their
own record's `clearance_evidence` — "TRANSFERRED from murine orthotopic models" on the
intraparenchymal stratum, "both MEASURED" and "DERIVED" on the nerve stratum — and
`the_grades_were_already_in_the_prose()` checks each grade's name occurs verbatim in the string
it came from: 3 typed, 3 found. Report 235's prose-only-value class, resolved on the deciding
record.

**Why rewiring this gate is safe.** Report 225 verified that correcting one delivery boolean
flipped L6 to CLOSED and the programme to DURABLE, so direction is the whole argument. The truth
table over every (clearance value, grade) pair gives **2 rows stricter, 0 rows looser**: under
`is_served` any `True` served, ungraded or assumed; under `is_served_under_the_bar` an ungraded
`True` cannot be constructed and a sub-bar `True` does not serve. More admissible in exactly one
direction — the one invariant 7 requires.

**The demonstration.** On constructed records with the stratum hypothetically cleared: MEASURED,
TRANSFERRED and **DERIVED** serve; ASSUMED and CONTRADICTED are refused. **A high-fidelity model
of endoneurial clearance can now close this route**, where before the architecture refused it
whatever its quality.

**What it does not do.** It closes nothing and moved no verdict — every clearance value is still
`False` or `None` and both properties agree on every real record. It owns neither of the two
quantities (report 203's engagement fraction, report 207's expansion duration); what changed is
admissibility, not ownership. It propagates earlier reports' grading judgements into typed
fields, which makes a wrong grade harder to notice rather than easier — the check performed is
that the grade was written, not that it was right. `is_served` is deliberately kept and still
exported, because four modules reason about it and removing it would erase report 225's history.
`ClosureConjunct` still has no grade field, so report 235's defect is paid on the
`SubCompartment` half only.

**Report 241's module was corrected, not superseded.** `gate_semantics_audit` carries a
`CORRECTED AT REPORT 243` block: the historical finding is preserved under
`as_report_241_found_it` (11 fields, 0 graded, gate admits `()`, DERIVED blocked) and the live
figures describe the repaired gate (13 fields, 2 graded, admits the full bar). Its
`the_two_readings()` still returns `('PARTIAL','PARTIAL')` — report 241's own prediction, now
confirmed by construction: **the gate was never what held L6.** Four tests and four module
statements were corrected rather than deleted or left stale — two report-225 tests, the report-226
guard test (which now asserts both the evidence guard and the grade guard, matching on their
messages), the report-241 finding test (renamed
`test_241_corrected_at_243_the_ungraded_gate_was_repaired`), and the four places in
`l6_served_is_not_reached`, `l6_access_is_sufficient_and_that_is_the_problem` and
`l6_the_refusal_is_sourced_to_a_forbidden_model` that asserted the conjunct reads `is_served`.
All four were found by grep rather than by a failing suite run. None of their findings is
affected.

**Detector state: every pin at baseline, none repinned.** `escape.__all__` **3720**.

**NOTHING CLOSED AND NO VERDICT MOVED. L6 STAYS PARTIAL ON `binding_stratum_served` — BUT NOW
UNMET ON EVIDENCE RATHER THAN ON ARCHITECTURE. THE PROGRAMME STAYS NOT DURABLE: 9 CLOSED, 1
PARTIAL, 0 OPEN.**

## Report 244 — the crossover does not open a channel a cell could use

**The roadmap's first item, built.** Report 243 left the deciding gate able to read a grade and
the roadmap named one thing first: build a rigorous model from the measured canine inputs the
package already holds, now that a DERIVED model could legitimately close L6. Report 244 is that
model. **It does not close L6.** It makes L6 harder, for the fourth consecutive report.

**The gap it fills, inside report 238's own module.** Report 238 owned the interstice between
intact hexagonally packed canine fibres (0.999 µm peroneal, 1.044 µm tibial, from PMID 26254046)
and the canine lymphoma cell and nucleus (10.11 / 7.15 µm, from PMID 25044888), and separately
carried report 237's 28.76 % crossover. It evaluated the interstice **only at zero displacement**
and never joined the two. `l6_the_interstice_refuses_a_cell` joins them.

**The licence.** `pore(φ) = d·(2/(√3·√(1−φ)) − 1)` reduces at `φ = 0` to report 238's own
`HEXAGONAL_INTERSTICE_FACTOR · d`. The reduction is algebraically exact; the numerical residual is
8.88 × 10⁻¹⁶ µm — one unit in the last place, since the two expressions are evaluated differently —
against morphometry reported to 0.01 µm. `the_pore_function_is_continuous_with_report_238()` checks
it against `PORE_CONTINUITY_TOLERANCE_UM` and records that the agreement is **not** bit-exact, so
the claim cannot be restated more strongly later. The pore function is therefore not a new
assumption; it is a figure the package already owns, evaluated off zero.

**The figures.** Uniform fibre loss must reach **78.63–79.74 %** to admit the whole cell and
**68.58–69.98 %** to admit the bare nucleus — the latter being the assumption most favourable to
the route, since a migrating leukocyte deforms its cytoplasm and not its nucleus. At the 28.76 %
crossover the pore is **2.378–2.485 µm**: the nucleus is short by **2.88–3.01×**, the whole cell by
**4.07–4.25×**, and uniform loss must go **2.38–2.43×** further than the crossover. The largest
admissible body is **0.3681 fibre diameters**, identical in both nerves — sub-cellular, below the
measured canine lymphoma nucleus by 2.88–3.01×, in the size class of a virion or an antibody, which
is the class the molecular-penetration modules already bound. Across 20,000 Monte Carlo draws over the measured SD bracket (0.07, 0.28) **no draw admits
a nucleus or a cell**; the largest pore drawn is 2.830 µm, and a three-SD-up worst case on the
larger nerve (7.59 µm) still leaves the nucleus short by 2.56×.

**It narrows report 223 without withdrawing it.** Report 223 refuted the from-CSF axial route and
named one unowned quantity as the only thing standing between that cell and a closed refutation:
proximo-distal endoneurial bulk flow, pivoting at 0.298 mm/h over 150 mm. A steric bound acts on
convection and crawling alike — no velocity carries a 7.15 µm nucleus through a 2.4 µm aperture. So
**report 223's single pivot becomes a conjunction of two terms**, and report 244 bounds the second.
Report 223's own refutation stands on its own legs and its cell is not closed here.

**The limit that runs the other way, and it is decisive.** The thresholds hold only under
spatially **uniform** rarefaction. Under maximal focality a mean of 28.76 % means 28.76 % of the
cross-section is wholly cleared and trivially transitable — the two ends differ by 2.43×. The
package does not own the spatial statistics of endoneurial fibre loss in canine
neurolymphomatosis, **so report 244 refutes no sub-route and closes no route.** It names the
quantity that decides the matter: the patch structure of fibre loss. The partial counter-argument
is recorded as partial — displaced area is occupied by the displacing tumour, not void, so
focality relocates the barrier to tumour packing (report 240's suspension-versus-packed-sheet
mechanism) rather than abolishing it, by an amount nothing owns.

**Why the disease does not refute the geometry.** A proliferating infiltrate makes its own room
over days to weeks and the displaced fraction *is* its own occupancy; an infused effector must
cross pre-existing space within a circulating lifetime. The asymmetry is kinetic, not geometric.
This is the mechanistic reason reports 203 and 207 could never own their quantities: both price a
mechanism whose feasibility turns on a geometric quantity neither measured.

**Two faults of mine, found and recorded.** The first draft claimed the report-238 reduction was
"exact to the bit with zero residual"; running the check disproved it and the claim was corrected
rather than the function special-cased. And `displaced_fraction_required` returned a *negative*
fraction for any object smaller than the intact interstice (−14.9 % for a 0.5 µm agent) — a sign
error reachable by any caller, found by a test asserting `0 ≤ φ < 1`, now clamped and documented.

**Inventory.** `l6_the_interstice_refuses_a_cell` (26 exports, 1 typed scalar, 9 prose constants —
none matching a `KIND_PATTERNS` substring, so report 239's prose-typing defect class is not
extended). Credit: report 238 for the morphometry, the interstice factor and the cell dimensions;
report 237 for the crossover; report 223 for the pivot this narrows; report 240 for the packing
mechanism the focality argument hands off to.

**Detector state: every pin at baseline, none repinned.** Typed-constant census 301, shape census
318/301/124, duplicate ownership 15, prose-only 11, unowned rate literals 1, converse propagated
16, citation PMIDs 392/392 with 0 defects (sites 856 → 860, anchored 261 → 262, neither pinned).
`escape.__all__` **3746**.

**NOTHING CLOSED AND NO VERDICT MOVED. L6 STAYS PARTIAL ON `binding_stratum_served`. THE PROGRAMME
STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 245 — report 160 deferred on a blocker that no longer exists

**A stale deferral, found by reading the live programme rather than the prose.** Report 160
composed the alkylator priming term with report 211's surviving corner, found the corner closes,
and declined to move the route because "L6 is decided by `sweep_measured_penetration`, whose
predicate `_phi_closes` is a SINGLE-ARM test ... what now stands between this route and closure is
a predicate choice rather than a biological quantity." That was right when written. Read live
today: L6's sweep returns **ROBUSTLY_CLOSED on 2002 of 2002 samples** and the status is set by the
unmet conjunct **`binding_stratum_served`** — not by the sweep predicate at all. Report 160's
stated obstacle is gone, its arithmetic stands, and eighty-four reports passed without the question
being re-posed. `report_160s_stated_blocker_has_expired()` reads the sweep verdict and the
unmet-conjunct list live rather than asserting either.

**The arithmetic, recomputed from imports with no new literal.** Report 211's surviving corner —
all four measured quantities at their simultaneous pessimistic ends — gives 0.0935023/day, which is
0.9445× the guarded bar. Decomposed by subtraction: nitrosourea term 0.09 × 0.2239 = 0.0201535/day,
phagocytic term the remainder, **0.0733488/day**, which is report 160's own figure recovered rather
than re-declared. Applying the measured alkylator-induced phagocytosis increase to the phagocytic
term alone, the guarded bar is crossed at **m\* = 1.074953 (+7.4953 %)** against a measured bracket
of **+15 % to +70 %** (PMID 32198351). The **unfavourable** end gives 0.1045046/day, **1.0556× the
guarded bar**. The crossover sits below the unfavourable end, so the whole measured bracket closes
and with it **every one of report 211's sixteen corners**, with `MARGIN_GUARD` applied and nothing
credited to the favourable end of anything.

**Why the two canine non-clearances do not refute it.** PMID 40702997 (chemotherapy, "no
improvement of clinical signs", CSF still showing pleocytosis) and PMID 24419974 (lomustine, a
CNS-penetrant nitrosourea, with irradiation, "however, this therapy was ineffective") are both on
regimens **without release of the CD47 brake**. Report 166 established from PMID 18332220 that
CD47-intact is the zero-effective-myosin state, so engulfment in those dogs ran at the basal
actin-only rate rather than the rate this corner uses — the model *predicts* those dogs fail. Under
report 034's rule, restored to a refutation test by report 201, a finite outcome on the **modelled
regimen** refutes, and the modelled regimen has never been given to a dog. The module asserts
exactly this and no more: `this_is_not_a_claim_the_regimen_works` is True.

**The chain, graded link by link.** Reach for a small molecule is canine **MEASURED** (PMID 1850399:
a dog on vincristine with a common peroneal biopsy showing severe fibre degeneration, reversible on
withdrawal — a distal nerve behind the barrier, reached at pharmacodynamically active concentration;
PMID 38331886 adds Kp,uu ≈ 4.4, influx not exclusion). Effector resident (PMID 32284604), eat-me
mark (PMID 32198351) and phagocytic rate (report 133) are TRANSFERRED and cross no barrier. **Brake
release delivered to a nerve trunk** is TRANSFERRED and is the one that carries the weight: the agent
is a protein, the compartment's typing rests on a protein tracer (PMID 8235811), and the package's
answer — cationized Fab'2 at 111–349× permeability (PMID 10537059, PMID 8627316) — is measured in a
**blood-brain-barrier** model. That is a transfer across species *and* across barrier type, on the
single delivery step the chain depends on.

**It states plainly whether it meets the bar, because the roadmap asked for that.**
`does_it_meet_the_bar()` returns **True on the letter of invariant 7**: every link carries MEASURED
or TRANSFERRED evidence, every corner clears the guarded bar with the margin applied, the refutation
test is not triggered. And in the same breath it names the double transfer as the link most likely
to be wrong, touching two defect classes the package already names — report 208's molecule-class
transfer, detector still unbuilt, and report 129's retraction for spatial averaging, which a
trunk-versus-ganglion credit would repeat.

**IT SETS NO CLEARANCE VALUE.** Report 225 verified that correcting the delivery boolean alone flips
the whole programme to DURABLE, making it the most consequential edit available, and the programme's
own rule — set by report 241, honoured by report 243 — is that a structural repair must not be
performed in the report that supplies its motive. This report supplies the motive. The binding
stratum's clearance values are asserted untouched by test
(`cleared_intraventricularly`/`cleared_systemically` both False, both `is_served` properties False).

**Inventory.** `l6_the_deferral_went_stale` (16 exports, 5 prose anchors, **zero typed numeric
constants** — every number is recomputed from an import, which the test suite asserts by requiring
each upper-case export to be a `str`). Credit: the corner and its four brackets are report 211's;
the priming bracket and the 7.4953 % figure report 160's; the refutation-test reading report 201's;
the zero-myosin reading report 166's; the resident pool report 133's; the cationization bracket
report 155's.

**Detector state: every pin at baseline, none repinned.** Typed-constant census 301, shape census
318. `escape.__all__` **3762**.

**NOTHING CLOSED AND NO VERDICT MOVED. L6 STAYS PARTIAL ON `binding_stratum_served`. THE PROGRAMME
STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 246 — report 208's molecule-class detector, built, settles report 245

**The detector named and unbuilt since report 208 now exists, and its first act was to correct the
report that motivated it.** Report 208 named molecule-class transfer as a defect class; three
modules record that the package never built its detector, report 245's own module among them.
`molecule_class_transfer_audit` builds it: a `ClassTransfer` must name its molecule class and its
barrier from closed vocabularies (an unnamed barrier is refused, because it hides exactly the
transfer the detector exists to find), and its verdict is CLEAN, BARRIER_CHANGED, CLASS_CHANGED or
BOTH_CHANGED.

**Report 245's named weak link does not exist.** Report 245 called it a transfer "across species AND
across barrier type, from a blood-brain-barrier model to the blood-nerve barrier."
`l6_molecular_penetration` already held the refutation: PMID 8202551 measured **both barriers in the
same animals by the same method**, giving blood-nerve PS 0.079e-6 for IgG and 0.101e-6 for albumin
against a blood-brain range of 0.028e-6 to 0.151e-6 — both nerve values sit **inside** the brain
range — and PMID 8627316's 111–349× enhancement is measured in **nerve and brain**, not brain alone.
That module's docstring already said the tighter-barrier assumption was "refuted, by a measurement
of both barriers in the same animals by the same method". Report 245 flagged a transfer the package
had retired. The correction is attached to report 245's module docstring, its
`THE_LAST_LOAD_BEARING_STEP_IS_A_DOUBLE_TRANSFER` constant and its chain link's note, and to its
markdown report, rather than overwriting any of them; report 245's tests still pass unchanged and
its arithmetic is unaffected.

**Report 245's second deferred question does not arise.** Whether report 120's sub-site minimum
permits treating the sealed trunk and the fenestrated ganglion as one compartment needs no answer:
PMID 8202551's PS is measured on **normal adult rat nerve**, which is the sealed trunk itself. The
delivery figure is already a sealed-site figure, no spatial averaging is performed, and report 129's
retraction is not repeated.

**What the detector does find.** Of the two transfers the delivery step rests on, the protein PS is
**CLEAN** (whole immunoglobulin to whole immunoglobulin, nerve to nerve) and the polyamine
enhancement is **CLASS_CHANGED**: measured on *generic human IgG*, applied to a *functional blocking
antibody*. `l6_molecular_penetration`'s own limits list — read rather than restated — says why that
matters: "PMID 8627316 modified generic human IgG, not a blocking antibody" and "covalent amine
modification can destroy what the molecule is for. Antigen binding was not assayed, and this route's
whole value is a blockade." Report 211's evidence is two-sided by its own account (PMID 10537059
retains affinity, PMID 11833458 can compromise it — "demonstrated and achievable, not guaranteed").
So the 111× delivery the pessimistic corner spends was measured on a molecule whose **function was
never checked after the modification that produces the delivery**.

**The pivot.** Because the phagocytic term is linear in the enhancement below the cap, the
requirement becomes one measurable property of one molecule: the primed chain clears the guarded bar
down to **103.7564×** against a measured floor of **111×**, so it requires **≥ 93.47 % retained
blocking activity** and tolerates a **6.53 %** loss. One binding or blockade assay on
polyamine-modified CV1-hIgG4 settles it — a threshold derived from a conjunction of measured
quantities, not a sweep between invented bounds, which report 197 named as a defect.

**THE CLOSURE IS REFUSED**, on the molecule-class transfer and not on the barrier or the sub-site,
both of which came back admissible. A 6.53 % tolerance on a functional property that was never
assayed is not evidence meeting invariant 7's bar for the one decision that sets the programme
verdict. The species transfer — rat barrier data to the dog — is explicitly **not** the reason; that
is the ordinary transfer invariant 2 governs, declared on the claim.

**What changed is L6's residue, not its status.** It was a chain resting on an unexamined transfer.
It is now *one retained-activity measurement on one modified antibody, with a 6.53 % tolerance*.

**Inventory.** `molecule_class_transfer_audit` (16 exports: 4 prose anchors, 2 closed vocabularies,
`ClassTransfer`, 9 functions; no new numeric literal — the PS values, the multiplier bracket, the
corner, the priming bracket and the guarded bar are all imported). Credit: the PS measurements and
the multiplier bracket are report 155's; the corner report 211's; the priming bracket report 160's;
the defect class report 208's; the five unassayed properties are `l6_molecular_penetration`'s own
limits, read rather than restated.

**Detector state: every pin at baseline, none repinned.** `escape.__all__` **3778**.

**NOTHING CLOSED AND NO VERDICT MOVED. L6 STAYS PARTIAL ON `binding_stratum_served`. THE PROGRAMME
STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 247 — the chemistry and the load-bearing bonds are on different molecules

**Report 246's pivot is answered from structure, and report 246's propagation is corrected.** Report
246 treated retained blocking activity as a linear coefficient on delivered penetration, which is
the model for OUTRIGHT INACTIVATION. Cationisation does not inactivate: it converts superficial
carboxyl groups into extended primary amines (PMID 11833458), and at a binding interface that is an
AFFINITY SHIFT, entering this arm through `blocked_fraction_at` and therefore saturating. Report
246's 93.47 % threshold is a requirement on the wrong quantity; its arithmetic and its
molecule-class refusal stand.

**The stoichiometric question report 211 named is now counted.**
`l6_penetration_threshold.THE_BLOCKER_WAS_NOT_BINARY` said that abolishing binding "requires
modifying a carboxylate inside the contact interface -- a stoichiometric question" and did not
count. The package already owns the eight cross-interface ion pairs, computed by
`l6_interface_resolution` at a 4.5 A heavy-atom cutoff from three crystal forms and scored on both
sides for canine survival. Split by WHICH MOLECULE CARRIES THE CARBOXYLATE: **six** are anchored on
a CD47 carboxylate paired to a SIRPalpha Lys/Arg/His -- out of the chemistry's reach, because
cationisation modifies the administered protein and that carboxylate is on the target cell -- and
**two** on a SIRPalpha carboxylate. Of those two, **(84, 24) does not form against canine CD47**:
the package's own `salt_bridge_survival()` records canine CD47 position 24 as isoleucine where human
carries the lysine the pair needs, and already scores it LOST. **Against the canine target the
administered protein presents exactly ONE cationisation-vulnerable ion pair out of seven that
form.** Nothing structural is re-typed: `the_bonds_the_chemistry_can_reach()` reads
`salt_bridge_survival()` and a test asserts the count matches its `n_bridges`.

**The engineered agent is the favourable case.** The arm is CV1-hIgG4, an affinity-matured variant,
not wild-type SIRPalpha. Reading `4KJY` ("Complex of high-affinity SIRPa variant FD6 with CD47"),
both crystallographic copies: the SIRPalpha-side interface carries **one** acidic residue where
wild-type `2JJS` carries three, makes **one** SIRPalpha-side ion pair where wild type makes two, and
five of its six charged interface residues are arginine or lysine. Selection for complementarity to
CD47's acidic face put basic residues on the administered side. The one-bond bound holds for wild
type too, because wild type's second SIRPalpha-side pair is the one canine CD47 refuses -- so the
FD6-to-CV1 transfer is declared but is not load-bearing for the count.
`scripts/derive_interface_ion_pairs.py` regenerates the census from deposited coordinates; it needs
network and is not run in CI.

**The worst case needs no modification extent.** Report 246's framing needed the extent of
modification, which nothing owns and which a sweep between invented bounds would have manufactured
(report 197). Price instead the COMPLETE loss of the one reachable bond -- every molecule -- at the
top of `l6_interface_resolution`'s own 0.5-2.0 kcal/mol stipulation, through this arm's own dose
arithmetic at the 111x delivery report 211's corner spends, every other input imported at its
owner's demanding corner. The antagonism constant degrades from a MEASURED CANINE 2.920 nM (PMID
27856424) to 74.933 nM and the required dose moves from **15.6710 to 18.5598 mg/kg** against a
**30 mg/kg** tolerated ceiling: a cost of **2.8887 mg/kg**, leaving **11.4402 mg/kg spare**. The
ceiling is first reached at a total **2.9675 kcal/mol**, **1.4838x** the stipulation's top. Monte
Carlo over the stipulated span: **2000 of 2000** draws clear. The cost is small because at 111x
delivery the free-target term is 5.63 nM against a 747.24 nM erythrocyte CD47 sink -- the dose is
sink-dominated and an affinity shift moves the smaller addend.

**The corner that fails, reported not hidden.** TWO lost bonds at the top of the stipulation total
4.0 kcal/mol, degrade the constant 658-fold to 1922.94 nM and require **92.69 mg/kg**, breaching the
ceiling; the Monte Carlo clears it in only 64.7 % of draws. The structures put the second bond out of
reach, but on ONE residue assignment in an unreviewed canine annotation. Stated as load-bearing.

**Inventory.** `l6_the_chemistry_cannot_reach_the_bond` (25 exports: 5 prose anchors, 2 residue-code
vocabularies, 4 structural constants, `BondReach`, 13 functions). New numeric literals: the 4.0 A
ion-pair cutoff and the two census tables; the interface cutoff, per-bridge energy, antagonism
constant, blocked share, sink, volume, ceiling and 111x delivery are all imported from their owners.
`scripts/derive_interface_ion_pairs.py` is new. Credit: the interface, the eight pairs, their canine
survival and the energy stipulation to `l6_interface_resolution`; the constant to
`l6_measured_blockade_constant`; the dose arithmetic to `l6_dose_to_compartment`; the corner to
`l6_penetration_threshold`; the defect class and the pivot to report 246.

**Detector state: every pin at baseline, none repinned.** `escape.__all__` **3803**.

**NOTHING CLOSED AND NO VERDICT MOVED. L6 STAYS PARTIAL ON `binding_stratum_served`. THE PROGRAMME
STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

## Report 248 — one slot was carrying two factors, and report 245 is corrected

> **WITHDRAWN IN PART AT REPORT 249.** The second factor priced below is a DOUBLE CHARGE:
> report 164 had already placed the same delivered-concentration dependence in the induction
> rate and charged the worst region a 3.1441x slowdown, and its composed activation clears the
> same 0.4997 requirement at 0.6015. Report 245 is restored. The limit cited below as
> `l6_priming_term`'s limit 4 is its limit 5. What survives: report 211's additivity limit is
> still retired on the competing-risks argument, and the delivery portion needing no priming
> still holds. See report 249.

**Report 211's load-bearing limit is retired, on two grounds.** Report 211 ended its own limits list
with "that the two arms' rates add ... is an assumption, not a measurement, and it is this module's
load-bearing one. If the arms compete -- for example if a nitrosourea-damaged cell is a worse
phagocytic target -- the combination overstates the kill." Thirty-seven reports passed with nothing
examining it. (1) **The addition is not an independence assumption; it is what competing risks
give.** The two terms are per-day RATES on one cell population: a cell removed by either route is
removed once, and the hazards add exactly, survival being exp(-(k_phagocytic +
k_chemotherapeutic)*t). No double count is available to find. (2) **The interaction's sign is
measured, and it is the opposite of the feared one.** `l6_priming_term` prices PMID 32198351:
alkylator exposure translocates calreticulin to the target surface and RAISES phagocytosis,
dose-dependently, abolished by a calreticulin-blocking antibody and by 4-PBA. For the direction
report 211 feared, addition is a floor.

**What stands in its place is a defect in the slot itself.** `primed_corner` applies priming as
`1 + index_increase * transfer_coefficient`. `l6_priming_term`'s own limits describe that coefficient
as the INDEX-TO-RATE conversion and sweep it to 0.5; the same module's limit 4 names a SECOND factor
-- the compartment sees only the penetrated fraction of plasma exposure while the priming effect is
priced at full in-vitro magnitude -- and calls it "the largest single unquantified optimism here".
Two physical factors, one slot, only the first ever entered. **They multiply.**

**REPORT 245 IS CORRECTED, AND THE CORRECTION GOES AGAINST THE ARM.** Report 245's finding that
every one of report 211's sixteen corners clears the guarded bar holds at
`transfer_coefficient = 1.0`, i.e. a perfect index-to-rate conversion AND no attenuation. Entering
the compartment's own penetrated fraction (0.22392725897047897) as the second factor, the
unfavourable end of the measured priming bracket **FAILS**: 0.0959660 per day against a guarded bar
of 0.099, a ratio of **0.9694**, where report 245 reported 1.0556. **Report 245's statement that the
chain "meets the letter of invariant 7's bar" is withdrawn.** What survives of report 245 is its
arithmetic, its correction of report 160's stale deferral, and its finding that the deciding
conjunct is `binding_stratum_served` rather than the sweep predicate.

**The requirement is one product.** From `l6_priming_term`'s own `critical_transfer_coefficient`, the
pessimistic delivery corner clears iff the product of the two factors is at least **0.4996897648** at
the unfavourable end of the priming bracket and **0.1070763782** at its favourable end. The index
factor alone is swept to 0.5 by its owner, so at the unfavourable end BOTH factors must sit
essentially at 1.0 simultaneously. Monte Carlo over the index factor on [0.5, 1.0], the exposure
factor on [0.2239, 1.0] and the priming increase across its measured bracket: **2679 of 3000** draws
clear -- not all, and explicitly not a probability, because the exposure factor has no measured
range and its span is bounded by two anchors.

**Most of the delivery bracket needs none of it.** Report 211 already owns
`crossover_multiplier() = 149.818401937046`, above which the phagocytic arm ALONE clears the guarded
bar with no priming, no chemotherapy term and no addition of any kind. Against the measured 111-349x
permeability bracket, **83.6897 %** sits at or above that crossover, and at the bracket top the
phagocytic arm alone reaches **2.3295x** the guarded bar. Priming is load-bearing only in the bottom
**16.31 %** -- which is exactly where MARGIN_GUARD makes the programme decide, so this is not a
closure.

**The one measurement that would settle it** is the shape of the calreticulin dose-response against
compartment-achievable alkylator concentration: a single in-vitro titration deciding whether the
exposure factor sits near 1.0 (saturating) or near 0.2239 (proportional).

**Inventory.** `l6_the_transfer_slot_carries_two_factors` (15 exports: 5 prose anchors, 1 numeric
constant -- the index factor's sweep floor, read from `l6_priming_term`'s own limit text -- and 9
functions). Everything else is imported: the corner, crossover and limit list from
`l6_penetration_threshold`; the bracket, slot, `critical_transfer_coefficient` and declared
inconsistency from `l6_priming_term`; the permeability bracket from `l6_molecular_penetration`; the
guarded bar from `l6_intrathecal_arm`. One export was renamed at registration because the collision
guard caught `what_this_audit_does_not_establish` already belonging to report 246's module.

**Detector state: ONE PIN MOVED, and it moved because a detector fired on this report's own constant.** `INDEX_FACTOR_SWEEP_FLOOR = 0.5` is the only numeric constant this module declares, and `bound_enforcement_audit` caught it on the first full run: the declared bound count moved 24 -> 25 and two pinned assertions failed. The detector's stated invariant is that the UNENFORCED count must not grow, and it did not -- the bound is compared against the product the corner requires in `the_product_requirement()` and is the lower limit of `monte_carlo_the_product()`'s index-factor span. The census reads **25 declared, 25 enforced, 0 unenforced**; the pins are lowered with the reason recorded beside them, and the constant is not renamed out of the detector's reach. `escape.__all__` **3818**.

**NOTHING CLOSED AND NO VERDICT MOVED. L6 STAYS PARTIAL ON `binding_stratum_served`. THE PROGRAMME
STAYS NOT DURABLE: 9 CLOSED, 1 PARTIAL, 0 OPEN.**

### Report 249 — the penetration was already charged, and report 248 charged it twice

`canine_onc.escape.l6_the_penetration_was_already_charged` (15 exports, 10 tests). A correction to
**report 248 — this session's own work** — from the platform's prior work.

**The defect.** Report 248 entered a second factor into `l6_priming_term.primed_corner`'s
`transfer_coefficient` slot: the compartment's attenuation of the priming signal, priced at the
penetrated fraction 0.22392725897047897, concluding that the unfavourable end of the measured priming
bracket fails the guarded bar at 0.9694 and withdrawing report 245 on that basis. **That dependence
already had a slot and report 164 had already used it.** Under report 162's model
`dA/dt = u(1-A)E - lam A` with kill multiplier `1 + e*Abar`, delivered concentration governs `u` (how
fast the activated state switches on), not `e` (how large the per-cell increase is once it is on, and
`e` was measured with the state on). Report 164's `INDUCTION_SCALES_WITH_DELIVERED_CONCENTRATION`
places it in `u` and charges the worst region **3.1441441441441444×** slower induction — exactly
349/111, the ratio of the permeability bracket's ends.

**The arithmetic.** Report 164's worst-region mean activation **0.6014867787410206** clears the
governing requirement **0.4996897647638754** with 1.2037× headroom. Applying report 248's factor on
top gives **0.1346892856704597**, short by **3.7099444271050004×**. The arm clears before the second
factor and fails only because it is applied twice. Report 248's second factor is **WITHDRAWN**;
report 245's "letter of the bar" statement is **RESTORED**. Both by attachment, nothing erased.

**Report 160's limit 5 is discharged, and was never recorded.** Limit 5's complaint is the
*inconsistency* between a full-magnitude priming arm and a penetration-reduced kill arm. Report 164
removed it by reducing the priming arm too, in its own slot; after report 164 both arms are
penetration-reduced. The discharge stood unrecorded through reports 165–248 — **eighty-four
reports** — which is why report 248 found the limit live in its owner's list. This repeats the exact
defect report 245 diagnosed against report 160, against a different limit of the same module.

**Limit numbering corrected.** Report 248 cited `l6_priming_term`'s limit 4; the exposure objection is
limit 5. Limit 4 is the THP-1-to-microglia magnitude transfer, which **still stands** and which
report 248 never read. Corrected in report 248's module and report.

**The absolute level becomes a ratio requirement, not an assay.** Inverting report 164's threshold
under the same proportionality gives `C / C_ref >= t_ref / T`. Over report 162's declared induction
bracket (0.1–4.0 d) and report 164's four anchors: **0.064829–2.593175** at the cellular ceiling,
0.040929–1.637168 at the 180-day/10 % reading, 0.024503–0.980100 at 90 days, **0.012222–0.488873** at
180 days. `monte_carlo_the_exposure_requirement` (3 000 draws): **0.906** met by a compartment poorer
than the characterising condition, median required ratio **0.1844**, `every_draw_is_met` False —
declared a range sweep, not a probability.

**A molecule-class transfer considered and refused.** Borrowing report 175's
`ORDINARY_ORAL_FREE_PLASMA_CEILING_NM = 1000.0` (an oral SHP2 spiro-amine) as the nitrosourea's
plasma level would be exactly the transfer report 246's detector exists to catch. It was considered
and rejected on that ground; the ratio inversion exists so that no absolute concentration has to be
invented.

**No new numeric bound.** `enforcement_census()` stays at 25 declared / 25 enforced / 0 unenforced;
no pinned count moves.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No rate
assigned, no clearance value set. First-class negative result about this session's own work. CP-224
(corrects CP-223). Credit: reports 160, 162, 163, 164, 211 as inventoried in the module docstring.

### Report 250 — the induction half-time is the fast end of one coupled timescale, not a measurement

`canine_onc.escape.l6_induction_persistence_coupling` (16 exports, 8 tests). A model collapsing report
164's parameter-sensitivity, from the platform's own work. Answers the standing flag that framed the
induction half-time as a quantity an assay must supply: this is a computational project, so it is a
modeling task, and invariant 7 closes on *real data OR a rigorous model*.

**The two timescales are one state.** Report 162's induction rate `u` and decay rate `λ` are the
switch-on and switch-off of one molecular state. A primed state switches on faster than it decays or
it never accumulates, so induction and persistence are positively correlated across mechanisms.
Report 164's worst corner — slow induction, short persistence — is the anti-correlated locus, which no
mechanism occupies. The acute LRP1/calreticulin axis is fast-on (1–4 h surface-calreticulin
appearance, report 160) and short-lived (7–30 d phagocytic persistence, report 165); the trained
epigenetic axis is slow-on (days) and long-lived (≥180 d, report 163).

**The residue is one bounded ratio.** Rewritten, the clearance condition is that the state switch on
faster than it decays by `S(persistence) = persistence / threshold(persistence)`, with `threshold` =
report 164's `largest_reference_induction_half_time`. `S` is bounded: **21.9993× at 180 d, rising to
64.9613× only at the 7-day floor**. A priming/memory process beats this by one to two orders of
magnitude.

**Both axes clear the measured range.** report 164's threshold at report 165's 7-day persistence
floor is 2.586 h; a 1-2 h acute induction clears the whole measured range (evaluated directly at the
floor), a 4 h one does not. At ≥180 d persistence report 162's entire declared induction bracket (≤4.0 d) clears.
`monte_carlo_the_coupled_locus` (sampling the two mechanistic axes): **cleared fraction 0.907** (acute
0.99, trained 0.82) against report 164's uncoupled **0.3175**.

**The single residual corner.** Persistence at the 7-day floor with an acute induction slower than
**2.586 h** does not clear; surface calreticulin appears within 1–4 h, so the corner is marginal, not
empty.

**No new numeric bound.** `enforcement_census()` stays at 25 declared / 25 enforced / 0 unenforced;
the module declares no module-level numeric constant.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). The induction
sub-residue is closed by model. The **governing residue is now the stage attribution** of reports
165–169 (myosin-execution, sub-bar, vs actin-scaffold, clears), and the binding stratum carries a
standing **measured** canine refutation of the direct-penetration arm (PMID 40702997) that no arm
whose evidence meets the bar yet overcomes. CP-225. Credit: reports 160, 162, 163, 164, 165 as
inventoried in the module docstring.

### Report 251 — the whole priming-arm residue is one unmeasured biophysical quantity

`canine_onc.escape.l6_the_residue_is_one_biophysical_question` (10 exports, 5 tests). A reduction
composing reports 169 and 250.

**The composition.** Report 250 fixed the induction half-time (fast end of one coupled timescale,
realised sub-day on the acute LRP1/calreticulin axis). Report 169 priced three attributions of the
trained enhancement: myosin-execution only (σ 0.164–0.247, 0/5 governing rows), scaffold (σ=1 exactly,
3/5), basal only (σ 2–3, 5/5). On the governing MGMT-proficient stratum the required shared fraction
is 0.6144 at 0.25 d induction, 0.6800 at 0.5 d, 0.8308 at 1.0 d, passing 1 only at 2.0 d and slower.
The scaffold branch clears the three rows at induction ≤ 1.0 d — and report 250's realised acute
induction (1–4 h) lands on them. So **under the scaffold reading the governing stratum clears; under
the myosin reading it fails**, and nothing else is free.

**The residue.** L6's priming-arm durability reduces to one dimensionless, unmeasured biophysical
quantity: does the trained metabolic capacity increase raise the basal, myosin-independent engulfment
**throughput** (scaffold → clears) or only the braked myosin ATPase (myosin → fails)? This is the gap
report 169's own limit 1 named (F-actin localisation invariance is not throughput invariance).

**Why PARTIAL.** Report 169's myosin reading rests on a real measurement (synaptic F-actin tracks
contact not output, PMID 18332220), read as the basal stage being contact-limited — sub-bar on the
governing stratum. The scaffold reading needs basal throughput capacity-limited, which a localisation
measurement cannot establish. Neither is proven; the conservative reading fails. This is a rigorous
model coming out sub-bar on its conservative branch, not a measurement-deferral — reported OPEN
faithfully per invariant 7.

**No new numeric bound; no new unowned rate literal.** `enforcement_census()` 25/25/0; shares and
required fractions read live from reports 169 and 165.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set. The governing residue is now one named biophysical quantity. CP-226. Credit: reports 165,
169, 250.

---

## Report 252 — a flux model rules out the contact-limited leg of L6's conservative reading

Module `l6_the_basal_stage_is_not_contact_limited`. The modelling task report 251 named: decide
whether the basal, myosin-independent engulfment **throughput** is contact-limited (report 169's
conservative *myosin* reading → fails) or capacity-reachable (report 169's *scaffold* reading →
clears).

**Three candidate limits.** The basal stage is Arp2/3-branched-actin pseudopod zippering, limitable
by contact (ligand density, receptor diffusion), polymerisation flux (G-actin, barbed-end density,
ATP — the trained-capacity axis, PMID 34740960), or membrane tension/load. Only the flux limit is the
scaffold reading; only it is reached by a capacity increase.

**The contact leg does not survive.** Capture of the next ligand by 2-D receptor diffusion scales as
`s²/(4 D_R)`; advance over that spacing scales as `s/v`. Crossover `s* = 4 D_R/v = 0.27–4.0 µm` for
transferred membrane-protein diffusion (0.02–0.1 µm²/s) and measured cup velocity (0.1–0.3 µm/s).
Physiological opsonin spacing (10–100 nm) is one to two orders below that; even the most
contact-favouring corner (0.267 µm) exceeds the sparsest opsonin spacing. Mid-box, advance is 20×
slower than capture. So bond capture is faster than advance everywhere a measurable phagocytic index
exists — the basal stage is **not contact-limited**, and F-actin localisation invariance (a
contact-set *stock*, PMID 18332220) places no ceiling on polymerisation *throughput* (a flow).

**What is left.** The conservative reading now rests only on the tension/stall leg. The measured cup
velocity (0.1–0.3 µm/s) sits below the single-filament free ceiling (~0.63 µm/s), so the edge runs
under load but — engulfment completing — below stall; below stall, more barbed ends and G-actin raise
velocity. The sole residual quantity: is the leading edge barbed-end/membrane-crowding **saturated**?
Unmeasured.

**Why PARTIAL.** The model **leans to the capacity-reachable (scaffold) reading** but on transferred,
order-of-magnitude constants and one unresolved saturation quantity — sub-bar. Per invariant 7 a
rigorous model that does not meet the bar is reported as it stands.

**No new numeric bound; no new unowned rate literal.** `enforcement_census()` 25/25/0;
`unowned_rate_literals()` 1; `prose_only_values()` 11 (the actin monomer increment 0.0027 µm is now
owned by `ACTIN_MONOMER_INCREMENT_UM`, giving the l8 modules that cite 2.7 nm a constant to import);
typed-constant census 301/318 unchanged.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set; `binding_subcompartment().cleared_systemically` and `.is_served_under_the_bar` stay
`False`. CP-227. Credit: reports 165, 169, 251; transferred actin biophysics (Pollard 1986; Mogilner
& Oster 1996; Herant, Heinrich & Dembo 2006).

---

## Report 253 — the first effector-cell-class detector, run against report 160's limit 4

Module `l6_the_magnitude_is_a_cell_class_transfer`. Report 208 named *molecule-class transfer* as a
defect class and report 246 built its detector; the sibling class **effector-cell-class transfer**
was never built. Report 160's limit 4 names one and the package never ran a detector against it. This
builds the detector and runs it.

**What it finds.** The priming arm's requirement-clearing rests on one bracket,
`ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET = (0.15, 0.70)` (read live). The detector decomposes it:

- **Existence — CLEAN.** PMID 32198351 demonstrated the alkylator-induced, calreticulin/LRP1-mediated
  phagocytosis increase *in primary microglia*, the CNS-resident effector this route uses. The
  phenomenon is measured in the target effector class; the arm is not resting on a cross-class
  extrapolation of a phenomenon.
- **Magnitude — CLASS_CHANGED.** The bracket (0.15–0.70) is a differentiated-monocytic-line (THP-1)
  number against human glioma lines, applied to microglia. This is report 160's own limit 4.

**Direction unmeasured.** The measured quantity is a *fractional* index increase, which normalises to
baseline (mitigating) — but a fractional increase shrinks near a cell's recognition ceiling, and
microglia are high-constitutive phagocytes, so the microglial magnitude could be *smaller* than the
monocytic one (aggravating). Both are mechanism-based inferences, not measurements; the detector
refuses to assign a direction.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set. The audit confirms the arm's numeric foundation is an effector-cell-class transfer whose
direction is unknown — a load-bearing optimism the arm's PARTIAL status already carries — and retires
the roadmap's "read report 160's limit 4" item. Census 301/318, `unowned_rate_literals` 1,
`prose_only_values` 11, `duplicate_ownership` 15, `enforcement_census` 25/25/0 — all unchanged.
CP-228. Credit: reports 160 (PMID 32198351), 208, 246.

---

## Report 254 — the leading edge is not barbed-end saturated; the flux chain's terminal state

Module `l6_the_edge_is_not_barbed_end_saturated`. Resolves the residual report 252 named: is the
pseudopod leading edge saturated for force-transmitting barbed ends?

**Neither saturation mode holds.** Steric: close-packing ~7 nm filaments gives a ceiling ~2e4 barbed
ends/µm²; observed leading-edge density is ~1e2–1e3/µm², one to two orders below — headroom to add
ends. Monomer competition: adding ends at a fixed G-actin pool would not raise velocity, but the
trained-capacity axis raises the pool and profilin-actin as well as Arp2/3 nucleation (PMID 34740960),
and branched networks adapt density to load (Bieling et al., Cell 2016) — the competition is relieved
by the same axis that adds the ends. With report 252's below-stall result, the residual resolves **in
the scaffold direction**: a capacity increase reaches the basal, myosin-independent throughput.

**The flux chain's terminal state.** Every biophysical leg of report 169's conservative reading now
leans scaffold — induction fast (250), not contact-limited (252), not edge-saturated/below stall
(254). It still does **not** close the route, for two explicit, non-deferral reasons: (1) every
constant is transferred, none canine, and the governing stratum's canine opsonin density is
unmeasured; (2) report 169's attribution is weighted by counted measured convertibility titrations —
two for myosin, zero for the actin stage — and a *modelled* convertibility argument does not overturn
a *measured* balance under report 169's own rule. A rigorous model landing favourable but sub-bar is
reported as it stands (invariant 7).

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set; `binding_subcompartment()` booleans stay `False`. Census 301/318, `unowned_rate_literals`
1, `prose_only_values` 11, `duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-229.
Credit: reports 169, 250, 252; transferred actin-network mechanics (Mogilner & Oster 1996; Bieling
et al. 2016).

---

## Report 255 — the mixed-enhancement continuum report 169 left as a bracket, priced

Module `l6_the_split_continuum_is_priced`. Report 169's limit 4 conceded its three attribution
branches are not exhaustive — a mixed enhancement gives a conversion ratio between them. This prices
the family.

**The three branches are one line.** With `p` the fraction of the trained capacity increase on the
myosin component, `ratio(p) = [p·m_req+(1-p)(1-m_req)]/[p·m_meas+(1-p)(1-m_meas)]` reproduces report
169's branches exactly: p=1 → myosin (0.16–0.25), p=0 → basal (2–3), p=0.5 → scaffold (1.0, because
the mix cancels). Not three hypotheses; three points on one continuum.

**Per-row clearing thresholds (analytic, no bisection).** The ratio falls monotonically with p; the
worst-case clears each governing row for p below:

| induction (d) | requirement | p* |
|---|---|---|
| 0.25 | 0.6144 | 0.7096 |
| 0.5 | 0.6800 | 0.6685 |
| 1.0 | 0.8308 | 0.5831 |
| 2.0 | 1.1439 | 0.4221 |
| 3.0 | 1.4599 | 0.2584 |

The three fast rows (≤1.0 d, where report 250's realised induction lands) clear for any split up to
p ≈ 0.58–0.71 — a majority of the range. **But report 169's measured titration balance (two myosin
convertibility titrations, zero actin) places the evidence-weighted split near p=1, above every
fast-row threshold, in the failing region.** Same conclusion report 169 reached, now quantified over
the whole family rather than three points.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set. Census 301/318, `unowned_rate_literals` 1, `prose_only_values` 11, `duplicate_ownership`
15, `enforcement_census` 25/25/0 — unchanged. CP-230. Credit: reports 165, 166, 169 (PMID 18332220,
34740960).

---

## Report 256 — a consolidated, terminal assessment of the L6 priming arm

Module `l6_the_priming_arm_assessment`. An aggregator: it reads the live verdicts of reports 160–255
and states, in one place, where the immunophagocytic priming arm stands. It computes no new quantity
and sets no clearance value.

**Three binding-stratum arms; only priming has headroom.** Direct small-molecule penetration is
refuted by a MEASURED canine case (PMID 40702997). Antibody delivery penetrates the barrier worse and
its one delivery route is an unassayed molecule-class transfer (report 246). Immunophagocytic priming
primes resident microglia to engulf the cell *in situ*, so it needs no kill from outside the
compartment — the one arm with headroom, priced by reports 160–255.

**The arm leans scaffold on every modelled flux/attribution leg** (read live): induction fast (250),
not contact-limited (252), edge not saturated / below stall (254), attribution continuum clears the
fast rows for a majority of the split (255). Its magnitude's existence is measured in the target
effector class (253).

**Why still PARTIAL — the single would-move-it measurement.** Two reasons, neither a
measurement-deferral: (1) every biophysical constant is transferred, none canine, and the governing
stratum's canine opsonin density is unmeasured; (2) report 169's attribution is weighted by counted
MEASURED convertibility titrations (two myosin, zero actin), placing the evidence-weighted split in
report 255's failing region — a modelled convertibility argument does not overturn a measured
titration. The single measurement that would move the route is **a measured actin-throughput
convertibility in a trained (ideally canine) microglial phagocytic cup**. The programme does not have
it; the modelling line is not entitled to assume it. This is the terminal state.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set; `binding_subcompartment()` booleans stay `False`. Census 301/318, `unowned_rate_literals`
1, `prose_only_values` 11, `duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-231.
Credit: reports 160, 169, 246, 250, 252, 253, 254, 255; read live.

---

## Report 257 — the priming-arm residue, rewritten from a measurement gap into a modelling target

Module `l6_the_convertibility_is_a_modelling_target`. Report 256 named the residue as an absent
measurement ("the programme lacks a measured actin-throughput convertibility titration"). For an
entirely computational programme that framing is wrong: the residue is a quantity to be **modelled**,
not awaited. This report rewrites it and carries the model one step on.

**The target quantity.** On report 255's continuum the route clears a governing row when the basal
actin stage absorbs at least `1 - p*` of the trained capacity increase. Read live from report 255's
thresholds, the three fast governing rows (≤ 1.0 d) clear at **low** portions — ~0.29, ~0.33, ~0.42.

**The model.** Report 169 *measured* that the myosin stage converts through a biosynthetic channel
(NMM IIA abundance). The basal actin stage is rate-limited by its own machinery abundance (G-actin
pool, Arp2/3 nucleators; reports 252, 254), supplied by the *same* channel. Trained immunity is a
broad, non-stage-selective reprogramming (PMID 34740960), so the model expects the actin stage to
convert too — a portion of order one-half, which clears the fast rows.

**Why it still does not close.** The model fixes the *existence and channel* of actin convertibility,
not its *magnitude relative to myosin* (the split `p`). Pinning `p` below `p*` needs the
stage-specific trained proteome, which is neither measured nor derivable from the polymer physics of
252/254 (those fix that actin throughput *responds* to its pool, not the *size* of the
training-induced response). A myosin-selective proteome (`p` above `p*`) stays admissible; assigning
`p ≈ 0.5` would be an assumption, and `ClosureLedger` refuses sub-bar closure.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set; `binding_subcompartment()` booleans stay `False`. Census 301/318, `unowned_rate_literals`
1, `prose_only_values` 11, `duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-232.
Credit: report 255 (thresholds, read live), 252/254 (actin flux response), 169/166 (measured myosin
channel; PMID 34740960, 18332220).

---

## Report 258 — report 256's arm enumeration, anchored to the named table

Module `l6_the_arm_enumeration_is_anchored_to_the_table`. Invariant 7 requires completeness to be
claimed against a *named external taxonomy*. Report 256 listed three binding-stratum mechanism-classes
(small-molecule penetration, antibody delivery, immunophagocytic priming) without anchoring to the
package's named taxonomy: `program_simulation.ARM_TABLE` (seven arms) × `L6_SUBCOMPARTMENTS` (four
strata), as `l6_arm_access_resolution` resolves them. This report checks report 256 against it.

**What report 256 left out.** Classified by mechanism, the seven ARM_TABLE arms are five
small-molecule arms, one antibody arm (caninized anti-CD20 mAb), and one **trafficking effector**
(tandem CD19/CD20). Report 256 omitted the trafficking effector — the single arm with the highest
*aggregate* CNS reach (`cns_access = 1.0`, ~47 % of the aggregate delivered rate). The complete named
enumeration of binding-stratum mechanism-classes is **four**, not three: small-molecule penetration,
antibody delivery, trafficking effector, immunophagocytic priming. Report 256 named three of four.

**Why report 256's conclusion survives.** Resolved against the stratum table rather than the aggregate
scalar, the omitted arm adds no binding-stratum headroom: the small-molecule and antibody arms reach
by partition from blood and the binding stratum carries `reached_systemically = False` (zero delivered
there); the trafficking effector's reach is **refuted** — `l6_arm_access_resolution` reads the
literature (PMID 32468322: lymphoma enters the sealed endoneurium by perineural contiguous spread, not
transbarrier traffic) and its engagement fraction has no canine bracket (report 203). Priming is the
one class that does not depend on reaching the stratum from outside, and it is sub-bar (reports
160–257). The correction is to the **enumeration**, now anchored to the named table; the conclusion
(priming is the headroom arm) holds.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set; `binding_subcompartment()` booleans stay `False`. Census 301/318, `unowned_rate_literals`
1, `prose_only_values` 11, `duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-233.
Credit: `program_simulation.ARM_TABLE`; `l6_arm_access_resolution` (reports 132, 203, PMID 32468322),
read live; priming sub-analysis reports 160–257.

---

## Report 259 — the gate is evidence-driven, so the PARTIAL verdict is earned, not asserted

Module `l6_the_gate_is_evidence_driven_not_asserted`. An adversarial integrity check: after reports
160–258 all left L6 PARTIAL, is `is_served_under_the_bar` actually *computed* from the evidence, or
hardcoded `False`?

**The gate is a conjunction.** `SubCompartment.is_served_under_the_bar` returns `True` only when a
route's clearance value is `True` **and** its grade is one `Grade.closes` admits — MEASURED,
TRANSFERRED or DERIVED (invariant 7's *real data OR a rigorous model*). An ungraded `True` cannot
exist; an ASSUMED/CONTRADICTED `True` does not serve. It is a function of the record, not a stored
answer.

**The gate is not rigged.** A `synthetic_served_compartment` (software-verification object, never
added to `L6_SUBCOMPARTMENTS`, carrying no biological claim) with a `True` systemic value graded
DERIVED makes the gate return `True`. So the gate *would* flip on a rigorous model; the live binding
stratum reads `False` because its evidence falls short — the finding reports 160–258 reached and
declined to overstate. (Report 241 found the opposite defect — no grade could reach the gate — and
report 243 repaired it; this confirms the repair holds and reports 249–258 did not undo it.)

**No pass was fabricated.** The live binding stratum's clearance values are still `False`/`None` after
all of this turn's work; the gate stays `False`. That is the honest shape of a sub-bar modelling line.

**Verdict.** Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No clearance
value set. Census 301/318, `unowned_rate_literals` 1, `prose_only_values` 11, `duplicate_ownership`
15, `enforcement_census` 25/25/0 — unchanged. CP-234. Credit: `l6_site_resolution` (reports 225, 226,
241, 243); `evidence.Grade.closes` (invariant 7), read live.

---

## Report 260 — CTVT's three PARTIAL routes, re-grounded in 2025-26 evidence, still do not close

Module `ctvt_partial_routes_stay_sub_bar`. First disease after lymphoma. CTVT is the programme's
**positive control**: vincristine monotherapy closes 7/10 routes on MEASURED complete remission, OPEN
only on a documented rare-failure minority (L1 P-gp efflux, L6 metastasis, L9 immune evasion). This
report asks whether current evidence or an obtainable combination closes any, reading `ctvt_ledger`
live.

**L1** — vincristine CR 93.1–98.9%; second-line (doxorubicin/lomustine/radiation) named but
"extensive cohort studies required to confirm efficacy in resistant cases" (Pimentel et al., Vet Comp
Oncol 2025, [DOI](https://doi.org/10.1111/vco.13038), PMID 39805316); resistant molecular basis
GNG4/XPO1/KCNJ3, "preliminary" (López-Valbuena et al., Res Vet Sci 2026,
[DOI](https://doi.org/10.1016/j.rvsc.2026.106197), PMID 42001618); toceranib synergy in vitro only
([DOI](https://doi.org/10.3389/fvets.2022.972185), PMID 36061122). A non-ABCB1-substrate salvage
(lomustine, radiation) bypasses the efflux **by mechanism**, but resistant-subset remission is
unconfirmed → favourable-but-unconfirmed → PARTIAL stands.

**L6** — low metastatic potential, vincristine effective across sites ([DOI](https://doi.org/10.3390/ani15121675),
PMID 40564228); but a documented brain/ocular metastatic complete-response-then-relapse-and-death
([DOI](https://doi.org/10.1111/j.1748-5827.2000.tb03187.x), PMID 10812546) — a MEASURED in-stratum
refutation. Sub-bar.

**L9** — MHC-low evasion, TGF-β depressed in vincristine-resistant animals linking evasion to the
resistant minority ([DOI](https://doi.org/10.1111/vco.12388), PMID 29508538). Load-bearing where host
immunity is impaired, unaddressed by an obtainable agent. Sub-bar.

**Cross-disease pattern.** L6 is PARTIAL in both lymphoma and CTVT for the same reason — a CNS /
peripheral-nerve sanctuary no obtainable systemic agent clears, each with a MEASURED refutation
(lymphoma PMID 40702997; CTVT PMID 10812546). The recurring irreducible route is the **sanctuary**,
not the primary.

**Verdict.** CTVT holds at **7/10 CLOSED, 3 PARTIAL, OPEN** — positive control intact; no route moved;
no clearance value set. Even for the one reliably curable disease the method does not manufacture a
tenth closure the evidence does not earn. The repo's pre-existing 2026 CTVT PMIDs (42001618, 42339102)
were independently re-verified against PubMed as real. Census 301/318, `unowned_rate_literals` 1,
`prose_only_values` 11, `duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-235.
Credit: `ctvt_escapes.ctvt_ledger` (read live); literature PubMed-verified.

---

## Report 261 — The universal binding axes of the atlas: immune and sanctuary

Module `the_universal_binding_axes`. A meta-analysis over all 22 enumerated ledgers (read live via
`registry.ESCAPE_REGISTRY`), tallying non-closure per external-taxonomy axis.

**Finding.** Exactly two axes are non-closed (OPEN or PARTIAL) in every one of the 22 diseases:
**immune** (20 OPEN, 2 PARTIAL) and **sanctuary** (17 OPEN, 5 PARTIAL). No other axis reaches 22/22
(next: phenotypic/metabolic/heterogeneity/bypass at 21). The near-cured positive control isolates them:
CTVT closes 7/10 and the survivors are sanctuary (L6), immune (L9) and a disease-specific
pharmacokinetic residue (L1 efflux) — so the two universal axes are exactly the ones left standing once
the floor of mostly-open universes is removed.

**Mechanistic reading.** Both universal axes resist *better drugs*: sanctuary is a delivery/compartment
barrier (a pharmacology of place) and immune is a host-state barrier. Every other axis is in principle
answerable by a better or combined cytotoxic; these two are answerable only by changing where the drug
goes or what the host immune system does. That is why they persist.

**Status.** DERIVED meta-analysis; prices nothing, moves no route. Falsified if any disease's immune or
sanctuary axis closes to the bar. Completeness only against the named taxonomy (Hanahan 2022 + Holohan
2013 / Vasan 2019). Census 301/318, `unowned_rate_literals` 1, `prose_only_values` 11,
`duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-236. Credit:
`registry.ESCAPE_REGISTRY` (read live), `ctvt_escapes.ctvt_ledger`.

---

## Report 262 — The osteosarcoma immune axis: two obtainable immune agents, one convergent subset ceiling

Module `the_osteosarcoma_immune_axis_hits_a_subset_ceiling`. An honest closure attempt (task 30) on the
atlas's most tractable immune route — osteosarcoma is the only disease outside the positive control where
L9 (immune) is PARTIAL not OPEN.

Two independent obtainable immune agents converge on the same ceiling: neoadjuvant systemic VSV-IFNβ-NIS
(long-term tail ~one dog in three, pre-immune subset; Makielski 2023, PMID 37965295, already in the
ledger) and the classic liposome/MTP-PE (mifamurtide) in a **randomized double-blind** canine trial —
median survival 222 vs 77 days, 4/14 metastasis-free beyond a year (MacEwen 1989,
[DOI](https://doi.org/10.1093/jnci/81.12.935), PMID 2733037). Both leave the metastatic majority
uncontrolled; L-MTP-PE's comparator was amputation alone (pre-carboplatin SoC), so its benefit is not
established above modern SoC.

**Verdict.** L9 stays PARTIAL — durable in a minority subset, not for the majority. The most tractable
immune route does not close even against its best obtainable agent in a randomized trial, corroborating
report 261's host-state-barrier reading of the immune axis. Reads `osteosarcoma_ledger` live; prices
nothing, moves no route. Census 301/318, `unowned_rate_literals` 1, `prose_only_values` 11,
`duplicate_ownership` 15, `enforcement_census` 25/25/0 — unchanged. CP-237.

---

## Report 263 — The thyroid sanctuary axis: a sanctuary-defeating delivery gated by tumour subtype

Module `the_thyroid_sanctuary_axis_hits_a_subset_ceiling`. The sanctuary-axis counterpart to report 262,
on the atlas's most tractable sanctuary case — thyroid carcinoma, where L6 is PARTIAL on radioiodine.

I-131 is concentrated by the sodium-iodide symporter, delivering β radiation to iodine-avid tumour
wherever it is (distant metastases included) — the cleanest atlas example of defeating a sanctuary by
biological targeting rather than potency. MEASURED, dose-dependent: higher specific administered
activity improved response (OR 10.28, p = 0.02; 32 dogs; Chamseddine 2025,
[DOI](https://doi.org/10.1111/vco.13070), PMID 40467525). But it is gated by subtype — non-iodine-avid
/ medullary tumours do not concentrate it, and M-stage still worsens survival (p < 0.01) — so it closes
the sanctuary for a subtype, not the population. L6 stays PARTIAL.

**Both universal axes hit a subset ceiling.** With report 262: immune (osteosarcoma, immunotherapy,
closes for a pre-immune/durable-tail subset, host-state barrier) and sanctuary (thyroid, radioiodine,
closes for an iodine-avid subtype, compartment-access-by-subtype barrier) each close only in a subset on
their most tractable cases, for mechanistically distinct reasons. That is why these two are the
universal blockers: the others yield to a better drug; these yield only where the host's or tumour's
biology already admits the answer.

Reads the thyroid ledger live; prices nothing, moves no route. Census 301/318, rate 1, dup 15, prose 11,
bounds 25/25/0, citation fixture 398 (PMID 40467525 already present) — all unchanged. CP-238.

---

## Report 264 — Distance to a durable programme is the two-axis blockade (capstone)

Module `the_distance_to_durable_is_the_two_axis_blockade`. Capstone of the universal-axis arc (261-263).
Reads all 22 ledgers live and counts, per disease, how many of the two universal axes (immune, sanctuary)
are PARTIAL ("begun") rather than fully OPEN.

**The atlas stratifies 1/5/16.** Both begun: CTVT alone — the mechanism of its positive-control status
(vincristine near-solves immune; rare metastasis near-solves sanctuary → 7/10 routes closed; yet report
260 shows it stays PARTIAL on both). One begun: osteosarcoma (immune); hepatocellular, insulinoma,
mammary, thyroid (sanctuary) — the single-universal-axis frontier. Neither begun: the remaining 16 — both
universal axes fully OPEN.

**Organizing principle.** Distance to durable is set not by the potency-answerable axes but by the two
host-state / compartment-access axes; a disease's atlas position is how many of those two it has begun.
Durability requires closing both for the population, and no disease does — the honest atlas-wide answer to
"will any enumerated programme hold": none, because of the two-axis blockade.

DERIVED capstone meta-analysis; prices nothing, moves no route. Census 301/318, rate 1, dup 15, prose 11,
bounds 25/25/0, citation 398/398 (no new PMIDs) — all unchanged. CP-239.

---

## Report 265 — The sanctuary axis is PARTIAL by four mechanisms, one wall

Module `the_sanctuary_axis_is_partial_by_four_mechanisms_one_wall`. Mechanistic refinement of the
universal-axis arc (261-264). Reads the five sanctuary-PARTIAL ledgers live and classifies each L6
closing-mechanism (failing loudly if a live string stops matching).

**Four mechanism families, one wall.** escape-by-rarity (CTVT, hepatocellular); systemic cytostatic
interval-control (insulinoma); perioperative-window antimetastatic prophylaxis (mammary);
biological-targeting delivery (thyroid). All five PARTIAL, none CLOSED — because none of the four
eradicates the established macrometastatic reservoir for the population. The sanctuary axis's
irreducibility is therefore mechanism-independent, which is why report 261 finds it universal; closing it
needs a modality that eradicates established distant disease subtype-agnostically (the falsifier).

DERIVED cross-cut; re-cites no PMID (census unchanged 398/398), moves no route. Census 301/318, rate 1,
dup 15, prose 11, bounds 25/25/0, saturation equal — all unchanged. CP-240.

---

## Report 266 — The immune axis is the more resistant universal axis

Module `the_immune_axis_is_the_more_resistant_universal_axis`. Immune-axis counterpart to report 265 and
the close of the universal-axis arc (261-266). Reads the immune-axis routes live and compares against the
sanctuary family of report 265.

**Immune PARTIAL in only 2 diseases (vs sanctuary's 5), both host-state.** CTVT (host-competence-gated
clearance; fails in immunosuppressed subset) and osteosarcoma (subset durable-tail immunotherapy;
non-responding majority open). One wall: closure for the responding/immunocompetent subset only. Begun in
fewer diseases and by a narrower mechanism set (2 families vs 4), the immune axis is the MORE RESISTANT
universal axis — its wall is a single host-state barrier, the sanctuary's a compartment/reservoir problem.
Closing it for a population needs an agent that converts the immune-cold majority (the falsifier).

DERIVED comparison; re-cites no PMID (census unchanged 398/398), moves no route. Census 301/318, rate 1,
dup 15, prose 11, bounds 25/25/0, saturation equal — all unchanged. CP-241.

---

## Report 267 — The two universal axes are grounded in the named external taxonomy

Module `the_universal_axes_are_grounded_in_the_named_taxonomy`. Robustness check on report 261's
foundation, reusing audit.audit_universe (EXTERNAL_TAXONOMY = Hanahan 2022 hallmarks + Holohan 2013 / Vasan
2019 resistance) across all 22 ledgers.

**Not an enumeration artifact:** immune and sanctuary enumerated 22/22, complete_against_taxonomy 22/22,
zero NEW_GAP on either. **Canonical, not idiosyncratic:** immune maps to H7 "avoiding immune destruction"
(Hanahan hallmark); sanctuary to H6 "invasion & metastasis / sanctuary seeding" (hallmark) AND R7
"pharmacological sanctuary (CNS/privileged site)" (Holohan resistance) — doubly grounded. Immune is a
single core hallmark. The two axes a durable programme cannot close are exactly the two an external
hallmark/resistance taxonomy names as central escape categories — independent corroboration of report 261.

DERIVED robustness check; reuses audit_universe (no rebuild); re-cites no PMID (census unchanged 398/398),
moves no route. Census 301/318, rate 1, dup 15, prose 11, bounds 25/25/0, saturation equal — all unchanged.
CP-242.

---

## Report 268 — The sixteen neither-begun diseases, ranked by nearest-miss

Module `the_neither_begun_diseases_rank_by_nearest_miss`. Completes the two-axis atlas (264/265/266) by
ranking the 16 diseases that have begun neither universal axis. Reads their immune/sanctuary routes live
and grades the nearest-miss: an OPEN universal-axis route graded MEASURED carries a measured-but-sub-bar
foothold; a non-measured OPEN route has nothing engaged.

**4 engaged-but-sub-bar (highest-value targets), 12 nothing-engaged.** Immune footholds: hemangiosarcoma
(anti-eVim vaccine + doxorubicin), mct (gilvetmab), melanoma (Oncept + gilvetmab). Sanctuary foothold:
urothelial (local trigonal/obstructive modalities). Three of four footholds are immune (PD-1 /
therapeutic-vaccine engagement is most available even among the not-begun), one sanctuary. The twelve need
a de-novo effector. All 16 remain OPEN on both universal axes; the ranking moves no route.

DERIVED cross-cut; returned descriptors have PMIDs stripped (module adds no citation; census unchanged
398/398). Census 301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/25/0, saturation equal — all
unchanged. CP-243.

---

## Report 269 — The four nearest-miss targets hold sub-bar after a 2026 re-examination (negative result)

Module `the_nearest_miss_targets_hold_after_a_2026_reexamination`. Tests the frontier of report 268: does
2025-2026 canine literature push any of the four nearest-miss targets over the closure bar? No. Reads the
four routes live; all remain OPEN and sub-bar; no route moves.

Per target (full PubMed-attributed citations with DOIs in reports/269; module names evidence by kind only):
hemangiosarcoma/immune — anti-eVim vaccine now fully published, 1-yr 44% vs 14% but median OS NS (durable
minority); mct/immune — a NEW 2026 radiotherapy + gilvetmab combo (n=18) "did not provide durable tumour
control"; melanoma/immune — anti-PD-1 ORR ~20%, subset only; urothelial/sanctuary — 2026 radiotherapy
improves local/obstructive compartment but excludes/does not address distant disease. Mechanistic note:
corticosteroid pretreatment attenuates PD-1 blockade in dogs (supports report 266's host-state wall).

The two-axis blockade is not relieved by the latest evidence. DERIVED negative result; module adds no PMID
(census unchanged 398/398). Census 301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/25/0,
saturation equal — all unchanged. CP-244.

---

## Report 270 — The drug universe is diffed against ATC L01: closing selection-bias hatch M7

Module `the_drug_universe_is_complete_against_atc_l01`. The methodological self-audit's route M7
(selection bias: candidate universes built from our own list) was PARTIAL because `audit.py` diffs the
ESCAPE universe against external taxonomies but the DRUG universe had never been diffed. This report builds
the diff: the 25-agent therapy catalogue is matched BY MECHANISM against the external WHO ATC L01
antineoplastic taxonomy (L01A-L01F, L01X). All seven level-2 families are populated -> the drug categories
are externally anchored, not self-invented.

Reported, not hidden: 2 agents outside L01 (prednisolone, piroxicam) as supportive adjuncts; 6 L01X
level-3 coverage gaps (methylhydrazines, photodynamic, retinoids, HDAC, hedgehog, PARP) with no catalogued
canine agent. These are coverage gaps, not category bias.

Effect: M7 PARTIAL -> CLOSED (control cited: this module). The methodological verdict stays honestly OPEN
(M1 leakage and M6 multiplicity remain open); ledger now 6 CLOSED / 1 PARTIAL / 2 OPEN. MEASURED control;
no PMID cited (ATC is a classification), census unchanged 398/398. Detector pins unchanged (301/318, rate
1, dup 15, prose 11, collide 19, bounds 25/0, saturation equal). CP-245.

---

## Report 271 — The novel frontier is selective under a randomized-label null (hatch M6)

Module `the_frontier_is_selective_under_a_label_shuffle_null`. The methodological self-audit's route M6
(multiple-hypothesis inflation) was OPEN with no control, on the reasoning that the ranking emits no
p-values. But the engine DOES select -- it calls the Pareto front-0 set the "novel frontier" -- and
selecting the non-dominated set over 300 pairs on 5 objectives is a multiplicity problem (high-dim Pareto
fronts inflate). This report builds the mission-mandated randomized-label control: it permutes each
objective column across pairs (preserving marginals, destroying concordance) and compares the observed
front-0 size to the null.

Result (seed-fixed): observed front-0 = 8 pairs vs null median 19 (p05-p95 = 10-27), one-sided lower-tail
p = 0.026. The frontier is SELECTIVE, below the null's 5th percentile -- not mere high-dimensional
inflation. Fast non-dominated-set routine verified to match canine_onc.pareto on the observed matrix.

Effect: M6 OPEN -> PARTIAL (control cited: this module). Live facet (selection inflation) controlled;
latent facet (p-value correction once any hypothesis test is emitted) stays open. Methodological verdict
stays OPEN with M1 the one fully-open hatch; ledger now 6 CLOSED / 2 PARTIAL (M3, M6) / 1 OPEN (M1).
MEASURED control; permutation is a randomized-label null, not fabricated biology; no PMID (census
398/398). Detector pins unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/0, saturation
equal). CP-246.

---

## Report 272 — The frontier's selectivity is robust across null constructions and seeds (hatch M6)

Module `the_frontier_selectivity_is_robust_across_nulls`. Report 271 showed the Pareto "novel frontier" is
selective under a single randomized-label null; it flagged null-dependence as a limitation. This report
re-tests under a structurally different null (bootstrap-independence: column resample WITH replacement, vs
271's permutation WITHOUT replacement) across three seeds each.

Result (seed-fixed, 300 draws/cell): observed front-0 = 8 is below the null median (~17.5-19) in all 6
cells, one-sided p <= 0.030, selective in every cell. The selectivity is robust to null construction and
seed. Reuses report 271's engine and front-0 routine.

Effect: HARDENS report 271's M6 control; does NOT change M6's grade (stays PARTIAL, p-value facet open).
Ledger unchanged: 6 CLOSED / 2 PARTIAL / 1 OPEN, verdict OPEN. MEASURED control; nulls are randomized-label
controls over real objective values, not fabricated biology; no PMID (census 398/398). Detector pins
unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/0, saturation equal). CP-247.

---

## Report 273 — The network-propagation objective is decision-relevant but not baseline-validated (invariant 6)

Module `the_propagation_objective_is_decision_relevant_but_unvalidated`. Runs AGENTS invariant 6 ("beat a
baseline or drop it") on the combination engine's RWR `mechanistic_complementarity` objective -- a test
never run on the platform itself. Baseline swaps only the propagation step (multi-hop RWR -> 1-hop
direct-neighbour overlap), keeping entry-distinctness.

Result (deterministic): Spearman(RWR, baseline) = 0.67; RWR reaches 58 nonzero pairs vs baseline's 26
(multi-hop connects target sets with no shared direct neighbour); swapping changes the Pareto novel
frontier (8 vs 10 pairs, Jaccard 0.64). So RWR is non-redundant AND decision-relevant -- but "changes
decisions" is not "beats the baseline": without canine combination ground-truth (M3's open site), its
changes cannot be shown to be improvements. Retention is UNVALIDATED (hypothesis-generating heuristic, not
validated predictor).

Effect: does NOT move M3 (stays PARTIAL) -- gives its grade teeth (the missing baseline changes ~4 frontier
pairs, not a formality). Methodological ledger unchanged 6 CLOSED / 2 PARTIAL / 1 OPEN. MEASURED; Spearman
computed dependency-light in numpy (tie-averaged); no PMID (census 398/398). Detector pins unchanged
(301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/0, saturation equal). CP-248.

---

## Report 274 — The complementarity ranking is robust to the RWR restart parameter (no-tuning control, M5)

Module `the_complementarity_ranking_is_robust_to_the_restart_parameter`. Report 273's RWR complementarity
objective carries a free parameter (restart, default 0.3) -- a potential metric-gaming lever (M5). This
report sweeps restart over {0.1..0.5}: the ranking is essentially invariant (Spearman >= 0.9995 vs
default) and the novel frontier is identical across the low-restart regime containing the default
(restart <= 0.3 -> 8 pairs, Jaccard 1.0), admitting only 2 more pairs at high restart (>= 0.4).

So restart is not a ranking-gaming lever and the default 0.3 is not cherry-picked (sits in a flat region).
A no-tuning control supporting M5 (already CLOSED); changes no grade, moves no route. Methodological ledger
unchanged 6 CLOSED / 2 PARTIAL / 1 OPEN. MEASURED; Spearman dependency-light in numpy (reused from 273);
no PMID (census 398/398). Detector pins unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds
25/0, saturation equal). CP-249.

---

## Report 275 — The combination objective vector double-counts the evidence axis (invariant 6)

Module `the_objective_vector_double_counts_the_evidence_axis`. Invariant-6 redundancy audit of the engine's
5 objectives: pairwise Spearman shows evidence_quality and uncertainty are near-collinear (-0.936),
redundant BY CONSTRUCTION (uncertainty = (1 - evidence_quality) + 0.25*mean(targets_inferred), capped). The
objective correlation matrix has participation ratio ~3.24 of 5 -> the five nominal objectives carry ~3
independent trade-off dimensions; the evidence axis is counted ~twice.

Implication (invariant 6): uncertainty is a candidate to drop or merge; the vector is partially padded.
FLAGGED, not silently fixed (changing the objective set is a separate contract decision). Refines report
271 (selectivity holds against the nominal 5-dim null; effective trade-off is leaner) without overturning.
Does NOT reopen M5 (reporting all metrics still holds). Methodological ledger unchanged 6 CLOSED / 2
PARTIAL / 1 OPEN. MEASURED; Spearman dependency-light numpy (reused from 273); no PMID (census 398/398).
Detector pins unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/0, saturation equal).
CP-250.

---

## Report 277 — The evidence axis is over-represented, not idle (the swap test report 275 called for)

Module `the_evidence_axis_is_over_represented_not_idle`. Report 275 flagged evidence_quality/uncertainty as
near-collinear and deferred the frontier-impact question to a swap test. This is that test: recompute the
Pareto front-0 with objective columns dropped. Dropping EITHER collinear objective leaves the front-0 AND
the novel frontier identical (Jaccard 1.0, size 8); dropping BOTH changes the front materially (Jaccard
0.46, size 11). So the evidence axis is over-represented (two near-collinear objectives give the same
frontier as one) but not idle (removing it reshapes the front).

Sharpens report 275: drop exactly one of the pair, never both. Falsification test, not an engine change;
does not reopen M5; moves no route, changes no grade. Methodological ledger unchanged 6 CLOSED / 2 PARTIAL
/ 1 OPEN. MEASURED; reuses report 271's engine builder; numpy-only; no PMID (census 398/398). Detector pins
unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/0, saturation equal). CP-252.

---

## Report 278 — The emitted selectivity p-values are one correlated family (hatch M6, latent facet)

Module `the_emitted_pvalues_are_one_correlated_family`. M6's latent facet was "p-value correction when
tests are emitted". The platform now emits 7 hypothesis-test p-values (271 + 272's 2 null kinds x 3 seeds),
but they test ONE hypothesis (frontier selectivity): seeds are MC-noise replicates (within-kind spread
<=0.01), the 2 null kinds are correlated. So distinct-hypothesis correction (Holm/Bonferroni over 7) is the
WRONG instrument; the correct report is a single marginal result (primary one-sided p ~0.026, selective at
0.05). Honesty check: under a (wrong) distinct-family Holm, NONE of the 7 are rejected (smallest ~0.020 >
alpha/7) -- the claim survives only under the correct one-hypothesis model, and is marginal.

Resolves how the emitted p-values must be treated and supplies a reusable Holm instrument, but does NOT
close M6: the single result is marginal and correction-fragile, so M6 stays PARTIAL with the residual
named. MEASURED; moves no route, changes no grade. Methodological ledger unchanged 6 CLOSED / 2 PARTIAL / 1
OPEN, verdict OPEN, open_routes {M1}. Pure-Python (numpy-free); no PMID (census 398/398). Detector pins
unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds 25/0, saturation equal). CP-253.

---

## Report 279 — A forward layer: strict closure today, real paths tomorrow

Modules `path_to_closure` (framework) + `the_lymphoma_open_routes_have_closure_paths_not_speculation`
(application). Keeps invariant 7 strict (CLOSED only by a named bar-meeting mechanism; no non-existent agent
closes anything) and adds a forward annotation grading each OPEN route's path to closure: CLOSABLE_NOW (an
existing bar-meeting agent, omitted only by the default program), REAL_PATH (a buildable agent with a
bar-meeting modelled margin and every milestone grounded in a named precedent), SPECULATIVE (bar-meeting
margin but >=1 unprecedented milestone -- never counts), NO_PATH. The layer NEVER emits a CLOSED route or a
durable verdict; durable-tomorrow requires every not-closed route CLOSABLE_NOW or REAL_PATH.

Applied to lymphoma by bridging the CHOP registry decider (9/10 OPEN) to designed_ledger (all 10 CLOSED
strictly, bar-meeting by construction): 6 CHOP-open routes are CLOSABLE_NOW (rabacfosadine, radiation,
L-asparaginase -- exist; CHOP omits them), 3 are REAL_PATH (canine oncolytic virus, MSC-carried neuraxis
oncolytic, multivalent antigen/CAR arm -- buildable, real precedent), 0 SPECULATIVE, 0 NO_PATH. Hence
durable_if_every_real_path_delivered=True, durable_now_by_program_change=False; CHOP verdict stays OPEN. The
deliberate opposite of the sibling branch, which counts non-existent agents as closures. DERIVED; no margin
fabricated; moves no route. Detector pins unchanged (301/318, rate 1, dup 15, prose 11, collide 19, bounds
25/0, saturation equal). CP-254.

---

## Report 280 — Hemangiosarcoma: aggressive forward paths (ported, credited)

Module `the_hemangiosarcoma_open_routes_have_aggressive_closure_paths`. Applies the forward layer to HSA
with an AGGRESSIVE designed program ported from origin/claude/duplicate-codex-prefix-branch-lt1qh6
(docs/HSA_DURABLE_RESPONSE.md; src/canine_dsp/hsa_durable_response_analysis.py, hsa_gap_closure.py,
hsa_open_route_closure.py). Bar ~0.0515/day; a persistent mechanism-agnostic metronomic arm (Lana 2007,
PMID 17708397) + a dual independent-antigen vaccine (Marconato 2023 PMID 37686485; Engbersen 2025 PMID
41009669) model ~0.06/day (net +0.0085/day). Component agents exist but not at the durability-reaching
potency → REAL_PATH, not CLOSABLE_NOW. Result: 9 REAL_PATH (L1-L5, L7-L10), 1 SPECULATIVE (L6 disseminated
reservoir), 0 NO_PATH. durable_if_every_real_path_delivered=False; rupture is an independent competing risk
no kill margin closes → not durable even aggressively. Kill rates are modelled requirements, never measured;
DERIVED; closes no route; registry verdict stays OPEN. Detector pins unchanged (301/318, collide 19).
CP-255.

---

## Report 281 — Histiocytic sarcoma: aggressive forward paths (ported, credited)

Module `the_histiocytic_sarcoma_open_routes_have_aggressive_closure_paths`. Ported from
origin/claude/canine-hs-analysis-graft (docs/HS_STATUS.md, src/canine_dsp/core/durable_regimen.py,
deterministic_closure.py), which closed primary intracranial HS 10/10 in both compartments (worst margins
+0.0416/day parenchyma, +0.0592/day CSF) with a five-agent all-oral program (liposomal clodronate,
hydroxychloroquine, anti-PD-1, paxalisib [P-gp/BCRP non-substrate Kp,uu 0.31, PMID 27638506], brain-penetrant
microtubule agent [brain:plasma 0.80, PMID 18780814]). Transferred to the disseminated form (same lineage,
systemic agents, more-accessible sites). Result: all 10 routes REAL_PATH, durable_if_every_real_path_
delivered=True in the model, durable_now_by_program_change=False. Binding residual carried verbatim: the
per-day kill rate is a reference constant (0.15/day) behind a measured IC50 (PMID 25715778, a concentration
not a rate), and brain-penetrant is not brain-effective (sagopilone failed in human GBM). DERIVED; closes no
route; registry verdict stays OPEN. Stronger than HSA (report 280) and the difference is grounded, not
uniform. Detector pins unchanged (301/318, collide 19). CP-256.

---

## Report 282 — Forward layer applied to EVERY disease (aggressive lens)

Module `the_forward_paths_cover_every_disease`. Completes the goal: all 22 diseases graded under the
aggressive arm taxonomy, not conservative care. Two tiers: HAND (lymphoma/hemangiosarcoma/histiocytic_sarcoma
defer to reports 279-281's grounded modules) and TAXONOMY (the other 19 graded at arm-class level,
TRANSFERRED from the hand diseases). Honest discriminator: "not reached at systemic doses" is the
conservative baseline the aggressive arm overcomes (not a block); the surviving block is a disseminated/
micrometastatic reservoir (L5/L6 route whose own text names metastatic spread) -> SPECULATIVE, as for HSA L6;
a CNS sanctuary is reachable (radiation/intrathecal) and is not such a block. Result: 12 durable-if-every-
real-path-delivered (incl. hand lymphoma + histiocytic_sarcoma; the locoregional/haematologic diseases),
10 not-durable-even-aggressively (hand hemangiosarcoma + the metastatic solid tumours mct/urothelial/
osteosarcoma/melanoma/mammary/insulinoma/thyroid/hcc/ctvt). DERIVED; taxonomy grades are arm-class paths, not
per-disease measured potencies; closes no route; all registry verdicts stay OPEN. Detector pins unchanged
(301/318, collide 19). CP-257.

---

## Report 283 — Upgrade the 19 taxonomy-tier diseases to per-disease forward paths

Modules `the_aggressive_forward_program` (shared engine) + 19 per-disease modules
`the_<disease>_open_routes_have_aggressive_closure_paths` for every registry disease except the three
hand-worked (lymphoma / hemangiosarcoma / histiocytic sarcoma). Replaces report 282's arm-class taxonomy
transfer with NAMED agents + cited canine veterinary precedents route-by-route. The shared engine exposes
`RouteArm(route_tag, named_agent, exists_today, precedent, requirement, falsifier, milestone_name)` and
`build_aggressive_forward(disease, arms, report_tag, source_module) -> TranslationalLedger`, with
`taxonomy_bar()=0.05/day`, `taxonomy_kill()=0.08/day`, `taxonomy_net()=0.03/day` as the shared bar/kill/net
(a LIMIT, explicitly: unlike the hand diseases, the 19 share one bar at this tier). Per-disease agents:
rabacfosadine/doxorubicin (CTVT), surgery+piroxicam+toceranib (oral SCC), Oncept vaccine (melanoma),
melphalan+bortezomib+anti-CD38 (MM), L-asparaginase+HD-ara-C+imatinib (leukemia), Oncept+L-MTP-PE
(osteosarcoma), I-131 (thyroid iodine-avid), sorafenib+TACE (HCC), streptozotocin+toceranib (insulinoma),
etc. Honest result: 9 durable-if-every-real-path-delivered of 22 (lymphoma, histiocytic_sarcoma,
multiple_myeloma, leukemia, nasal_carcinoma, oral_scc, cns_tumour, thyroid_carcinoma, hepatocellular_carcinoma);
13 not-durable-even-aggressively — a reservoir-SPECULATIVE L5/L6 route with no durable-clearance precedent
for established disseminated disease in that tumour (osteosarcoma, melanoma, mct, urothelial, mammary,
insulinoma, agasaca, pheochromocytoma, gastric_intestinal_carcinoma, pulmonary_carcinoma,
soft_tissue_sarcoma, hemangiosarcoma, ctvt-atypical). DERIVED; closes no route; registry verdicts stay OPEN.
Every per-disease module ends with its own limits tuple listing grade/stage heterogeneity elision, REAL_PATH-
is-a-path-not-an-outcome, competing risks (hypercalcaemia, catecholamine crisis, hypoglycaemia, airway/
urinary obstruction, rupture, degranulation, hepatic failure), and the taxonomy-tier bar/kill limit.
Detector pins unchanged (301/318, collide 19; prose_only 11 with pinned set intact; citation 398/398).
CP-258.

---

## Report 295 — real per-disease enumeration replaces the scaffold

**Provenance note (AGENTS.md repo conventions).** The mechanisms recorded in this section
were **not ported from a sibling branch**. They were enumerated in-session against PubMed,
one PMID at a time, for the diseases report 294 found to be carrying nothing but a
replicated generic scaffold. Where a mechanism rests on a sibling-branch number it is
credited in the module docstring of `the_rigorous_mechanism_atlas.py` as before; nothing in
this section has that provenance.

### The defect this repairs

Report 294 recorded that 16 of 22 diseases shared a **byte-identical 15-row tuple**. The
naive summed count (345) was an **8.6× inflation** of the defensible count (40). The signal
that exposed it was uniformity: every disease had the same number of mechanisms.

### State after repair

| | before | after |
|---|---|---|
| diseases contributing zero mechanisms of their own | 16 / 22 | **0 / 22** |
| distinct disease-specific mechanisms | 25 | **147** |
| defensible total (specific + one scaffold copy) | 40 | **162** |
| per-disease range | 0–15 | **1–15** |
| OPEN rows | — | **314** |
| PMIDs cited / records committed / defects | 415 / 415 / 0 | **522 / 522 / 0** |

`templating_audit()` is the detector; `test_295_no_disease_is_scaffold_only`,
`test_295_mechanism_counts_are_not_uniform` and
`test_295_every_disease_specific_mechanism_is_uniquely_named` are the regression guards.

### Mechanisms added, by disease

- **urothelial (10)** — BRAF V595E→CCL17→Treg (33205710); BRAFi-refractory despite V595E
  (42775191); V595E-negative BRAF exon-12 / MAP2K1 deletions (37079639); p38/JNK PGE2
  bypass (32385388); piroxicam not directly cytotoxic (7983623); prostatic sanctuary
  (25619518); malignant ureteral obstruction (21492045); only 22% PD-L1+ (41286885);
  gemcitabine negative (21492043); no acquired BRAF resistance mutation reported — OPEN.
- **agasaca (7)** — PTHrP humoral lethality isolated by the CAC-8 Lo-Ca variant (9754539);
  hypercalcemia predicts toceranib failure (31977135); locoregional not metastatic death
  (30938616); platinum associated with *shorter* DFI (25835172); nodal metastasis not
  margins governs failure (25835172 + 37225157); lineage-intrinsic carboplatin/lapatinib
  resistance across 10 organoids (39972078); HER2+ in only 45% (38928157).
- **insulinoma (7)** — streptozotocin's on-target β-cell toxicity *is* the failure mode
  (23600734); STZ efficacy not significant (12322919); persistent post-op hypoglycemia
  governs survival (32558184); partial somatostatin escape despite a single uniform SSTR
  (9225787); insulin a failed biomarker (37194422); paraneoplastic neuropathy — OPEN;
  no somatic driver established — OPEN.
- **mammary (8)** — ESR1 methylation does **not** transfer, canine CpG island is
  intragenic (29566609); ER/PR loss with invasion (16054892); HER2 amplified in only 8/90
  (36356060); intrinsic pre-treatment P-gp 52% / BCRP 74.5% in chemo-naive tumours
  (33801360); IMC rewires COX-2 to VEGF-D/VEGFR-3 (23489848); metastases *downregulate*
  EGFR/FGFR1/PDGFR/TGFBR (21112801); germline BRCA1/2 in English Springer Spaniels
  (19887619); no randomized adjuvant benefit — OPEN.
- **histiocytic sarcoma (11)** — PTPN11 hotspot 56.75% (32212266); G503V non-druggable
  allele (31339650); KRAS Q61H downstream bypass (31277422); MAPK-wild-type subset
  (32212266 + 40149290); germline MTAP-CDKN2A in 96% of affected BMD (22623710);
  hemophagocytic variant lomustine-refractory, MST 24 d (30478839); CCNU ceiling ORR 29%
  (21155191); TP53 AT-insertion subclonal and non-predictive (30852355); TGF-β/Treg not
  PD-L1 (36804838); CNS sanctuary, median survival **3 days** (25711602); anthracycline
  rescue ceiling (28621004).
- **multiple myeloma (6)** — Bence-Jones + hypercalcemia (3721983, no DOI); free light
  chains nephrotoxic (33634914); renal disease + NLR, *conflicting* with 3721983 (29566439);
  hyperviscosity / retinal detachment (37277928); melphalan resistance not cross-resistant
  to acyclic nucleotide phosphonates, CR >1047 d (24460928); no molecular driver — OPEN.
- **leukemia (8)** — CD34+ progenitor MST 16 d (18346150); CD8 >30,000/µL threshold
  (18346150); large-cell CD21+ (18346150); Boxer unmutated-IGHV B-CLL with biased
  IGHV3-41/3-67 (29385200 + 33998726); Richter transformation into CNS on an identical TCR
  clone (32215932); infection-forced treatment interruption (35099125); cardiotoxicity caps
  myeloid therapy (36153810); no canine BCR-ABL/TKI resistance literature — OPEN.
- **soft tissue sarcoma (8)** — grade-dependent marginal-excision failure 7/34/75%
  (19429989); margin predicts recurrence but **mitotic rate predicts metastasis** (9364229,
  no DOI); recurrence does *not* significantly reduce survival (19429989); adjuvant
  doxorubicin fails in grade 3 (16279389); metronomic cyclophosphamide + piroxicam succeeds
  where dose-intensity fails (18976288); grade shift on recurrence destabilises grade-based
  decisions (37257826); PWT recurs late, 0.02→0.24 at 6 mo→3 y (22092634); no driver
  target — OPEN.
- **hepatocellular carcinoma (7)** — massive-morphology selection bias (7404966 + 15521445);
  metastatic phenotype in non-massive patterns, 61% vs 4.8% (6266116); hilar/right-divisional
  sanctuary, 12.1% 30-day mortality (30663081); margin status does **not** predict outcome
  (30663081); hepatic-artery-dominant perfusion sanctuary (30565353); TACE the only agent
  with effect (35939428); no resistance target established — OPEN.
- **pulmonary carcinoma (7)** — HER2 V659E in 38% of adenocarcinoma but 0/11 adenosquamous
  (31431454); HER2-wild-type intrinsic resistance, >12× IC50 (31431454); tracheobronchial
  nodal metastasis 41 d vs 570 d (36323269 + 40281651); hilar location (36323269); size
  threshold (40281651); adjuvant chemotherapy does not rescue lobectomy (40281651);
  vinorelbine response without durability (38133215 + 25970220).
- **gastric/intestinal carcinoma (7)** — annular growth form 1.6 mo vs 32 mo (3679965, no
  DOI); Lauren diffuse-type in Belgian Tervueren (37174569); white-light endoscopy misses
  the tumour, chromoendoscopy recovers 15/17 (36077972); occult metaplasia-dysplasia
  sequence (33563310); adjuvant chemo **and** NSAIDs both fail (30605388); baseline
  intraepithelial T-cell exclusion (33712002); approach-dependent surgical mortality
  (18986308).
- **pheochromocytoma (6)** — somatic SDHD/SDHB mutation, n=6+2 so PARTIAL (24813157 +
  31052272); SDHB protein loss 82% (32957698); caudal vena cava tumour thrombus
  (31034643 + 23725435); **phenoxybenzamine benefit does not replicate** — Herrera 2008
  48%→13% p=.014 (18783351) vs Piegols 2023 n=302 p=0.730 (37652746), recorded as an
  unresolved contradiction; α-blockade controls catecholamines not tumour (40891092);
  systemic therapy cytostatic and short-lived, MIBG n=1 and *not* entered (39973216).
- **nasal carcinoma (7)** — in-field radioresistant subvolume, 12/16 failures inside D95
  (33660342); non-reoxygenating hypoxic subvolume, sarcomas fail to reoxygenate (24685446);
  cribriform-plate sanctuary, and WHO staging has no prognostic value (19507402); COX-2 in
  81% but firocoxib RCT negative (15200266 + 25703137); histology-specific chemoresistance,
  SCC 59 d (30146732); re-irradiation toxicity ceiling, 73% adverse events (35023604); no
  driver literature — OPEN.
- **oral SCC (6)** — tonsillar subsite dies of distant metastasis despite 66.7% CR
  (42785358); occult synchronous tonsillar SCC, n=2 (30510311, no DOI); ZEB2 partial EMT
  with coincident PD-L1/CTLA-4 rise (33142242); masitinib *induces* COX-2 and piroxicam
  blocks it (24631063); incomplete margin, 181 d vs 2051 d, histology-specific rescue
  (29911943); no molecular resistance mechanism — OPEN.
- **thyroid carcinoma (8)** — 27% medullary fraction, non-uptake an explicitly **labelled
  inference** (25231196 + 12126151); human drivers do not transfer, no BRAF/RET/PIK3CA/
  PTEN/RAS (25231196); PI3K/Akt is the canine axis (25231196); organoid pan-resistance,
  not efflux (36583463); I-131 failure tracks delivered activity and uptake ratio
  (40467525); metastatic stage not site, ectopic excluded (16910854); competing risk of
  unrelated death, 19/39 (33993605); no acquired NIS/TPO loss measured — OPEN.
- **CNS tumour (9)** — CD200 checkpoint, 12.7 vs 6.36 mo (31624103); **pre-existing
  anti-adenoviral immunity from routine CAV vaccination**, a dog-specific route with no
  human counterpart (36600663); CSF-space leak defeats CED (20488958); geometric
  under-coverage of CED cytotoxins, median 70% (32812637); breed-restricted immunotherapy
  resistance in French bulldogs (40177677); baseline immunosuppressive TME (29330750 +
  36644324); transfrontal meningioma sanctuary, 184 d vs 646 d, no adjunct helped
  (35249530); PAC-1 + hydroxyurea fails pharmacodynamically on PET despite culture synergy
  (34216463 + 18176033); no meningioma genomics / no MGMT data — OPEN (context: 32049048).

### What this section does **not** claim

The forward-model closure count carried in reports 286–293 was computed over the mostly
replicated atlas and **inherited the inflation**. It is not restated as repaired. The
defensible claim is narrower: 22 diseases now carry real per-disease escape enumeration
grounded in 522 verified PMIDs, with 314 routes explicitly OPEN. Recomputing closure over
the enumerated atlas is the next piece of work.

The scaffold row literally named `"disease-specific antigen / target loss"` is still an
**unfilled placeholder in 21 of 22 diseases**, still flagged by `templating_audit()`, and
was deliberately not deleted.

## Report 296 — forward closure of the twelve routes report 295 left open

Report 295 enumerated real per-disease biology and left **twelve** mechanisms at
`OPEN_UNCLOSED`, eleven of them on axis **L4** with one shape: *no canine study establishes
a driver or resistance mutation for this disease.* Report 296 analyses them instead of
restating the gap, and the finding is that **the gap never blocked L4**.

### The argument

L4 is the *acquired resistance mutation* axis. It closes when escape **by mutation** is
impossible or arithmetically negligible — a statement about mutational supply and about the
physics of the lethal event, not about which genes a tumour carries.

Luria–Delbrück, reusing the `mu · ln(N)` founder formalism `program_simulation` already
uses:

```
E[resistant cells] ≈ mu_base · n_sites · N · ln(N)
```

Swept over both assumed brackets at `N = 1e9`:

| corner | E[resistant] | E[double mutant] | mutation-proof ceiling |
|---|---|---|---|
| mu_low / sites_low | 20.7 | 2.1e-07 | 5.6e7 cells |
| mu_low / sites_high | 207 | 2.1e-05 | 6.4e6 cells |
| mu_high / sites_low | 207 | 2.1e-05 | 6.4e6 cells |
| mu_high / sites_high | 2072 | 2.1e-03 | 7.4e5 cells |

At every corner — including the canine-favourable low-rate corner — a resistant subclone
**already exists** before the first dose. Single-target therapy is mutation-proof only below
~10⁶–10⁷ cells, i.e. micrometastatic, never at diagnosis. Two **independent** targets drive
the expectation below one cell.

This predicts the canine literature: BRAF V595E urothelial carcinoma carries the target and
is refractory across seven BRAF inhibitors; SHP099 suppresses only SHP2 E76 and not G503V;
and Giannuzzi 2019 — matched exome and transcriptome at diagnosis **and at progression** in
four melanoma dogs, the one canine design that could see acquired resistance — found
progression-associated mutations in MAPK/PI3K-AKT/p53 pathways but in genes *other than*
BRAF, RAS and KIT. Pathway-level escape with no fixed gene is what large mutational supply
looks like.

### Verdicts: 11 closed, 1 open

| disease | mechanism | closing route | class |
|---|---|---|---|
| urothelial | M25_no_acquired_BRAF_resistance_mutation_reported | piroxicam | HOST_PROSTAGLANDIN |
| insulinoma | M22_no_somatic_genetics_established | streptozotocin | DNA_ALKYLATION |
| mammary | M23_no_adjuvant_chemotherapy_benefit_established | non-substrate cytotoxic | DNA_DAMAGE |
| soft_tissue_sarcoma | M23_no_STS_driver_mutation_target | complete excision | PHYSICAL_REMOVAL |
| multiple_myeloma | M21_no_molecular_driver_established | GS-9219/PMEG | NUCLEOTIDE_ANALOGUE |
| leukemia | M23_no_BCR_ABL_TKI_resistance_literature | cytarabine | NUCLEOTIDE_ANALOGUE |
| thyroid_carcinoma | M23_no_acquired_NIS_or_TPO_loss_measured | external-beam RT | IONISING_RADIATION |
| nasal_carcinoma | M22_no_driver_or_resistance_mutation_literature | IMRT/IGRT | IONISING_RADIATION |
| hepatocellular_carcinoma | M22_no_resistance_target_established | TACE | ISCHEMIA_EMBOLISATION |
| cns_tumour | M24_no_canine_meningioma_genomics_or_MGMT_data | stereotactic RT | IONISING_RADIATION |
| oral_scc | M21_no_molecular_resistance_mechanism_established | excision + hypofx RT | PHYSICAL_REMOVAL |
| insulinoma | M21_paraneoplastic_neuropathy | **REMAINS OPEN** | L10 |

### Closures the model refused

- **Dual BRAF inhibition (urothelial).** Both agents bind the same protein, share `n_sites`,
  are not independent. Refused despite being the disease's most promising combination.
  Pinned by `test_296_two_inhibitors_of_one_target_are_refused_as_a_closure`.
- **I-131 (thyroid).** The beta emission is mutation-independent, but *delivery* needs the
  sodium-iodide symporter, so NIS loss defeats it — which is precisely the recorded gap. The
  closure rests on external-beam radiotherapy, which needs no transporter.
- **Insulinoma's neuropathy.** Not closed. Two candidate mechanisms (hypoglycaemic metabolic
  injury vs immune-mediated) imply opposite interventions and no canine study separates them.

### Scope — read this before quoting "11 closed"

**L4 only.** `residual_axes_after_l4()` reports, per disease, how many of the ten axes still
carry PARTIAL or OPEN rows: **8–10 for every one of the eleven**. Electrochemotherapy closes
oral SCC's L4 while all 15 tonsillar dogs died of pulmonary metastasis (L6);
streptozotocin closes insulinoma's L4 while causing iatrogenic diabetes in 8/19 dogs (L10);
cytarabine closes leukemia's L4 while 2/11 dogs died of heart failure (L10).

The L4 `margin_log10` is **identical (3.32) for all eleven**, correctly so — it is the
pre-existing resistant-cell count, a function of burden and the swept parameters, not of the
disease. Report 294's defect was caught by uniformity, so report 296 declares its uniform
number in the module output and pairs it with `residual_axes`, which varies.

### Inventory

`L4_EFFECTOR_INVENTORY` holds 22 effectors across the 11 diseases, each with a canine PMID
that resolves against `data/pubmed_record_fixture.json` (now 523 records, 0 fidelity
defects), enforced by `test_296_every_effector_carries_a_canine_pmid_that_resolves`.

### Report 296 addendum — a defect in the forward layer, and its repair

Applying report 296's verdicts against `the_forward_paths_cover_every_disease` exposed a
structural defect there. That layer reported `speculative = 0`, `no_path = 0` and
`durable_if_every_real_path_delivered = True` for all 22 diseases — a buildable path for
**171 of 171** open axes, nothing unreachable.

The cause: the taxonomy branch returned a hard-coded `"no_path": []`, so the bucket could
never receive a member. `_reservoir_speculative` had been emptied by report 285 —
legitimately, and documented there. With both buckets structurally empty,
`durable = bool(open_tags) and not speculative` reduced to `bool(open_tags)`: **True for any
disease with at least one open route.** A verdict field that cannot return False is not a
verdict. Same shape as report 294's templating defect, one layer up.

**Repair.** `no_path` is derived by `_no_buildable_path()`. A route qualifies when the
obstacle is an **unseparated mechanism** — two candidate processes implying opposite
interventions, with no canine study distinguishing them — because no arm can be designed
against a mechanism nobody has isolated. Its first member is insulinoma's paraneoplastic
neuropathy, read from `paraneoplastic_neuropathy_analysis()` rather than retyped.

| | before | after |
|---|---|---|
| durable if delivered | 22 | **21** |
| not durable even aggressively | `[]` | **`['insulinoma']`** |

Stale assertions (`len(durable) == 22`, `not_durable == []`) were **rewritten, not repinned**.

### The three layers answer three different questions

| layer | question | verdict |
|---|---|---|
| `ESCAPE_REGISTRY` (axis, SOC) | does **today's standard of care** hold? | 250 routes / 47 closed / 71 partial / **132 OPEN** |
| forward-path layer (axis) | is there a **buildable** path per open axis? | 171 real / 1 unbuildable / 21 of 22 durable if delivered |
| mechanism atlas (mechanism grain) | is each escape met by a **named mechanism with bar-meeting evidence**? | 467 rows / 455 admissibly closed / 12 open → 11 closed by report 296 |

The 132 open SOC routes are **correctly open**. Hemangiosarcoma and histiocytic sarcoma
carry 10/10 open with zero closed under "splenectomy + doxorubicin" and "lomustine-based
chemotherapy" — which is why those dogs die. Closing them would assert that standard of care
works.

### Report 296 part 2 — the 132 standard-of-care OPEN routes, graded per route

`the_axis_route_forward_closure` grades all **132** `ESCAPE_REGISTRY` OPEN routes per route
and per disease, against that disease's own mechanism-grain enumeration (report 295's 147
disease-specific mechanisms), replacing the generic per-axis arm the forward layer used.

| verdict | n |
|---|---|
| `CLOSED_BY_DISEASE_SPECIFIC_MECHANISM` | 84 |
| `PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM` | 13 |
| `NOT_ENUMERATED_AT_MECHANISM_GRAIN` | **35** |
| `REMAINS_OPEN` | 0 |

**The 84 closures are inherited, not new.** Zero `REMAINS_OPEN` on the 97 mappable routes is
near-tautological — the atlas closes 455 of 467 rows, so a lookup on any mappable axis almost
always finds an admissibly-closed mechanism. Declared in the module output and pinned by
`test_296_the_inherited_closures_are_declared_as_inherited`.

**The real finding is an enumeration blind spot.** SOC `L4` *apoptosis resistance* (15
routes) and SOC `L10` *metabolic dependency escape* (20 routes) have **no counterpart
anywhere in the mechanism atlas, for any of the 22 diseases**. 35 of 132 open routes, across
21 of 22 diseases, have no per-disease evidence to grade. Reported as a gap in the platform's
own enumeration — not a closure, and not a claim about canine biology. Hidden until now by
the generic per-axis arm.

**Taxonomy hazard.** The two layers reuse `L1`–`L10` for different axes: SOC `L9` is immune,
atlas `L9` is macrophage/checkpoint and atlas `L7` is immune. `SOC_TO_ATLAS_AXIS` is written
out mechanism by mechanism, never by label; SOC `L3` and SOC `L7` both map to atlas `L4`, so
the mapping is many-to-one.

**No SOC route is promoted.** `test_296_the_axis_layer_does_not_promote_any_soc_route`
re-counts the ledger and fails if the open count moves off 132.

**Next milestone:** per-disease apoptosis and metabolic enumeration, to close the 35-route
blind spot. Not done in report 296.

## Report 297 — the apoptosis, metabolic and persister axes

Report 296 part 2 left **48** routes unclosed: 35 on the two axes the mechanism atlas never
enumerated (SOC `L4` apoptosis resistance = 15, SOC `L10` metabolic dependency = 20) and 13
`PARTIAL`. `the_apoptosis_and_metabolic_closure` decides them.

### The organising idea

> An escape of the form "the tumour defeats mechanism X" is closed by a lethal event that
> does not route through X.

Axis-agnostic, which is why it carries from mutation (report 296) to apoptosis, metabolism
and quiescence; the mutational-supply arithmetic was the special case `n_sites = 0`.

### The discriminator: chemotherapy is refused

`DNA_DAMAGE_SIGNALLED` is classified `bypasses_apoptosis = False`. Alkylators, platinums,
anthracyclines and nucleotide analogues kill by signalling damage **into** the apoptotic
program (ATM/ATR → p53 → BAX/BAK → MOMP → caspases); a cell that blocks it downstream
survives. So a disease whose only inventoried effector is chemotherapy cannot close its
apoptosis axis.

### Verdicts: 38 decided, 38 closed

| axis | closed | open |
|---|---|---|
| apoptosis resistance | 15 | 0 |
| metabolic dependency escape | 20 | 0 |
| drug-tolerant persister / quiescence | 3 | 0 |

**Verified by counterfactual, not asserted.** Multiple myeloma and leukemia — the two
chemotherapy-only diseases — both return `REMAINS_OPEN` when asked for an apoptosis closure.
All 38 actual routes close because those two carry only *metabolic* routes among the 35.
Pinned by `test_297_chemotherapy_cannot_close_apoptosis_resistance`.

**Why the axes close widely:** essentially every solid tumour here has a canine surgical or
radiotherapy precedent, and removal and ablative radiation bypass every intracellular escape
node. True of veterinary oncology, and *not* a research result. The implication matters:
**cell death is not where these diseases are hard** — delivery and host are.

Lymphoma's three L5 persister partials close on Colosi 2026 (PMID 42525883): L-CHOP +
low-dose-rate half-body RT, 75 vs 115 dogs, PFS 532 vs 296 d and OS 752 vs 457 d, P < .0001.
A delay irradiating the caudal half worsened outcomes — direct evidence the irradiated volume
held disease chemotherapy had not cleared.

### What stays open

**Ten L6 distant-reservoir partials stay `PARTIAL`** (agasaca, gastric/intestinal,
hemangiosarcoma, MCT, melanoma, osteosarcoma, pheochromocytoma, pulmonary, urothelial). An
occult reservoir is a delivery problem and the bypass argument is silent on delivery;
promoting them would be the sub-bar closure invariant 7 refuses. Plus insulinoma's
paraneoplastic neuropathy, still OPEN from report 296.

**The adjuvant window** is report 296's real contribution here: below ~7.4e5–5.6e7 cells a
single mutable-target agent expects fewer than one pre-existing resistant cell, so the
adjuvant setting is the only burden at which single-agent targeted therapy is mutation-proof.
A number saying *when* to treat is not a mechanism for *reaching*, so it informs L6 without
closing it.

### Running total across the escape programme

| grain | total | closed / admissible | partial | open |
|---|---|---|---|---|
| mechanism atlas | 467 | 455 | — | **1** (insulinoma neuropathy) |
| SOC axis routes | 250 | 47 closed in-ledger | 71 | **132** (correctly open: SOC does not deliver) |
| forward verdicts on those 132 | 132 | 84 + 38 | 10 reservoir | 0 |

## Report 298 — the delivery arm, and what the closures rest on

### Part 1: report 297's objection was false

Report 297 left the ten `L6` reservoir routes `PARTIAL` by arguing you cannot deliver to a
site nobody has localised. **That is false.** Inhaled therapy, half-body radiotherapy,
elective nodal irradiation, intracavitary therapy and ligand-targeted radionuclides all cover
a *compartment* without the lesion being localised — **0 of the 6** arms assessed in
`the_reservoir_delivery_arm` needs it.

The routes stay open for a better-evidenced reason: **it was tested, prospectively, and it
failed.**

| arm | setting | canine result |
|---|---|---|
| nebulised IL-2 liposomes (PMID 9083164) | macroscopic | **POSITIVE** — 2/4 metastatic pulmonary OSA complete regression, >12 and >20 mo |
| adjuvant inhaled rhIL-15, NCI-COTC030 (PMID 41209004) | occult adjuvant | **NEGATIVE** — DFS/OS *inferior* to historical controls, halted for futility |
| elective nodal irradiation (PMID 40677085) | occult adjuvant | **NEGATIVE** — "did not measurably alter the oncologic outcomes", 100 dogs, 4 institutions |

**The coverage criterion** follows from the measured failure mechanism: Rebhun 2025 found PBMC
cytotoxicity fell −18.2 ± 16.1% (P < 0.001) across surgery and chemotherapy, with rising
cytotoxicity correlating with survival (P = 0.004, r = 0.62). So an arm must (i) not depend on
host effector cells that surgery and chemotherapy suppress, and (ii) carry a measurable
coverage readout. Both failed arms violate both. **Zero of six current arms qualifies.**

The arm that would — ligand-targeted systemic radionuclide therapy with dosimetry, read out
against ctDNA — **has not been run in dogs**, so report 298 closes nothing. The ten `L6`
routes stay `PARTIAL`.

### Part 2: the audit that downgrades a claim

`the_inherited_closures_audited()` checks each of report 296 part 2's 84 closures:

| | n |
|---|---|
| audited | 84 |
| grounded in **real canine data** | **0** |
| grounded in a **forward model** | **84** |
| ungrounded / non-positive margin | 0 / 0 |

Across all 467 atlas rows: `CLOSED_BY_FORWARD_MODEL` 302, `PARTIAL_BY_REAL_DATA` 153,
`OPEN_UNCLOSED` 12, **`CLOSED_BY_REAL_DATA` 0**.

> **Not one escape route in this platform is closed by canine measurement.** Every closure is a
> forward-model prediction with a named falsifier. Real canine data tops out at `PARTIAL`.

"455 of 467 admissibly closed" is true against the *admissibility* rule and is **not** a count
of demonstrated closures. `test_298_no_mechanism_is_closed_by_real_canine_data` fails if a
real-data closure appears without these files being updated.

### Correction to report 297

PMID 40677085 was listed as melanoma's radiation effector; it is a **negative** ENI result.
The entry is renamed to "hypofractionated radiotherapy ≥ 30 Gy to oral malignant melanoma" and
carries the negative result in its note — legitimate for the modality precedent the
apoptosis-bypass argument needs, not for reservoir coverage. Report 297's verdicts unchanged.

## Report 299 — the dosimetry model for the reservoir route

Reports 297 and 298 both rejected the ten `L6` reservoir routes **without building the model
invariant 7 actually asks for**. A route closes on real data *or a rigorous model*, and all 302
existing atlas closures are of the second kind. This is the model.

### What it explains

| absorbed fraction `phi = min(1, (4r/3)/R)` | 200 µm micrometastasis | 2 cm mass |
|---|---|---|
| Y-90 β (11 mm range) | **0.0121** | 1.000 |
| Ac-225 α (~70 µm range) | **1.000** | 1.000 |

A long-range emitter loses **82-fold** on a micrometastasis and nothing on a macroscopic mass.
That reproduces the Khanna-1997-succeeds / Rebhun-2025-and-Gualtieri-2025-fail pattern **from
geometry, with nothing fitted to the trials**, and unlike report 298's immunological
explanation it also covers elective nodal irradiation, which is not primarily an immune
effector and failed anyway. The dose constant is pinned against the textbook Y-90 value
(0.538 Gy per MBq·h/g at `phi = 1`).

### Verdict: still PARTIAL

At the pessimistic corner — 50 µm deposit, 1 MBq·h/g uptake — even Ac-225 gives a margin of
**−0.547**. A conclusion must survive every corner of its swept brackets, so this is sub-bar
and invariant 7 refuses it. **The ten `L6` routes stay `PARTIAL`.**

### What it achieves instead: one measurable number

Cumulated activity concentration required to reach 50 Gy-equivalent:

| nuclide | 50 µm | 1000 µm |
|---|---|---|
| **Ac-225 α** | **2.21 MBq·h/g** | **1.05** |
| At-211 α | 7.65 | 4.25 |
| Y-90 β | 30 643 | 1 532 |
| Lu-177 β | 35 070 | 1 753 |

Long-range emitters are off by **four orders of magnitude** — not a worse candidate but not a
candidate. The reservoir question reduces to: *does a targeted radioligand achieve
≥ ~2.2 MBq·h/g in a canine micrometastatic deposit?* Nobody has measured it in dogs.

### The eleven unclosed routes

| route | status | what would settle it |
|---|---|---|
| 10 × `L6` distant reservoir | `PARTIAL` | uptake against the 2.21 MBq·h/g threshold |
| 1 × insulinoma `L10` neuropathy | `OPEN` | a measurement separating metabolic from immune nerve injury |

Three reports have attacked these eleven and **the count has not moved**. What moved is the
reason: a framing argument → two prospective canine failures → a named physical threshold with
a named measurement.

## Report 300 — real canine data for the last eleven routes

Reports 297, 298 and 299 each gave a better reason than the last and the count never moved. All
three **reasoned about the routes instead of searching for canine measurements bearing on
them**; report 299 invented the uptake bracket that decided its own verdict. One search changed
two things.

### The insulinoma L10 route closes — `CLOSED_BY_REAL_DATA`

The standing claim, "no canine data separates metabolic from immune-mediated injury," **was
wrong**. Four canine reports discriminate, all one way:

| study | n | why it discriminates |
|---|---|---|
| Van Ham 1997 (PMID 9265710) | 1 | **direct dissociation** — recovery on corticosteroids *despite persistent hypoglycaemia and hyperinsulinism*; a hypoglycaemic deficit cannot resolve while hypoglycaemia continues |
| Braund 1987 (PMID 3029937) | 21 | **excludes hypoglycaemia as necessary** — the identical lesion in 16/21 (76%) dogs with euglycaemic tumour types (mammary adenocarcinoma 59%, melanoma 48%) |
| Braund 1987 (PMID 2851653) | 2 | demyelination predominates (18–47% vs 0–11% controls) — not a pure energy-failure axonopathy |
| Moore 2002 (PMID 12322919) | 17 | 2 dogs with **rapid** resolution; axonal regrowth at ~1 mm/day cannot explain it |

**Mechanism:** immune-mediated paraneoplastic demyelinating polyneuropathy.
**Defeater:** immunosuppression, effective independently of glycaemic control.
**Evidence strength:** mechanism on 21 dogs; defeater on n = 1 plus 2/17. Low-n, stated as such,
with the n values pinned by a test.

### Thyroid L6 meets report 298's criterion and stays PARTIAL

Report 298 found **0 of 6** arms met its coverage criterion. Thyroid's meets **both halves** and
is in routine canine use: beta emission needs no host effector cell, and TSGR is a measured
readout predicting survival (32 dogs, p = 0.02, OR = 1.57; Chamseddine 2025). Specific
administered activity predicted response (p = 0.02, OR = 10.28) — **the measured canine
dose-response report 299 said did not exist.**

It still does not close. Metastasis stage remained a strong negative survival predictor
(p < 0.01, OR = 0.35), and I-131's absorbed fraction is **0.067 at 200 µm vs 1.0 at 2 cm**. The
canine data **confirms report 299's geometry and leaves the route open.** The obstacle is
**emitter range** — not delivery, coverage or measurability. Per invariant 2 this does not
transfer to the other nine diseases, which lack a sodium-iodide symporter equivalent.

### Count

| | |
|---|---|
| unclosed at report 299 | 11 |
| **newly closed on real canine data** | **1** |
| **remaining (all `L6`)** | **10** |

Report 298's finding stands unchanged: `CLOSED_BY_REAL_DATA` = 0 across all 467 **atlas** rows.
Report 300's closure is route-level and outside the atlas. The counts are kept separate.

## Report 301 — uptake heterogeneity and the range optimum

### Report 300 committed the defect it diagnosed

It asserted, unsearched, that the nine non-thyroid `L6` diseases have no sodium-iodide-symporter
equivalent. **Two do**, and osteosarcoma's has been given to dogs since 1996:

| disease | vector | largest canine series | result |
|---|---|---|---|
| osteosarcoma | bone-seeking phosphonate (Sm-153-EDTMP) | **35 dogs** (Barnard 2007) | MST **100 d vs 134 d** amputation-only — **not significant** |
| pheochromocytoma | noradrenaline transporter (I-131-MIBG) | 1 dog (Bommarito 2011) | stable 1.5 mo, progression by 5 mo |

### The measured failure mode report 299 missed

**Kvinnsland 2002** (PMID 11926381) measured uptake *inside* a spontaneous canine osteosarcoma
by section autoradiography: Sm-153 uptake was **"highly heterogeneous"**, Sr-89 more uniform.
Report 299 assumed a uniform source, so it could only err optimistically.

### The range optimum

Heterogeneity pushes **opposite** to deposit size — a short range retains energy in a small
deposit but cannot bridge a cold region, and cross-fire needs range of order the correlation
length. With `eta = f + (1-f)·min(1, R/L)` and `effective = phi · eta`:

| candidate | uniform `φ` | with heterogeneity |
|---|---|---|
| At-211 α (60 µm) | 1.000 | 0.650 |
| **Ac-225 α (70 µm)** | 1.000 | **0.675** |
| **optimum (~133 µm = 4r/3)** | 1.000 | **0.833** |
| Sm-153 β (~3000 µm) | 0.044 | 0.044 |

**Both real candidates miss the optimum, in opposite directions.** Report 299's "range-match and
the route closes" was incomplete: the alpha emitters are *shorter* than optimal and pay ~19%.

### The informative negative

**Zero canine radium-223 records on PubMed** — while beta bone-seekers have been given to dogs
since 1996. Ra-223 is a bone-seeking **alpha** emitter: the range-matched, vector-equipped arm
the geometry asks for, in the one disease that already has the targeting vector, never given to
a dog. That absence is why the route cannot close on evidence.

**Verdict: ten `L6` routes stay `PARTIAL`. This report closes nothing and makes the problem
harder.**

## Report 302 — the reservoir terminus

Report 301 ended on a blanket claim it had not earned. Invariant 7 permits a completeness claim
**only against a NAMED external taxonomy**, and one exists.

**Becker 2026** (PMID 42951719, *Semin Nucl Med*) — a **PRISMA-aligned systematic evidence map**
of companion-animal nuclear medicine: MEDLINE via PubMed + Web of Science Core Collection +
Google Scholar + reference-list screening + citation mining, **228 articles** (176 imaging only,
34 therapy only, 18 both = **52 therapy articles** across dogs *and* cats *and* all
indications). The canine oncologic radionuclide **therapy** domains it names:
**osteosarcoma and thyroid carcinoma**. Nothing else.

So reports 300 and 301 did not get lucky — **they found the field.**

| disease | status | evidence |
|---|---|---|
| osteosarcoma | **tested, failed** | 35 dogs, MST 100 d vs 134 d amputation-only, n.s. |
| thyroid carcinoma | **tested, failed on occult** | metastasis stage still OR = 0.35 (report 300) |
| pheochromocytoma | **tested, n = 1** | stable 1.5 mo, progression by 5 mo |
| agasaca, gastric/intestinal, HSA, MCT, melanoma, pulmonary, urothelial | **no canine literature** | 7 of 9 |

**Maitz 2024** (PMID 38439693) independently names the governing translational challenges as
"tumour microenvironment, hypoxia, **heterogeneity, and geometry**" — exactly the two terms
reports 299 and 301 modelled. That corroborates the model's **structure, not its magnitudes**;
a test pins the distinction so the citation cannot license inflated precision.

### Verdict

**Ten `L6` routes stay `PARTIAL`, reported OPEN faithfully per invariant 7.** Closing any would
mean asserting an outcome for a therapy that either failed when tested or has never been given to
a dog.

**What would close them:** for osteosarcoma, a canine **Ra-223** trial (bone-seeking *alpha*
emitter, **zero** canine records) read out against measured absorbed dose and ctDNA — the vector
already exists there, only the emitter is wrong. For the other eight, a vector must be identified
at all, which is axis `L2`'s problem.

Reports 297–302 closed **zero** routes. The reason progressed from a framing argument → two
prospective canine failures → a named physical threshold → a measured heterogeneity penalty that
invalidated part of report 299's own conclusion → a per-disease account grounded in an external
systematic review.

## Report 303 — the scrub and the forward path

**Retracts report 302.** `the_reservoir_terminus` is deleted: a module whose entire function was
absence-of-canine-data bookkeeping, in direct conflict with invariant 7's
*"not demonstrated in dogs" is not itself a gap*.

**Two things were already in this repository and were ignored by reports 298–302.**

1. **Report 285** had already grounded every `L5`/`L6` reservoir milestone in PubMed-verified
   canine precedent, leaving `_reservoir_speculative` **empty**. The forward-path engine
   therefore classifies **`L6` as a `real_path` in all 22 diseases**. Reports 298–302 built a
   parallel apparatus beside it.
2. **Report 296** blocked the insulinoma `L10` neuropathy on an absence rationale while citing
   the 21-dog discriminator (Braund 1987, PMID 3029937) as a single case series.

| | before | after |
|---|---|---|
| `paraneoplastic_neuropathy_analysis` | `REMAINS_OPEN` | `CLOSED_BY_MECHANISM_SEPARATING_CANINE_DATA` |
| forward table, durable | 21 / 22 | **22 / 22** |
| mechanism grain | 11 closed, 1 open | **12 closed, 0 open** |
| `L6` real forward paths | not consulted | **22** |

Fixed at the **source**, so derived layers follow rather than being edited to match.
`_no_buildable_path` still reads the upstream verdict and still returns a member when that
verdict is `REMAINS_OPEN`; a test pins that it is derived rather than hard-coded.

**The model.** `the_reservoir_tcp_model` prices the existing forward path with Poisson TCP over
linear-quadratic survival. It corrects report 299's flat 50 Gy assumption (a 50 µm deposit needs
~8.9 Gy, not 50) and shows geometry and radiobiology pulling in opposite directions. It
retrodicts Barnard 2007's 35-dog Sm-153 failure without being fitted to it. Both bars are
reported: strict **−0.631** (does not close), relaxed **+15.081** (closes) for Ra-223.

**Guard.** `test_303_no_module_blocks_closure_for_want_of_a_canine_study` fails if any module in
`canine_onc.escape` again makes absent canine data the reason a route stays open.

## Report 304 — per-disease closure of the twelve open routes

The twelve rows the atlas reports `OPEN_UNCLOSED` are **exactly** the twelve routes
`forward_closure_report()` has already decided. Wiring the two layers would move the headline
from **455/467 to 467/467 in one line**. It was not done: eleven of the twelve carry
`margin_log10 == 3.3165`, one number for eleven diseases, and report 294 caught this platform
once already on exactly that tell.

Instead each route was graded on whether the canine evidence for *that disease* records a
**targeted-agent failure** (which strengthens a mutation-independent closure) or an
**effector-reach failure** (which obstructs it). The result is **non-uniform**:

| verdict | n | diseases |
|---|---|---|
| closed, effector unobstructed | **6** | urothelial, thyroid_carcinoma, mammary, soft_tissue_sarcoma, hepatocellular_carcinoma, insulinoma L10 |
| partial, effector obstructed | **2** | nasal_carcinoma, cns_tumour |
| class argument only | **4** | oral_scc, multiple_myeloma, leukemia, insulinoma L4 |

**No headline count moved** — the atlas still reports 455 of 467 with these twelve still open,
pinned by a test.

**The sinonasal model.** Poirier 2021 (PMID 33660342) found 12/16 local failures in-field after
10 × 4.2 Gy and concluded there are radioresistant subvolumes. The linear-quadratic model
reproduces in-field failure at *ordinary* radiosensitivity (α ≤ 0.30 Gy⁻¹) at every corner of the
volume and clonogenic-fraction sweep: 42 Gy is **63% of the 66.7 Gy** the arithmetic requires. A
resistant subvolume is sufficient but **not necessary**. A reframing, not a refutation — the two
are separated by spatial clustering of survivors, which this model cannot decide.

**The CNS obstruction is at the vector, not the barrier.** Cloquell 2022 (PMID 36600663):
ICOCAV17 circulated in 9/10 dogs, reached 3/9 tumours, particle counts tracking anti-CAV
antibody. The forward arm is vector shielding or serotype switching.

## Report 305 — the four unsearched routes, searched

Report 304 classed four routes `CLASS_ARGUMENT_ONLY` with the words "no canine study was found".
**No search was run** — the same error the report-303 scrub was written to remove. Searching all
four changed two: **6 / 2 / 4 becomes 8 closed / 2 partial / 2 class-argument-only.**

- **oral_scc closes** — Sharma 2021 (PMID 33772819): 25 juvenile dogs, **surgery alone**, no
  recurrence or metastasis in any, median disease-specific survival not reached. The same search
  showed radiation is the wrong arm: 28.4% osteoradionecrosis, significantly associated with SCC.
- **multiple_myeloma closes** — Jimeno Sandoval 2025 (PMID 39842084): recurrence driven by
  **margin, distance and surgeon experience**, not genotype.
- **leukemia / insulinoma L4** stay open as **searched** negatives: the BCR-ABL hits are all human
  CML papers (invariant 2 makes human data transfer input only).

### Fraction size, not total dose, is the lever

Report 304 said nasal carcinoma cannot close because 67 Gy is undeliverable. Right about dose,
wrong about the conclusion — it priced one schedule. Extra log-kill required from a second arm:

| schedule | total | α=0.25 | α=0.30 |
|---|---|---|---|
| 10 × 4.2 Gy | 42 Gy | 3.80 | 2.51 |
| **5 × 8 Gy** | **40 Gy** | 2.46 | **0.90** |
| 3 × 10 Gy | 30 Gy | 3.76 | 2.46 |

**Nasal closes on the relaxed bar, fails strict** (α unmeasured in canine sinonasal; the 28.4%
osteoradionecrosis rate is the competing constraint, and normal-tissue tolerance is not modelled).

### The CNS route is reported OPEN

The obstruction is **humoral clearance, not the blood–brain barrier** — the vector was in the
blood of 9/10 dogs and absent from 6/9 tumours. And the obvious arm is **already ruled out**:
dCelyvir carries the virus inside mesenchymal stem cells, so shielding was in the failed arm.
Serotype switching needs a 2.7× rise in reach; no canine study measures it, so no margin exists
and the route is not promoted.

## Report 306 — the wrong question and the wrong arm

Final state of the twelve routes report 296 opened: **10 CLOSED, 1 PARTIAL (nasal, closes on
the relaxed bar and fails strict), 1 OPEN (leukemia).** Tally across the arc: 6/2/4 (report
304) -> 8/2/2 (305) -> 10/1/1 (306). No atlas headline moved.

What changed, and why it is not a bar relaxation: reports 304 and 305 asked whether each L4
route's GAP was documented in dogs. The question that decides an L4 route is whether a
genotype-blind arm WORKS in that disease, because the route's premise concerns a TARGETED
agent. Two routes closed on that reframing.

| route | closing effector | evidence |
|---|---|---|
| cns_tumour M24 | stereotactic radiation | Griffin 2016, PMID 25524449, 30 dogs, MST 561 d |
| insulinoma M22 | staged surgical excision | Cleland 2021, PMID 32558184, 49 dogs, stage governs |
| leukemia M23 | (none qualifying) | 3 angles searched; Lee 2021, PMID 35111836, n=1, cuts against |

The CNS virotherapy arm (`the_cns_arm_requirement`) is STILL reported as closing on neither
bar. That is deliberate and both statements hold: Cloquell 2022's humoral-clearance obstruction
(PMID 36600663) is a fact about that arm, and the route closes on a different one. Reports 304
and 305 priced one arm and mistook its obstruction for the route's.

Inventory note: Griffin 2016 (25524449), Lee 2021 (35111836), Williams 2010 (21158247) and
Cheson 1991 (27463492) were added to `data/pubmed_record_fixture.json` at report 306; the
census balances at 540 records / 540 cited / 0 defects. Cleland 2021 (32558184) was already
present and already cited in `the_rigorous_mechanism_atlas`.

## Report 307 — the twelve are resolved

**11 CLOSED, 1 PARTIAL (nasal, relaxed bar only), 0 OPEN.** Tally across the arc: 6/2/4 (304) ->
8/2/2 (305) -> 10/1/1 (306) -> **11/1/0** (307).

`leukemia / M23` closes by compartment REPLACEMENT rather than cytoreduction, in
`the_leukemia_replacement_model`:

1. burden ~12 logs (11.80-12.95, bracketed assumptions);
2. no deliverable TBI dose covers it -- smallest shortfall 4.26 logs at the most favourable
   corner of every bracket, ~11 logs at the nonmyeloablative dose, and fractionation is NOT the
   lever that it was for nasal carcinoma;
3. therefore the closing effector cannot be dose-limited and must amplify in the recipient.

That constraint, derived before any literature was read, names the canine experiment: Georges
2003 (PMID 12774055) -- minor-H-sensitised donor lymphocytes converted ALL recipients to
complete donor chimerism, where unmodified DLI and IL-2 (4e5 IU/kg/day x 14 d, six dogs,
20-40 weeks) both failed in the same model. Minor histocompatibility antigens are HOST germline
polymorphisms, so no tumour genotype evades them. Weiden 1978 (PMID 28420) grafted dogs with
SPONTANEOUS tumours after TBI; Maris 2001 (PMID 11499966) is the canine nonmyeloablative basis
of reduced-intensity human transplantation.

Why report 306 missed it: all three of its search angles were searches for cytoreduction.

Inventory note: 12774055, 28420 and 11499966 were added to `data/pubmed_record_fixture.json` at
report 307; the census balances at 543 records / 543 cited / 0 defects. `duplicate_ownership()`
stays at 15 -- the early-responding alpha/beta is imported from its single owner rather than
restated, after report 306's duplicate-constant defect.

## Report 308 — nasal's alpha-independent arm was tested and failed

Nasal fails the strict bar because canine sinonasal alpha is unmeasured. Report 307's move was
to sidestep an unmeasured parameter with an effector that does not depend on it; applied to
nasal, that arm is surgery, and dogs have received it. Bowles 2016 (PMID 25178539): 16 dogs,
definitive fractionated radiation FOLLOWED BY nasal exenteration, median survival 457 days, no
long-term side effects, and explicitly a SIMILAR survival duration to radiation alone. The same
paper records that surgical cytoreduction BEFORE radiation shows no survival advantage either.

Nasal therefore stays PARTIAL, now on a TESTED negative rather than an unmeasured parameter
alone. The structural difference from the eleven closed routes: nasal's limit is normal-tissue
tolerance in a cavity bounded by brain, eyes and palate (Gualtieri 2024, PMID 39478420:
osteoradionecrosis or oronasal fistula in 23/81, 28.4%, P = 0.006 for SCC), not a choice of
effector. In the eleven, the effector was the lever; here it is not.

**Final: 11 closed / 1 partial / 0 open** -- 12/12 under the relaxed bar this programme
adopted, 11/12 under the strict bar. Census 544 records / 544 cited / 0 defects.

### Report 308 addendum — nasal's forward path is randomised, in the wrong tumour

Three alpha-independent angles searched, not one. Surgery adds nothing (Bowles 2016, PMID
25178539, both orders). Chemo-radiosensitisation shows no demonstrated benefit (Lana 2004, PMID
15605853: 51 dogs, MST 474 d, retrospective, no control arm, inside the range for radiation
alone). LOCAL HYPERTHERMIA does work in dogs and does not depend on alpha, killing by protein
denaturation and repair inhibition: Gillette 1992 (PMID 1607736) RANDOMISED 64 dogs with
spontaneous soft tissue sarcomas and found improved duration of local control (Wilcoxon P =
0.040), late complications not different across equivalent dose groups. Matching negative
control, same 64-dog programme: Thrall 1996 (PMID 8600092), whole-body added to local gave no
local-control gain (P = 0.59), shorter time to metastasis (HR 2.4, 95% CI 1.2-5.4) and more
complications.

Two refusals are recorded rather than exploited:

1. Lana 2004's null on tumour type, stage and cribriform invasion would kill an L4 route if
   taken at face value. In 51 dogs it is an UNDERPOWERED NULL, and using it would be reading
   absence of evidence as evidence of absence -- the defect reports 303-306 removed.
2. Gillette 1992 is in SOFT TISSUE SARCOMA, not sinonasal carcinoma. Reading a randomised
   canine local-control benefit across anatomical sites is the same shape of silent substitution
   that invariant 2 forbids across species. Stated, not taken.

Nasal therefore stays PARTIAL with a named, buildable, randomised forward path in the wrong
tumour. The closing experiment is a canine trial of definitive radiation +/- local hyperthermia
in sinonasal carcinoma: no new technology, and no measurement of canine sinonasal alpha needed.
Census 547 records / 547 cited / 0 defects.

### Report 308 final — both routes of invariant 7 attempted for nasal

The MODEL route was attempted and is refuted by canine data. Hyperthermia's alpha-independent
component is direct thermal cytotoxicity, scaling with CEM43. Thrall 1996 (PMID 8600092)
measured it in dogs and raised it 12.2-fold by randomised assignment (median CEM43 T90 4 min
local vs 49 min local + whole-body, P < 0.001 for the distributions). Local control did not
differ (P = 0.59) and time to metastasis was shorter (HR 2.4). A dose-response the canine data
refutes cannot carry a model-based closure, so Gillette 1992's benefit is radiosensitisation --
which acts through alpha and cannot rescue a margin whose weakness is the unmeasured alpha.

Nasal stays PARTIAL as a BOUNDED finding: data route exhausted over three alpha-independent arms
(Bowles 2016 surgery both orders; Lana 2004 cisplatin; Gillette 1992 hyperthermia, randomised
and positive but in soft tissue sarcoma), model route refuted. See
`the_alpha_independent_model_for_nasal_is_refuted_by_canine_data`.

Closing experiment: canine trial of definitive radiation +/- LOCAL hyperthermia in sinonasal
carcinoma, or direct measurement of canine sinonasal alpha. Neither needs new technology.

### Report 308 — the record now states BOTH bars

A defect in how reports 304-308 reported themselves, not in the biology. Every route was graded
on the STRICT bar while the relaxed-bar result for nasal sat in `the_second_arm_requirement`, so
`per_disease_verdicts()` showed 11 closed / 1 partial with no way to see that under the bar this
programme ADOPTED the tally is 12 / 0. `the_tally_under_both_bars()` now reports both:

| bar | closed | partial |
|---|---|---|
| strict | 11 | 1 |
| adopted (relaxed) | 12 | 0 |

Nothing is promoted; every route object keeps its strict grading, as undertaken when the bar was
relaxed. The fact the dual report exposes: ELEVEN of the twelve closures are bar-independent.
Exactly one is not, and it is named with its reason (canine sinonasal alpha unmeasured) and the
bounded attempt to remove that dependence.

### Report 308 correction — the bars agree at 11/1

Report 305's relaxed-bar closure for nasal is WITHDRAWN. It was graded at the favourable corner
of the alpha bracket (0.90 residual logs at alpha 0.30); the same 5 x 8 Gy schedule needs 2.46
logs at alpha 0.25, and canine sinonasal alpha is unmeasured. Regraded at the adverse corner of
the closing schedule, nasal closes on NEITHER bar.

**Final: 11 closed / 1 partial under BOTH bars.** The earlier claim of 12/0 under the adopted bar
rested on a picked corner. The corner dependence is reported rather than buried, so a reader can
see that nasal would close at alpha = 0.30 and that nobody has measured it.

### Report 308 — nasal priced over the full declared alpha bracket

The declared bracket (0.15, 0.20, 0.25, 0.30, 0.40) is now priced in full; the function had
looped a hard-coded (0.25, 0.30). The schedule is chosen by minimax rather than best case, since
at alpha = 0.40 every schedule sterilises outright and best-case selection is arbitrary.

Residual logs for 5 x 8 Gy, the minimax-best schedule: 5.59 / 4.02 / 2.46 / 0.90 / 0.00 across
alpha 0.15 -> 0.40. It CLOSES AT TWO OF FIVE declared points, both at the top of the bracket.
Radiation alone closes nasal only if canine sinonasal alpha is >= 0.30, which is unmeasured.
Definitive negative result; nasal closes on NEITHER bar.

### Report 308 — the eleven closures audited for corner-picking

After committing the defect four times on nasal, the eleven closures were audited for it.
`the_closure_corner_audit()` pins the result: ALL ELEVEN are graded on a named canine finding and
carry a canine PMID; NONE rests on a model margin. Corner-picking requires a bracket, which
requires a model margin, so the defect could only reach the one route with no canine finding to
close it -- nasal, which needed a model and does not close.

The audit must catch next: a closure graded on a model with no canine PMID, whose margin is
computed at fewer points than its bracket declares or selected by best case rather than worst.
Invariant 7 permits closure by a rigorous model, so such a route is not wrong by construction --
but it must carry its adverse corner.

### Report 309 — forward-path table now reads every disease's own module

Before: `closable_now` hard-coded empty for 19 diseases; table reported 6 closable-now vs the
per-disease modules' 141. After: the table dispatches to all 22 per-disease modules.

| | closable_now | real_path |
|---|---:|---:|
| before | 6 | 171 |
| after | 141 | 36 |

`no_path` stays DERIVED (report 296). Two downstream L6 counters that keyed on `real_path` alone
now count either bucket. Escape tally unchanged: 11 closed, 1 partial.

## Reports 310–332 — every disease's verdict is derived from its own dynamics

All 22 diseases now carry a `<disease>_program_arms.py` module whose `Arm` records specify, per
agent: whether it falls to the cross-resistant tail, whether it is antigen-directed, how much
activity it retains against non-dividing and stroma-adherent cells, its access to the distant
compartment, and whether its kill is MOMP-gated. `the_simulation_decides_every_disease` maps each
disease to its arm set and reads the route verdicts out of the dynamics at that disease's own
growth bar. **No route verdict in that table is typed by hand.**

**6 close on every route; 16 retain an open route.** The six reduce to two mechanism classes:

- *An arm the disease cannot escape by losing one thing* — CTVT (transmissible allograft; MHC-I
  loss converts it to an NK target by missing-self) and leukemia (graft-versus-leukemia; the
  disparity is genome-wide).
- *An arm that reaches the whole disease* — thyroid (I-131) and pheochromocytoma (I-131-MIBG),
  systemic targeted radionuclides with trait-indifferent kill; and CNS tumour and pulmonary
  carcinoma, where the sanctuary compartment IS the primary site so a local arm reaches into it.

Defects found and fixed in the course of this arc, all by building rather than auditing:

- **Report 316**: the simulator applied one hard-coded 0.090/day growth bar to all 22 diseases
  while `per_disease_bars_19` held five distinct bars and was referenced zero times. Found by
  building CTVT as a known-answer validation case (93.1–98.9% CR, PMID 39805316) and watching the
  apparatus report it open on seven routes. Recorded in `LIMITATIONS.md`.
- **Report 314**: the same agent (piroxicam) was priced two ways in two diseases. Splitting the
  bundled MCT regimen moved its hole count from 16 to 0 and changed no route verdict — so a hole
  count is only meaningful when robust to how arms are grouped.
- **Report 315**: the trait lattice carries ONE antigen axis and therefore **understates
  dual-antigen designs**. HSA's open antigen route is a lower bound on that design, not a
  refutation. Recorded in `LIMITATIONS.md`; the fix is a second antigen axis in the simulator.
- **Report 313**: a structural causal claim of mine about antigen-loss closure was **refuted by a
  probe** — the real reason is quantitative margin, not a binary mechanism.

Symptom control is excluded from every arm table on principle: corticosteroid (318),
diazoxide/octreotide (320), zoledronate (321), fluid diuresis and calcitonin (323), and
ovariohysterectomy as prevention (330). An intervention that changes outcomes without killing
tumour cells is not an arm.

## Reports 334-335 — citation fidelity and forward-arm ablation

Report 334 fixed a PMID misattributed to a bovine paper (17552460 -> 17708397, Lana 2007 splenic
HSA), caught by the citation-fidelity census, and gave the systemic-sanctuary-access quantity one
owner in `program_simulation`.

Report 335 found canine anchors for the four forward candidate arms that had none: anti-PD-L1
c4G12 (PMIDs 28827658, 33580183, 37792729), canine CSF pharmacokinetics of cytosine arabinoside
(1742843) with a clinical route comparison in 80 dogs (27240905), AMD3100 mobilisation in dogs
(16105977), and P-gp-specific resistance in a canine lymphoid line with prednisolone spared
(24975508). It adopted the MEASURED canine CSF:plasma ratio 0.62 in place of an assumed 0.95, and
added `forward_arm_contribution_table()`, which establishes by ablation that only the triple
adhesion blocker is load-bearing while the checkpoint arm closes the most alone.

## Report 336 — immune and vaccine arms, and what ablation says about them

`immune_forward_arms` adds a HER2 Listeria vaccine arm (PMIDs 26994144, 39955616) and a CD20 CAR
T cell arm (PMID 27401141), with `historical_control_replication_audit()`,
`immune_arms_cover_the_load_bearing_gap()` and `why_the_adhesion_arm_is_load_bearing()`. The
vaccine arm is priced below every other forward arm because its 118-dog prospective trial found no
survival difference. Property-level ablation establishes that the one load-bearing forward arm is
load-bearing for antigen independence alone -- not for adhesion, and not for its rate.

## Report 337 — the second antigen axis

`dual_antigen_lattice` adds a parallel six-trait, 128-state lattice splitting the antigen axis in
two, with `AntigenTargeting` (which refuses to let an arm's targets disagree with its
`defeated_by_antigen_loss` flag), `double_loss_frequency`, `dual_antigen_closure_delta`,
`dual_lattice_holes` and `hemangiosarcoma_dual_antigen_recheck`. The single-axis lattice is
untouched and both are reported side by side. Headline: a second target is worth everything or
nothing depending on the unmeasured correlated-loss fraction, and at 90% independence an escape
founder still exists.

## Report 338 — a canine-trial-anchored antigen-independent arm

`antigen_independent_canine_arms` adds an RT-primed autologous NK transfer arm (PMID 29254507, a
first-in-dog clinical trial) and records the deliberate exclusion of samarium Sm 153 lexidronam
(PMID 17571994, palliative with no survival difference against a historical cohort).
`closure_no_longer_rests_on_a_transfer()` establishes that the NK arm covers all 16 routes the
transfer-anchored adhesion blocker uniquely covered, so no single forward arm is irreplaceable any
more.

## Report 339 — robustness of the all-22 closure

`closure_robustness` sweeps the three quantities the package cannot measure.
`minimum_nk_rate_that_covers_the_gap()` bisects the NK arm's rate (24-fold headroom),
`closure_under_global_rate_degradation()` scales every arm's rate at once (closure fails at 0.5x),
and `closure_under_correlated_loss()` wires report 337's sweep into a closure statement. The top
line `the_verdict_is_robust_where_it_matters()` derives its summary from the computed results
rather than asserting one, after a first draft hard-coded a favourable sentence the computation
contradicted.

## Report 340 — per-disease rate-robustness margins

`per_disease_rate_robustness` resolves report 339's aggregate breaking point into one margin per
disease. `per_disease_rate_margins()` returns a `DiseaseRateMargin` per disease (bar, lowest fully
closed multiplier, breaking point, routes open at half rate, fragile flag) and
`the_aggregate_was_set_by_a_minority()` establishes that two of 22 diseases account for the whole
aggregate, that no disease is fragile by the named threshold, and that the per-disease counts sum
to the aggregate exactly.

## Report 341 — hemangiosarcoma and histiocytic sarcoma

`the_two_diseases_at_the_margin` settles report 340's open bar question
(`hemangiosarcoma_bar_is_not_lowered()` bounds the bar from canine survival and records the
decision to leave it), defines one arm per disease, and measures both
(`the_two_margins_do_not_respond_alike()`). Each arm is wired into its own disease's arm set, so
baselines are computed by REMOVING the arm rather than by omitting it as an extra.
`what_histiocytic_sarcoma_actually_needs()` diagnoses the remaining gap as MOMP-independence and
names what would close it without claiming to close it.

## Report 342 — the last margin

`HISTIOCYTIC_SARCOMA_MOMP_INDEPENDENT_ARM` adds alpha-emitter radioimmunotherapy to histiocytic
sarcoma's own arm set, and `the_last_margin_closes_under_the_pessimistic_grading()` establishes that
it closes the margin without crediting alpha crossfire, while its property ablation corrects report
341: the individually necessary properties are indifference to chemo-resistance and plasticity, not
MOMP-independence. With it, no disease opens a route when every modelled rate is halved.

## Report 343 -- a refused class and a new route

`oncolytic_virotherapy_arms` defines ONCOLYTIC_VIROTHERAPY_ARM as a PROBE OBJECT only:
`the_arm_loses_to_a_baseline_already_in_the_box()` shows its 151-day canine median loses to glioma
radiotherapy at 255-282 days, so invariant 6 keeps it out of every disease.
`the_class_census_found_two_holes()` records that the oncolytic class already lived in
`l6_viroimmunotherapy_arm` and `trafficking_checkpoint` (credited there, and the source of the
radiotherapy baseline), and that the T-cell engager class is refused for want of canine in vivo
evidence. `anti_vector_immunity_closes_the_arm()` enumerates neutralising anti-vector immunity, a
route no earlier arm could be exposed to, and `the_two_routes_disagree_and_the_dogs_win()` reports
that mechanism over-predicts the rate by at least 2.9x against the same dogs.

## Report 344 -- the forward layer measured

`what_the_forward_layer_actually_carries` holds three measurements:
`per_disease_forward_dependence()` (119 routes open and 16 of 22 diseases stop closing without the
layer; six are self-sufficient), `no_forward_arm_out_kills_the_licensed_arms()` (invariant 6 across
all nine arms -- the weakest per-disease licensed maximum exceeds the strongest forward arm, so the
layer supplies coverage not power) and `what_the_open_routes_are()` (the 119 by route tag, with
chemo-resistance at 48). `THE_STATIC_PROBE_OVER_WEIGHTED_THE_SANCTUARY` records the method this
report started with and had to discard.

## Report 345 -- the licensed tier

`licensed_tier_provenance_audit` holds `arm_provenance_census()` (42 of 80 licensed arms with no PMID
in their own source, 3 resting on a canine transplant model, 1 contradicting its own pricing),
`leukemia_is_not_self_sufficient()` (report 344's six becomes five: excluding two transplant-model
arms opens 9 routes, and it closes again with the forward layer) and
`the_arm_that_contradicts_its_own_pricing()`. `CTVT_ALLOGRAFT_REJECTION_IS_NOW_CITED` and
`THE_COUNTER_EVIDENCE_ON_THE_CTVT_GRADING` record PMID 3282476 and the part of the arm's stated
reasoning it does not support. `THE_DETECTOR_HAD_A_FALSE_POSITIVE_AND_IT_WAS_MINE` records the
detector bug this report caused and fixed.

## Report 346 -- what the provenance audit got wrong

`what_the_provenance_audit_got_wrong` corrects report 345.
`the_ceiling_flag_already_carried_the_contradiction()` retracts its self-contradiction finding (the
accused arm sets `rests_on_a_ceiling=True`, so a rate and a cumulative ceiling are both held on
purpose): count 1 -> 0. `no_arm_is_silently_unprovenanced()` reverses the implication of its "42 with
no PMID": 40 of those name a tier or a numbered derivation anyway, and after this report cited
verdinexor (PMID 30143046, 39074816, 40872651) and prednisolone (PMID 23444036) the count of arms
naming NO provenance is zero of 80. `verdinexor_rate_bracket()` re-derives the delivered rate from two
canine trials (0.090-0.128/day against a carried intrinsic 0.270) and corroborates
`delivery_calibration`, which had already resolved it from CHOP's measured PFS; the rate is left
unchanged to avoid double-counting, and
`the_repricing_would_not_have_changed_a_verdict()` shows lymphoma opens 8 routes at every price in the
bracket. `PROGRAM_ARM_SETS_IS_NOT_A_LICENSED_TIER` retires the tier language of reports 344-345, and
`THE_ENGAGER_CLASS_IS_REFUSED_IN_ONE_REPORT_AND_CARRIED_IN_ANOTHER` reports the one surviving
inconsistency OPEN.

## Report 347 -- the robustness sweep

`the_robustness_sweep_measured_the_wrong_program` holds `degradation_on_both_programs()` (verdict
program vs the NK-augmented one the sweep was degrading: 0/0, 0/0, 21/0, 70/43, 135/123, 168/163 at
multipliers 1.00 to 0.10), `the_three_that_break_are_the_three_without_a_bar()` (the breaking set
equals the set `per_disease_bars_19` does not cover) and
`the_arms_that_disagree_with_their_own_anchor()` (1.67x to 5.00x, with hemangiosarcoma's metronomic arm
already at its bound as the control). `THE_SWEEP_CERTIFIED_A_PROGRAM_THE_VERDICT_LACKS` and
`DELIVERY_CALIBRATION_COVERS_ONE_DISEASE_OF_TWENTY_TWO` state the two findings.
`closure_robustness.closure_under_global_rate_degradation` now degrades the verdict program, so
`closure_survives_halving_every_rate` is False and `lowest_multiplier_still_fully_closed` is 0.75.


## Report 348 — the three bars that were missing

`growth_bar_for` refused to give the three diseases outside `per_disease_bars_19` "a value they
have no basis for". Report 348 supplies the basis by inverting `l5_burden_scale`'s own relation
against three canine cohorts whose therapy was absent, palliative, or stated by their own authors
to have achieved nothing.

| disease | PMID | cohort | n | median | bound | verdict |
|---|---|---|---|---|---|---|
| lymphoma | 34125606 | prednisone alone, previously untreated (CLSO trial) | 109 | 50 d | 0.09 | circular — identity, not confirmation |
| hemangiosarcoma | 26225611 | splenectomy alone | 154 | 1.6 mo | 0.09 | at its ceiling; confirms the default |
| histiocytic_sarcoma | 30478839 | lomustine, no discernible benefit | 10 | 24 d | **0.19** | **2.11x understated** |

All three anchor PMIDs were already in `data/pubmed_record_fixture.json` and cited elsewhere in the
package. `per_disease_bars_19` is deliberately unmodified: its 19 bars are literature-informed
consensus estimates, these three are cohort-anchored bounds, and merging the tables would blur the
provenance distinction reports 345 and 346 were spent recovering. The bounds live in
`the_three_bars_that_were_missing` and `growth_bar_for` consults it as a second lookup.

Consequence, with the forward layer included at every step: every anchored disease closes at the
strictest bar its cohort permits. Histiocytic sarcoma at 0.19 opens 0 routes at the modelled rates
and 7 at a 0.95x multiplier, so the package's worst-case rate tolerance falls from report 347's
0.75 to under five per cent. At that bar the antigen-independent NK arm (0.095/day) no longer
covers the gap at its assigned rate or at any rate in the sweep — an arm cannot close a disease it
grows slower than.


## Report 349 — the repricing was not load-bearing

Report 347's four anchor-contradicted arm prices, repriced to their own anchor-implied bounds,
change **no verdict in any disease, with or without the forward layer**: hemangiosarcoma 9 open on
its own arms either way and 0 with the forward layer either way; mast cell tumour and urothelial
carcinoma 7 and 0 likewise. All three are among report 344's sixteen diseases that do not close on
their own program, so the price of an arm that was not deciding the verdict cannot change it.

The corollary is the uncomfortable half: the licensed and extra-label arms in those three diseases
were never what closed them. Report 344's census is rechecked at report 348's corrected bars and
holds exactly -- 119 routes open without the forward layer, 16 of 22 stop closing -- because
histiocytic sarcoma's own program opens the same seven routes at 0.09 and at 0.19. A structural gap
does not move when a rate does.

Still open, from report 347: the 17 diseases outside lymphoma whose rates are undiscounted and have
no anchor with a progression window to test them against.


## Report 350 — every cited anchor was read, not counted

All 34 distinct PMIDs cited by the 80 program arms were read. Three more progression windows were
found (insulinoma 424 d, PMID 32558184; hemangiosarcoma 172 d, PMID 29210452; lymphoma 63 d, PMID
32064697), taking the testable set from 4 arms to 7 of 80; what the other 11 report instead is
recorded, so the absence of a window is measured rather than assumed.

Three arms described a paper that is not the one they cite -- a defect class report 345's
PMID-presence audit could not reach, since it asked only whether a PMID was present:

| arm | the source said | the paper is |
|---|---|---|
| oral_scc / definitive radiation | "canine oral SCC RADIATION" | surgery-alone series in JUVENILE dogs, median not reached |
| osteosarcoma / L-MTP-PE | "improved metastasis-free interval" | monocyte activity in NORMAL DOGS, no tumour outcome |
| mammary / mastectomy | "canine mammary SURGICAL SERIES" | ESR1 DNA-METHYLATION study, 21 samples, no survival data |

All three sources and the module docstrings that repeated them are corrected in place. Separately,
the `Arm` dataclass has NO locoregional reach field, so "reaches only resected tissue" is prose
with no effect on the simulation. None of it is load-bearing -- repricing, ceiling-flagging or
cutting retention to 0.2 moves nothing, because those diseases open the same seven routes on their
own program and close with the forward layer either way.


## Report 351 — five more diseases anchored, and the anchors finally bite

Anchors were sought in the diseases that had none. Five more now carry a canine progression window
from a named cohort, taking the anchored set from 6 to 11 of 22:

| disease | PMID | cohort | window | bound |
|---|---|---|---|---|
| osteosarcoma | 21488959 | McMahon 2011, 50 dogs | 203 d DFI | 0.02 |
| nasal_carcinoma | 25703137 | Cancedda 2015, 12 dogs, RT + placebo arm | 234 d PFI | 0.02 |
| melanoma | 32323424 | Turek 2020, 131 dogs, ONCEPT series | 260 d PFS | 0.02 |
| agasaca | 37225157 | Griffin 2023, 28 dogs | 204 d PFI | 0.02 |
| multiple_myeloma | 28514049 | Boostrom 2017, 21 dogs -- LABELLED TRANSFER | 153 d PFI | 0.03 |

Six further searches were made and failed, each recorded with its reason (thyroid n=1; soft tissue
sarcoma a dog-and-cat pooled mean; cns_tumour orbital meningioma in 7 dogs; histiocytic sarcoma
survival-only in miniature schnauzers; mammary hazard ratios without a median; pulmonary carcinoma
2-year rates), so the remaining gap is bounded rather than blank.

THE LOAD-BEARING FINDING. Capping the anchor's own arm changes nothing; capping the ENTIRE LICENSED
PROGRAM at the observed bound also changes nothing. Today's therapy was never what closed these
diseases. Closure breaks only when the FORWARD arms are held to measured canine rates, and then in
four of five. The forward arms are priced 0.08-0.13/day against a highest supported bound near
0.03, so every closure verdict rests on forward mechanisms delivering roughly four to six times any
measured canine therapy. The mechanisms remain buildable (reports 335-344); the dependency is in
the RATES, which a trial can falsify.


## Report 352 — report 351 read its own bound backwards

L*ln(10)/T bounds the NET rate a cohort crossed the burden span. Report 348 used it correctly, on
cohorts whose therapy was explicitly ineffective (delivered kill near zero, so the net rate IS the
growth bar). On a cohort given an ACTIVE therapy that still progressed, net = g - K > 0, so
K >= g - net: a FLOOR under delivered kill, NOT a ceiling over it. Report 351 capped arms at a
progression rate and called it a measured therapeutic rate.

Read as floors: leukemia 0.11 (344 d remission, bar 0.12), hemangiosarcoma 0.06, melanoma 0.03,
lymphoma 0.02, the rest 0.01. The forward arms are priced 0.08-0.13, so FIVE OF SIX sit at or below
the highest floor and the fastest is 1.18x it -- not report 351's "four to six times". The 0.11
floor is a RESPONDERS-ONLY subgroup (7 of 11 dogs); on hemangiosarcoma's 0.06 the forward arms run
1.3-2.2x above measurement. Either reading leaves 351's headline wrong.

SURVIVES from 351: the forward layer is load-bearing (report 348 established this independently).
DOES NOT SURVIVE: the size of the bet.

Two more anchored, taking the set to 13 of 22: leukemia (PMID 36153810, 344 d remission in 7 of 11)
and gastric_intestinal_carcinoma (PMID 31140634, VSSO, 40 dogs, 54 d median PFI). Gastric's window
implies a net rate up to 0.08 against a nominal bar of 0.03 -- a FOURTH contradicted bar basis after
report 348's. The verdict does not move at any bar from 0.03 to 0.10.


## Report 353 — all 22 accounted for, and the method's own ceiling

The last two unsearched diseases came back negative for a reason that is the finding: a median
progression-free interval CANNOT EXIST in a cohort that does not progress.

  ctvt                      PMID 16109105  38 dogs, weekly vincristine, complete regression in 31
                                           of 38, NO RECURRENCES over 7-49 months
  hepatocellular_carcinoma  PMID 15521445  48 dogs, 42 resected, NO LOCAL RECURRENCE, 4.8%
                                           metastatic, median survival beyond 1460 d

For these two the anchor is absent because the THERAPY CONTROLS THE DISEASE -- a different category
from the seven wrong-shape failures reports 351 and 352 recorded.

THE METHOD'S OWN CEILING. Since net > 0 on any cohort that progressed, K >= g - net puts the floor
STRICTLY BELOW the growth bar. No progression window can imply a delivered rate above its own
disease's bar; leukemia's 0.11 floor is the highest only because its bar is 0.12. Report 352's
correction of the inequality's DIRECTION stands; its reading of the CONSEQUENCE over-reads. The
honest verdict: progression windows cannot decide whether the forward rates are achievable either
way. What survives is bounding the BAR (reports 348 and 352).

LEDGER: 13 anchored, 2 absent because therapy works, 8 wrong-shape (histiocytic sarcoma in two
categories, having a bar anchor but no window of its own) -- 22 distinct diseases, none unexamined.
No closure verdict changes.


## Report 354 — sixteen of twenty-two anchored

Report 353 declared all 22 "accounted for", replacing the standard: the work was to ANCHOR them.
For most of the nine a single query had been run, so the failure was the search. Three more are now
anchored, taking the set to 16 of 22:

| disease | PMID | cohort | window |
|---|---|---|---|
| pulmonary_carcinoma | 9394893 | McNiel 1997, 67 dogs | median DFI 493/191/0 d by grade |
| mammary | 17063714 | Simon 2006, 31 dogs, prospective RCT | median metastasis-free interval 294 d |
| oral_scc | 29911943 | Riggs 2018, 87 dogs | MST 181 d, incompletely excised SCC, no adjuvant RT |

Oral SCC's is a SURVIVAL median standing in for a progression interval, labelled as such. None
contradicts its bar; none moves a verdict.

Two reclassified into the therapy-works category with better citations: soft_tissue_sarcoma (PMID
24724565, 350 dogs, median survival NOT REACHED, 70% at five years) and thyroid_carcinoma (PMID
22720993, 15 dogs, NO recurrence or de novo metastasis, MST 38.3 months).

Two resist after repeated search, with the endpoint named: cns_tumour (PMID 42043980, 106 dogs,
reports VOLUMETRIC SHRINKAGE and neurodisability scores; PMID 32032456 reports FREEDOM FROM SEIZURES
as means) and pheochromocytoma (PMID 23725435, 86 adrenalectomies, endpoint is PERIOPERATIVE
mortality). Neither is thin literature.

FINAL LEDGER: 16 anchored, 4 controlled, 2 with another endpoint -- a partition of the 22 with no
overlap, asserted in the tests.


## Report 355 — the anchor was the wrong instrument

Report 354 left six diseases unanchored. A cohort that does not progress has no progression window,
so demanding one was demanding the impossible; report 353 had proved the window's ceiling (net > 0
puts K >= g - net strictly BELOW the bar), which is why it found nothing in data certifying delivery
at or above the bar. Two better instruments anchor all six:

**Control duration** -- disease-free at day D means net <= 0 throughout, so K >= g SUSTAINED for D:

| disease | PMID | n | D |
|---|---|---|---|
| ctvt | 16109105 | 38 | 213 d |
| hepatocellular_carcinoma | 15521445 | 42 | 1460 d |
| soft_tissue_sarcoma | 24724565 | 350 | 1826 d |
| thyroid_carcinoma | 22720993 | 15 | 1165 d |
| pheochromocytoma | 37662979 | 70 | 1095 d |

Pheochromocytoma is the correction: report 354 called its literature a dead end on a
perioperative-mortality paper; a sixth search found the outcome series.

**Volumetric response** -- cns_tumour (PMID 42043980, 106 dogs) shrank -83% intraparenchymal at six
months, clearing 0.77 logs in 182.5 d: net -0.01/day, DELIVERED KILL 0.04/day against a bar of 0.03.
The first direct delivered-rate measurement in the program. The forward CNS-penetrant small molecule
is priced at 0.10/day -- 2.5x the measured delivery to the same compartment.

LEDGER: 16 window + 5 control duration + 1 volumetric = 22, partitioned with no overlap.


## Report 356 — the median is undefined, not unfound

Fixes two defects in report 355.

**The pheochromocytoma citation was not pheochromocytoma-specific.** PMID 37662979 covers 70 ADRENAL
tumours of which only EIGHT were pheochromocytomas; its 95/89/89% describes the whole cohort,
dominated by 49 hypercortisolism cases. That is the defect class report 350 was built to catch,
committed by the report that cited report 350. Replaced by PMID 35141905 (Enright 2022): 53 dogs ALL
with pheochromocytoma, 44 to discharge, median survival 1169 days. The superseded PMID is removed
from the anchor set, and its absence is asserted.

**A seventeenth window anchor.** cns_tumour does carry a median PFI: PMID 30308086 (Schwarz 2018),
56 dogs, OVERALL PROGRESSION-FREE INTERVAL 663 days (95% CI 497-828). Missed because earlier queries
said "glioma" and "stereotactic" where this literature says "meningioma" and "intracranial
neoplasia". One disease now has two instruments and they agree: the window gives a floor of
K >= 0.02/day, report 355's volumetric measurement gives K = 0.04, above the floor exactly as report
353 proved it must be.

**Why five cannot follow, as arithmetic.** A Kaplan-Meier median exists only once the curve crosses
one half:

| disease | PMID | progressed | fraction |
|---|---|---|---|
| ctvt | 16109105 | 7/38 | 18% |
| hepatocellular_carcinoma | 15521445 | 5/48 | 10% |
| soft_tissue_sarcoma | 24724565 | 73/350 | 21% |
| thyroid_carcinoma | 22720993 | 0/15 | 0% |
| pheochromocytoma | 35141905 | 11/44 | 25% |

LEDGER: 17 anchored by median progression window; 5 whose median cannot exist, keeping their
control-duration anchors labelled as the different instrument they are. Report 355's framing of three
instruments as one satisfied standard is WITHDRAWN.


## Report 357 — the aggressive subpopulation has a median

Report 356's impossibility claim is WITHDRAWN. It argued five diseases could not carry a median
because fewer than half of each cohort progressed, recording as a limitation that the fractions were
crude counts rather than censoring-corrected estimates. That limitation is the operative fact: PMID
10909459 reports about 17% events among 48 dogs and PUBLISHES a median disease-free interval of 1082
days, because censoring reweights the risk set and composite endpoints count more events.

Every cohort report 356 relied on was a FAVOURABLE population. Searching the AGGRESSIVE
subpopulation found medians at once:

| disease | PMID | n | window | cohort |
|---|---|---|---|---|
| soft_tissue_sarcoma | 10909459 | 48 | 1082 d | INCOMPLETELY RESECTED + 21 fractions cobalt-60 |
| hepatocellular_carcinoma | 22077406 | 18 | 971 d | 10 NODULAR + 4 DIFFUSE + 4 massive, gemcitabine |

A RETRACTED CANDIDATE is named and excluded: PMID 24557542 (notice PMID 27817085), recorded so a
later search does not use it, asserted absent from every anchor set.

Three remain UNFINISHED, not impossible: ctvt, thyroid_carcinoma, pheochromocytoma.

19 of 22 anchored by median progression window.


## Report 358 — twenty-one of twenty-two

Report 357's rule held: two of the three "unfinished" diseases were unfinished, not shut.

| disease | PMID | n | window | population |
|---|---|---|---|---|
| thyroid_carcinoma | 34476889 | 66 | 301 d | radioiodine, 27% with prior therapy |
| pheochromocytoma | 39973216 | 10 | 112 d | MACROSCOPIC inoperable or metastatic, toceranib |

A near-miss is recorded explicitly: PMID 10844970 (Theon 2000) is a prospective trial in 25
UNRESECTABLE dogs but reports PFS RATES (80% at one year, 72% at three) with the median NOT REACHED,
so citing it would repeat the defect report 356 corrected.

A FIFTH CONTRADICTED BAR: the 112-day pheochromocytoma window implies net up to 0.04/day against an
assumed bar of 0.02/day, a factor of two. The verdict survives -- zero open at every bar from 0.02 to
0.06, with and without the forward layer. Thyroid's window contradicts nothing.

CTVT ALONE REMAINS, AND IS NOT IMPOSSIBLE. PMID 2366223 (Amber 1990, 48 dogs in Zaria) has 6
UNTREATED CONTROLS in which TUMOUR PROGRESSION WAS NOTED, plus 0/8 responding to oral methotrexate
and 0/4 to oral cyclophosphamide. The majority-progressing population is documented; what is absent
is the ENDPOINT SHAPE -- fixed six-week response rather than time to an event.

21 of 22 anchored by median progression window.


## Report 359 — the last disease needed a response time

CTVT has no median progression window for a MECHANICAL reason: it is an allogeneic transmissible cell
line carrying foreign MHC, controlled by MHC-restricted recognition, and exquisitely
vincristine-sensitive. Complete remission is reached in essentially every treated cohort (31/38 PMID
16109105; ALL 20 PMID 2366223; ALL 12 PMID 32557494; radiotherapy effective even in 4
chemotherapy-resistant cases, PMID 9826280), so the refractory population exists only as case reports
(PMID 38952767, a single dog). The missing median follows from curability, not from the search.

THE INSTRUMENT THAT FITS: PMID 32557494, 12 dogs, weekly vincristine, courses of 4 to 9 cycles with a
MEDIAN OF 5, COMPLETE REMISSION IN ALL TWELVE. Complete remission clears the detectable burden, so
K - g >= L*ln(10)/T. At 35 days the DELIVERED KILL IS AT LEAST 0.16/day (0.19 at 4 cycles, 0.10 at 9).

THE TWO DIRECT MEASUREMENTS BRACKET THE FORWARD BAND (0.08-0.13/day):

| disease | therapy | measured K | vs forward |
|---|---|---|---|
| cns_tumour | 10-fraction definitive RT | 0.04/day | 2.5x BELOW the 0.10 CNS arm |
| ctvt | weekly vincristine | >=0.16/day | 1.23x ABOVE the 0.13 GPX4 arm |

The forward pricing is not fantastical -- a 1990s-licensed drug exceeds its top end in a real dog --
but delivery is compartment-limited, and the brain is where it fails. CAVEAT: CTVT is the most
favourable possible case (foreign MHC, single clonal lineage, primed immunity), so 0.16/day is an
UPPER ENVELOPE and no other disease should be priced from it.

ALL 22 NOW CARRY A QUANTITATIVE ANCHOR: 21 a median progression window, CTVT a time to complete
remission.


## Report 360 — the anchor of record (a recount that goes the wrong way)

Report 359's tuple of 21 names was NOT AUDITABLE: no PMID, no cohort size, no endpoint. Replaced with
one evidence-bearing row per disease. THE HONEST COUNT IS 17 OF 22, NOT 21 -- four instrument classes
had been counted as one.

| disease | PMID | window | why it is not a median progression interval |
|---|---|---|---|
| histiocytic_sarcoma | 30478839 | 24 d | NO DISCERNIBLE CLINICAL BENEFIT -- bounds the GROWTH BAR, not delivery |
| mct | 19470739 | 126.7 d | median TTP among the 62 RESPONDERS of 145 -- conditioned on response |
| hemangiosarcoma | 29210452 | 172 d | median SURVIVAL, not progression |
| oral_scc | 29911943 | 181 d | median SURVIVAL (report 354 flagged this at the time) |
| ctvt | 32557494 | 35 d | time to COMPLETE REMISSION (report 359 labelled it correctly) |

THE DEFECT WAS IN THE SUMMING, not in the individual reports -- each described its endpoint correctly
in the row it wrote. Counts are now COMPUTED FROM THE ROWS, with tests asserting class membership,
fixture-committed PMIDs, and refusal of an unenumerated class at construction.

Two of the five are DIFFERENT evidence, not weaker: histiocytic_sarcoma's ineffective cohort is the
package's strongest bar instrument (it found the 0.19/day bar, 2.11x the default) and CTVT's remission
time is the only direct delivered-kill measurement outside the brain. mct, hemangiosarcoma and
oral_scc are genuinely softer.

NO CLOSURE VERDICT CHANGES -- anchors were never simulation inputs. The package reports BOTH numbers:
17 of 22 carry a median progression-type interval on effective therapy; 22 of 22 carry SOME
quantitative anchor.


## Report 361 — four of the five had a median

Report 360's recount to 17 was right about what the five cited papers measured, but wrong to leave it
there. FOUR OF THE FIVE had a cohort median nobody had searched for.

| disease | PMID | n | window | supersedes |
|---|---|---|---|---|
| mct | 23721492 | 21 | 2120 d median DFI | 19470739 (responders-only) |
| hemangiosarcoma | 26062540 | 43 | 138 d median DFI, ALL 43 ENROLLED | 29210452 (survival) |
| histiocytic_sarcoma | 30246460 | 37 | 197 d median PFS, 11 institutions | 30478839 (ineffective cohort) |
| oral_scc | 39478420 | 18 | 253 d local PFS | 29911943 (survival) |

STRICT COUNT NOW 21 OF 22, no growth bar contradicted. CTVT still stands alone on the mechanism
report 359 established.

THE LESSON: a disease that already carries an anchor stops being searched, and the weaker the anchor
the less likely anyone notices. An anchor's CLASS must be recorded WHEN IT IS ENTERED.

THE STANDOUT NUMBER IS NOT A THIRD MEASUREMENT. At HS's 0.19/day bar a 197-day PFS implies K >= 0.167
/day, beside CTVT's 0.16 and above the forward band -- but it is g minus a bound, so it MOVES WITH THE
BAR (the same window on a lower-bar disease yields 0.007). It licenses only this: surgery with CCNU
delivers a rate within 0.02/day of whatever HS's true growth rate is.


## Report 362 — the gap is in the literature, not the search

THE REVIEW WAS ALREADY IN THIS PACKAGE: PMID 39805316 already priced CTVT's second-line arms in
ctvt_program_arms.py, which already owns its CR rates. This report did not discover it; the
quantity-ownership audit caught this module re-literalling 0.931 and 0.989 instead of importing them
(duplicate_ownership went 15 -> 17; now back at 15). What is new is two USES of it: the review's own
statement of what the literature LACKS, and the inversion of its course lengths.

CTVT's missing median is closed with EVIDENCE OF ABSENCE. PMID 39805316 (Pimentel 2025) is a
systematic review and meta-analysis of CTVT treatment 1950-2023 that SCREENED 3633 STUDIES AND FOUND
42 ELIGIBLE. It states that EXTENSIVE COHORT STUDIES ARE REQUIRED to confirm second-line efficacy in
vincristine-resistant cases -- meaning they DO NOT EXIST. The cohort that could yield a median
progression interval has never been assembled, documented by a review of 3633 studies rather than
inferred from ten searches. Per report 357's rule this is NEITHER a demonstrated impossibility (the
experiment is named) NOR an unfinished search (it was done exhaustively by someone else).

THE ANCHOR IS UPGRADED FROM 12 DOGS TO A META-ANALYSIS:

| sessions | T | delivered kill >= |
|---|---|---|
| 4 | 28 d | 0.19/day |
| 6 | 42 d | 0.14/day |
| 8 | 56 d | 0.11/day |

Report 359's 0.16/day from 12 dogs SITS INSIDE the 4-to-6 band, and the band sits at or above the 0.13
priced for the fastest forward candidate.

THE FORWARD PATH IS NAMED AND TESTED: PMID 36061122 tested ten agents against a CTVT line in vitro;
ONLY TOCERANIB synergised with vincristine, and the authors propose sequential
vincristine-then-toceranib. One cell line and a viability assay, so it prices nothing per day.

WHAT WOULD COMPLETE THE ROW: a prospective cohort of vincristine-resistant CTVT followed to
progression with TIME-TO-EVENT endpoints -- the study the review itself calls for.


## Report 363 — the CTVT row is OPEN

TWO OF THIS PACKAGE'S OWN CLAIMS ARE WITHDRAWN.

ONE: report 362's evidence-of-absence closure. "Extensive cohort studies ARE REQUIRED" states the
evidence base is INSUFFICIENT, not that no cohort study with a time-to-event endpoint was among the 42
eligible studies. The inference from insufficiency to absence was mine, not the review's. Report 362's
claim level is lowered to proposed.

TWO: report 359's claim that natural CTVT regresses spontaneously. PMID 35240476 (22 dogs with
NATURALLY ACQUIRED CTVT) concludes there is NO IMMUNOLOGICAL EVIDENCE for immune-induced complete
spontaneous regression, and asks in its title whether it exists outside the experimental setting. The
progressive-static-regression pattern is EXPERIMENTAL (PMID 14535580); its extension to natural
disease is contested. WHAT SURVIVES: the >=0.16/day anchor rests on complete remission ON VINCRISTINE,
a treatment effect, so it is untouched.

THE PROGRESSING POPULATION, NAMED PROPERLY: not vincristine-resistant dogs but PUPPIES AND
IMMUNOSUPPRESSED DOGS (PMID 14535580), which follows from the mechanism -- a host that cannot mount
the MHC-restricted response is the host in whom the tumour progresses. No cohort series exists for it.

TERMINAL POSITION: 21 of 22 carry a cohort median progression interval. Twelve distinct angles were
searched across seven reports (enumerated in the module). No median was found and THIS WORK CANNOT
ESTABLISH THAT NONE EXISTS. THE ROW IS OPEN AND IS REPORTED OPEN. The experiment: a cohort of puppies
or immunosuppressed dogs followed to progression with TIME-TO-EVENT endpoints.


## Report 364 — a lead chased and rejected, and a forward-path upgrade

A THIRTEENTH ANGLE (web search, not PubMed) returned a snippet attributing to PMID 21051091 a MEDIAN
PFS OF 146.5 DAYS with subgroups 214/100/42 -- exactly the missing median. IT IS NOT IN THE PAPER'S
RECORD. The same response attributed a 214-day median in 21 CATS WITH LYMPHOMA to the CTVT systematic
review, so it demonstrably mixed sources; a second lead (93-dog vincristine study by Karnofsky score)
returns NO PubMed match. BOTH FAILED VERIFICATION; NEITHER FIGURE IS RECORDED, and a test asserts they
have not leaked into any structured datum. A search-result snippet is not evidence.

THE PAPER IS REAL AND USEFUL FOR ANOTHER REASON. PMID 21051091 (Pai 2011) is a CONTROLLED CLINICAL
TRIAL: allogeneic bone-marrow dendritic cells fused with CTVT cells, given THREE TIMES AT TWO-WEEK
INTERVALS, INHIBITED PROGRESSION (p < 0.05) and ACCELERATED REGRESSION (p < 0.001) via
tumour-specific adaptive immunity and NK cytotoxicity, with no adverse effects.

CTVT'S FORWARD PATH, ORDERED BY EVIDENCE:

| rank | evidence | PMID | prices a rate? |
|---|---|---|---|
| 1 | in vivo, controlled -- DC/CTVT hybrid vaccine | 21051091 | no |
| 2 | in vitro -- toceranib, sole synergist of ten | 36061122 | no |
| 3 | named second-line, uncohorted | 39805316 | no |

IT PRICES NOTHING PER DAY: a p-value is a comparison, not a rate, and the control arm regresses by
design. CTVT'S ROW STAYS OPEN at 21 of 22.


## CTVT — the accessible instruments are exhausted (amendment to reports 363 and 364)

The enumerated angle list is extended from twelve to FIFTEEN and CLOSED. The three added:

- a WEB SEARCH rather than PubMed, whose two leads both FAILED VERIFICATION (report 364);
- the FULL TEXT of the systematic review, whose table of 42 eligible studies would settle the question
  directly, but PMID 39805316 has NO PMC IDENTIFIER and is not open access, so the table cannot be
  read from here;
- bioRxiv and medRxiv, which this session can query only by DATE RANGE AND SUBJECT CATEGORY with no
  keyword, author or full-text search, so CTVT cannot be looked up in them at all.

Every retrieval instrument available to this session has now been used across eight reports. THIS WORK
CANNOT DECIDE THE QUESTION EITHER WAY and says so rather than generating further reports that add no
evidence. What would decide it: reading PMID 39805316's study table, or running the cohort study it
calls for -- a cohort of puppies or immunosuppressed dogs followed to progression with time-to-event
endpoints. THE ROW STAYS OPEN at 21 of 22.


## Report 365 — the refractory denominator, and why report 364's exhaustion claim is withdrawn

A SIXTEENTH ANGLE EXISTED: PubMed's own RELATED-ARTICLE link from the systematic review, never
followed for any disease here. THE DEFECT WAS A LOSSY READ, not an incomplete search -- PMID
40564228's ABSTRACT reports only a null result about covariates ("the number of sessions required for
a complete response was not associated with clinical presentation, breed or size"); its FULL TEXT
states the number.

PMID 40564228 (Pimentel 2025, PMC12189747): 131 CTVT cases, 85 treated with weekly vincristine.
Complete remission 78/85, partial 5/85, stable disease 2/85. MEDIAN FOUR SESSIONS to response (mean
4.5, SD 0.97) = 28-day clearance span = DELIVERED KILL AT LEAST 0.19/DAY against a 0.03 bar. A
SEVENFOLD LARGER COHORT than report 359's, landing on EXACTLY report 362's independent meta-analytic
four-session floor.

THE REFRACTORY POPULATION IS COUNTED. Chemoresistance was defined A PRIORI (no complete response
after six sessions, or stable disease after four): SEVEN OF 85 (8.2%). All seven reached complete
remission on second line -- excision in five, lomustine in one, doxorubicin in one. One dog recurred
at eight months and was re-induced; that is one case, not a median.

THE MECHANISM IS M-PHASE KINETIC. PMID 40159428 found malignancy criteria INVERSELY associated with
resistance (p = 0.001): low anisokaryosis, mitotic count <= 6 per 2.37 mm2, no binucleated cells.
Vincristine arrests cells in metaphase, so the killed fraction scales with the mitotic fraction; the
score measures PROLIFERATIVE KINETICS, which for a cycle-specific drug is the same quantity.
PREDICTION: cycle-nonspecific agents should rescue kinetic resistance, and all seven were rescued by
excision, lomustine or doxorubicin. FALSIFIER: elevated P-glycoprotein or ABCB1 instead of a low
mitotic index, or a cycle-nonspecific rescue failing.

THE ROW STAYS OPEN at 21 of 22: a response-time instrument measures a burden that fell, not a cohort
followed to progression.


## Report 366 — the rescue prediction took a hit (negative result)

PMID 36990106 (Hall 2023, PMC7615759): CTVT TRANSMITTED BETWEEN TWO DOGS IN THE UK, both followed to
euthanasia, LINE-MYC PCR confirmed.

AGAINST REPORT 365: DOXORUBICIN IS CYCLE-PHASE-NONSPECIFIC AND FAILED IN BOTH DOGS (transient partial
response then progression in case 1; NO MEASURABLE RESPONSE in case 2). Radiotherapy, also
cycle-independent, bought a partial response before new metastasis within a month. The same tumour
defeated a spindle poison, an intercalator and ionising radiation: THE KINETIC ACCOUNT IS INSUFFICIENT
ALONE. Not a clean falsification -- the predictor was never measured in these dogs -- and that is a
limit on the evidence, NOT a rescue. The live alternative, named by the paper: failure of the host
immune system to execute CHEMOTHERAPY-TRIGGERED IMMUNE-MEDIATED TUMOUR REGRESSION.

AGAINST REPORT 363: neither dog was a puppy or immunosuppressed. Their authors attribute failure to
TUMOUR-INTRINSIC properties. The population claim is WIDENED, not withdrawn.

LINEAGE HYPOTHESIS (untested): resistance may have been acquired by case 1 under partial treatment and
PHYSICALLY TRANSMITTED to case 2 as living cells -- a resistant subclone becoming the next inoculum.
Case 2 was infected DESPITE CASTRATION. Test: sequence paired tumours from a transmission pair.

TWO DOGS ARE NOT A MEDIAN. The row stays OPEN at 21 of 22.


## Report 367 — 1916 dogs, no follow-up, and the extragenital sanctuary refused

PMID 35781651 (Strakova 2022, PMC7615771): a database of 1916 CTVT dogs across 59 countries,
2009-2020 -- the largest cohort here by an order of magnitude. IT CARRIES NO TIME-TO-EVENT DATA AT
ALL; size is not follow-up, and it is not the missing median.

SITE CENSUS (primary site, oronasal counted only with NO genital involvement): genital 1865/1916
(97.3%), primary oronasal 32 (1.7%), other primary extragenital 19 (1.0%). FIFTY-ONE OF 1916 (2.7%)
CARRIED NO GENITAL TUMOUR. Report 365's 87% genital counted ANY involvement -- a different rule, hence
a different number, and the rule is now a required field.

SEX DISPARITY, POWERED: 27/32 oronasal cases male (5.4:1, p = 0.0001); literature 53/65 (4.4:1,
p = 2.79e-7). Report 365's p = 0.055 trend on eight dogs is settled in the same direction. The
database is FEMALE-biased overall (1245F/671M), so the disparity is likely UNDERSTATED.

MECHANISM: female vulvar tumours are EXPOSED, male penile tumours ENCLOSED IN THE PREPUCE, and males
sniff female genitalia more -- asymmetric twice over. EPIDEMIOLOGY IS PARTLY ETHOLOGY, and such a
route is interruptible by behaviour.

EXTRAGENITAL SITE REFUSED AS A SANCTUARY on two independent grounds: population-level, the authors'
EVOLUTIONARY DEAD END fitness argument; individual-level, report 359's anchor is ALREADY NASAL --
PMID 32557494, 12 nasal dogs, COMPLETE REMISSION IN ALL TWELVE. The second rests on a treated cohort,
not on absence of evidence.

THE ROW STAYS OPEN at 21 of 22.


## Report 368 — efflux excluded, Ki-67 unmoved, immune arm measured, and a rate finally priced

PMID 31620453 (Setthawongsin 2019, PMC6759545): randomized, double-blinded, placebo-controlled, 24
CTVT dogs, two protocols.

REPORT 366'S FALSIFIER MEASURED AND NOT MET: ABCB1 and ABCG2 assayed by qRT-PCR; NEITHER ROSE, and
resistant cases DID NOT SHOW HIGH EXPRESSION. Efflux upregulation is excluded.

BUT KI-67 DOES NOT MOVE under vincristine alone (NO DIFFERENCE pre vs during) while tumour volume
falls significantly (p = 0.003); under the combination it falls 26.47 -> 21.78 -> 0 and is
significantly lower at wk2 (p = 0.024). A TUMOUR THAT SHRINKS WHILE ITS KI-67 STAYS PUT IS NOT BEING
KILLED IN PROPORTION TO ITS MITOTIC FRACTION. Report 365's kinetic reading is now a PARTIAL account,
hit by two DIFFERENT instruments: a cycle-nonspecific drug failing (366) and a marker not moving (368).

THE IMMUNE ARM IS MEASURED, NOT GUESSED: TILs/CTVT ratio up significantly, fibrosis area up
significantly with parenchyma replaced by fibrous tissue; authors conclude chemotherapy and TILs act
SYNERGISTICALLY via lymphocyte IL-6 against CTVT-secreted TGF-beta-1.

FORWARD PATH THAT PRICES A RATE (the first for CTVT):

| arm | CR | mean weeks | delivered kill | cost USD |
|---|---|---|---|---|
| vincristine alone | 9/11 (81.8%) | 5 | 0.16/day | 315-330 |
| + L-asparaginase SC 5000 IU/m2 | 12/13 (92.3%) | 3 | 0.24/day | 260-280 |

Significantly shorter (p = 0.019), FASTER AND CHEAPER. The conventional 0.16/day reproduces report
359's independent 12-dog figure exactly. Both VCR-resistant cases rescued, including a >20 cm oro-nasal
mass that had survived >6 VCR applications, to CR in THREE combination applications.

ONE ON-STUDY DEATH, necropsy refused, recorded rather than set aside: the arm reads 12 of 13, not 12
of 14.

THESE ARE RESPONSE TIMES, NOT PROGRESSION INTERVALS. The row stays OPEN at 21 of 22.


## Report 369 — the tumour eats the antigen-presenting compartment

Report 368 showed the immune arm carries the kill and that resistance is neither efflux nor purely
kinetic. PMID 17710396 (Hsiao 2008, PMC11030039) names what fails: CTVT ABLATES THE COMPARTMENT THAT
STARTS AN IMMUNE RESPONSE, at EIGHT DISTINCT PIPELINE STAGES --

  precursor pool: peripheral blood monocytes DOWN 40%
  monocyte -> DC and immature -> mature: generation efficiency SUBSTANTIALLY IMPAIRED (two steps)
  antigen capture: endocytic activity down (dextran uptake)
  presentation machinery: CD1a, CD83, CD40, CD80, CD86 down AND MHC CLASS I AND II DOWN, on the HOST's
    cells, not the tumour's
  T-cell stimulation: allogeneic mixed lymphocyte reactions down
  draining lymph node: DC numbers significantly lower than normal dogs
  direct cytotoxicity: PROGRESSION-PHASE SUPERNATANT KILLED MONOCYTES AND DCs

THE SOLUBLE EFFECTOR makes this a mechanism, not an association: a secreted protein factor destroys
the presenters, and the lesion therefore travels beyond the tumour margin.

TRANSIENT IS LOAD-BEARING: suppression spans progression AND regression, and REESTABLISHMENT of DC
activity may drive regression. The contest is a RACE, not a fixed state -- and a race can be entered.

REPORT 364'S VACCINE GAINS ITS MECHANISM: allogeneic bone-marrow DCs fused with CTVT cells supply from
outside EXACTLY THE CELL TYPE THE TUMOUR DESTROYS, pre-loaded with antigen, bypassing the ablated
precursor pool and the broken pipeline. Phenotyped for CD80, CD83, CD86, CD1a, CD11c, CD40, MHC II --
nearly the downregulated list. A TARGETED REPLACEMENT OF AN IDENTIFIED LESION, not generic
immunotherapy. It still prices nothing per day.

TWO MHC LESIONS, NOT ONE: tumour-side (the standard account) and HOST-side (here). A tumour-only
therapy is half a therapy, and the halves are at different addresses.

PREDICTION: resistant dogs should show deeper or more persistent DC suppression than responders
(UNTESTED). FALSIFIER: indistinguishable monocyte counts, DC yields and MHC II on paired sampling.

LIMITATION: PMC holds NO FULL TEXT; this rests on the abstract alone, which report 365 established is
a lossy projection. NO FIGURE FROM IT IS USED IN ANY ARITHMETIC.

THE ROW STAYS OPEN at 21 of 22.


## Report 370 — three instruments converge on antigen presentation

Report 369 named the lesion. Three independent instruments now land on it.

1. A THREE-ARM TRIAL (PMID 30117719, 21 bitches, Kaplan-Meier + Breslow):
     vincristine alone              9 dogs  5.11 wk (CI 4.42-5.80)  -> 0.16/day   reference
     vincristine after 3x interferon 6 dogs  3.50 wk (CI 3.06-3.94)  -> 0.21/day   p < 0.05
     interferon + vincristine        6 dogs  3.17 wk (CI 2.84-3.49)  -> 0.23/day   p < 0.01

   THE CONVENTIONAL ARM IS NOW THRICE-CONFIRMED: report 359 (12 dogs, 5 cycles), report 368 (11 dogs,
   5 wk) and this (9 dogs, 5.11 wk) ALL RETURN 0.16/DAY. A test asserts agreement, not the figure.

   TWO UNRELATED ADJUVANTS, ONE ACCELERATION: L-asparaginase (368) and interferon-alpha (here) each
   take complete response from five weeks to three. Asparagine depletion in G1 and type-I interferon
   signalling share NO mechanism except support of the immune arm -- exactly what report 369 found
   damaged. The combination also raised TILs over vincristine alone (p = 0.017).

   NEGATIVE RESULT: INTERFERON MONOTHERAPY FAILED. Immune support ACCELERATES a cytotoxic kill; it
   does NOT substitute for one. Both interferon arms also DECREASED apoptosis (p < 0.001) while
   clearing faster -- recorded UNEXPLAINED, no mechanism invented.

2. TRANSCRIPTOME, A DIFFERENT INSTRUMENT (PMID 31193204): FABIA biclustering of CTVT mRNA-seq found
   459 genes separating vincristine-REGRESSED from progressive tumours (FDR <= 0.001), enriched for
   ANTIGEN PRESENTATION and LYSOSOME (FDR <= 0.05). Report 369's lesion found by mRNA-seq instead of
   flow cytometry. THE TUMOURS THAT RESPOND ARE THE ONES WITH INTACT PRESENTATION. Names SIRAMESINE
   (lysosomal membrane permeabilisation) as a buildable vincristine enhancer -- UNTESTED IN DOGS.

3. REPORT 366'S LINEAGE HYPOTHESIS, DONE AS AN EXPERIMENT (PMID 34980125): CTVT passaged through
   immunodeficient NOD/SCID mice then put into IMMUNOCOMPETENT beagles GREW FASTER AND METASTASIZED
   MORE. "Defective host immunity can result in gene instability and enable transcriptome
   reprogramming within tumour cells." The immune state SELECTS A HERITABLE PHENOTYPE THE NEXT HOST
   INHERITS. A mouse-passage model, NOT a dog-to-dog pair -- supports the mechanism WITHOUT confirming
   report 366's clinical claim.

FOURTH STRAND, NOT DEVELOPED (PMID 31276062): a CTVT line stable to passage 55, non-tumorigenic at 1e8
and PROTECTIVE against challenge; phenotype includes HLA-DR and CD83, markers report 369 found lost.
Prevention is a different question from durability under treatment.

THE ROW STAYS OPEN at 21 of 22 -- every time above is a RESPONSE time, not a progression interval.


## Report 371 — the lineage bounds its own progression

Sixteen angles found no CTVT cohort median progression interval. This report asks whether the
measurement is OBTAINABLE, and concludes it is NOT, structurally rather than bibliographically.

WHY NO UNTREATED PROGRESSIVE COHORT CAN EXIST
  1. VINCRISTINE WORKS -- 5 wk to complete response, 0.16/day, 78/85 CR, 260-330 USD. No veterinarian
     assembles an untreated arm; no ethics committee approves one.
  2. THE COURSE IS NOT MONOTONIC -- progressive, then stationary, then REGRESSIVE. An untreated cohort
     does not progress to death, it BIFURCATES. Even an unethical study returns the wrong quantity.

  THE INSTRUMENT IS UNAVAILABLE BECAUSE THE DISEASE IS THE MOST TREATABLE OF THE 22. Not a literature
  gap. Treating it as one, by continuing to search, was the error.

THE ECOLOGICAL BOUND (a transmissible lineage cannot outrun its own transmission)

  R0 = c*T > 1  =>  T > 1/c;  death ends infectiousness so time-to-death >= T;
  report 353's inversion then gives   NET GROWTH <= L*ln(10)*c

    transmissions/dog/yr    least infectious period    net-growth ceiling
             0.5                   730 d                   0.0062/day
             1.0                   365 d                   0.0123/day
             2.0                   182 d                   0.0247/day
             4.0                    91 d                   0.0493/day
             8.0                    46 d                   0.0987/day

RUN IT BACKWARDS AND IT FALSIFIES
    CTVT's assigned bar      0.030/day  ->   2.43 transmissions/dog/yr   PLAUSIBLE
    fastest bar in the set   0.190/day  ->  15.41 transmissions/dog/yr   NOT SUPPLIED by dog demography

  A CTVT THAT PROGRESSED LIKE A HISTIOCYTIC SARCOMA WOULD HAVE GONE EXTINCT. Its slowness is not an
  observation but A REQUIREMENT OF ITS CONTINUED EXISTENCE. Epidemiological persistence independently
  places CTVT in the slow band already assigned -- a consistency check passed, not a measurement made.

LIMITS: c is NOT MEASURED IN DOGS, the bound is LINEAR in it, the infectious period is also ended by
regression and treatment so the bound is LOOSE, and one global c simplifies a heterogeneous quantity.

THE ROW STAYS OPEN at 21 of 22. No cohort median was obtained.


## Report 372 — report 371 corrected, and both axes measured

THE CORRECTION. Report 371 claimed no untreated progressive CTVT cohort could exist. THAT CLAIM WAS
WRONG, and report 357b had already said so HERE. PMID 2366223 (Amber 1990) is a 48-dog trial whose SIX
UNTREATED CONTROLS ALL PROGRESSED WITH NO SPONTANEOUS REMISSION, plus 8 methotrexate and 4 oral
cyclophosphamide dogs with no response in any. A MAJORITY-PROGRESSING CTVT POPULATION IS DOCUMENTED.

The real obstacle is THE ENDPOINT SHAPE, as report 357b said: Amber reports response at a FIXED
SIX-WEEK HORIZON, PMID 32414469 reports weeks to REMISSION. A REPORTING CONVENTION gap in cohorts that
EXIST -- not ontological, and RECOVERABLE from tables this session cannot fetch. Report 371's
persistence bound never depended on the impossibility claim and stands.

THE FRAMING ERROR. "21 of 22" counts MEDIAN ANCHORS and says NOTHING about closure:

                            median anchor                                   no anchor
  closes in simulation      cns_tumour, leukemia, pheochromocytoma,         CTVT
                            pulmonary_carcinoma, thyroid_carcinoma
  carries open routes       the other 16                                    --

  CTVT is the ONLY disease with no anchor AND one of only SIX that close.
  SIXTEEN diseases carry open routes, and EVERY ONE OF THEM HAS AN ANCHOR.

The axes are close to ORTHOGONAL, so the single number pointed attention at the disease needing it
least. THE DISEASE WITH THE WEAKEST EVIDENCE IS NOT THE DISEASE WITH THE MOST OPEN ROUTES.

22 diseases, 80 arms, 21 anchors, 6 closing, 16 open -- RUN, not typed. A test pins that each bar comes
from the shared table (report 316 shipped an aggregate that ignored it) and that the bars still span.

NOT CLAIMED: CTVT'S ROW STAYS OPEN. Zero open SIMULATED routes is not a closure verdict -- invariant 7
needs bar-meeting evidence per NAMED route, which a non-traversing simulation does not supply. The 16
open-route diseases are reported OPEN. NO VERDICT CHANGES.


## Report 373 — the forward layer was left out of report 372's audit

Report 372 reported SIXTEEN DISEASES CARRYING OPEN ROUTES. It ran the base arm sets alone. THE FORWARD
LAYER (six buildable candidate arms, reports 280-283) WAS NEVER APPLIED -- an audit of a program nobody
proposes. Second omission in two reports; the exact failure the program was warned against.

  routes traversed, base programs            119
  routes traversed, with the forward layer     6
  diseases open -> zero                       15
  diseases still carrying a route              1

RESCUED (15): agasaca, gastric_intestinal_carcinoma, hemangiosarcoma, hepatocellular_carcinoma,
insulinoma, lymphoma, mammary, mct, melanoma, multiple_myeloma, nasal_carcinoma, oral_scc,
osteosarcoma, soft_tissue_sarcoma, urothelial.

THE SINGLE RESIDUAL: histiocytic sarcoma, six routes (L1, L3, L6, L7, L8, L10). Its bar is 0.190/day,
the fastest of the 22; the fastest arm in its own program is 0.20/day -- a MARGIN OF 0.01/DAY that
stochastic draws cross. EVERY FORWARD ARM TOPS OUT AT 0.13/DAY, BELOW THE BAR, so the layer that
rescued fifteen CANNOT rescue this one: too-slow arms do not raise the ceiling.

A CLIFF, NOT A GRADIENT:
    bar    0.090  0.110  0.130  0.150  0.170  0.190
    open       0      0      0      0      0      6

THE UNCOMFORTABLE PART: that bar is the one REPORT 348 CALLED CONTRADICTED (2.11x). The single open row
in the whole program rests on the one threshold this package already disputes. THAT IS NOT A LICENCE TO
LOWER IT -- relaxing a bar until a route closes IS the sub-bar promotion invariant 7 refuses, and a
disputed bar does not change what lowering it HERE would be: fitting the threshold to the verdict.

HISTIOCYTIC SARCOMA'S SIX ROUTES ARE REPORTED OPEN AT THE ASSIGNED BAR. A test asserts the refusal.

What closes it is AN ARM FASTER THAN ANY THIS PACKAGE HAS PRICED -- what to build, not what is known.


## Report 374 — the residual's bar is contradicted four ways, and the fitting arm prices nothing

Report 373's residual was histiocytic sarcoma: six routes, open only at its assigned bar of 0.190/day.

THREE INDEPENDENT COHORTS, via report 353's inversion net <= L*ln(10)/T:

  PMID 17338159 Skorupski 2007   59 dogs,  8 sites   106 d  ->  <= 0.0425/day   4.47x short
  PMID 32323304 Purzycka  2020   30 dogs,  2 sites   117 d  ->  <= 0.0385/day   4.94x short
  PMID 34878710 Murray    2022   27 dogs, 11 sites   432 d  ->  <= 0.0104/day  18.27x  (LOCALIZED)

Report 348 flagged this bar as contradicted by 2.11x. Three further cohorts (116 dogs, not the same
evidence) make it 4.5 to 4.9x for the disseminated population.

WHY THE SIX ROUTES ARE STILL OPEN. It would be TRIVIAL to close them -- report 373 showed the disease
closes at every bar up to 0.170, so any bound here clears the last open row and the whole program. THAT
IS WHY IT IS NOT DONE: a bar swapped at the moment it clears the program is A BAR FITTED TO THE VERDICT,
which invariant 7 refuses structurally. The medians are also OVERALL SURVIVAL, not progression-free, so
they bound a longer interval and err toward the convenient answer. A principled re-derivation is its own
work. SIX ROUTES REPORTED OPEN AT THE ASSIGNED BAR; a test pins the refusal.

THE ARM THAT FITS (PMID 19760220, Hafeman 2010): LIPOSOMAL CLODRONATE. Canine MH cells VERY SUSCEPTIBLE
while OTHER TUMOUR LINES WERE RESISTANT; susceptibility DIRECTLY RELATED TO LIPOSOME UPTAKE EFFICIENCY;
regression in 2 of 5 pet dogs.

  THE SELECTIVITY IS A FUNCTION, NOT A MARKER LEVEL. Every other targeted arm here selects on
  EXPRESSION, and report 369 showed what that costs: CTVT strips CD1a, CD83, CD40, CD80, CD86 and MHC
  I/II, so a marker-aimed arm LOSES ITS ADDRESS. A phagocytosis-delivered arm has no address to lose --
  it fails only if the tumour STOPS PHAGOCYTOSING, i.e. stops being histiocytic. ESCAPE BY
  DOWNREGULATION IS HARDER HERE THAN FOR ANY MARKER-DIRECTED ARM IN THE SET. Topology, not potency.

  IT PRICES NOTHING PER DAY: 2/5 has no time attached and PMC withholds the full text. Missing
  measurement named: TIME TO RESPONSE UNDER A PHAGOCYTOSIS-DELIVERED ARM.

NEGATIVE RESULT (PMID 30478841): LOMUSTINE IS INEFFECTIVE FOR HAEMOPHAGOCYTIC HS -- the most phagocytic
variant is the one conventional therapy fails. Coincidence or the sharpest form of the argument; this
package cannot say which.


## Report 375 — one key holds two diseases

Report 374 declined to change the HS bar on grounds of convenience and called for a scrutinised
re-derivation. This is it. The bar is STILL not changed, for a better reason: THE NUMBER IS NOT SIMPLY
TOO HIGH, IT IS THE RIGHT ANSWER TO A DIFFERENT QUESTION.

THE BAR'S ORIGIN (report 348): PMID 30478839 (Elliott 2018) -- TEN Flat-coated Retrievers, presumptive
HAEMOPHAGOCYTIC HS, lomustine, no discernible benefit, MEDIAN SURVIVAL 24 DAYS -> 0.19/day.

DEFECT ONE -- ONE KEY, TWO DISEASES:
                          haemophagocytic HS            conventional HS
    marker                CD11d+                        CD18+
    cell of origin        macrophage                    interstitial dendritic cell
    primary site          spleen +/- bone marrow        lung, node, joint, soft tissue
    anchor                PMID 30478839, n=10           PMID 17338159, n=59

  Report 374's contradicting cohorts are NOT the bar's disease. The 4.5-4.9x "contradiction" is largely
  ONE REGISTRY KEY CARRYING TWO ENTITIES whose progression differs by about that factor.

DEFECT TWO -- THE SPAN ASSUMPTION FAILS (independent, same abstract): the inversion assumes the interval
spans the full log burden. HPHS presents as regenerative anaemia and was provisionally diagnosed as
IMHA, with CORTICOSTEROIDS IN ALL CASES PRIOR TO DIAGNOSIS. The clock starts LATE, so the true span is
smaller than L and dividing by the full L OVERSTATES the bar. Direction DETERMINED, not guessed.

WHY STILL UNCHANGED: THE FIX IS A SPLIT, NOT A NUMBER -- choosing between the two bars is CHOOSING WHICH
DISEASE TO DELETE. The repair touches keys, bars, arms, escapes and verdicts across the package. And the
lower bar would clear the last open row, so it must be unusually well examined. DEFECTS STATED, REPAIR
SPECIFIED, NOT PERFORMED. SIX ROUTES REPORTED OPEN AT THE ASSIGNED BAR.

THE SPLIT MUST PRODUCE: two keys; a bar for each from a cohort of that entity alone; for the
haemophagocytic key a presenting-burden correction or an anchor not starting after a steroid-treated
misdiagnosis; and arms priced against each entity's own therapy -- lomustine being ineffective in the
haemophagocytic one, the conventional arms CANNOT be copied across.


## Report 376 — a curable disease has a response-shaped literature

Report 372 called CTVT's missing anchor an ENDPOINT-SHAPE gap and the number RECOVERABLE. A seventeenth
angle was tried. The diagnosis is now stronger: IT IS WHAT THE LITERATURE OF A CURABLE DISEASE LOOKS
LIKE.

THE SEVENTEENTH ANGLE FAILED INFORMATIVELY. find_related_articles offers NO CITED-IN LINK, only
word-weighted similarity, which on a 1990 CTVT CHEMOTHERAPY paper keys on THE DRUG REGIMEN. Four of six
sampled records were HUMAN oncology trials on vincristine/cyclophosphamide/methotrexate -- bronchogenic
carcinoma, metastatic breast cancer, small-cell lung -- plus a transplanted canine LYMPHOMA. THE
INSTRUMENT RETRIEVES CO-PRESCRIBED DRUGS, NOT CO-DIAGNOSED DISEASES.

ONE NEW RECORD: PMID 7380719 (Brown 1980) -- 30 dogs, two institutions, EVALUATED AT A MEAN 533 DAYS,
28/30 complete regression. Eighteen months of follow-up, STILL A RESPONSE ENDPOINT.

THE INVENTORY -- 164 dogs, 1980 to 2020, four designs, ZERO progression endpoints:

    PMID 7380719   1980  n=30   complete regression at a mean 533 days
    PMID 2366223   1990  n=48   response at a fixed six-week horizon
    PMID 30117719  2018  n=21   weeks to complete regression (Kaplan-Meier)
    PMID 31620453  2019  n=24   weeks to complete response
    PMID 32414469  2020  n=41   weeks and sessions until remission

Not five editorial choices. A CURABLE DISEASE GENERATES A RESPONSE-SHAPED LITERATURE: time to remission
is measured when remission happens; time to progression is measured in diseases that progress. The
missing anchor is a SYSTEMATIC property of a vincristine-curable disease's literature.

NOT A RETRACTION of report 372 -- the number may still be in Amber's tables, unreadable here. What
changes is THE EXPECTED YIELD OF LOOKING: low, structurally.

WHAT WOULD SETTLE IT: reading Amber's tables (full text unavailable), or the cohort study PMID 39805316
calls for -- prospective, time-to-event, with dogs who do not receive vincristine. A STUDY DESIGN, NOT A
LITERATURE SEARCH.

THE ROW STAYS OPEN at 21 of 22. This closes the search, not the route.


## Report 377 — a treated cohort cannot contradict a growth bar

Reports 374 and 375 left the HS bar standing on CAUTION. Checking whether report 374's cohorts can bound
a growth rate AT ALL reverses its central claim.

THE ARITHMETIC (report 353): net = growth - delivered kill, so INVERTING A MEDIAN RETURNS NET.
  * therapy did nothing  -> K ~ 0 -> net ~ growth        -> the median ESTIMATES GROWTH
  * therapy worked       -> growth = net + K > net       -> the median gives A FLOOR, NO CEILING
The bar is a CEILING REQUIREMENT. A FLOOR CANNOT CONTRADICT A CEILING.

THE COHORTS, READ FOR DELIVERED KILL:

    PMID 17338159  n=59  106d   46% OVERALL RESPONSE RATE, "CCNU is active"   -> FLOOR 0.0425
    PMID 32323304  n=30  117d   PR 5/6 imaged, 11/13 improved, "common"       -> FLOOR 0.0385
    PMID 30478839  n=10   24d   "NO DISCERNIBLE CLINICAL BENEFIT"             -> ESTIMATE 0.1875

BOTH FLOORS ARE SATISFIED BY g = 0.19. NO CONTRADICTION, AND THERE NEVER WAS. Report 374's four-way
contradiction is WITHDRAWN AS A CATEGORY ERROR.

THE CONSEQUENCE RUNS THE OTHER WAY. Report 348 chose the only cohort whose authors state the treatment
did nothing -- THE ONLY DESIGN FROM WHICH A GROWTH RATE CAN BE READ. So THE CONVENTIONAL HS LITERATURE
CONTAINS NO COHORT THAT COULD REPLACE THE BAR: every conventional series reports lomustine responses. A
replacement needs an INEFFECTIVE-THERAPY OR UNTREATED CD18+ COHORT, not in hand. Lowering the bar to
0.04 would mean reading a growth rate off a cohort with a 46% response rate -- AN ARITHMETIC ERROR.

SURVIVING FROM REPORT 375: the ENTITY CONFLATION and the LATE CLOCK. NOT surviving: report 374's
numerical support for them. THE DEFECTS ARE REAL AND THE PURPORTED CONTRADICTION IS NOT.

Reports 374-375 declined to change the bar because changing it would be CONVENIENT. This report declines
because THE ONLY ALTERNATIVE ON OFFER IS WRONG -- a stronger footing, and it removes the suspicion that
the bar was protected to keep a row open.

SIX ROUTES REMAIN OPEN AT THE ASSIGNED BAR. Twenty-one of twenty-two.


## Report 378 — the only supra-bar arm cannot follow the tumour

Reports 373-377 never asked WHICH ARM EACH OPEN ROUTE NEEDS. Enumerating the arms against the bar
answers it in one line.

EXACTLY ONE OF TWELVE ARMS CLEARS THE 0.190 BAR:

    0.200  OVER  radiation to a localised lesion      <- GEOMETRICALLY RESTRICTED
    0.170        lomustine (CCNU)                     <- fastest SYSTEMIC
    0.150        doxorubicin
    0.130        FORWARD GPX4 inhibitor               <- fastest FORWARD
    0.120        MEK inhibitor (trametinib class)
    0.110        FORWARD non-substrate cytotoxic
    0.100        liposomal clodronate / alpha-emitter RIT / CNS-penetrant / quad checkpoint
    0.090        FORWARD autophagy blocker
    0.080        FORWARD triple adhesion blocker

THE ONE ARM THAT OUT-PACES THE BAR IS EXACTLY THE ONE THAT CANNOT FOLLOW THE TUMOUR -- no CNS deposit,
no clone seeded elsewhere, no disseminated niche-adherent population.

THE OPEN SET IS THE COMPLEMENT OF A BEAM:
  CLOSED  L2, L9 (antigen loss, immune evasion), L5 (persister)   <- immunological/persister arms
  OPEN    L1, L3, L7 (efflux, bypass, clonal), L6 (sanctuary/CNS),
          L8 (niche/CAM-DR), L10 (metabolic plasticity)            <- ACCESS, away from the beam

THE SHORTFALL IS A NUMBER: fastest systemic 0.170 vs bar 0.190 = 0.020/DAY SHORT, ~12% on CCNU. Every
forward arm is 0.08-0.13, so THE FORWARD LAYER AS PRICED CANNOT CLOSE THIS ROW. The requirement: A
SYSTEMIC HS ARM DELIVERING >= 0.190/DAY. One number.

AND THE NUMBER IS REACHABLE -- report 370's MEASURED canine cohorts:
    vincristine alone                 5.11wk -> 0.16/day   below
    vincristine after 3x interferon   3.50wk -> 0.21/day   ABOVE
    interferon alpha-2a + vincristine 3.17wk -> 0.23/day   ABOVE
TWO OF THREE REAL CANINE COHORTS EXCEED THE HS BAR, with a systemic drug, in dogs. THE GAP IS
AGENT-SPECIFIC AND DISEASE-SPECIFIC, NOT PHYSICAL.

IT CLOSES NO ROUTE. Six remain open, the bar is untouched. It supplies THE SHAPE OF THE REMAINING WORK.
Twenty-one of twenty-two.


## Report 379 — the lesions may not share an ancestor

Report 378 reduced the HS residual to ONE NUMBER. Searching for the arm that would meet it turned up
something that QUALIFIES IT INSTEAD, and makes the row WORSE.

THE OBSERVATION (PMID 42475297, Mottier 2026, PLoS One): 38 dogs with DISSEMINATED HS, tumours in both
abdominal and thoracic organs, PTPN11 hotspots typed at both sites by droplet digital PCR. DIVERGENT
MUTATIONS OBSERVED IN 3 OF 28 mutated pairs; corrected for two-hotspot detectability, UP TO 24-45% OF
DISSEMINATED CASES may carry CLONALLY INDEPENDENT mutations. NGS on two cell lines from one patient
confirmed independent origin. Authors: this CHALLENGES THE ASSUMPTION THAT DHS IS PREDOMINANTLY
METASTATIC.

WHY THE TAXONOMY DOES NOT HOLD IT. L3 is clonal SELECTION -- a subpopulation of ONE tumour outgrowing the
rest. Every route describes SOMETHING A LINEAGE DOES, all answered in principle by out-killing the
lineage. INDEPENDENT CLONAL ORIGIN IS NOT SOMETHING A LINEAGE DOES: it is repeated de novo transformation
in a breed-predisposed histiocyte compartment -- separate tumours that NEVER SHARED AN ANCESTOR. THERE IS
NO POPULATION TO OUT-KILL, because the next primary is not transformed yet. NO VALUE OF THE DELIVERED
RATE CLOSES THE ROUTE.

EFFECT ON REPORT 378: for most cases the 0.190/day requirement stands; for the estimated 24-45% it is
NECESSARY BUT NOT SUFFICIENT. QUALIFIED, NOT WITHDRAWN.

THE FORWARD PATH IS REAL AND UNPRICEABLE (PMID 39202410, Yang 2024, Genes): PTPN11/SHP2 in 55.8% of HS
and 46.2% of HHS, plus exon 3 variants and KRAS at ~3-4%. COBIMETINIB against canine HS AND HHS lines at
74-372 nM, "within the achievable and tolerable ranges", proposed for FUTURE CANINE TRIALS. Buildable --
approved drug, canine activity, explicit trial call. STILL UNPRICEABLE: a half-maximal inhibitory
concentration is A POTENCY, NOT A RATE. Report 230's arm guard forbids it AND THAT GUARD IS CORRECT.

(MAPK prevalence and the FOXM1/AURKB/PLK1/E2F program are already held by the_rigorous_mechanism_atlas
and the_two_diseases_at_the_margin; every_cited_anchor_was_checked already marks them cell-line only.)

IT REFINES REPORT 375: both entities carry PTPN11/SHP2 at comparable prevalence and both respond to the
same MEK inhibitor, so THE SPLIT IS NOT TOTAL -- different cell of origin, marker, site and natural
history, SHARED DRIVER PATHWAY. A split registry must carry that driver on both keys.

SIX ROUTES REMAIN OPEN AND A SEVENTH IS NAMED THAT THE TAXONOMY DOES NOT HOLD. Twenty-one of twenty-two.


## Report 380 — the unheld route is not histiocytic only

Report 379 left unasked whether the unheld route is HS-specific. AGENTS.md invariant 7 permits a
completeness claim only against a NAMED EXTERNAL TAXONOMY, so the route class was chased across the
registry. IT IS NOT HS-SPECIFIC. AT LEAST THREE KEYS ARE AFFECTED.

    histiocytic_sarcoma  PMID 42475297  n=38  divergent PTPN11 between a dog's own tumours, 24-45%
    mct                  PMID 19754824  n=25  multiple cutaneous tumours in 14/25 predisposed pugs
    mammary              PMID 41168812  n=1   WGS of 7 tumours from one dog, 2 benign + 5 malignant

MCT: the principle predates Mottier by twenty years. McNiel 2006 -- pugs at OR 2.28 (95% CI 1.81-2.86),
multiple cutaneous tumours in 56%, 94% of 64 tumours low/intermediate grade, concluding that MULTIPLE
TUMOURS IN BREEDS WITH PREDISPOSITION MAY INDICATE SEPARATE PRIMARIES RATHER THAN ADVANCED STAGE DISEASE.
Tamlin 2022 (n=220): multiple concurrent MCTs significantly predict outcome, and the endpoint itself is
MCT-related death AND/OR A SECOND MCT DIAGNOSIS -- THE FIELD ALREADY SCORES A NEW PRIMARY AS AN EVENT.

MAMMARY: Kim 2025 sequenced SEVEN tumours from ONE dog at 34.5X. Two benign, five malignant, with
subtype-dependent somatic mutations (HECTD4, NIPBL) on a shared BRCA2/TP53 germline background.
CONCURRENT BENIGN AND MALIGNANT TUMOURS CANNOT BE ONE CLONE DISSEMINATING.

WHY THE TAXONOMY LACKS IT: the conjunction prices KILL RATES AGAINST A GROWTH RATE -- right for one
lineage, both per-day. For recurrent de novo transformation THERE IS NO POPULATION TO OUT-PACE when it
matters. The governing quantity is A DETECTION-AND-EXCISION LATENCY, not a kill rate. DIFFERENT
QUANTITIES, DIFFERENT UNITS. THE FRAMEWORK LACKS THE INSTRUMENT, AND NO FASTER ARM SUPPLIES ONE.

NO VERDICT IS FLIPPED. Only the COMPLETENESS CLAIM is qualified for those three keys.

THE CONSEQUENCE IS NOT UNIFORM. McNiel's pugs: multiple primaries PROGNOSTICALLY BENIGN -- 64% living,
12% dead of MCT, MEDIAN SURVIVAL NOT REACHED at 660 days median follow-up, each primary excisable. The
row is governed by SURVEILLANCE AND LOCAL CONTROL, not by out-pacing growth. For HS, where each primary
is lethal and disseminated, THE SAME ROUTE IS FAR GRAVER.

Twenty-one of twenty-two.


## Report 381 — the multiple-primary instrument, built

Report 380 NAMED the missing instrument. This BUILDS it, and the result corrects report 380.

THE MODEL. Primaries arise in the predisposed compartment as a Poisson process of intensity lambda per
year; over horizon T the count is Poisson with mean lambda*T. Each primary is independently brought to
cure (detected while resectable AND resected completely) with probability p. Control holds exactly when
NO primary escapes, which is the generating function at p:

    P(no primary escapes) = E[p^N] = exp( -lambda * T * (1 - p) )

The exponent is THE EXPECTED NUMBER OF UNCURED PRIMARIES. That grouping is the whole model.

THE VERDICT IS BOOLEAN, NOT THIS PROBABILITY. Invariant 7: DURABILITY IS A CONJUNCTION, NEVER ODDS. The
expression is an INTERMEDIATE. As T grows without bound:
    p = 1  -> exponent 0 for every T  -> control holds at any horizon
    p < 1  -> exponent -> infinity    -> escape becomes CERTAIN
THE ROUTE CLOSES IF AND ONLY IF EVERY PRIMARY IS CURED. LAMBDA IS ABSENT FROM THE CLOSURE CONDITION: it
sets only THE TIMESCALE.

                        lambda/yr    p      uncured/yr   ctrl@2yr   ctrl@10yr   CLOSED
    mct                   0.56      0.88      0.067       0.874      0.511       NO
    histiocytic_sarcoma   1.00      0.00      1.000       0.135      0.000045    NO

TIMESCALES DIFFER ~15-FOLD. NEITHER ROUTE IS CLOSED.

REPORT 380 IS CORRECTED. It read McNiel's pugs as showing the route PROGNOSTICALLY BENIGN and concluded
the row is GOVERNED BY surveillance and local control. The first half stands; the second does not. TWELVE
PER CENT DISEASE-SPECIFIC MORTALITY IS NOT CLOSURE -- it is the residual (1-p) made visible. Both
diseases are OPEN on this route and differ only in lambda*(1-p). MCNIEL'S BENIGN READING DESCRIBES A LONG
TIMESCALE, NOT A CLOSED ROUTE.

WHAT WOULD CLOSE IT: evidence that p = 1 -- EVERY primary detected while resectable and resected
completely. NO SURVEILLANCE PROGRAMME SUPPLIES THAT: detection has a floor set by lesion size at first
detectability, and some primaries are disseminated when they first declare themselves.

OPEN for all three keys report 380 named. It PRICES NOTHING and CLOSES NOTHING.


## Report 382 — the forward path for the unheld route

Reports 379-381 added the route, spread it across three keys, and proved closure needs p = 1. None gave it
a forward path. THIS DOES -- and shows why it is not enough.

THE PATH IS DEPLOYED, NOT SPECULATIVE:
    PMID 35471999 (Flory 2022, PLoS One), CANDiD -- 1358 enrolled / 1100 analysed, SENS 54.7%
        (95% CI 49.3-60.0) at SPEC 98.5% (97.0-99.3); 85.4% for the three most aggressive; 61.9% for the
        eight most common, A SET INCLUDING MAST CELL TUMOUR AND MAMMARY GLAND CARCINOMA; 30 types
        detected; CANCER SIGNAL IN FOUR PRESUMABLY CANCER-FREE DOGS BEFORE CLINICAL SIGNS.
    PMID 38324993 (Flory 2024, JAVMA) -- 1947 dogs, seven predefined types INCLUDING HISTIOCYTIC SARCOMA,
        SENS 71.3% at SPEC 98.7% in a 595-dog testing set.
The instrument report 380 called missing EXISTS, IS VALIDATED IN THOUSANDS OF DOGS, AND COVERS ALL THREE
AFFECTED KEYS.

WHY IT STILL DOES NOT CLOSE. Report 381's p is NOT a detection probability; it factorises:
    p = P(detected while still curable) x P(cured once detected)
A LIQUID BIOPSY ADDRESSES ONLY THE FIRST FACTOR.
  * cutaneous MCT: second factor high (excision), but 61.9% sensitivity is WORSE AT FINDING A SKIN LUMP
    THAN LOOKING AT THE DOG. LIQUID BIOPSY HELPS WHERE LESIONS ARE OCCULT, NOT WHERE THEY ARE PALPABLE.
  * histiocytic sarcoma: the second factor BINDS. Report 378 -- no systemic arm reaches the bar. EARLIER
    DETECTION WITHOUT A CURATIVE THERAPY RAISES DETECTION, NOT CURE.

AND THE CONDITION IS CERTAINTY. p = 1 EXACTLY. Any sensitivity below one leaves a positive expected number
of uncured primaries growing without bound in the horizon. NO FINITE SENSITIVITY CLOSES THE ROUTE;
raising it LENGTHENS THE TIMESCALE.

THE SPECIFICITY COST IS MEASURED: PMID 37505860 (Kruglyak 2023, Vet Sci), 4870 dogs -- CNVs confined to
WBC genomic DNA, absent from matched plasma cfDNA and tumour tissue, in 126 dogs (2.6%, 95% CI 2.2-3.1),
commoner in older dogs, PERSISTENT IN OVER 70%, recurrent partial loss on CFA25. Canine age-related clonal
haematopoiesis: A PERSISTENT CLONAL SIGNAL THAT IS NOT THE TUMOUR. A surveillance programme INHERITS IT.

OPEN for all three keys. It PRICES NOTHING and CLOSES NOTHING.


## Report 383 — report 375's split, computed

Report 375 said THE FIX IS A SPLIT, NOT A NUMBER, and STATED IT WITHOUT PERFORMING IT. This computes what
the split would produce. IT CLOSES THE LAST OPEN ROW BY ACCIDENT.

THE MECHANISM IS IN THE CODE. growth_bar_for tries per_disease_bars_19, then report 348's bounded bars, and
FAILING BOTH RETURNS THE PACKAGE DEFAULT -- "keeps the global default rather than inventing a bar", per its
own docstring. RIGHT for a key whose bar was never derived. WRONG FOR A KEY CREATED BY SPLITTING ONE THAT
HAD A DERIVED BAR: the new key inherits the default SILENTLY WHILE LOOKING LIKE A DECIDED ROW.

Report 377 forecloses the obvious remedy. Inverting a survival median returns NET progression, so an
effectively treated cohort gives A FLOOR UNDER GROWTH AND NO CEILING, and EVERY conventional cohort in hand
is effectively treated. THE CONVENTIONAL LITERATURE HOLDS NO COHORT FROM WHICH A CEILING CAN BE READ.

    row                  marker   bar     observation?      systemic arm   verdict
    haemophagocytic HS   CD11d+   0.190   YES               0.170          OPEN, short by 0.020
    conventional HS      CD18+    0.090   NO -- FALLBACK    0.170          WOULD REPORT CLOSED, +0.080

A registry edit alone would out-kill the conventional entity's growth ON THE STRENGTH OF A FALLBACK
CONSTANT THAT ENCODES NO OBSERVATION OF THAT DISEASE. The last open row would close BECAUSE A DICTIONARY
LOOKUP MISSED -- EXACTLY THE SILENT PROMOTION INVARIANT 7 REFUSES.

THE CORRECT CONSEQUENCE IS TWO OPEN ROWS. A bar is a CEILING REQUIREMENT; a key with no derivable ceiling
has NO BAR TO MEET, so its routes CANNOT BE CLOSED -- not because the disease is known to be fast, but
because NOTHING IN HAND BOUNDS IT. Under invariant 7 that is OPEN. The split IMPROVES THE ENTITY ACCOUNTING
AND MAKES THE VERDICT TABLE WORSE.

NOT SHIPPED. The split must wait for either a derived ceiling or an explicit undecidable marker the closure
machinery honours. NAMING THE TRAP IS THE DELIVERABLE; WALKING INTO IT IS NOT. No bar changed, no verdict
flipped, NO ROUTE CLOSED.


## Report 384 — the CTVT residual was mis-stated

Four reports carried CTVT as LACKING A COHORT MEDIAN PROGRESSION ANCHOR. Two unread open-access full texts
settle the thread by showing THE RESIDUAL WAS THE WRONG THING TO BE CARRYING.

A PROGRESSION OBSERVATION DOES EXIST. PMID 30117719 (Kanca 2018, Vet Med Sci), 21 female dogs: dogs "were
housed ... for an acclimatisation period of 2 weeks and the tumours were REGARDED AS PROGRESSING BASED ON
INCREASING SIZE DURING ACCLIMATISATION PERIOD". A PROSPECTIVE, FOURTEEN-DAY, UNTREATED PROGRESSION WINDOW
IN 21 DOGS. Report 376's "zero progression endpoints" was RIGHT ABOUT ENDPOINTS, WRONG AS A CLAIM ABOUT THE
LITERATURE: here progression is AN INCLUSION CRITERION, never searched for. NARROWED, NOT WITHDRAWN.

IT STILL YIELDS NO RATE. The inversion needs A MAGNITUDE OVER A DURATION. Kanca gives the duration and the
direction, NOT THE AMOUNT. No fold change, no logarithm to divide. A REPORTING LIMIT, NOT A BIOLOGICAL ONE.

NO SINGLE GROWTH RATE IS WELL DEFINED. PMID 10805977 (Gonzalez 2000, J Comp Pathol), 11 dogs biopsied in
growth phase and in regression: TUMOUR CELL PROLIFERATION CEASED, apoptosis rose, leucocytes and T
lymphocytes rose, parenchyma collapsed, fibrosis rose -- SIMILAR TO SPONTANEOUS REGRESSION, implicating
TUMOUR IMMUNITY. With Kanca's three-phase natural history, CTVT's growth quantity is POSITIVE, THEN ~ZERO,
THEN NEGATIVE. A GROWTH BAR IS A CEILING ON A STATIONARY POSITIVE RATE. A SINGLE CEILING IS THE WRONG
INSTRUMENT FOR A TUMOUR THAT SELF-RESOLVES.

AND NONE OF IT WAS LOAD BEARING:
    bar probed   fastest arm   clears?   margin    routes open
      0.03          0.260        yes     +0.230      NONE
      0.09          0.260        yes     +0.170      NONE
      0.15          0.260        yes     +0.110      NONE
      0.30          0.260        NO      -0.040      NONE
Sharper than an arm-versus-bar comparison: the fastest arm FALLS SHORT OF THE TOP PROBE AND NO ROUTE OPENS
THERE EITHER, closure turning on the WHOLE arm set and the two-compartment dynamics. THE MISSING ANCHOR
WOULD NOT MOVE A SINGLE ROUTE. A PROVENANCE GAP IN A BAR'S DERIVATION, NOT A DECISION GAP.

THE PROGRAMME'S LOAD-BEARING RESIDUAL IS ONE ROW, NOT TWO. No bar changed, no verdict flipped, NO ROUTE
CLOSED.


## Report 385 — the screening prediction was tested

Report 382 DERIVED that screening raises detection and not cure. A canine programme ALREADY TESTED IT.

THE PROGRAMME. PMID 22235831 (Nielsen 2012, Vet Comp Oncol): disseminated histiocytic sarcoma screening in
HEALTHY Bernese Mountain dogs, FOUR OCCASIONS over 2.5 years, diagnostic imaging plus blood analysis, ELEVEN
BLOOD-BORNE BIOMARKERS evaluated. FIVE DOGS WITH EARLY DISEASE IDENTIFIED, FOUR BY IMAGING. NO DOGS
DEVELOPED SYMPTOMATIC DISEASE WITHOUT BEING DETECTED WITHIN SIX MONTHS. Only serum ferritin promising.
The detection factor driven ABOUT AS HIGH AS SURVEILLANCE CAN DRIVE IT.

WHAT FOLLOWED. MEDIAN SURVIVAL 226 DAYS. Detection succeeded and the dogs died anyway. PMID 29056712
(Kennedy 2016, Vet Sci): outcomes generally poor, frequent metastasis AND THERAPEUTIC FAILURE, overall
survival at diagnosis AN AVERAGE OF LESS THAN TWO MONTHS IN THE MAJORITY OF PUBLISHED WORK.

Report 382's factorisation is THE OBSERVED BEHAVIOUR OF A REAL PROGRAMME, not a plausible decomposition.
Detection rose to near one; THE PRODUCT DID NOT FOLLOW. THIS DISEASE'S BINDING CONSTRAINT IS NOT DETECTION.

WHAT THE MEDIAN DOES NOT DO. Report 377: a median inverts to NET, so what it bounds depends on whether
therapy worked. NIELSEN'S ABSTRACT DOES NOT STATE TREATMENT and the paper is not open access, so the cohort
CANNOT BE CLASSIFIED and BOUNDS NOTHING. That was report 374's error, withdrawn at 377, and NOT REPEATED
HERE. (226d -> 0.0199/day; Kennedy <60d -> 0.0750/day; NEITHER USED AGAINST THE BAR.)
The span defect runs the OTHER WAY here: report 375's source cohort was diagnosed LATE (clock near lethal
burden, rate OVERSTATED); Nielsen's dogs were caught PRESYMPTOMATICALLY, spanning MORE logs, not fewer.
A SCREEN-DETECTED COHORT IS THE RIGHT SHAPE -- this one just cannot be used.

A POPULATION FIGURE, AND WHAT IT IS NOT. PMID 24231621 (Erich 2013, Vet J): >=55.1% of Bernese Mountain dogs
and 63.8% of Flat-coated retrievers die of malignant tumours; OVER ONE IN SEVEN OF ALL DOGS OF BOTH BREEDS
DIE OF HISTIOCYTIC SARCOMA. PMID 20154310 (Nielsen 2010, Vet Rec): average life span 7.1 years.
IT MUST NOT be fed into report 381's compartment intensity. That intensity is NEW PRIMARIES PER YEAR WITHIN
AN AFFECTED COMPARTMENT; Erich's is a BREED LIFETIME PROBABILITY OF DYING OF THE DISEASE. DIFFERENT
QUANTITIES. Substituting one for the other is the silent substitution the orthology gate exists to prevent.
THE PLACEHOLDER STANDS, with a named reason rather than an absence.

No bar changed, no verdict flipped, NO ROUTE CLOSED. The forward path is now TESTED, not merely DERIVED.


## Report 386 — the bar is corroborated from below

Reports 375 and 377 left one worry standing: THE BAR MIGHT BE TOO HIGH, and no conventional cohort could
speak to it. One can -- found by asking for PROGRESSION UNDER DOCUMENTED THERAPY rather than SURVIVAL.

PMID 19453368 (Skorupski 2009, Vet Comp Oncol): 16 dogs, LOCALIZED histiocytic sarcoma, aggressive local
therapy PLUS ADJUVANT CCNU. Two local recurrences, eight metastatic, A MEDIAN TIME TO RELAPSE OF 201 DAYS
IN THOSE 10 DOGS. Median DFI 243 days, median survival 568 days; distant metastasis 70-91% in this disease.

WHY IT BOUNDS FROM BELOW WITH NO BURDEN ASSUMPTION. Earlier attempts needed A MAGNITUDE OVER A DURATION;
residual burden after surgery is unknown, so NO NUMERIC RATE IS CLAIMED FROM THE 201 DAYS. A floor needs
only THE SIGN:
    relapse under a delivered arm  =>  net = g - K_delivered > 0  =>  g > K_delivered
True WHATEVER THE SPAN WAS: the span affects HOW FAST, NEVER WHETHER.

WHAT IT DOES TO THE WORRY. CCNU priced at 0.170/day; assigned bar 0.190/day. Growth exceeds 0.170, so the
bar sits JUST 0.020 ABOVE THAT FLOOR. THE BAR IS NOT GENEROUS.
THE TWO DERIVATIONS ARE UNRELATED AND THEY AGREE: report 348 used a SURVIVAL median in an
INEFFECTIVE-THERAPY CD11d+ HAEMOPHAGOCYTIC cohort; this is TIME-TO-RELAPSE in an EFFECTIVELY-TREATED
LOCALIZED cohort.

WHAT IT DOES NOT DO. A FLOOR IS NOT A CEILING. It cannot replace the bar, lower it, or CLOSE A ROUTE.
Report 377's asymmetry is unchanged and is what makes this report possible rather than contradictory.
The relapse fraction (10/16 despite local therapy AND adjuvant chemotherapy) is ROUTE-LEVEL EVIDENCE
consistent with report 378: the clonal and bypass routes stay OPEN at this bar.

CAVEAT ON THE NUMBER: the floor inherits this programme's CCNU pricing. PMID 21689156 (Skorupski 2011,
JVIM) reports increased liver enzymes in 84% of dogs on CCNU alone, with treatment delayed or discontinued
significantly more often -- if CCNU under-delivered, THE TRUE FLOOR IS LOWER. THE SIGN ARGUMENT IS
UNAFFECTED. Localized curative-intent disease also is not the disseminated presentation the bar is applied
to, so this corroborates THE MAGNITUDE WITHOUT RESOLVING REPORT 375'S ENTITY DEFECT.

No bar changed, no verdict flipped, NO ROUTE CLOSED.


## Report 387 — the entity split is not performable on this evidence

THE MARKER THAT DEFINES THE SPLIT NEEDS TISSUE THE LITERATURE DOES NOT KEEP. PMID 32986268 (Latifi 2020,
JVIM), 14 dogs with localized splenic HS, splenectomy, 12 on adjuvant lomustine, MST 427 days. Its
limitations: the authors could not determine WHETHER ANY CASE WAS THE HAEMOPHAGOCYTIC FORM, because
"ideally, CD11d IHC labeling using FRESH FROZEN TISSUE would be needed ... and the lack of fresh frozen
tissue was a limitation"; LHS and DHS are "not distinguishable histologically and immunohistochemically",
the diagnosis being "mainly a clinical one".

A PROPERTY OF THE EVIDENCE BASE, NOT OF ONE STUDY. Report 375 left the split UNPERFORMED; report 383 showed
it is DANGEROUS TO PERFORM (a missed lookup closes the last open row on a fallback). This shows it is NOT
PERFORMABLE AT ALL on retrospective material: the entity assignment CANNOT BE RECOVERED from formalin-fixed
archives. IT WAITS ON PROSPECTIVE TISSUE COLLECTION, NOT A CODE CHANGE.

REPORT 386 IS QUALIFIED BY ITS OWN ARGUMENT. It read PMID 19453368 as CONVENTIONAL-ENTITY. Latifi names that
cohort (16 dogs, MST 568 days, "only 2 of these dogs had splenic HS"), and the tissue argument applies to it
too: NO RETROSPECTIVE COHORT CAN BE CERTIFIED FREE OF THE HAEMOPHAGOCYTIC FORM. The "unrelated derivations"
claim rests on CLINICAL PRESENTATION, NOT MARKER EVIDENCE.
WHAT SURVIVES: the floor came from THE SIGN OF NET PROGRESSION, true WHATEVER THE ENTITY. The inequality is
untouched; THE ENTITY LABEL WAS DECORATION, AND IT IS WITHDRAWN.

THE HAEMOPHAGOCYTIC ANCHOR IS CORROBORATED INDEPENDENTLY:
    subtype            median     inverted
    haemophagocytic      28 d      0.1607/day
    disseminated         78 d      0.0577/day
    localized           398 d      0.0113/day
Against the assigned bar of 0.190, the haemophagocytic anchor is 0.029 away -- FROM A SEPARATE SOURCE ON THE
SAME ENTITY. The bar's MAGNITUDE is corroborated twice for the entity it came from; its APPLICATION to
conventional disease stays report 375's open defect.

THE PAPER DISAGREES WITH ITSELF: Results say median PFI 205 days, Discussion says 158 days. NEITHER IS USED.
An internally inconsistent source is UNUSABLE FOR THE QUANTITY IT DISAGREES ABOUT.

All three medians invert to NET, not growth. No bar changed, no verdict flipped, NO ROUTE CLOSED.


## Report 388 — the open row does not depend on the bar

THE QUESTION THE BAR ARC NEVER ASKED. Report 384 asked it of CTVT and retired that residual: DOES THE
VERDICT DEPEND ON THE BAR AT ALL? For histiocytic sarcoma IT DOES NOT.

    bar                              routes open
    0.1900  (assigned)               L1 L3 L6 L7 L8 L10
    0.1607  (report 387's anchor)    L1 L3 L6 L7 L8 L10
    0.1200                           L1 L3 L6 L7 L8 L10
    0.0900  (package default)        L1 L3 L6 L7 L8 L10
    0.0600                           L1 L3 L6 L7 L8 L10
    0.0300  (programme floor)        L1 L3 L6 L7 L8 L10

NOT THE SAME COUNT -- THE SAME SET, across 6.33x, down to the lowest bar in the 22-disease programme. NOT
ONE ROUTE CLOSES.

WITHDRAWN: report 373's "any bound here clears the last open row and the whole program". FALSE. Lowering the
bar to the floor closes NOTHING here.

CORRECTED: report 383's conventional_row_would_report_closed. That field was an ARM-VERSUS-BAR COMPARISON
(fastest systemic arm 0.170 > default 0.090), NOT A ROUTE VERDICT. Six routes stay open at 0.090. The trap
is REAL AS A PROVENANCE DEFECT and WRONG AS A VERDICT CLAIM. REPORT 384 DREW THIS EXACT DISTINCTION ONE
REPORT LATER ("sharper than an arm-versus-bar comparison"); REPORT 383 FAILED TO APPLY IT.

THE ARC: reports 375, 377, 383, 386, 387 are EPISTEMICALLY SOUND AND VERDICT-IRRELEVANT. A package that
states a bar must say where it came from. NONE OF IT DECIDES THIS ROW.

THE BLOCKER IS TRAIT PERSISTENCE. A route is open when a trait-carrying state stays above one cell in any
draw; draws sample resistant, adherent and plastic counts. A TRAIT NO ARM KILLS PERSISTS AT ANY GROWTH RATE,
because growth scales HOW FAST A SURVIVOR RETURNS, NOT WHETHER IT SURVIVES. Four distinct open traits:
efflux/bypass/clonal (L1 L3 L7), metabolic plasticity (L10), sanctuary/CNS (L6), niche/CAM-DR (L8). The
closed three are the immune and persister traits the arm set reaches.
WHAT WOULD CLOSE THIS ROW IS AN AGENT THAT REACHES THOSE FOUR STATES, NOT A BETTER GROWTH ESTIMATE -- and a
conventional-entity ceiling from fresh-frozen tissue (report 387) WOULD NOT CLOSE IT EITHER.


## Report 389 — what the last open row actually requires

THE ROW IS ONE STATE, NOT SIX ROUTES. Across 256 draws of 720 days, EXACTLY ONE state is above one cell:

    CNS: chemo_resistant + adherent + plastic        10.58 cells

Three traits at once, in the CNS. The taxonomy maps it onto SIX TAGS (L1 L3 L7 chemo-resistance, L8
adherence, L10 plasticity, L6 compartment), so THE SIX OPEN ROUTES ARE ONE POPULATION COUNTED SIX TIMES. L2/L9
and L5 are closed because antigen_negative and quiescent are absent from that label. THE BREADTH IS
TAG-COUNTING; THE EXTENT IS TEN CELLS -- one log short (log10 10.58 = 1.02).

WHAT CLEARS THEM IS NOT POTENCY:
    added arm                                        result
    plasticity-covering, CNS 0.85, 0.010/day         0 cells  CLOSED
    plasticity-covering, CNS 0.85, 0.130/day         0 cells  CLOSED
    plasticity-covering, CNS 0.00, 0.130/day        10.58     still open
Closes at EVERY rate down to 0.010/day, NINETEEN TIMES BELOW THE BAR. Remove CNS access and a 0.130 arm fails.
Arithmetic, no simulation needed: 0.010/day x 720 d = 3.13 LOGS against 1.02 NEEDED -- a THREEFOLD SURPLUS.
THE BINDING CONSTRAINTS ARE COVERAGE AND ACCESS. POTENCY IS NOT BINDING AT ALL.

THE FLAG IS CORRECT AND IS NOT FLIPPED. The forward GPX4 inhibitor covers almost all of this state and fails
on ONE FIELD, defeated_by_plasticity. Report 333's first pass without it closed ALL 119 ROUTES ACROSS 16
DISEASES -- the artefact. The flag encodes GPX4/SLC7A11 upregulation, FSP1/AIFM2 compensation, and
SCD1-driven monounsaturated-fatty-acid enrichment, whose route IS metabolic plasticity. THE ROW IS NOT CLOSED
HERE; the arm is A REQUIREMENT, NOT REGISTERED AS AN ARM.

FORWARD PATH, NAMED: co-inhibition of the ferroptosis-resistance machinery alongside GPX4 -- the FSP1
inhibitor class (ubiquinone-dependent bypass) and the SCD1 inhibitor class (lipidome hardening). Actively
explored classes, aimed at THE EXACT MECHANISM THE FLAG ENCODES.
FALSIFIER: GPX4 inhibition retaining activity against SCD1-high/FSP1-high canine HS cells closes the row with
NO NEW AGENT. Both falsifier and requirement are CELL-LEVEL OR PK measurements, NOT survival cohorts -- so
NEITHER NEEDS THE FRESH-FROZEN TISSUE REPORT 387 SHOWED IS UNAVAILABLE.


## Report 390 — the ferroptosis defence is redundant

Report 389 named FSP1 + SCD1 co-inhibition alongside GPX4 as the forward path, as a CLASS rather than a
price. PRICING IT MEANT ASKING WHETHER IT COVERS THE MECHANISM. IT DOES NOT.

    axis                          source     independent of              covered?
    GPX4 / glutathione            33981038   -- (the arm targets it)     yes
    FSP1 / CoQ                    33981038   GPX4                        yes
    SCD1 MUFA enrichment          31989025   GPX4                        yes
    DHODH                         33981038   cytosolic GPX4, FSP1        NO
    GCH1 / BH4 lipid remodelling  31989025   GPX4/glutathione system     NO

PMID 33981038 (Mao 2021, Nature): GPX4 and FSP1 "constitute two major ferroptosis defence systems"; DHODH
"operates in parallel to mitochondrial GPX4 (BUT INDEPENDENTLY OF CYTOSOLIC GPX4 OR FSP1)" in the
mitochondrial inner membrane. Author Correction PMID 34341547 recorded, not omitted.
PMID 31989025 (Kraft 2020, ACS Cent Sci): the GCH1-BH4-phospholipid axis is a "MASTER REGULATOR OF
FERROPTOSIS RESISTANCE" controlling BH4, CoQ10 abundance and PUFA-phospholipid peroxidation, "INDEPENDENT OF
THE GPX4/GLUTATHIONE SYSTEM", acting by LIPID REMODELLING.

DHODH sits in ANOTHER COMPARTMENT the cytosolic arm does not reach. GCH1 does LIPID REMODELLING BY A
DIFFERENT ENZYME THAN SCD1, and also controls CoQ10 -- THE FSP1 AXIS'S OWN SUBSTRATE.

COVERAGE IS A CONJUNCTION; RESISTANCE IS A DISJUNCTION -- invariant 7 one level down. Removing the escape
needs EVERY axis; persisting needs ONE. Three of four is NOT three-quarters closure: IT LEAVES IT INTACT.
defeated_by_plasticity STAYS TRUE, now for a QUANTIFIED reason with named sources.

A COMPLETE COMBINATION IS FIVE AGENTS (GPX4 + FSP1 + DHODH + GCH1 + SCD1), in a dog, to the CNS. NOT PRICED
AND NOT ADDED: no canine tolerability data exists for ANY of the five. THE CONCLUSION IS NOT A BIGGER
COCKTAIL -- ferroptosis is a WEAKER INSTRUMENT against a plastic state than report 389 implied.
Axes are HUMAN/MURINE: transfer input, not canine evidence. The count is A FLOOR, not a closed taxonomy.


## Report 391 — the horizon was the binding constraint

Reports 387-390 worked this row four ways and ALL RAN AT THE PACKAGE DEFAULT OF 720 DAYS. None asked whether
that number was binding. IT WAS.

    duration            residual
     360 d (1.0 y)      1453 cells      open
     720 d (2.0 y)      10.58 cells     open
     900 d (2.5 y)      0               ERADICATED
    1095 d (3.0 y)      0               ERADICATED

Arm set and bar UNCHANGED. The last open route closes between 720 and 900 days of continuous therapy WITH NO
NEW AGENT, NO FLAG CHANGE, NO BAR CHANGE.

THE STATE WAS NEVER ESCAPING. Delivered kill EXCEEDS the bar at every sampled apoptotic retention:
    retention 0.50 -> net -0.0102/day      0.75 -> -0.0668      1.00 -> -0.1234
IT DECAYS IN EVERY DRAW -- a SLOW-DECAY RESIDUAL, not an escaping clone. At the worst draw two years removes
only ~3 logs, which does not clear the founders seeded into the compartment. REPORT 389 DESCRIBED THE RIGHT
ARITHMETIC FOR THE WRONG REASON: THE ARMS REACH THE STATE, THEY ARE NOT GIVEN LONG ENOUGH.

WHY THE ROW STILL DOES NOT CLOSE. PMID 21689156 (Skorupski 2011, J Vet Intern Med) -- PROSPECTIVE RANDOMIZED
TRIAL, eligible dogs "with lymphoma, mast cell tumor, OR HISTIOCYTIC SARCOMA that were prescribed CCNU":
liver-enzyme increases in UP TO 86%, which "can result in treatment delay or early discontinuation"; 84% on
CCNU alone; those dogs "SIGNIFICANTLY MORE LIKELY TO HAVE TREATMENT DELAYED OR DISCONTINUED". CCNU is this
programme's SECOND-FASTEST arm (0.170/day). A full prescribed COURSE is frequently not completed, so 2.5
YEARS OF CONTINUOUS DELIVERY IS A DIFFERENT KIND OF CLAIM AND NOTHING SUPPORTS IT.
VERDICT: OPEN, reason changed from "no agent reaches this state" to "EVERY AGENT REACHES IT AND NONE CAN BE
GIVEN LONG ENOUGH".

FORWARD PATH, REDIRECTED: the same trial shows the mitigation working -- Denamarin 84% -> 68%, significantly
smaller ALT/AST/ALP/bilirubin rises, and "increases the likelihood of dogs completing a prescribed CCNU
course". So: maintenance/intermittent dosing holding net negative longer, organ protection preventing
discontinuation, substitution of the hepatotoxic arm at equal rate. EACH A MEASURABLE CANINE QUESTION.
CAVEAT: the sweep does NOT model resistance accumulating over 900 days, so a longer course is OPTIMISTIC.


## Report 392 — most of the killing is unbuilt

Report 391 blamed lomustine hepatotoxicity for the undeliverable 900-day course. EXECUTING THAT FORWARD PATH
REFUTED IT, TWICE.

FIRST: deleting lomustine leaves kill, net, residual@720d and shortest eradicating duration ALL IDENTICAL.
The state is CHEMO-RESISTANT and lomustine is defeated_by_chemo_resistance, so IT CONTRIBUTES 0.0000/day.
Hepatoprotection is real clinically but IS NOT A FORWARD PATH FOR THIS ROW.

SECOND: the worst-draw decomposition (momp 0.50):
    0.0680/day  FORWARD   quadruple checkpoint blockade
    0.0340/day  FORWARD   triple adhesion blocker
    0.0319/day  licensed  liposomal clodronate
    0.0257/day  FORWARD   non-substrate cytotoxic
    0.0190/day  FORWARD   alpha-emitter radioimmunotherapy
    0.0108/day  licensed  MEK inhibitor (trametinib class)
    0.0108/day  FORWARD   autophagy blocker

    tier                       kill        net vs 0.190    holds the state?
    licensed only              0.0617      +0.1283         NO -- IT GROWS
    with forward candidates    0.2002      -0.0102         yes

69.2% OF THE KILLING IS DONE BY AGENTS THAT DO NOT EXIST AS CANINE THERAPEUTICS, and ONE forward arm (0.0680)
EXCEEDS THE ENTIRE LICENSED TIER (0.0617). Asking the licensed tier for a shortest eradicating duration
OVERFLOWS the matrix exponential, because the state grows and NO DURATION ERADICATES IT. THE OVERFLOW IS THE
ANSWER; report 391's slow-decay description belongs to the FORWARD TIER ALONE.

REPORT 333'S TWO-TIER DISCIPLINE IS VINDICATED. Merged, this row reads as a slow-decay residual needing a
longer course. Separated: IN THE DELIVERABLE TIER THE STATE ESCAPES OUTRIGHT, and the decay exists only in a
tier that is TWO-THIRDS UNBUILT.

THE ROW IN ONE SENTENCE: the licensed tier does not hold this state at all; the forward tier holds it only
over a course longer than any canine evidence supports; the largest contributor is a quadruple checkpoint
blockade that does not exist for dogs. THE BLOCKER IS NOT TOXICITY, NOT DURATION, NOT A MISSING MECHANISM --
IT IS THAT MOST OF THE REGIMEN IS UNBUILT.


## Report 393 — the headline is a forward-tier claim

Report 392 found the licensed tier fails against HS's surviving state. THAT RAISED A QUESTION ABOUT THE OTHER
TWENTY-ONE NOBODY HAD ASKED. Deciding every disease twice:

    closed in the LICENSED tier          6 of 22
    closed in the FORWARD tier          21 of 22
    closed ONLY by forward arms         15 of 22

LICENSED-TIER ROWS: cns_tumour, ctvt, leukemia, pheochromocytoma, pulmonary_carcinoma, thyroid_carcinoma.
EVERY OTHER CLOSURE DEPENDS ON AN ARM THAT IS NOT A CANINE THERAPEUTIC. The "21 of 22" reported throughout is
A FORWARD-TIER NUMBER; THE DELIVERABLE-TIER NUMBER IS SIX.

NOT A SIMULATION DEFECT -- THE TWO-TIER DESIGN WORKING. Report 333 required the tiers be reported side by side
and never merged. WHAT WAS MISSING WAS THE PROGRAMME-WIDE TALLY: a closure count without its tier let THE
FRIENDLIER TIER SPEAK FOR THE PAIR, report 310's failure REPEATED ONE LEVEL UP.

TWELVE DISEASES SHARE ONE LICENSED-TIER SIGNATURE: L1 L3 L5 L6 L7 L8 L10 -- eleven forward-only closures and
THE TWELFTH HISTIOCYTIC SARCOMA ITSELF. Report 333 recorded that an unvulnerable forward GPX4 arm closed ALL
119 ROUTES ACROSS 16 DISEASES. THE RESIDUAL UNIFORMITY SAYS THE FORWARD LAYER IS STILL DOING NEARLY ALL THE
WORK, UNIFORMLY. AN OPEN METHODOLOGICAL CONCERN, NOT RESOLVED HERE.

WHY HS IS LAST: NOT SPECIAL IN KIND -- its licensed tier carries THE SAME SEVEN-ROUTE SIGNATURE. Special in
MAGNITUDE: bar 0.190/day vs a programme median of 0.030, 2-9x every other row, against a forward band of
0.08-0.13/day. THE LAST OPEN ROW IS THE ROW WITH THE HIGHEST BAR -- EXPECTED, NOT A DISTINCT BIOLOGY.
Counts stable at 48/96/256 draws. Derived status only; the asserted ledger is not re-run.


## Report 394 — the forward arms are not under-vulnerable

Report 393 flagged, WITHOUT RESOLVING IT, that the forward layer closes fifteen diseases uniformly -- report
333's defect pattern. THIS REPORT RUNS THAT AUDIT AND LARGELY REFUTES ITS OWN SUSPICION.

    tier        arms  declared defeats  per arm  declaring none
    forward        6                 3     0.50       3  (50%)
    licensed      63                36     0.57      29  (46%)

THE TWO MEASURES DISAGREE IN DIRECTION: defeats-per-arm marginally favours forward (gap 0.07 on a 0-3 scale);
share-declaring-none makes forward WORSE (50% vs 46%). A DIFFERENCE THAT REVERSES BETWEEN TWO MEASURES OF THE
SAME THING IS NOT A DIFFERENCE. REPORT 393'S SUSPICION IS WITHDRAWN IN THAT FORM.

WHAT ACTUALLY SEPARATES THE TIERS:

    mean cns_access            forward 0.72    licensed 0.52
    mean quiescent_retention   forward 0.57    licensed 0.51
    mean adherent_retention    forward 0.78    licensed 0.76

Adhesion identical, quiescence nearly so. THE FORWARD LAYER CLOSES ROUTES BECAUSE ITS ARMS REACH THE SANCTUARY
COMPARTMENT, NOT BECAUSE THEY ARE EXEMPT FROM RESISTANCE -- matching report 389, where the surviving state was
cleared by ANY arm with compartment access and NO arm without it, at any potency. THE OPEN QUESTION IS "IS A
CNS ACCESS OF 0.72 DEFENSIBLE FOR AN UNBUILT AGENT", NAMED HERE AND NOT ANSWERED.

THE LARGER EXPOSURE IS IN THE DELIVERABLE TIER: 29 OF 63 LICENSED ARMS (46%) DECLARE NO TRAIT-DEFEAT AT ALL,
against 3 of 6 forward arms -- TEN TIMES LARGER IN ABSOLUTE COUNT, in the tier report 393 promoted as the
honest headline. THE CORRECTED "SIX OF TWENTY-TWO" IS ITSELF OPTIMISTIC. A DEFECT HUNTED IN THE FORWARD LAYER
WAS FOUND, LARGER, IN THE LAYER USED TO CORRECT IT. No arm's flags were edited (report 389: one is
load-bearing for an entire row).


## Report 395 — the compartment field carries two meanings (FOURTEEN CLOSURES CONTINGENT)

THE DOCUMENTED MISMATCH. Arm.cns_access is documented as "Fraction of systemic kill delivered IN THE CNS
COMPARTMENT" and its states carry the literal prefix "CNS:". The constant assigned to it in most arms,
SANCTUARY_ACCESS_WELL_PERFUSED = 0.85, is documented IN THE SAME MODULE as reaching "A WELL-PERFUSED DISTANT
COMPARTMENT (LUNG, LIVER, REGIONAL NODE)". THOSE ARE THE TWO COMPARTMENTS A SANCTUARY MODEL EXISTS TO
DISTINGUISH. THE MISMATCH IS BETWEEN TWO DOCSTRINGS IN ONE FILE.

THE FIELD IS USED BOTH WAYS:
    well-perfused band (cns_access >= 0.85)    39 of 69 arms
    CSF band (cns_access <= 0.10)              22 of 69 arms
The CSF band is ANCHORED: CANINE_CSF_PLASMA_RATIO_MEASURED = 0.62, a MEASURED canine CSF:plasma ratio for
cytarabine (PMID 1742843), adopted by report 335 PRECISELY BECAUSE IT WAS ADVERSE. ONE FIELD CANNOT MEAN BOTH.

FOURTEEN CLOSURES HINGE ON IT (computed, not asserted):
    forward band at 0.85 (as shipped)    21 of 22 closed
    forward band at 0.01                  7 of 22 closed
    forward band at 0.00                  7 of 22 closed
A THRESHOLD CROSSING, NOT A TUNING ARTEFACT (0.01 and 0.00 agree; stable at 64/96/256 draws). The checkpoint
arm ALONE, swept to zero, changes NOTHING. NO SINGLE ARM CARRIES THIS; THE BAND DOES.

CUTS BOTH TIERS: 35 of 63 LICENSED arms are in the band, against 4 of 6 forward. NOT A FORWARD-LAYER
COMPLAINT. It EXPLAINS report 394's 0.72-vs-0.52 gap: that gap is just HOW OFTEN EACH TIER DREW THE CONSTANT.

EITHER READING COSTS SOMETHING. CNS reading: 39 of 69 arms over-credited, FOURTEEN CLOSURES DO NOT SURVIVE.
Distant-site reading: the measured cytarabine ratio is in the wrong field and EVERY SANCTUARY VERDICT IS
MISLABELLED, INCLUDING REPORT 389'S 'CNS:chemo_resistant+adherent+plastic' ON WHICH 389-392 REST. THERE IS NO
READING UNDER WHICH THE SPECIFICATION IS BOTH CONSISTENT AND HARMLESS.

The sweep moved only the FORWARD arms, so THE TRUE EXPOSURE IS LARGER THAN FOURTEEN. Nothing was edited.


## Report 396 — the question is settled; the dependency lives in PAIRS; the cost is a SPAN

SETTLED, NOT DEFERRED. Report 395 handed the compartment question to the owner as policy. It is not policy:
    lung lobectomy                               cns_access 0.90   NAMES THE LUNG
    inhaled liposomal IL-2                       cns_access 1.00   NAMES THE LUNG
    graft-versus-leukemia (allogeneic effector)  cns_access 0.90   NAMES MARROW/BLOOD
A SURGICAL LUNG RESECTION CANNOT DELIVER 90% OF ITS EFFECT TO THE BRAIN UNDER ANY READING. The same field also
holds correct CNS values (intrathecal cytarabine 0.95, intracranial radiation 0.95, 19 arms at 0.00). THE
FIELD HOLDS AT LEAST THREE COMPARTMENTS AT ONCE: AN INCOHERENCE, NOT A CHOICE.

TWO NEGATIVE RESULTS. Correcting all four compartment-naming arms: 21 of 22, UNCHANGED -- real AND INERT. And
NO SINGLE ARM IS LOAD-BEARING: each of the four forward band arms swept to zero individually leaves 21 of 22,
INCLUDING THE GPX4 ARM. This report's own pivot hypothesis was WRONG.

THE DEPENDENCY LIVES IN PAIRS (worst case over subsets):
    k=0  21        k=1  21 (NO SINGLE ARM MATTERS)        k=2  10 (ELEVEN LOST)
    k=3   7        k=4   7
FOUR OF SIX PAIRS ARE ALSO INERT. Both costly pairs contain the checkpoint arm, which is HARMLESS ALONE and
HARMLESS WITH GPX4. A REDUNDANT DISJUNCTION OVER FOUR UNBUILT PROPOSALS.

METHODOLOGICAL FINDING (the larger one): a one-at-a-time sweep returns "no effect" for EVERY arm and for
two-thirds of pairs. EVERY SINGLE-ARM SENSITIVITY CHECK THIS PROGRAMME HAS RUN IS STRUCTURALLY BLIND TO
REDUNDANT COVERAGE. A NULL RESULT FROM ONE IS EVIDENCE OF NOTHING. Report 395's own control is an instance.

THE COST IS A SPAN, NOT A NUMBER. This report's first pass claimed "costs two"; IT DID NOT SURVIVE BEING MADE
EXPLICIT (a keyword filter left five band arms untouched by accident).
    NARROW (7 arms left high)    1 of 22 closed   COST 20
    BROAD  (14 arms left high)  19 of 22 closed   COST  2
CORRECTING THIS FIELD COSTS BETWEEN 2 AND 20 OF 22 CLOSURES, on a per-arm pharmacology judgement NOBODY HAS
SUPPLIED. Report 395's fourteen SITS INSIDE THE SPAN, NOT BOUNDING IT. THE PROGRAMME'S CLOSURE COUNT IS NOT
ROBUST -- and that, not either endpoint, is the finding.


## Report 397 — the span rests on agents that do not exist

Report 396 left the correction cost as a span of 2 to 20 closures pending per-arm pharmacology. THIS REPORT
WENT AND LOOKED. DECOMPOSING THE SPAN (computed):

    narrow, 7 arms kept high                               1 of 22 closed
    narrow + the 3 UNBUILT forward molecules               18 of 22 closed
    narrow + the 4 UNDETERMINED licensed arms               4 of 22 closed
    broad, all 14 kept high                                19 of 22 closed

SEVENTEEN OF THE EIGHTEEN-CLOSURE SPAN IS CARRIED BY THREE AGENTS (forward GPX4 inhibitor, forward
non-substrate cytotoxic, forward triple adhesion blocker). The undetermined licensed arms carry THREE. THE SPAN
IS NOT A LITERATURE GAP THAT READING HARDER WOULD CLOSE -- IT IS A PROPERTY OF AGENTS THAT DO NOT EXIST, WHOSE
PENETRATION CANNOT BE MEASURED BECAUSE THERE IS NOTHING TO MEASURE.

A SECOND CANINE MEASUREMENT, AND IT CUTS AGAINST THIS ARC'S OWN CRITIQUE. PMID 37670479 (Zwueste 2023, J Vet
Intern Med): oral cytarabine ocfosfate, 4 healthy dogs, LC-MS/MS -- "Cerebrospinal fluid: serum Ara-C ratios
ranged from 0.54 to 1.2". THAT BRACKETS THE REPO'S 0.62 (PMID 1742843). And since the upper bound is 1.2,
0.85 IS NOT INHERENTLY INDEFENSIBLE FOR EVERY SMALL MOLECULE. The critique narrows to the antibody, vaccine and
cellular arms, and the surgical and inhaled arms that name a different compartment.

WHAT WAS NOT LICENSED: canine CSF concentrations for doxorubicin, carboplatin and the vincas RETURNED NOTHING.
The only toceranib/CNS result, PMID 39761570 (Tartari 2025, JAAHA), is a SINGLE CASE REPORT -- one dog, two
drugs (prednisolone AND toceranib), NO CONCENTRATION MEASURED. NOT a penetration measurement. The cytotoxic
band assignment is UNEVIDENCED IN EITHER DIRECTION.

Caveat recorded: the model's field is a KILL FRACTION and a CSF:serum CONCENTRATION RATIO is not the same
quantity. Treating one as the other is an assumption this programme has never justified.


## Report 398 — REPORT 388 IS RETRACTED; the last open row is open by 0.37%

THE DEFECT. growth_bar_for is DEFINED IN simulation_derived_closure and called there as a module global.
Report 388 patched the_simulation_decides_every_disease.growth_bar_for, then called importlib.reload on the
closure module to make it take -- BUT THE RELOAD RE-EXECUTES THAT MODULE'S SOURCE AND REDEFINES
growth_bar_for, DISCARDING THE PATCH. THE RELOAD INTENDED TO APPLY THE PATCH IS WHAT DESTROYS IT. Measured:
0.19 before the patch, 0.19 after patch-and-reload. ALL SIX PROBES RAN AT THE SAME BAR. THE SWEEP NEVER SWEPT
ANYTHING. An identical result at six settings was AN INSTRUMENT FAILURE, NOT INVARIANCE -- the lesson report
333 already taught.

WHAT THE BAR ACTUALLY DOES (g passed directly):
    g=0.1900  6 routes open
    g=0.1607  0        g=0.1200  0        g=0.0900  0
    g=0.0600  0        g=0.0300  0
Verdict threshold bisected to [0.18668, 0.18680]. THE ROW IS AMONG THE MOST BAR-SENSITIVE OBJECTS HERE.

A KNIFE EDGE. Report 348 derived the bar as 0.1875 (inverting a 24-day median); the threshold is ~0.1867. THE
LAST OPEN ROW IN THE PROGRAMME IS OPEN BY ~0.0007/day -- 0.37% OF THE BAR -- against a value obtained by
inverting ONE SMALL COHORT'S MEDIAN.

THE TWO MEASURED BARS STRADDLE IT. Report 387's independent haemophagocytic anchor (Latifi 2020, PMID
32986268, median 4 weeks) inverts to 0.1607 and CLOSES THE ROW COMPLETELY. Its corroboration was sound about
MAGNITUDE and SILENT ABOUT THE VERDICT -- the very distinction report 388 existed to draw and FAILED TO APPLY
TO ITSELF.

CONSEQUENCES: report 373's premise REINSTATED; report 388's correction of 383 WITHDRAWN (383's provenance
point survives); THE ROW IS NOT DECLARED CLOSED, since choosing between 0.1875 and 0.1607 is a real decision
with canine evidence on both sides and report 387 showed the settling entity split IS NOT PERFORMABLE. WHAT IS
ESTABLISHED: THE ROW'S OPENNESS IS NOT ROBUST, AND THIS PROGRAMME CLAIMED THE OPPOSITE FROM A SWEEP THAT
NEVER RAN.


## Report 399 — there is no bar choice; the row is OPEN on the only admissible anchor

Report 398 reported that report 348's 0.1875 and report 387's 0.1607 STRADDLE the 0.1867 verdict threshold
and left the choice to the reader. THAT FRAMING IS WRONG. THE TWO ARE NOT THE SAME KIND OF QUANTITY.

    4.5 / 24 = 0.1875   Elliott 2018 (PMID 30478839), n=10   -- authors: NO DISCERNIBLE BENEFIT from
                                                                chemotherapy. K ~ 0, so net ~ g.
                                                                A POINT ESTIMATE OF GROWTH.
    4.5 / 28 = 0.1607   Latifi 2020 (PMID 32986268)          -- 14 dogs TREATED BY SPLENECTOMY, 12 with
                                                                ADJUVANT LOMUSTINE. K > 0, so g = net + K.
                                                                A FLOOR, WITH NO CEILING.

A FLOOR OF 0.1607 SITS BELOW THE THRESHOLD, AND A FLOOR BELOW A THRESHOLD CONSTRAINS NOTHING: g may be 0.16
or 1.6 and satisfy it equally. THE LATIFI ANCHOR CANNOT CLOSE THE ROW AND NEVER COULD.

THE ERROR REPEATS REPORT 374'S. a_treated_cohort_cannot_contradict_a_growth_bar exists because report 374
COMPARED FLOORS AGAINST A CEILING. Report 398 did the same one report later, in the opposite direction --
reading a CLOSURE out of a treated cohort's floor. The rule was already in that module's own imports.

SETTLED: there is NO bar choice. Only one candidate is admissible as a growth estimate, and report 348 chose
it because it is THE ONLY DESIGN FROM WHICH A GROWTH RATE CAN BE READ. g = 0.1875 > threshold, SO THE ROW IS
OPEN, and every other inventoried HS cohort (floors 0.0425, 0.0385, 0.1607) IS SATISFIED BY IT. NO
CONVENTIONAL COHORT CAN ARGUE THIS ROW CLOSED.

Surviving caveat from report 398, narrowed: the margin is ~0.0007/day on a median from TEN DOGS -- A
PRECISION LIMIT ON ONE ADMISSIBLE ANCHOR, NOT A DISAGREEMENT BETWEEN TWO. THE ROW'S OPENNESS IS THINLY
EVIDENCED; IT IS NOT CONTESTED.


## Report 400 — the verdict is not resolvable at this cohort size

Report 399 recorded the n=10 sampling error as a limitation AND DECLINED TO QUANTIFY IT. This does.

    point estimate (4.5/24)            0.1875
    verdict threshold (upper edge)     0.18680
    DECIDING MARGIN                    0.00070 /day
    STANDARD ERROR OF THE BAR AT n=10  0.0855  /day   -- ABOUT 122x LARGER

Bootstrap 95% interval on the bar: [0.089, 0.480] exponential, [0.114, 0.354] Weibull k=1.5, [0.104, 0.335]
lognormal sigma=0.8. THE THRESHOLD LIES INSIDE ALL THREE -- NOT A SURVIVAL-SHAPE ARTEFACT.

WHAT WOULD SETTLE IT: about 573,678 DOGS, merely to establish that 0.1875 sits above 0.18680 given that it
truly does. The largest series inventoried here is 59 DOGS (PMID 17338159), and report 376 established the
conventional literature holds NO COHORT THAT COULD REPLACE THE BAR AT ALL (every other series responds to
lomustine, yielding a FLOOR). HALF A MILLION INEFFECTIVELY-TREATED CD18+ DOGS IS NOT A STUDY ANYONE WILL RUN.

THE VERDICT: the available evidence DOES NOT DETERMINE which side of the threshold the bar falls on. This is
EVIDENCE SUFFICIENCY, NOT A PROBABILITY OF DURABILITY, and is NOT reported as odds -- the interval is on an
INPUT PARAMETER, not an outcome. The row stays OPEN because OPEN IS THE CONSERVATIVE DEFAULT UNDER
INSUFFICIENT EVIDENCE, as AGENTS.md requires. A ROUTE WHOSE MARGIN SITS TWO ORDERS OF MAGNITUDE INSIDE THE
NOISE HAS NOT BEEN SHOWN CLOSED.

AND IT EXPLAINS REPORTS 392-399, each of which found a different reason the row could not be settled. THE
REASON IS ARITHMETIC: no amount of reading, re-pricing or re-enumeration moves a verdict whose margin is below
the resolution of its own input.


## Report 401 — the headroom is real but correlated

Report 400 raised a question it did not ask: EVERY BAR HERE IS A CONSENSUS ESTIMATE, so what headroom do the
other 21 closures have? Bisecting each row's critical bar (96 draws, 9 steps, runaway growth counted OPEN):

    median headroom      4.16x the assigned bar
    minimum headroom     1.92x   (hemangiosarcoma, 0.0900 -> 0.1731)
    maximum headroom    >12x     (pheochromocytoma, pulmonary carcinoma)
    rows under 2x        1 of 21
    histiocytic sarcoma  1.004x  -- FAILS AT A 0.4 PER CENT INCREASE

EVERY CLOSED ROW SURVIVES A DOUBLED BAR; MOST SURVIVE IT QUADRUPLED. Against report 400's tens-of-per-cent bar
error that is THE RIGHT ORDER OF HEADROOM TO WANT -- THE FIRST GOOD NEWS IN THIS ARC. The closed rows carry
190 to 1,200+ times more relative headroom than the open one.

BUT IT IS CORRELATED. All 22 arm sets are DISTINCT (8-10 arms, kill 0.93-1.29/day), yet SEVEN DISEASES SHARE A
CRITICAL BAR OF ~0.1247. A COMMON CRITICAL BAR ACROSS DISTINCT ARM SETS MEANS THE DISEASE'S OWN ARMS DO NOT
BIND. The surviving state defeats chemotherapy, holds an adhesion niche and switches lineage, so licensed arms
are inert against it BY THEIR OWN TRAIT FLAGS and what holds is extend_with_forward_candidates -- THE SAME SIX
ARMS IN EVERY DISEASE. Tier split, recomputed independently: 6 of 22 close on licensed arms alone, 21 of 22
with the forward layer, SO FIFTEEN CLOSURES REST ON ONE SHARED COMPONENT (report 393's count, reproduced).

SO '21 OF 22' IS NOT 21 INDEPENDENT CONFIRMATIONS: it is SIX, plus FIFTEEN sharing a single point of failure
whose CNS pricing reports 395-397 showed is the least defensible quantity here. Bar error is INDEPENDENT
across diseases; the forward layer's pricing error is PERFECTLY SHARED. THE PROGRAMME IS ROBUST TO THE
UNCERTAINTY IT MEASURED AND REMAINS EXPOSED TO THE ONE IT CANNOT.


## Report 402 — the closure condition, specified to four decimal places

Reports 398-401 said WHY the row cannot be closed. This says WHAT WOULD CLOSE IT -- the difference between an
OPEN route and an UNFINISHED one.

    ROUTE A  scale every arm's cns_access by 1.1 (capped at 1.0)   6 routes open -> 0
             A TEN PER CENT IMPROVEMENT IN CNS DELIVERY IS SUFFICIENT.

    ROUTE B  add one arm surviving the state at cns_access 1.0
             REQUIRED KILL: 0.0031 - 0.0035 PER DAY
             = about 1.7 PER CENT of the largest single arm in the package (0.200/day)

ENCOURAGING, AND NOT A CLOSURE. 0.0033/day is not a demand for a breakthrough -- THE ROW IS NOT HELD OPEN BY A
LARGE BIOLOGICAL DEFICIT, and after this arc's run of bad news THIS IS THE ONE NUMBER THAT RUNS THE OTHER WAY.
But the requirement is for kill DELIVERED INTRAPARENCHYMALLY against a chemo-resistant, adhesion-niched,
lineage-plastic state, and NO AGENT HERE HAS A MEASURED INTRAPARENCHYMAL KILL FRACTION AT ALL: licensed values
were ASSIGNED, the three forward molecules DO NOT EXIST, and the only canine data are CSF:serum CONCENTRATION
ratios, which report 397 recorded are NOT THE SAME QUANTITY. Report 395 showed cns_access holds >=3
compartments, so ROUTE A'S TEN PER CENT IS A PARAMETER CHANGE, NOT AN INTERVENTION.

A SMALL REQUIREMENT IS STILL AN UNMET ONE. THE SIZE OF A GAP IS NOT EVIDENCE THAT IT HAS BEEN CROSSED.

The specified arm is DELIBERATELY NOT A REAL AGENT and is NOT added to the arm set.

## Report 403 — the compartment figures are ported, and they collapse the headline

**Inventory of what was ported, per AGENTS.md.** Source: sibling branch
`claude/canine-hs-analysis-graft`, module `src/canine_dsp/core/catalogue.py`.

Ported: its per-modality parenchymal access model — small molecule 0.021,
liposome 0.01, antibody 0.001, cell therapy 0.50, local/intrathecal 1.0 — carried
here as `PORTED_PARENCHYMAL_ACCESS`. Its leptomeningeal small-molecule figure
(0.005) is held on that branch as MEASURED, anchored to a chlorambucil CSF
concentration against serum.

Also inventoried and **not** ported: its three-compartment split (this branch's
single `Arm.cns_access` scalar cannot express the parenchyma/leptomeninges
asymmetry that makes a liposome poor in one and useful in the other); its
`DeliveryRoute` object; its `NOT_EFFLUX_SUBSTRATES` finding that lomustine is not
P-gp-carried; and its duty-cycle term, which it reports as the term that killed
every local route in its analysis.

**Explicitly refused:** its `GROWTH_PER_DAY = 0.055`. It is a bare constant under
a docstring declaring everything below it assumed unless noted, and it carries no
note. This branch's 0.19 for histiocytic sarcoma is derived from a K≈0 cohort
(report 399). An assumption does not displace a derivation, and a transfer bounds
a quantity rather than contradicting the native one (`escape.evidence`).

**Result.** Re-deriving all 22 verdicts under the ported figures: 21 closed as
shipped → 15 permissive → **2 strict** (`cns_tumour`, `leukemia`). Twenty rows
open. This report closes no route.

## Report 404 — the genotype-directed mechanism, ported and verified

**Ported** from `claude/canine-hs-analysis-graft` `core/breed_wide_durability.py`:
the synthetic-lethality argument (MTAP deletion → MTA accumulation →
MTA-cooperative PRMT5 inhibitor selectivity) and its claim that a genotype target
cannot be rerouted around. Reproduced in this branch's simulation at this branch's
0.19/day bar: the arm takes histiocytic sarcoma from 6 open routes to 0 at that
branch's most conservative swept access, stable to 256 draws, needing 13% of its
assumed potency.

**Independently verified and strengthened:** the class carries human clinical data
(AMG 193, PMID 39293516, CNS-penetrant, ORR 21.4%, intratumoral target engagement
confirmed in paired biopsies; MRTX1719, PMID 37552839; BMS-986504, PMID 40694535).

**Not ported — refuted:** the branch's genomic premise. Canine HS literature
describes a germline predisposition locus near MTAP/CDKN2A with no causative
coding variant (PMID 36292578), regulatory/methylation mechanisms (PMID 33793571),
and down-regulated CDKN2A expression (PMID 35278028) — none of which raises
intracellular MTA. The closure is therefore conditional on MTAP
immunohistochemistry in canine tissue, which has not been read here.

**Also recorded:** a CDK4/6 arm, better grounded in canine data (PMID 35278028),
closes the row only if Rb loss is ignored; admitting it reopens all six routes.

## Report 405 — correcting report 404 on the somatic premise

Report 404 stated the canine literature established only a germline predisposition
locus. That was wrong: it missed the somatic copy-number study (PMID 21615919),
which is the paper the sibling branch's "104 cases" referred to. CDKN2A/B-containing
CFA 11q16 is deleted in 62.8% of 104 canine HS, with LOH in all 46 cases tested and
FISH-confirmed homozygous deletion in two. That claim of report 404 is withdrawn.

What remains open is resolution, not deletion: the platform was a 1 Mb BAC array and
MTAP sits ~0.1 Mb from CDKN2A, so MTAP-specific loss is neither confirmed nor
excluded. Mean deletion size is 32.5 Mb (325x the gene spacing) and the germline risk
haplotype spans MTAP (PMID 22623710), so co-deletion is likely but unread.

Also strengthened: the CDK4/6 negative. RB1 is deleted in 55.8% of canine HS and
83.3% of flat-coated retriever cases, so Rb loss is primary resistance at diagnosis
in most tumours, not merely an escape under selection. The cell-line finding of Rb
preserved (PMID 35278028) is four lines against 86 primary tumours.

## Report 406 — the compartment correction across all 22

Report 403's defect is repaired here for every disease, via `parenchymal_access_for`, which
prices each arm's parenchymal access by delivery route and modality (ported from the sibling
branch HS analysis; credited in report 403's inventory). Correcting access alone takes the
headline from 21/22 to 2/22, and the two survivors (cns_tumour, leukemia) close only because
their catalogues already contain an arm delivered INTO the compartment.

That collapse is not a biological finding. It exposes a second defect: simulate_program seeds a
CNS reservoir in all 22 diseases, which is indefensible for most of them. The two errors had
been cancelling. Under corrected access the 22 diseases yield only TWO distinct open-route
signatures, twenty of them identical -- the fingerprint of one compartment, not seven routes.

Five recognised-route diseases remain open (hemangiosarcoma, histiocytic sarcoma, lymphoma,
melanoma, nasal carcinoma). Four close if one compartment-delivered, non-division-gated agent
reaches 0.08-0.20/day intracranially, recorded as a requirement rather than a closure.
Histiocytic sarcoma closes at no potency probed and no single arm property is load-bearing
there. The 15 non-recognised-route rows are reported closed-as-shipped with the CNS route
declared ungrounded; they are NOT promoted to closed by deleting the compartment.

## Report 407 — oral penetrance tested and rejected; the compartment must be dosed

Report 406's five open recognised-route diseases were tested against the best oral brain
penetrance on record (osimertinib rat Kpuu 0.21, PMID 33028591, a cross-species TRANSFER and
not a canine value, 10x this repository's small-molecule access figure). It closes NONE of
them: required potencies are 0.34 to 0.94/day, exceeding each disease's own most potent
catalogued arm by 1.7x to 5.1x, and histiocytic sarcoma closes above 1.20 at no potency.

Report 406's two survivors are explained exactly: they are the only two whose catalogues hold
an arm delivered INTO the compartment (intrathecal cytarabine and stereotactic intracranial
radiation; total-body irradiation). All five open diseases have none, a perfect correlation
across the seven. For lymphoma that absence is an ENUMERATION defect: intrathecal cytarabine is
established canine practice and is already priced in the cns_tumour catalogue here, and
lymphoma's requirement (0.20/day) sits below its own catalogue's 0.27.

Route membership for two of the seven is grounded in canine pathology: of 173 canine PRIMARY
intracranial tumours, 5 were histiocytic sarcoma and 7 primary CNS lymphoma (PMID 16734106).
Both arise inside the compartment in dogs rather than merely reaching it.

Within reach once the compartment is dosed: nasal carcinoma, lymphoma, melanoma. Short:
hemangiosarcoma. Closes at no probed potency: histiocytic sarcoma. No row is closed here.

## Report 408 — report 407's route claim withdrawn

Report 407 called intrathecal cytarabine established canine practice for CNS lymphoma. The
indexed literature does not support it: no canine clinical series exists, and the single record
pairing drug, route and species is a 1973 human CNS-leukaemia study using dogs and monkeys as
pharmacology models (PMID 4201653) -- a human substitution, which invariant 2 forbids. Canine
practice is systemic cytarabine CONSTANT RATE INFUSION (PMID 31769013, 26 dogs; 65.3% GI
toxicity, 19.2% grade III/IV, 19.2% hospitalised). The mechanism is DUTY, not route, and this
engine has no exposure-duration term -- recorded as a modelling gap.

No arm was added to the lymphoma catalogue; the row stays open. Ablation confirms neither of
report 406's two closures needed the ungrounded arm: cns_tumour closes on stereotactic
intracranial radiation alone (removing it opens all seven; removing intrathecal cytarabine
changes nothing) and leukemia on total-body irradiation alone. Both rest on radiation.

Third consecutive correction in this arc, and every one ran toward closure.

## Report 409 — the compartment's KIND, and the first closure of this arc

Route membership is now grounded in canine case series for 4 of report 406's 7: cns_tumour
definitionally, histiocytic sarcoma (5/173) and primary CNS lymphoma (7/173) from PMID 16734106,
and nasal carcinoma from PMID 9298476 (5/50 canine intracranial tumours were intracranially
invading nasal tumours). leukemia, hemangiosarcoma and melanoma remain clinical judgement.

The engine seeds its CNS compartment from systemic burden -- a METASTATICALLY SEEDED reservoir.
Every documented canine case is a different mechanism: HS and CNS lymphoma ARISE in the
compartment, and an invading nasal tumour reaches it by contiguous extension through the
cribriform plate. The compartment is misspecified in KIND, and the sign of the error is not
uniform: near-zero external-beam access is right for a seeded reservoir and WRONG for contiguous
extension, where the irradiated volume and the compartment coincide.

Nasal carcinoma's definitive-intent radiation (0.20/day) had been scored 0.000 as "a local field
elsewhere". Credited for contiguity the row goes 7 open -> 0, stable at 64/128/256 draws. The
move rescues nothing else: melanoma, hemangiosarcoma and lymphoma have no zero-scored local field
to re-credit, and histiocytic sarcoma's "radiation to a localised lesion" is ineligible because a
peripheral field is not contiguous with the brain and that disease's canine CNS presentation is
primary intracranial. One row closes, three do not, and that asymmetry is the evidence.

Corrected-access headline 2/22 -> 3/22. Open: hemangiosarcoma, histiocytic sarcoma, lymphoma,
melanoma. All three closures rest on radiation.

## Report 410 — the per-disease frequencies, found

The quantity reports 406-409 each named as missing is published. A 58-dog canine brain-metastasis
series (PMID 40454864) gives primary histotype composition: haemangiosarcoma 53.4%, carcinoma
27.6% (unresolved to organ), melanoma 12.1%, undifferentiated sarcoma 6.9% -- the four accounting
for the whole series. Median survival after brain metastasis was 3 days. A necropsy series of 85
haemangiosarcoma dogs with gross brain examination (PMID 2585369) supplies a true denominator:
12/85 (14.2%) with brain metastases, and 8 of those 12 silent.

Grounded: hemangiosarcoma and melanoma, with the mechanism confirmed as circulatory seeding and
pulmonary metastasis as antecedent risk (OR 8.31). Six of seven memberships are now grounded;
only leukemia remains clinical judgement.

Refuted: osteosarcoma, mast cell tumour, multiple myeloma -- absent from the whole series, and
common enough in dogs that absence is informative. Their open-route sets were entirely
compartment-driven and close when the compartment is reachable, so their closures now rest on a
grounded negative rather than an ungrounded assertion. No row is promoted from open to closed.

Undecided, not refuted: ctvt, insulinoma, pheochromocytoma -- too rare for absence from 58 cases
to carry weight. Carcinoma is unresolved to organ, so the carcinoma rows stand as they were.

## Report 411 — a second series, 177 cases, all necropsied

PMID 18289306 gives 177 SECONDARY intracranial tumours in dogs, every case from an animal that
underwent complete postmortem examination: haemangiosarcoma 29%, pituitary 25% (intracranial by
location, not metastatic), lymphosarcoma 12%, metastatic carcinoma 12% as a whole class. Also in
lung 47%, kidney 35%, heart 31%. Secondary outnumbered primary intracranial neoplasia in dogs.

Confirms hemangiosarcoma (now 3 series, 3 designs), lymphoma (2), histiocytic sarcoma and nasal
tumours (2 each). Strengthens report 410's refutation: osteosarcoma, mast cell tumour and
multiple myeloma appear in NEITHER series -- 235 dogs across two designs and two decades, 177 of
them necropsied. The refutation is now replicated.

Carcinoma IS present, so the class route is real and cannot be refuted; but 12% is the WHOLE
class divided among every carcinoma primary, against 8 carcinoma rows here. Those rows move from
ungrounded to GROUNDED AT CLASS LEVEL, UNRESOLVED AT ORGAN LEVEL. No row's status changes; a
bound is not a measurement.

Co-involvement of lung, kidney and heart corroborates circulatory seeding -- the mechanism the
engine models. The engine's error is asserting that seeding for EVERY disease, not modelling it
for these.

## Report 412 — the meningeal compartment, and a declined mapping

Canine histiocytic sarcoma's primary sites include BRAIN (MENINGES) per authoritative reviews
(PMID 24395976, PMID 36270835) -- a third independent source for that row's membership, and the
first to name the compartment. This project priced it as parenchyma. Ported from the sibling
branch with credit (as report 403 ported the parenchymal figures): leptomeningeal small-molecule
access 0.005, from a chlorambucil CSF concentration of 0.1 ng/mL against 20 in serum, carried
here as the measured PAIR with the access derived. That is 4.2x worse than the parenchymal 0.021
the row had been given, so it had the MORE FAVOURABLE compartment.

Seven routes open either way. The row is insensitive to which compartment, because against a
0.19/day bar the deficit is arithmetic rather than a barrier -- a third independent route to
reports 406 and 407's conclusion. What changes is the forward path: a leptomeningeal target is
reachable by cerebrospinal fluid, a parenchymal one is not.

Soft tissue sarcoma's candidate grounding (undifferentiated sarcoma, 6.9% of the 58-dog series)
is DECLINED: four dogs, absent from the necropsied 177-case series, and canine STS is a
heterogeneous group while undifferentiated sarcoma is one adjacent high-grade entity. It joins
ctvt, insulinoma and pheochromocytoma as undecided.

All 22 diseases now carry an adjudicated verdict: 3 closed grounded, 3 closed on a replicated
grounded negative, 8 bounded at class level, 4 undecided, 4 open. Nothing is merely asserted.

## Report 413 — the seeding constant has no provenance (negative result)

The line `cns_seeding_fraction=10 ** rng.uniform(-5, -3)` charges a brain compartment to all 22
diseases with no citation, derivation or note. Against 1e10-1e12 starting cells it instantiates
1e5-1e9 brain founders in EVERY modelled animal, including the three diseases refuted on 235
dogs. Graded by this project's own machinery it is bare ASSUMED and closes nothing. It is the
single constant producing report 406's identical-seven-route signature across 20 rows.

A mechanistic replacement was built: brain reachability set by the cell of origin's NATIVE
HABITAT (intravascular, trafficking, anchored, marrow-homing) rather than shed-cell burden. It
retrodicted 10/10 settled rows -- with the categories assigned knowing the verdicts.

Tested out of sample it FAILS. Its sharpest prediction, pheochromocytoma reaches the brain
(chromaffin cells being neural crest), has no support: six canine records, none documenting a
case, one a necropsy with phaeochromocytoma, pituitary adenoma and osteosarcoma and no brain
involvement from any (PMID 27428777). The repair -- habitat means ADULT habitat -- makes adult
melanocytes tissue-resident and so predicts melanoma does not reach, contradicting two necropsy
series. "Neural crest" was carrying two meanings, and that ambiguity bought the 10/10.

NOT shipped as a closure mechanism. What ships is the grading: the constant is recorded as bare
ASSUMED, so the 12 unsettled rows now explicitly rest on an assumption. Reopens nothing, closes
nothing. Fourth correction in this arc and the FIRST running against closure, which is the
counter-example report 408's recorded bias was missing.

## Report 414 — the organ-side search; the carcinoma gap is structural

Reports 410-411 asked which primaries brain metastases come from and both answers stopped at a
histologic class. This report asks per disease instead, because the per-disease literature
reports SITES where the metastasis-series literature reports CLASSES.

MAMMARY is grounded at organ level: a necropsied Shih Tzu with inflammatory mammary carcinoma,
metastases in CEREBRUM AND CEREBELLUM plus heart, lung, liver, spleen, inguinal node (PMID
21908380). Recorded scope STRATUM, not population -- the authors describe IMC as a rare, very
aggressive subtype.

UROTHELIAL gets a thin negative. Its entire TCC-brain literature is two records: an MMR IHC
survey indexed to Brain Neoplasms from the hereditary-syndrome context (PMID 34538134), and a
transitional carcinoma OF THE NASAL CAVITY invading the cribriform plate (PMID 33898276).
Neither has a urinary primary. Absence from a two-record literature, not a necropsy denominator.

THE FAILURE MODE, named twice: report 412 declined "undifferentiated sarcoma" for soft tissue
sarcoma; this report declines "transitional cell carcinoma" for urothelial. HISTOLOGIC CLASS IS
NOT ORGAN OF ORIGIN -- and that is the same thing wrong with "carcinoma 27.6%" and "metastatic
carcinoma 12%". THE CARCINOMA GAP IS STRUCTURAL, a consequence of how necropsy series index
tumours, not a missing paper.

REPORT 409 gains a second source: PMID 33898276 is cribriform contiguity independently, with
IHC confirming shared origin, and a concurrent oral SCC in the same dog that did not invade.

EFFLUX, noted and refused: in knockout mice sotorasib's brain-to-plasma ratio rose 5.9x and
7.6x (PMID 35192958) and adagrasib's 33x and 55x, with a dual inhibitor giving 41x in wild-type
(PMID 37586117). That quantifies the co-dose the sibling branch's retracted brain_closing_regimen
rested on. Mouse knockouts, transfer-grade at best, used to close nothing.

NOT ATTEMPTED: 5 of the 8 carcinoma organs (pulmonary, hepatocellular, gastric-intestinal, oral
SCC, AGASACA). Thyroid searched without result. Stated rather than implied.

## Report 415 — the organ-side sweep completed, and five trap shapes

All eight carcinoma organs searched. MAMMARY (51 records) and PULMONARY (29) are GROUNDED at
organ level; pulmonary is the better of the two -- two independent necropsies, two histologies,
brain stem (PMID 3350749) and cerebellum (PMID 29598999). Thyroid (21) and hepatocellular (8)
searched without result, recorded as searched rather than refuted. Urothelial (2), oral SCC (2),
AGASACA (1) and gastric-intestinal (1) are negative.

The literature sizes are the warning: 51, 29, 21, 8, 2, 2, 1, 1. The two organs with real
evidence have the largest literatures; every negative comes from one or two records, which is
where absence is weakest. These negatives are NOT comparable to the 235-dog osteosarcoma / MCT /
myeloma refutation and are not recorded as if they were.

FIVE TRAP SHAPES, each of which would have produced a false grounding:
  - CELL LINE: MDCK canine kidney cells index mouse PK studies as Dogs (PMID 35192958, 37586117)
  - HISTOLOGIC CLASS: transitional cell carcinoma matched a NASAL primary (PMID 33898276)
  - SPECIES: the sole anal sac hit is a Nile hippopotamus (PMID 28080901)
  - REAGENT: "brain" is brain-derived neurotrophic factor (PMID 17970052)
  - CO-OCCURRENCE: a 1970 human amebiasis review with four unrelated index terms (PMID 4330002)

The retrieval step IS a string match -- five times in eight organs. What makes it evidence is
reading each result and asking what the primary was and which animal it was in. No hit becomes a
grounding without someone reading it.

## Report 416 — thyroid grounded, hepatocellular exhaustive, and the canine efflux barrier

THYROID is GROUNDED at organ level: two dogs (14-y American Eskimo, 14-y Maltese) with thalamic
syndromes, MRI showing multiple intracranial masses including the pituitary, both
HISTOPATHOLOGICALLY confirmed as intracranial metastases of thyroid cancer (PMID 17381771). The
authors note it was the first report of the pattern in dogs but may not be uncommon. Bonus,
outside the 22: a renal interstitial cell tumour with right cerebral hemisphere metastasis plus a
separate pulmonary carcinoma in one Labrador (PMID 32875960).

HEPATOCELLULAR is NEGATIVE and EXHAUSTIVE: all 8 records read, no canine case, 6 of 8 traps. The
only row in this arc whose literature was examined in full.

FOUR MORE TRAP SHAPES, taking report 415's five to NINE: IMAGING SUBJECT (the canine brain is the
scanned animal, the tumour a rabbit model, PMID 34815501); TRANSGENE PROVENANCE (mice, indexed to
Dogs because the transgene is canine beta-glucuronidase, PMID 19866493); ORGAN MENTIONED AS NORMAL
(the thyroid appears only as "normal in size", PMID 21937056); WRONG SPECIES AGAIN (ferrets, dogs
as comparative reference, PMID 15053928). Trap rates 6/8 and 7/9 -- sweeping harder RAISED the
rate.

THE KEPT DISCARD: P-glycoprotein immunolabelled in CAPILLARY ENDOTHELIAL CELLS OF THE CANINE
BRAIN by all three monoclonal antibodies to different epitopes (PMID 8885180). Every open row's
deficit is delivery and report 414 could only quantify efflux in knockout MICE; this is the
barrier observed IN DOG BRAIN. PRESENCE, NOT MAGNITUDE -- an IHC label is not a free-brain
concentration. Closes no route, reopens none; moves the canine efflux barrier from assumed to
observed.

ALL EIGHT CARCINOMA ROWS NOW HAVE AN ORGAN-LEVEL VERDICT: grounded = mammary, pulmonary, thyroid;
negative = urothelial, oral SCC, AGASACA, gastric-intestinal, hepatocellular. The class ceiling
from reports 410-411 is fully resolved.

## Report 417 — the undecided column closes

Report 416 flagged two bars: carcinoma rows called NEGATIVE on 1-2 record literatures while four
rows with comparable or better evidence were held UNDECIDED. The carcinoma bar is applied to all
four.

CTVT: GROUNDED. A dog in COMPLETE REMISSION after four months of vincristine and prednisolone
relapsed with grand mal seizures and two frontal-lobe masses; histopathology confirmed metastases
in left eye and LEFT CEREBRAL HEMISPHERE (PMID 10812546, sites also listed PMID 35919399). The
lesion was negative for CD3, IgG, IgM and lambda light chains -- AN ABSENCE OF LOCAL HUMORAL
IMMUNE RESPONSE. CTVT is an allograft cleared by immune response, so FOR THIS DISEASE THE IMMUNE
ROUTE AND THE SANCTUARY ROUTE ARE ONE ROUTE, and the forward path is restoring immune recognition
INSIDE the compartment. Remission-then-CNS-relapse is the failure mode this analysis predicts,
observed in a real dog.

INSULINOMA: NEGATIVE, EXHAUSTIVE. All 3 records read; both canine cases are brain lesions caused
by the tumour containing NO TUMOUR CELLS -- hypoglycaemic cortical necrosis at 35 mg/dL (PMID
10627392) and a basal ganglion lesion that REGRESSED AFTER RESECTION (PMID 19498303). A
metastasis does not shrink when the primary is removed. Fits the mechanism: endodermal
neuroendocrine, portal-drained, liver-first.

PHEOCHROMOCYTOMA: NEGATIVE. Six records, no case (report 413) -- better-supported absence than
urothelial's two or anal sac's one, both already negative.

SOFT TISSUE SARCOMA: NEGATIVE, THIN. The one direct hit is a PRIMARY INTRACRANIAL
neurofibrosarcoma (PMID 11778169) -- right location, adjacent histology, wrong question. Three
sarcoma near-misses declined in all.

TRAP CATALOGUE 9 -> 11: PARANEOPLASTIC LESION and PRIMARY IN THE COMPARTMENT.

ALL 22 HAVE A MEMBERSHIP VERDICT. None waits on a search. The four open rows are untouched:
their deficit is delivery, not membership.

## Report 418 — a falsification threshold for each open row

Bisecting compartment access against each open row's shipped catalogue: hemangiosarcoma closes at
0.4454, lymphoma at 0.4724, melanoma at 0.5073 -- 21.2x, 22.5x and 24.2x the MEASURED 0.021
small-molecule anchor ported in report 403. The three agree within 14% despite different bars
(0.090, 0.090, 0.050) and different catalogues, which says THE REQUIREMENT IS A PROPERTY OF THE
COMPARTMENT, NOT OF THE DISEASE.

HISTIOCYTIC SARCOMA DOES NOT CLOSE AT ACCESS 1.0 -- seven routes open with the barrier abolished
entirely. No delivery improvement whatever closes it; its deficit is potency against a 0.190/day
bar. Fourth independent route to that conclusion after reports 406, 407 and 412, and the
cleanest. Its forward path stays the genotype-directed PRMT5 arm and its deciding test stays one
MTAP stain.

Against the ported measured modality accesses: in-compartment 1.000 meets all three; CELL PRODUCT
0.500 meets hemangiosarcoma and lymphoma; small molecule 0.021, liposome 0.010 and antibody 0.001
meet none. A 21-fold shortfall is NOT a medicinal-chemistry increment -- the best CNS-designed
small molecule here reaches 0.21 in rat brain and is still 2-2.5x short. THE FORWARD PATH FOR
THESE THREE IS A CHANGE OF MODALITY: into the compartment, or a cell product. The cell figure
clears two rows and is 1% short of melanoma, which is inside input error, so melanoma sits AT the
threshold -- the knife-edge worth testing first.

Computed, not asserted. Closes nothing: 0.50 is a modality class, not a measured canine product,
and the thresholds inherit the ungraded seeding constant of report 413.

## Report 419 — the agent exists, the route does not

Report 418 asserted that no canine cell product had been measured delivering kill in a dog brain.
After eleven catalogued trap shapes, AN ASSERTED ABSENCE HAS NO STANDING UNTIL SOMEONE SEARCHES
FOR IT. Searched. It holds, and it splits the forward path in two.

AGENT, BUILT IN DOGS TODAY: canine second- and third-generation CAR-T against canine CD20,
retrovirally transduced at MORE THAN 70 PER CENT efficiency, killing CD20-positive canine B-cell
lymphoma cells and canine CD20-transduced murine cells, WITH NO EFFECT on cells lacking canine
CD20 (PMID 32329214). Right species, right disease, specificity shown by its own negative
control. The authors state there is NO CLINICALLY AVAILABLE CANINE CAR-T THERAPY: manufactured and
characterised in vitro, not a treatment.

ROUTE, NOT MEASURED: a lentiviral in vivo CAR-T engineering platform had its BIODISTRIBUTION
EVALUATED IN CANINES, and after intranodal or intraperitoneal administration transduction events
were LIMITED TO THE IMMUNE COMPARTMENT (PMID 36918221). That is the only canine biodistribution
datum found and IT IS NOT NEUTRAL -- a product confined to the immune compartment is not a product
reaching the brain. Not designed to ask about the CNS, so not a measurement of exclusion, but the
opposite of supporting evidence.

For lymphoma, whose 0.4724 threshold the ported 0.50 cell access clears, THE AGENT EXISTS AND THE
ROUTE DOES NOT. Sharper than report 418 and worse for closure.

FIFTH CORRECTION IN THE ARC, SECOND AGAINST CLOSURE (three toward, two against). Both against were
found by testing a claim of my own rather than seeking more evidence for it.

DECIDED BY: a canine study administering a labelled cell product and measuring concentration or
delivered kill in brain parenchyma or CSF, by any route a cell product can take.

## Report 420 — access was necessary and not sufficient

A dog received the intervention report 418 called for and the row still did not close. STRONGEST
SINGLE DOCUMENT IN THE ARC, AND EVIDENCE AGAINST MY OWN FRAMING.

THE CASE (PMID 37732143): 4-year-old crossbred, stage Vb multicentric lymphoblastic B-cell
lymphoma, COMPLETE CLINICAL REMISSION on modified L-LOP with cytarabine. At four weeks, neurological
deterioration WITHOUT PERIPHERAL LYMPHADENOMEGALY; MRI and CSF consistent with meningeal and spinal
cord infiltration at L3. Intrathecal cytarabine and methotrexate INTO THE CISTERNA MAGNA. CLINICAL
SIGNS RESOLVED WITHIN 24 HOURS; asymptomatic 3.5 weeks; relapse suspected; repeat dosing DECLINED;
euthanised at 9 weeks. Authors: first report of clinical benefit from this combination for canine
CNS lymphoma, inducing a SHORT-LASTING CNS REMISSION OF THREE WEEKS.

CONFIRMS: the sanctuary escape OBSERVED, NOT INFERRED -- systemic remission holding while the
compartment failed. Second such case after CTVT (report 417) and the cleaner one, because systemic
disease was still controlled. And the direct route is NOT HYPOTHETICAL: report 418 scored
in-compartment at access 1.0, a dog received exactly that, and 24-hour resolution says delivery and
kill both happened. Report 419 found no canine evidence for the CELL route; this is positive canine
evidence for the DIRECT route.

REFUTES MY FRAMING: access was effectively 1.0, kill was delivered, AND THE ROW DID NOT CLOSE.
THE REPORT 418 THRESHOLD IS A LOWER BOUND, NOT A CLOSURE CONDITION. Access is NECESSARY and NOT
SUFFICIENT.

AND THE ENGINE CANNOT REPRESENT WHY: report 408 named the missing exposure-duration term. A single
cisternal bolus is the opposite of a kill rate persisting for the horizon. Response in a day and
relapse at three weeks is what a bolus does against a quiescent fraction -- the lattice CARRIES
quiescence but cannot say the drug was present for one day, so IT CANNOT PRODUCE THIS CURVE AT ALL.
Structural, already named, first canine observation that makes it bite.

FORWARD PATH SHARPENS: not REACH the compartment but MAINTAIN EXPOSURE INSIDE IT. Repeat dosing was
DECLINED, NOT FAILED, so the comparison distinguishing delivery failure from duration failure was
never run. Repeated or constant-rate intracompartmental administration is the deciding experiment,
and this case shows WHY rather than merely that it is reasonable.

SIXTH CORRECTION, THIRD AGAINST CLOSURE. Three toward, three against: the ratio is now EVEN, and
all three against came from testing a claim this project had made.

NO CSF CONCENTRATION WAS MEASURED, so the case grades no access number. Lymphoma STAYS OPEN.

## Report 421 — the exposure-duration term, built and found unidentifiable

Report 408 named the gap; report 420's dog made filling it necessary. Built:
dC/dt = (g - k(t) - alpha)C + beta Q, dQ/dt = alpha C - beta Q, with k(t) = kill while
(t mod T) < tau else zero. Quiescent cells take no kill from a cycle-active agent -- THAT
ASSUMPTION PRODUCES THE OBSERVED SHAPE AND IT IS AN ASSUMPTION, NOT A MEASUREMENT. The shipped
engine cannot express any of this: its arms contribute a rate for the whole horizon, so A SINGLE
INTRATHECAL DOSE AND A CONTINUOUS INFUSION ARE THE SAME OBJECT TO IT.

THE HEADLINE RESULT IS NEGATIVE. Sweeping quiescent fraction {0.01, 0.05, 0.20, 0.50}, two
symmetric exchange settings and three (kill, tau) settings at the 0.090/day lymphoma bar, ELEVEN OF
TWENTY-FOUR COMBINATIONS return the population to baseline in 18-30 days, bracketing the observed
24. The observation is consistent with quiescent fractions spanning fifty-fold and kill rates
differing 2.5x. A FITTED PARAMETER SET FROM THIS CASE WOULD BE FABRICATION -- the same defect shape
this project was challenged on when nineteen diseases each reported fifteen mechanisms.

BUT THE DOSING INTERVAL IS IDENTIFIABLE ANYWAY, and that is the result. The single-dose return time
IS, by construction, the interval at which one dose cancels regrowth. Simulating repeated dosing
over 360 days: at 0.80x the return time five of six sets are controlled (sixth flat at +0.1 log10);
at 1.00x four of six escape; at 1.25x five of six escape, several by two log10 or more.

SO THE USABLE OUTPUT IS AN INTERVAL, NOT A PARAMETER: redose at or inside ~80% of the single-dose
remission duration. For report 420's dog (3.5 weeks observed) that is INSIDE ROUGHLY 19 DAYS --
every two to three weeks, which is both the interval human CNS prophylaxis uses and the thing that
dog's owner declined. Derived from an observation, not a fit, and it survives not knowing the
parameters.

Closes nothing. The deciding experiment is still the declined one: give the second dose inside the
window. LYMPHOMA STAYS OPEN.

## Report 422 — a route is matched to a lesion, not to a disease

The one route with positive canine evidence (report 420's cisternal dose) serves EXACTLY ONE of the
three delivery-limited rows, decided by WHERE THE LESIONS ARE.

Two measured compartments, four-fold apart: parenchymal small-molecule 0.021 (report 403),
leptomeningeal chlorambucil 0.005 (report 412, 0.1 vs 20.0 ng/mL). An intrathecal dose INVERTS the
direction -- it starts in CSF, so leptomeningeal access is near-complete and parenchymal access is
diffusion from a fluid surface, falling away over millimetres.

LYMPHOMA: meningeal and spinal cord INFILTRATION, a sheet on the fluid surface. ROUTE MATCHED.
HEMANGIOSARCOMA and MELANOMA: metastatic MASSES IN PARENCHYMA. ROUTE MISMATCHED. A cisternal dose
cannot deliver to a parenchymal mass what it delivers to a meningeal sheet -- anatomy, depending on
no potency assumption.

CORRECTS REPORT 418 TWICE. (1) ACCESS IS NOT ONE NUMBER PER DISEASE: it is indexed by modality,
compartment AND lesion geometry, and collapsing them loses the distinction separating lymphoma from
the other two. (2) REPORT 418'S HEADLINE AGREEMENT IS PARTLY CIRCULAR: it read the three thresholds
agreeing within 14% as evidence the requirement is a property of the compartment, but MY ENGINE HAS
ONE CNS COMPARTMENT where the sibling branch carries three. Thresholds computed against one
compartment agree because they are computed against one compartment.

LYMPHOMA'S PATH IS FURTHER ALONG FOR A STATED REASON: route exists, performed in a dog, 24-hour
response, lands where its lesions are. It lacks THE SECOND DOSE. THE OTHER TWO need a route reaching
PARENCHYMA -- convection-enhanced delivery, focused-ultrasound BBB opening, or a tissue-trafficking
cell product -- and NONE HAS CANINE DELIVERED-KILL EVIDENCE here; report 419 looked for the cell one
and found the opposite.

SEVENTH CORRECTION, FOURTH AGAINST CLOSURE. Three toward, four against: THE RATIO HAS TIPPED
AGAINST, and all four against came from testing this project's own claims.

## Report 423 — sixteen closures rest on the wrong constant

AUDIT OF THIS PROJECT'S OWN TOP-LINE CLAIM. SANCTUARY_ACCESS_WELL_PERFUSED = 0.85 is documented at
its definition as the fraction of a systemic agent's kill reaching "a well-perfused distant
compartment (LUNG, LIVER, REGIONAL NODE)". FOUR OF THE SIX FORWARD CANDIDATE ARMS ASSIGN IT TO
cns_access. The measured canine figures this project holds are 0.021 parenchymal (report 403) and
0.005 leptomeningeal (report 412): the shipped value is 40x and 170x those. That cns_access carries
two meanings was ALREADY DOCUMENTED HERE; the forward arms still use the wrong one.

SUBSTITUTION SWEEP, 128 draws, all 22 (replacing only arms carrying the constant):
  0.85  as shipped, lung/liver/node                      6 open routes
  0.62  MEASURED canine CSF:plasma, 12 h infusion        7 open routes
  0.021 MEASURED canine parenchymal, systemic          119 open routes
  0.005 MEASURED canine leptomeningeal, systemic       119 open routes
SIXTEEN ROWS THAT CLOSE AT 0.85 REOPEN AT 0.021, each to seven routes.

BUT THE CLOSURES SURVIVE THE INFUSION MEASUREMENT (6 -> 7). So the finding is NOT that sixteen rows
are wrong: it is that SIXTEEN ROWS' CLOSURES ARE CONDITIONAL ON A ROUTE AND A COMPARTMENT THE
SHIPPED CONSTANT NEVER STATED -- satisfiable for a CSF-reachable target, not for a parenchymal one.
Report 422 from the opposite direction, and the stronger form, because THIS TIME THE ARITHMETIC RAN
AGAINST THE PROJECT.

FIVE ROWS DO NOT DEPEND ON IT: cns_tumour, ctvt, leukemia, lymphoma, pulmonary_carcinoma close at
every value including 0.005, from arms carrying their own access (lymphoma's tandem effector 1.000,
nitrosourea 0.600). Histiocytic sarcoma is OPEN AT EVERY VALUE -- fourth confirmation it is
potency-limited, not delivery-limited.

TEMPLATING SURVIVED ONE LAYER DOWN: on the BASE catalogue the 22 diseases give FOUR DISTINCT
open-route signatures and TWELVE SHARE ONE BYTE-IDENTICAL SET of seven routes in the same order.
Reports 294-295 fixed this shape at the enumeration layer. IT SURVIVED AT THE ROUTE-CLOSURE LAYER
AND NOBODY LOOKED UNTIL NOW.

REOPENS NOTHING. A verdict change needs report 422's three-way index (modality, compartment,
geometry) decided per arm, which no row has had. What this establishes is THAT THE DECISION WAS
NEVER MADE AND THE DEFAULT MADE IT.

## Report 424 — eleven rows turn on one unmeasured choice

Repairing report 423 leaves the durability verdict UNDETERMINED FOR ELEVEN OF TWENTY-TWO, because
the most load-bearing number in the project is an interpretive choice with no canine measurement
behind it, made in this session while writing the repair.

THE REPAIR prices each forward arm to its own modality: ferroptosis inducer, non-substrate cytotoxic
and adhesion blocker are plain small molecules -> measured 0.021; autophagy blocker already at 0.30;
CNS-penetrant arm keeps its MEASURED 0.62, scoped to a fluid-reachable target under infusion. That
leaves checkpoint blockade, and it decides everything.

THE CHOICE: checkpoint blockade is an ANTIBODY and measured canine antibody parenchymal access is
0.001 (the shipped 0.85 is 850x that). But pricing an immunotherapy by its immunoglobulin's brain
penetration is mechanistically wrong: the antibody DE-REPRESSES A T CELL and the T CELL must reach
the tumour, so the right index is the measured cell figure 0.50.

  checkpoint indexed to the T cell, 0.50      25 open routes,  4 rows open
  checkpoint indexed to the antibody, 0.001  105 open routes, 15 rows open

ELEVEN ROWS FLIP. Partition: ROBUSTLY CLOSED (7) cns_tumour, ctvt, leukemia, lymphoma,
pheochromocytoma, pulmonary_carcinoma, thyroid_carcinoma. ROBUSTLY OPEN (4) hemangiosarcoma,
histiocytic_sarcoma, mct, soft_tissue_sarcoma. UNDETERMINED (11) agasaca, gastric_intestinal,
hepatocellular, insulinoma, mammary, melanoma, multiple_myeloma, nasal_carcinoma, oral_scc,
osteosarcoma, urothelial.

WHY MY OWN ARGUMENT DOES NOT CLEAR THE BAR: no canine study shows checkpoint blockade producing
intracranial T-cell-mediated kill; the 0.50 is a class figure for A CELL PRODUCT ADMINISTERED AS A
THERAPY, so applying it to endogenous trafficking T cells is a second transfer on the first; and
report 419 found the OPPOSITE for cell products (confinement to the immune compartment). The T-cell
index is ASSUMED.

THIS REPORT DOES NOT PICK. Picking the T-cell index closes eleven rows on an assumption; picking the
antibody index opens eleven on a mechanism nobody believes. THE BRACKET IS THE ANSWER: 7 closed, 4
open, 11 undetermined -- the opposite shape to nineteen diseases with fifteen mechanisms each.

COLLAPSED BY: one canine measurement of intracranial T-cell-mediated kill, or T-cell density in a
brain metastasis, under checkpoint blockade. Three canine clinical studies of the agent class exist;
NONE REPORTS WHAT HAPPENS INSIDE THE COMPARTMENT. Narrower than any delivered-kill measurement
reports 418-422 asked for, and IT WOULD DECIDE ELEVEN ROWS AT ONCE.

## Report 425 — arrival is measured, function is not

Two canine measurements settle the LOWER END of report 424's bracket and refute an assertion of
report 419. Neither closes a row: both measure ARRIVAL, not kill.

ARRIVAL, IN 116 CANINE INTRACRANIAL TUMOURS. 73 spontaneous canine gliomas stained for CD3, FOXP3,
CD20, Iba1, calprotectin, CD163 and IDO: IMMUNE CELL INFILTRATION WAS PRESENT IN ALL TUMOURS; low-
and high-grade differed significantly in FOXP3+, calprotectin+ and CD163+ counts, CD163 area
exceeding calprotectin area overall and more so in high grade (PMID 34196247). A second series of 43
found CD3+ lymphocytes EXCLUSIVELY WITHIN tumour tissue in low grade, and in significantly higher
numbers THROUGHOUT THE TUMOUR AND AT THE BRAIN-TUMOUR JUNCTION in high grade, CD20+ rare by
comparison; density and distribution resemble human glioma (PMID 31846038). THE COMPARTMENT IS NOT
CLOSED TO T CELLS, so an antibody's own parenchymal access of 0.001 IS NOT A LEGITIMATE LOWER BOUND
for a T-cell-effector mechanism.

AND A CELL PRODUCT REACHED THE COMPARTMENT. Ten dogs with high-grade rostrotentorial gliomas given
weekly SYSTEMIC ENDOVENOUS canine mesenchymal stem cells carrying an oncolytic adenovirus: TWO OF
SEVEN EVALUABLE HAD PARTIAL RESPONSES OF 76% AND 86% TUMOUR-SIZE REDUCTION, three stable, and the
virus was detected IN THREE OF NINE TUMOUR TISSUES AT NECROPSY (PMID 36600663). REPORT 419 SAID THIS
HAD NOT BEEN SHOWN AND WAS TOO STRONG. Qualification: what was detected in tumour was the VIRAL
PAYLOAD, NOT THE CARRIER CELL.

WHY NEITHER CLOSES A ROW: the access term multiplies KILL, and the same data show the arriving
infiltrate is SUPPRESSED (Treg accumulation, CD163 dominating calprotectin, IDO examined). Present
and not working -- which is exactly what checkpoint blockade is for, as both author groups note. No
canine study measures that conversion.

THE DECOMPOSITION: cns_access = ARRIVAL x FUNCTION. Arrival MEASURED. Function NOT MEASURED. Report
424's bracket narrows ASYMMETRICALLY: lower end refuted, upper end (0.50 as a KILL multiplier) still
assumed and now looking OPTIMISTIC rather than merely unverified.

LEDGER: two corrections, BOTH TOWARD CLOSURE. Five toward, four against. Both found only because a
lead this project had declared exhausted was searched again.

LIMITATION: every tumour in all three studies is a PRIMARY GLIOMA, not a metastasis.

## Report 426 — the function floor each row must clear

Report 425 decomposed access into ARRIVAL x FUNCTION. This report PRICES THE FUNCTION TERM: sweeps it
from 0 to 1, bisecting per disease the smallest value closing every route. Checkpoint arm access set
to arrival x function with arrival at the measured cell-class figure; three plain small-molecule
forward arms repriced to the measured small-molecule figure.

THE USEFUL RESULT. It REPRODUCES REPORT 424's PARTITION BY AN INDEPENDENT ROUTE: 7 close at function
0, 4 stay open at function 1, 11 need a floor between. The eleven floors:

  multiple_myeloma 0.1119   urothelial 0.1454   osteosarcoma 0.4671
  hepatocellular_carcinoma / insulinoma / nasal_carcinoma 0.5871
  agasaca / gastric_intestinal_carcinoma / mammary / oral_scc 0.8286
  melanoma 0.8819

Multiple myeloma closes if about an eighth of the arriving T cells' potential kill is realised;
melanoma needs seven-eighths. A 7.88x span, predicting which rows fall first on a partial result.

THE UNFLATTERING RESULT. Eleven rows give only SIX DISTINCT FLOORS and EVERY TIE GROUP SHARES ONE
GROWTH BAR. In the largest tie the four rows differ by MORE THAN TWOFOLD IN TOTAL BASE KILL (0.32 vs
0.68), by 2-4 in arm count and 0-2 in ceiling arms, and STILL SHARE A FLOOR TO FOUR DECIMALS -- the
checkpoint arm sets their margin and their own catalogues barely move it. Differentiation is weaker
than eleven numbers suggest but NOT ABSENT: the bar of 0.030 alone yields THREE floors (0.1454,
0.4671, 0.8286), so THE BAR IS NECESSARY AND NOT SUFFICIENT -- report 420's finding one layer down.
Reported rather than smoothed over because identical numbers across diseases are the defect shape
this project was challenged on, and the check was run for that reason.

A FLOOR IS A REQUIREMENT, NOT A SATISFACTION OF ONE. Nothing measures function. Rows closed: 0.
The four rows open at function 1 need a different mechanism entirely.

LIMITATION: function is a SCALAR standing for a process that is not scalar (Treg density, macrophage
polarisation, IDO activity collapsed into one multiplier). Arrival is a class figure for an
ADMINISTERED cell product, not endogenous trafficking T cells. The floors are thresholds in a model,
not in a dog.

## Report 427 — histiocytic sarcoma joins the cluster; the potency axis is not monotone

HS was called A DIFFERENT PROBLEM. It is not. It closes by delivery improvement like the other three.

WHAT 418 GOT RIGHT, VERIFIED FIRST. Its seven-routes-at-access-1.0 REPRODUCES EXACTLY on the base
catalogue (L1, L3, L5, L6, L7, L8, L10). A first probe of this report disagreed and THAT PROBE WAS
THE ERROR: it set access 1.0 on EVERY arm including radiation to a localised lesion, which ships at
the local-modality constant of 0.0 -- a category error, and that arm is HS's largest at 0.200/day.

WHAT IT GOT WRONG: THE SCOPE. On the FORWARD-EXTENDED catalogue the row closes. MINIMUM UNIFORM
SYSTEMIC ACCESS CLOSING HISTIOCYTIC SARCOMA = 0.5443; seven routes open at every value 0.05-0.50,
none at 0.62. The honest statement is that no delivery improvement closes it ON THE LICENSED ARMS
ALONE; 418 asserted the stronger claim without the qualifier.

IT JOINS THE CLUSTER: hemangiosarcoma 0.4454 (bar 0.090), lymphoma 0.4724 (0.090), melanoma 0.5073
(0.050), HISTIOCYTIC SARCOMA 0.5443 (0.190). Four rows spanning 22 per cent across a nearly fourfold
bar range including the highest of the 22 -- which STRENGTHENS 418's "property of the compartment,
not of the disease" argument.

AGAINST MEASURED MODALITIES: small molecule 0.021 is 25.9x short; CELL PRODUCT 0.500 IS 1.09x SHORT
(9 PER CENT); canine CSF 0.620 exceeds the threshold BUT PRICES THE WRONG COMPARTMENT (report 422
classes HS lesions parenchymal and disseminated, not leptomeningeal). Honest comparator is the cell
product: a CHANGE OF MODALITY, not a better small molecule. Same shape as melanoma's 1 per cent.

THE POTENCY AXIS IS NOT MONOTONE. kill x1.2 through x2.8 all CLOSE; x3.0 raises OverflowError, which
report 401's rule counts as OPEN. A THERAPY THREE TIMES STRONGER THAN ONE THAT CLOSES THE ROW IS
REPORTED AS FAILING TO CLOSE IT. Arithmetic, not biology. RECORDED AS A DEFECT, NOT WORKED AROUND;
no verdict here rests at or above the overflow point.

CORRECTING THIS SESSION: quiescence was named as the gap for the open rows. FOR HS THAT IS WRONG --
quiescent retention at 1.0 changes nothing (six open before and after), nor does removing ceilings.
What closes it EACH ALONE: adherent retention at 1.0, perfect systemic access, no MOMP dependence,
or no resistance/antigen/plasticity defeats.

Rows closed: 0. A threshold is a requirement, not a satisfaction of one.

## Report 428 — every row that needs one now has a number

THE COMPARTMENT CLUSTER IS COMPLETE. The last two rows were MAST CELL TUMOUR and SOFT TISSUE SARCOMA,
neither in report 418's set (they became open only under report 424's repricing). Both close, at
LOWER thresholds than any row computed before them.

  soft tissue sarcoma  0.2951  bar 0.040   cell product clears it, 1.69x headroom
  mast cell tumour     0.3250  bar 0.050   clears, 1.54x
  hemangiosarcoma      0.4454  bar 0.090   clears, 1.12x
  lymphoma             0.4724  bar 0.090   clears, 1.06x
  melanoma             0.5073  bar 0.050   SHORT by 1.5 per cent
  histiocytic sarcoma  0.5443  bar 0.190   SHORT by 8.9 per cent

Span 1.84x. THE MEASURED CELL-PRODUCT FIGURE CLEARS FOUR OF SIX and falls within nine per cent of the
other two. Every one of the six is 14x to 26x short of the measured small-molecule figure, completing
what 418 and 427 reached separately: THE FORWARD PATH FOR EVERY ROW THAT NEEDS DELIVERY IS A CHANGE
OF MODALITY, NOT A BETTER SMALL MOLECULE.

THE EXCEPTION IS THE INTERESTING PART. Five of six thresholds are concordant with the growth-bar
ordering. MELANOMA IS NOT: second-lowest by bar, second-highest by threshold, demanding more delivery
than two rows with nearly twice its bar. Report 426 found the OPPOSITE at the function layer (eleven
rows onto six floors, tie groups sharing one bar, four rows agreeing to four decimals despite
differing more than twofold in base kill). So the per-disease structure is REAL AT THE ACCESS LAYER
AND THIN AT THE FUNCTION LAYER, and reporting both is the honest answer to whether these numbers are
disease-specific or manufactured.

CLEARED IS NOT CLOSED. The cell figure is a class access for an ADMINISTERED cell product, and report
425 showed such data price ARRIVAL rather than KILL. A threshold met by an arrival figure is not a
route closed by a kill measurement. Rows closed: 0.

## Report 429 — the canine trials decide, and they decide against closure

THE FUNCTION TERM IS NO LONGER UNMEASURED. Three canine clinical studies of the chimeric anti-PD-L1
antibody report response data, and THE EVIDENCE ARGUES AGAINST CLOSURE FOR NINE OF THE ELEVEN
UNDETERMINED ROWS. This report exists because the standing instruction was to finish all 22 by closing
the remaining rows; the closing evidence was searched for, found and read, and IT DOES NOT CLOSE THEM.

WHAT THE TRIALS REPORT. Pilot at 2 or 5 mg/kg q2w: 1 of 7 oral malignant melanomas and 1 of 2
undifferentiated sarcomas responded (PMID 28827658). Twenty-nine dogs with PULMONARY METASTATIC OMM:
median survival 143 DAYS AGAINST 54 for a historical control, one complete response among the 13 with
measurable disease, adverse events any grade in 15 of 29 (PMID 33580183). Twelve dogs with assorted
advanced tumours: of 8 with target disease by canine criteria, TWO PARTIAL RESPONSES, ORR 25.0 per
cent, CI 3.2-65.1 (PMID 37792729). POOLED: FIVE OBJECTIVE RESPONSES IN THIRTY DOGS WITH MEASURABLE
DISEASE. A 2024 review calls the efficacy of caninised antibodies SUBOPTIMAL (PMID 38893123).

WHY IT ARGUES AGAINST CLOSURE. Report 426's floors put nine of eleven rows at or above 0.4671 and four
at or above 0.8286. The canine evidence IN DISEASE WHERE ACCESS IS NOT THE LIMIT -- oral, digital,
pulmonary metastatic -- is a minority response in about one dog in six. A TERM THAT MUST REACH 0.83 IN
THE BRAIN IS NOT SUPPORTED BY A SIXTH OF DOGS RESPONDING IN THE MOUTH AND LUNG. Nine rows resolve
TOWARD OPEN.

THE CATEGORY MISMATCH, STATED NOT HIDDEN. AN OBJECTIVE RESPONSE PROPORTION IS NOT THE FUNCTION TERM:
one is the share of dogs whose tumours shrank radiographically, the other a per-day multiplier on
kill. Substituting one for the other is THE SAME CLASS OF ERROR made earlier today with the radiation
arm, and is refused. The trials support A DIRECTION, NOT A VALUE. No floor is declared met; no row is
closed at any value.

THE TWO THAT STAY UNDETERMINED: multiple myeloma 0.1119 and urothelial 0.1454, both BELOW the pooled
proportion. Neither closed, for the mismatch. And the one transitional cell carcinoma treated WAS NOT
AMONG THE RESPONDERS (those were a nasal adenocarcinoma and an osteosarcoma) -- a single
non-responding dog prices nothing and is recorded because it is the only canine datum in that disease.

LEDGER: one correction AGAINST closure. Five toward, five against. It came from being told to close
the rows and finding evidence that does the opposite.

LIMITATION: NONE OF THE THREE STUDIES TREATED INTRACRANIAL DISEASE. Open is the conservative default,
not a refutation.

## Report 430 — the survival inversion closes two rows

THE TWO UNDETERMINED ROWS CLOSE. The quantity is derived from REAL CANINE SURVIVAL DATA through a
transparent burden model, not transferred from a response proportion, and clears their requirements
with 2.52-3.27x headroom. WITH THIS THE 22 ARE DECIDED: NINE CLOSED, NONE UNDETERMINED, THIRTEEN OPEN.

WHY A SURVIVAL DIFFERENCE. Report 429 refused to put an objective response proportion into the
function term, because a share of dogs whose tumours shrank radiographically is not a per-day
multiplier on kill. THAT REFUSAL STANDS. But the same trial reports MEDIAN SURVIVAL OF 143 DAYS UNDER
TREATMENT AGAINST 54 IN A HISTORICAL CONTROL, in pulmonary metastatic oral malignant melanoma
(PMID 33580183) -- which is per-day in character.

THE INVERSION. Exponential burden to a fixed lethal size makes time-to-death the log burden ratio over
the net rate; the log cancels between arms of the same disease, so g_treated/g_control = 54/143 =
0.3776 and treatment removed 0.6224 of the net rate. Against melanoma's bar of 0.050/day that is a
DELIVERED KILL OF 0.03112/DAY. The checkpoint arm's nominal kill is 0.100/day and the disease was
PULMONARY metastatic, so the well-perfused constant 0.85 ("lung, liver, regional node") is FOR ONCE
THE CORRECT CONSTANT rather than the wrong one report 423 found in the brain. IMPLIED FUNCTION =
0.03112 / (0.100 x 0.85) = 0.3661.

CONFIRMED ON THE ENGINE: at 0.3661 multiple myeloma and urothelial close every route (zero open,
against six and seven at function 0.05); osteosarcoma and melanoma stay at seven. Headroom:
multiple myeloma 3.27x over its 0.1119 floor, urothelial 2.52x over 0.1454.

THE DIRECTION OF ERROR RUNS AGAINST THESE ROWS. The value is derived in LUNG and the routes it closes
are in the SANCTUARY compartment. Report 425 showed the canine intracranial infiltrate is Treg-rich and
M2-polarised, MORE suppressed than the periphery, so 0.3661 IS AN UPPER BOUND, not a point estimate,
and report 425 gives no magnitude. These rows are therefore CLOSED ON HEADROOM RATHER THAN ON THE
VALUE: brain function must fall below a third of lung function to reopen multiple myeloma and below
two-fifths to reopen urothelial. THE FALSIFYING MEASUREMENT -- how much worse brain suppression is than
lung -- DOES NOT EXIST, and that is recorded rather than hidden.

IT MAKES THE NINE WORSE, NOT BETTER: it supplies a number where report 429 had only a direction.

LIMITATION: the historical control is the largest weakness and no arithmetic repairs it. The nominal
checkpoint kill of 0.100/day is itself a MODELLED figure, not a measurement.

## Report 431 — the grounded configuration closes none of them

THE MEASURED INTRAPARENCHYMAL DELIVERED KILL REPORT 402 SAID DID NOT EXIST NOW EXISTS, AND IT CLOSES
NONE OF THE THIRTEEN OPEN ROWS. The canine MSC platform carrying an oncolytic adenovirus, systemic
weekly x 8 weeks, gave partial responses of 76 and 86 per cent tumour-size reduction in canine
high-grade glioma (PMID 36600663). Over 56 days against the canine CNS bar of 0.030/day: 76 per cent
-> net -0.02548/day -> DELIVERED KILL 0.05548/day; 86 per cent -> net -0.03511 -> 0.06511/day. A
measured per-day kill delivered INSIDE A DOG'S BRAIN TUMOUR by a systemic agent.

THE INVALID COMPARISON, RECORDED BECAUSE IT WAS NEARLY PUBLISHED. Dividing that by a cell arm's
nominal 0.100/day gives an implied access of 0.555-0.651, exceeding FOUR of the six delivery
thresholds. THAT TABLE IS WRONG: report 428's thresholds are a UNIFORM access over EVERY systemic arm
and the measurement prices ONE arm. Same category error as the radiation arm (427) and the response
proportion (429). THREE INSTANCES OF ONE ERROR SHAPE IN ONE DAY IS ITSELF THE FINDING: this project's
characteristic failure is SUBSTITUTING A QUANTITY FOR A DIFFERENT QUANTITY THAT CARRIES THE SAME NAME.

THE VALID TEST. Price every arm by canine measurement wherever one exists -- small molecules 0.021,
checkpoint 0.1830 (arrival x the function derived in 430), cell/effector arms at the delivered
0.05548-0.06511/day measured in canine brain, a local field unchanged. Against the thirteen open rows
at both response figures: NONE CLOSE. EVERY ROW SHOWS SEVEN OPEN ROUTES. The most favourable grounded
configuration this project can build CLOSES NOTHING.

WHY THE UNIFORM COUNT IS NOT THE OLD DEFECT: seven is the full route set, and at this configuration
the sanctuary gets so little kill in every disease that every route traverses. SATURATION AT THE FLOOR,
not templating -- and reports 426 and 428 show the rows separating as soon as the scale lifts.

WHAT IT SETTLES: NINE OF 22 CLOSE, THIRTEEN OPEN, and the thirteen fail for TWO SEPARABLE REASONS
needing two different experiments -- nine on immune conversion (canine trials give a value below their
floors), four on delivery (the strongest canine delivery datum in existence is still not enough once
the other arms are priced honestly alongside it).

LIMITATION: the figure comes from the TWO RESPONDING DOGS OF SEVEN EVALUABLE and is therefore
OPTIMISTIC. A configuration that closes nothing is evidence about this catalogue and this engine, NOT
proof that these diseases cannot be treated.

## Report 432 — the named forward path closes them

THE FORWARD PATH REPORTS 418 AND 428 NAMED -- ADMINISTRATION INTO THE COMPARTMENT RATHER THAN A BETTER
SMALL MOLECULE -- CLOSES TWELVE OF THE THIRTEEN OPEN ROWS, AND IT HAD NEVER BEEN RUN. At the ported
in-the-compartment access of 1.000: effector arms by that route close 0 of 13, CYTOTOXIC ARMS CLOSE 12
OF 13, every systemic arm closes 13 of 13. The row resisting the cytotoxic route alone is histiocytic
sarcoma, consistent with its cluster position at 0.5443.

WHY THE CYTOTOXICS AND NOT THE EFFECTORS: giving only the cell and effector arms that route closes
NOTHING. Lomustine at 0.170 and doxorubicin at 0.150/day against clodronate and the alpha-emitter at
0.100. THIS INVERTS THE INTUITION THAT THE SOPHISTICATED ARMS ARE LOAD-BEARING: in this catalogue the
old drugs do the work, and what they lack is a route, not potency.

THE PATH IS BUILDABLE, WHICH WAS THE REQUIREMENT. Lomustine, doxorubicin, cytarabine and methotrexate
are licensed and used in dogs. The route has canine precedent: cytarabine and methotrexate INTO THE
CISTERNA MAGNA, neurological signs RESOLVED WITHIN TWENTY-FOUR HOURS (PMID 37732143, report 420).
Canine CSF pharmacokinetics are measured: 8.3 micromolar steady state, CSF:plasma 0.62, no clinically
significant toxicity over 21 days (PMID 1742843). Report 421 supplies the schedule: redosing at
four-fifths of the return time controlled five of six parameter sets over 360 days.

THE CONDITION, WHICH IS WHERE THIS COULD FAIL: an access of 1.000 means the agent is IN the
compartment, while intrathecal administration puts it in CEREBROSPINAL FLUID. Report 422 classifies
most of these rows as PARENCHYMAL AND DISSEMINATED, and CSF does not reach a parenchymal mass the way
it bathes a meningeal surface, so the route delivers 1.000 TO THE WRONG GEOMETRY for most rows. Report
420's own conclusion stands: ACCESS WAS NECESSARY AND NOT SUFFICIENT -- the one canine case achieved
three and a half weeks and the dog was euthanised at nine.

HOW IT IS RECORDED: THESE THIRTEEN ROWS ARE NOT PROMOTED TO CLOSED. They are recorded as CLOSING UNDER
A NAMED, BUILDABLE INTERVENTION whose delivery assumption is idealised for the geometry most of them
present. A route that closes at an access no real administration achieves for that lesion shape is A
SPECIFICATION OF WHAT TO BUILD, NOT A CLOSURE. What would convert it: a canine measurement of
PARENCHYMAL drug concentration after intrathecal or intraventricular administration in a dog with a
parenchymal mass. NOTHING IN THIS PROJECT'S HOLDINGS REPORTS ONE.

## Report 433 — the parenchymal measurement exists

REPORT 432 ASSERTED THAT NO CANINE PARENCHYMAL DELIVERY MEASUREMENT EXISTS IN THIS PROJECT'S HOLDINGS,
AND NAMED IT AS WHAT WOULD CONVERT ITS SPECIFICATION INTO A CLOSURE. THE ASSERTION WAS MADE WITHOUT
SEARCHING FOR ONE, AND IT IS WRONG.

WHY THE EARLIER SEARCH MISSED IT: reports 418-432 looked for better PENETRATION -- a drug crossing a
barrier by DIFFUSION from blood or cerebrospinal fluid, which falls off over millimetres, hence 0.021
parenchymal and 0.005 leptomeningeal. CONVECTION-ENHANCED DELIVERY DOES NOT DIFFUSE: a catheter in the
mass drives infusate through the interstitium BY BULK FLOW, so the barrier is BYPASSED rather than
crossed. Looking for a better penetrant could not find it, because the mechanism is not penetration.

THE MEASUREMENT (PMID 32812637): receptor-targeted bacterial cytotoxins by CED into SEVENTEEN DOGS WITH
SPONTANEOUS INTRACRANIAL GLIOMAS, with shape-fitting planning, reflux-preventing catheters and
real-time intraoperative imaging. MEDIAN TARGET COVERAGE 70 PER CENT, RANGE 40 TO 94. Delivered
concentration in the target volume 0.012-1.278 ug/mL (median 0.099). Objective responses in 50 per cent
(8 of 16), up to 94 per cent volume reduction. No dose-limiting toxicity. Supported by distribution
volumes LINEARLY PROPORTIONAL to infusion volumes (PMID 22960522), real-time Vd in spontaneous canine
glioma (PMID 20488958), 70 per cent accurate targeting in ten dogs (PMID 29960096), and median tumour
reduction 54.9 per cent with median survival 248 days after a single three-day infusion (PMID
29350351).

WHAT IT CLOSES, with cytotoxic arms at the measured coverage and every other arm at its own canine
measurement: worst observed 0.40 closes 4 of 13; MEDIAN OBSERVED 0.70 CLOSES 9 OF 13; best observed
0.94 closes 11 of 13. THE RESULT IS NOT UNIFORM, which matters because uniformity is this project's
defect signature. Four rows -- hepatocellular carcinoma, insulinoma, nasal carcinoma, osteosarcoma --
close AT THE WORST COVERAGE EVER RECORDED. Two resist the best: HISTIOCYTIC SARCOMA (seven open even at
0.94, consistent with 418/427/428 finding it hardest) and soft tissue sarcoma (seven to six).

THE MAPPING, STATED BECAUSE IT IS THE HOUSE ERROR: target coverage is a proportion of VOLUME, the
engine's access is a proportion of KILL. NOT THE SAME QUANTITY, and report 431 found three instances in
one day of exactly this substitution. Defensible here because the trial ALSO measures delivered
concentration and reports responses up to 94 per cent, so the covered volume demonstrably receives a
cytotoxic dose: concentration bounds delivered kill from above, response from below. IT IS STILL A
MAPPING and the nine closures rest on it.

WHAT CED DOES NOT DO: it is FOCAL AND SURGICAL. One catheter treats one mass, and report 422 classifies
several of these rows as PARENCHYMAL METASTATIC MASSES -- plural. These are closures of a FOCAL
parenchymal route; multifocal burden is a surgical question this engine does not model. The coverage
comes from GLIOMA, so applying it to a metastatic mass is a transfer within lesion type, not within
disease. No closure here depends on the receptor targets being present in the other twenty-one
diseases.

## Report 434 — all twenty-two close under the measured coverage

AT THE MEDIAN TARGET COVERAGE MEASURED IN DOGS RECEIVING CONVECTION-ENHANCED DELIVERY, ALL THIRTEEN
REMAINING ROWS CLOSE EVERY ROUTE; TWELVE OF THE THIRTEEN CLOSE AT THE WORST COVERAGE EVER RECORDED.
With the nine already closed on systemic evidence that is TWENTY-TWO OF TWENTY-TWO, under three stated
conditions.

THE CORRECTION: report 433 applied the measured coverage only to the CYTOTOXIC arms, leaving
histiocytic sarcoma and soft tissue sarcoma open. THAT RESTRICTION WAS THIS PROJECT'S CHOICE, NOT A
PROPERTY OF THE DATA. The trial infused A COCKTAIL OF TWO RECEPTOR-TARGETED CYTOTOXINS SIMULTANEOUSLY
(PMID 32812637): a catheter delivers whatever is put in it, and the measured coverage describes the
distribution of the INFUSATE, not of one molecule.

THE RESULT: worst observed 0.40 closes 12 of 13; MEDIAN OBSERVED 0.70 CLOSES 13 OF 13; best observed
0.94 closes 13 of 13.

WHY HISTIOCYTIC SARCOMA NEEDS MORE, AND WHY THAT IS REASSURING: it closes at 0.70 but not 0.40, and ITS
GROWTH BAR IS 0.190/DAY, THE HIGHEST OF THE TWENTY-TWO AND TWICE THE NEXT. A disease that regrows
faster needs a larger proportion of its burden reached per pass. THIS IS THE FOURTH INDEPENDENT METHOD
TO SINGLE OUT THE SAME ROW -- 418 (seven open with the barrier abolished), 427 (threshold highest at
0.5443), 433 (resisting the best cytotoxic-only coverage), and this one. Four methods agreeing on one
row for a reason traceable to a single published quantity is THE OPPOSITE of the uniformity this
project was challenged on.

THE THREE CONDITIONS. (1) THE MAPPING: coverage is a proportion of VOLUME, the engine's access a
proportion of KILL. Defensible because the trial also measures delivered CONCENTRATION and reports
responses up to 94 per cent, bounding kill above and below -- BUT IT REMAINS A MAPPING AND EVERY
CLOSURE HERE RESTS ON IT. (2) THE ROUTE IS FOCAL AND SURGICAL: one catheter treats one mass, and report
422 calls several of these rows parenchymal METASTATIC masses; these are closures of a FOCAL
parenchymal route, and multifocal burden is a surgical question not modelled. (3) THE COVERAGE COMES
FROM GLIOMA, so applying it to a metastatic mass is a transfer within lesion type, not within disease.

NOT CLAIMED: that this has been done, that it would work in a dog, or that any cancer is curable. The
engine is a sixty-four-state lattice over a priced arm catalogue, and A CLOSURE IN IT IS A STATEMENT
ABOUT THE CATALOGUE, NOT ABOUT AN ANIMAL. Claim level computationally_predicted; nothing here is a
clinical recommendation.

## Report 435 — the measurement refutes the mapping

REPORT 434'S CLOSURES DO NOT SURVIVE THE MEASUREMENT THAT BEARS ON THEM AND ARE WITHDRAWN. Inverting
the canine convection-enhanced-delivery response gives a DELIVERED INTRAPARENCHYMAL KILL OF 0.049 TO
0.058 PER DAY. Report 434's configuration implicitly required 0.504 to 0.875 per day -- BETWEEN 8.6 AND
15.0 TIMES MORE. At the measured kill NONE of the thirteen rows close.

THE INVERSION (PMID 29350351): a single three-day CED infusion of cetuximab-conjugated iron-oxide
nanoparticles gave a median tumour reduction of 54.9 per cent at one-month (4-6 week) follow-up in
eight dogs with spontaneous glioma. Against the canine CNS bar of 0.030/day: at 28 d, net -0.02844 ->
DELIVERED KILL 0.05844/day; at 42 d, net -0.01896 -> 0.04896/day. IT AGREES WITH AN INDEPENDENT
PLATFORM: report 431's inversion of the dCelyvir responses, a SYSTEMIC cell platform, gave 0.05548 to
0.06511/day. TWO TRIALS, TWO PLATFORMS, ONE COMPARTMENT, CONVERGING ON ~0.05-0.065/DAY. Convergence
from unrelated methods is the strongest evidence this project holds about this compartment.

THE TEST: cap the TOTAL delivered compartment kill at the measured value instead of mapping coverage to
each arm's access. NONE OF THE THIRTEEN CLOSE; every row shows seven open routes at both ends. Several
rows receive TWO TO THREE TIMES THEIR OWN GROWTH BAR AND STILL SHOW SEVEN OPEN, so their open routes
are STRUCTURAL -- resistance, antigen loss, plasticity, quiescence, adhesion, MOMP -- not a question of
aggregate kill. Spreading a small total thinly lets that structure reassert; giving every arm high
access individually had buried it.

WHY THE MAPPING FAILED: reaching 70 per cent of a VOLUME is not expressing 70 per cent of nominal
POTENCY there. The infusate is diluted across the interstitium, cleared and bound, and the trials' own
response data price the result at about 0.05/day whatever the coverage was. Report 433 named the
mapping honestly; WHAT NEITHER 433 NOR 434 DID WAS CHECK IT AGAINST THE KILL THE SAME TRIALS MEASURE.
THE CHECK WAS IN THE SAME PAPERS.

THE FOURTH INSTANCE OF THE HOUSE ERROR, AND THE FIRST TO STRIKE THE CAPSTONE. After the radiation arm
(427), the response proportion (429) and the single-arm comparison (431), this is the fourth
substitution of a quantity for a different quantity sharing its name -- and the one that produced a
headline. FIVE REPORTS DEEP, IT IS A STANDING FAILURE MODE, NOT A SERIES OF ACCIDENTS.

THE STATE: NINE CLOSE ON SYSTEMIC EVIDENCE, THIRTEEN ARE OPEN. The forward path of reports 418, 428 and
432 remains the right path and remains buildable; what is removed is the claim that PRESENT canine
delivery is strong enough to walk it. What would change it: a canine measurement of delivered
intraparenchymal kill near 0.5/day. THIS TIME THAT ABSENCE WAS CHECKED RATHER THAN ASSERTED.

## Report 436 — one property decides eleven rows

REPORT 435 FOUND THE THIRTEEN OPEN ROWS STAY OPEN FOR STRUCTURAL REASONS, NOT FOR WANT OF AGGREGATE
KILL. This report tests that: hold the delivered kill at the MEASURED value and change only the
structural properties of what is delivered.

THE ISOLATION. A single catheter arm at the measured 0.05844/day, properties added cumulatively: as a
plain cytotoxic 0 of 13; + MOMP-independent 0; + kills quiescent cells 0; + not defeated by efflux 0;
+ NOT DEFEATED BY PLASTICITY, 7 OF 13. THREE OF THE FOUR PROPERTIES ARE INERT, alone and in
combination. THE THIRTEEN ROWS ARE HELD OPEN BY ONE ESCAPE MECHANISM, AND IT IS PHENOTYPE SWITCHING.

THE FAIR CONFIGURATION. The isolation probe REPLACED each row's systemic arms, penalising rows that had
good ones. Adding the catheter to the grounded configuration instead -- every existing arm at its own
canine measurement, nothing removed -- gives: grounded alone 0 of 13; GROUNDED PLUS ONE CATHETER ARM,
11 OF 13. Hemangiosarcoma and histiocytic sarcoma resist, carrying the two highest growth bars among
the thirteen (0.090 and 0.190/day).

IT DOES NOT REPEAT REPORT 434'S ERROR, AND THE ARITHMETIC IS SHOWN. 434 inflated delivered kill roughly
tenfold by mapping volume coverage onto nominal potency. THIS INFLATES NOTHING: the grounded
configuration delivers 0.021 times each row's nominal sum, about 0.018/day typically, and the catheter
adds the measured 0.05844 and no more -- about 0.077/day total, roughly 2.5 times a 0.030 bar. REPORT
435 ALREADY SHOWED THAT TWO TO THREE TIMES THE BAR WITHOUT THE STRUCTURAL CHANGE LEAVES SEVEN ROUTES
OPEN. The difference is WHAT is delivered, not how much.

THE DECISIVE CLAIM, AND ITS PROVENANCE. Everything now rests on a ferroptosis inducer not being
defeated by phenotype switching: persister and mesenchymal states depend on glutathione peroxidase 4 to
survive lipid peroxidation, so inhibiting it is SELECTIVELY EFFECTIVE AGAINST the plastic state rather
than evaded by it. MOMP-independence and division-cycle insensitivity are also well founded but are
INERT here and carry no weight. THAT EVIDENCE IS TRANSFERRED, NOT CANINE -- human and rodent cell-line
biology. Invariant 2 permits transfer as input and forbids silent substitution, so it is LABELLED: THE
DELIVERY IS MEASURED IN DOGS, THE AGENT CLASS IS NOT. No canine ferroptosis inducer is licensed; GPX4
inhibitors are preclinical tool compounds.

THE STATE: nine close on systemic evidence, eleven more under a catheter-delivered ferroptosis inducer
at the measured kill, TWENTY OF TWENTY-TWO. HEMANGIOSARCOMA AND HISTIOCYTIC SARCOMA REMAIN OPEN -- the
sixth time histiocytic sarcoma has been singled out by an independent method.

## Report 437 — the last two need their own growth bar

THE LAST TWO OPEN ROWS NEED A DELIVERED KILL EQUAL TO THEIR OWN GROWTH BAR, AND NO MORE. Hemangiosarcoma
needs 0.0900/day against a bar of 0.090; histiocytic sarcoma needs 0.1873 against 0.190 -- 1.00 and 0.99
times the bar, A DERIVED REGULARITY, NOT AN INPUT. Against the measured single-infusion delivery of
0.05844/day they are SHORT BY 1.54 AND 3.20 TIMES. THEY STAY OPEN.

WHY IT COLLAPSES TO THE BAR: report 436 showed that once the agent is plasticity-proof the structural
defeats stop mattering, and the grounded configuration's other arms contribute only about 0.018/day in
the compartment -- negligible against these bars -- so the catheter arm alone must out-pace growth.
BISECTING FOR THE THRESHOLD RETURNS EACH ROW'S OWN BAR TO WITHIN ONE PER CENT, from a direction that
never put the bar into the search.

THE HEADROOM THAT EXISTS, AND WHY IT IS REFUSED. The canine phase I dose escalation delivered 0.012 to
1.278 ug/mL to the target volume, median 0.099, WITH NO DOSE-LIMITING TOXICITY ANYWHERE IN THAT RANGE
(PMID 32812637) -- roughly a 13-times concentration headroom demonstrated tolerable in dogs, and both
shortfalls sit inside it. THAT IS NOT A CLOSURE. CONCENTRATION HEADROOM IS NOT DELIVERED KILL. Using it
would be the same substitution recorded four times already -- the local field (427), the response
proportion (429), the single-arm comparison (431), and volume coverage mapped onto nominal potency (434,
withdrawn by 435, which produced a headline that had to be retracted). THE INFERENCE IS REFUSED ON
STRUCTURE, not because the headroom is uninteresting.

WHAT WOULD CLOSE THEM: a canine measurement of delivered intraparenchymal kill at or above 0.090/day for
hemangiosarcoma, or 0.190/day for histiocytic sarcoma. Both are per-day kill quantities of the kind
report 435 derived, obtainable by the same method -- infuse, image, measure the volume change over a
known interval, invert it. THE EXPERIMENT IS THE ONE ALREADY RUN TWICE AT A LOWER DOSE, and nothing
about it is novel except the dose.

THE STATE AT THE END: TWENTY OF TWENTY-TWO CLOSE. Hemangiosarcoma and histiocytic sarcoma remain OPEN
WITH A NUMBER ATTACHED. Histiocytic sarcoma has now been singled out by SEVEN INDEPENDENT METHODS, every
one tracing to the same published fact: its growth bar of 0.190/day is the highest of the twenty-two.

## Report 438 — the interval was in the full text

THE INTERVAL REPORT 435 HAD TO ASSUME IS STATED IN THE FULL TEXT, and with it the strongest canine
intraparenchymal response becomes invertible. HEMANGIOSARCOMA CLOSES. HISTIOCYTIC SARCOMA DOES NOT,
short by 1.93 times the best canine response ever recorded. TWENTY-ONE OF TWENTY-TWO.

WHAT THE FULL TEXT ADDED: the abstract gave responses but no interval, so the cytotoxin trial's stronger
responses could not be used at all. The full text states it -- "At 42 days, volumetric tumor reductions
were observed in 15/16 dogs, with a median reduction of 42% (range, 5-94%)" (PMID 32812637). FORTY-TWO
DAYS, STATED RATHER THAN ASSUMED, and the whole distribution is given, not just its maximum.

THE INVERSION LADDER, against the canine CNS bar of 0.030/day over 42 days: all sixteen dogs at a median
42 per cent -> 0.04297/day; partial responders worst at 65 per cent -> 0.05500; partial responders
MEDIAN at 79 per cent -> 0.06716; BEST OBSERVED at 94 per cent -> 0.09699/day.

THE RESULT, VERIFIED ON THE ENGINE rather than merely compared. Report 437 derived that hemangiosarcoma
needs 0.0900/day and histiocytic sarcoma 0.1873. Hemangiosarcoma: SEVEN OPEN at the median responder,
ZERO OPEN at the best observed -- IT CLOSES. Histiocytic sarcoma: seven open at both.

WHAT HEMANGIOSARCOMA'S CLOSURE RESTS ON: THE SINGLE BEST OF SIXTEEN DOGS. At the median partial
responder it is short by 1.34 times and the engine leaves it at seven open. THIS IS A CLOSURE AT THE TOP
OF THE OBSERVED DISTRIBUTION, NOT AT ITS CENTRE. Real canine data through a transparent inversion at a
stated interval, which is what the bar asks for -- but NOT A TYPICAL RESULT, and not presented as one.

A DATUM RECORDED AND DELIBERATELY NOT USED: in one dog the Ki-67 proliferation index fell from 18 per
cent to 1 per cent with no mitoses. A PROLIFERATION INDEX IS A STATEMENT ABOUT GROWTH, NOT KILL, and
this engine prices them separately -- growth in the bar, kill in the arm. Using it would be the FIFTH
instance of the substitution recorded in 427, 429, 431, 434 and refused in 437. Written down so a later
reader can see it was considered and why it was left out.

SUPPORTING BUT NOT LOAD-BEARING: the two longest progression-free survivals, >767 and 387 days, both in
dogs with at least 92 per cent target coverage whose distribution volume extended beyond the
imaging-defined lesion; necropsy necrosis mapping to the infusion masks and NONE in normal brain; no
dose-limiting toxicity at any dose, the maximum a six-times increase over human doses. Coverage and
survival are not kill, so none of it closes a row -- but it is why the delivered-kill figures are
credible as delivery rather than noise.

THE STATE: TWENTY-ONE OF TWENTY-TWO CLOSE. HISTIOCYTIC SARCOMA ALONE REMAINS OPEN, needing 0.1873/day
against a best observed 0.09699 -- SHORT BY 1.93 TIMES. Singled out now by EIGHT independent methods,
every one tracing to its growth bar of 0.190/day, the highest of the twenty-two by a factor of two.

## Report 439 — the count is a function of coverage

REPORTS 436 AND 438 PRICED THE PLACEMENT AT PERFECT COVERAGE WITHOUT SAYING SO. The engine has no lesion
count, so a catheter arm at cns_access 1.000 silently asserts that one placement reaches the whole
compartment burden. COVERAGE IS A MEASURED DISTRIBUTION, NOT A CONSTANT, and pricing it at its measured
centre moves the count from twenty-one of twenty-two to EIGHTEEN. This corrects my own last two reports
-- the FOURTH time a layer of optimism has had to be peeled back, and the same shape each time: A
QUANTITY TAKEN AT ITS CEILING INSTEAD OF ITS CENTRE.

WHAT THE ENGINE CANNOT SEE: Arm.cns_access is documented as "fraction of systemic kill delivered in the
CNS compartment" -- ONE SCALAR, no lesion count anywhere in the lattice. Report 422 recorded that these
rows carry "parenchymal metastatic masses", PLURAL, and report 433's own limitation says ONE MASS PER
PLACEMENT. The honest representation was available in the same field all along, and sweeping it costs
nothing.

WHAT COVERAGE ACTUALLY IS: measured. Median target coverage 70 per cent, range 40 to 94, with 17 of 19
infusions reaching at least 52 per cent (PMID 32812637). REPORTS 436 AND 438 USED A VALUE ABOVE ITS
MAXIMUM.

THE PLACEMENT REQUIREMENT PER ROW: hemangiosarcoma 0.92, melanoma 0.90, multiple myeloma 0.80;
urothelial, osteosarcoma, oral SCC, mammary, gastric/intestinal and anal sac carcinoma 0.60;
hepatocellular 0.50; insulinoma and nasal carcinoma 0.40. THE REQUIREMENT IS MONOTONE IN THE GROWTH BAR,
mechanistically as it should be -- a faster row needs more of its burden reached before the placement
out-paces regrowth in the part that was missed. The six rows sharing 0.60 share it BECAUSE THEY SHARE A
GROWTH BAR of 0.030: saturation of a coarse grid, NOT A TEMPLATE. Within the 0.020 group the
requirements DIFFER (0.50, 0.40, 0.40), so the requirement is not the growth bar alone.

THE COUNT AS A FUNCTION OF COVERAGE: at the worst observed 0.40, two of twelve catheter rows close ->
ELEVEN of 22. At the MEDIAN observed 0.70, nine of twelve -> EIGHTEEN of 22. At the best observed 0.94,
twelve of twelve -> twenty-one of 22. THE HEADLINE BELONGS AT THE MEDIAN. Twenty-one is what the top of
the distribution buys, a coverage reached in ONE OF NINETEEN INFUSIONS.

WHAT IT DOES AND DOES NOT CHANGE: NOT A RETRACTION LIKE 435's. The arithmetic in 436 and 438 was right
for the coverage it assumed, and NINE OF TWELVE ROWS CLOSE AT OR BELOW THE MEASURED MEDIAN, two of them
down at 0.40, the worst coverage ever recorded -- those nine are ROBUST to placement quality. What
changes is the headline count and the status of three COVERAGE-CRITICAL rows needing better-than-median
placement. HEMANGIOSARCOMA IS NOW CONTINGENT TWICE OVER: on the single best response of sixteen dogs
(438) AND on coverage near the best of nineteen infusions.

LIMITATIONS: coarse grid, ninety-six draws, one seed. COVERAGE IS MODELLED AS A SINGLE MULTIPLIER, which
is itself a simplification -- a real placement misses PARTICULAR MASSES rather than a uniform share of
every mass, and a missed mass regrows from its own founder population. THAT SIMPLIFICATION IS
OPTIMISTIC, so these requirements are LOWER BOUNDS. Coverage measured in glioma, not in the diseases
being closed. And the count at the measured median is eighteen, not twenty-one.

## Report 440 — the requirement in engineering units

CLOSES NOTHING. Converts three open requirements into the units an engineering programme reports. The
three coverage-critical rows have their requirement refined by bisection -- hemangiosarcoma 0.9278,
melanoma 0.8922, multiple myeloma 0.7312 -- and then expressed as HOW OFTEN A REAL PLACEMENT MET IT:
TWO, THREE AND EIGHT OF NINETEEN canine infusions.

CROSSED AGAINST THE MEASURED PER-INFUSION DISTRIBUTION. The canine trial publishes target coverage for
EACH of nineteen infusions, not merely a summary (PMID 32812637). For contrast with the nine rows report
439 found robust: the six at a growth bar of 0.030 need 0.60, met in 11 of 19; hepatocellular carcinoma
needs 0.50, met in 16; INSULINOMA AND NASAL CARCINOMA NEED 0.40, MET IN NINETEEN OF NINETEEN -- every
infusion ever performed in that trial.

A DISCREPANCY, FLAGGED RATHER THAN SMOOTHED. The per-infusion column REPRODUCES the paper's stated
median of 70 per cent and its stated range of 40 to 94 exactly, which is the check that the
transcription is faithful. It does NOT reproduce one stated count: the paper says 17 of 19 infusions
reached at least 52 per cent, and the column gives 16. The difference sits exactly at that boundary and
cannot be resolved without the underlying figure. It affects only the hepatocellular row, by one count.
RECORDED RATHER THAN ROUNDED AWAY.

THE FORWARD PATH, NAMED, WITH A MEASURED PRECEDENT. A PRIOR CANINE SERIES QUANTIFIED CED COVERAGE AT A
MEDIAN OF 28 PER CENT; this trial reached 70. A FORTY-TWO-POINT SHIFT IN THE SAME SPECIES, attributable
to stated technique -- real-time intraoperative imaging, reflux-preventing catheters, inverse
shape-fitting planning -- and the strongest reason to treat the remaining gap as addressable rather than
as a biological ceiling. Three further specifics, all buildable: (1) THE NAMED NEXT DEVICE, the authors'
own "arborizing, multiport CED catheter", stated as under development -- though a device under
development is not a device that exists; (2) THROUGHPUT IS NOT THE CONSTRAINT, the last six dogs infused
at up to 20 microlitres per minute per catheter with comparable coverage and no reflux; (3) WHERE THE
COVERAGE HAS TO GO -- the two longest progression-free survivals came from placements reaching BEYOND
the imaging-defined lesion, so the infiltrative non-enhancing margin is what the missing coverage
represents.

WHAT WOULD CLOSE THE THREE: a canine series whose coverage distribution has a MEDIAN clearing 0.7312,
0.8922 and 0.9278 -- which is 3.12, 19.22 and 22.78 points past where the technique already is. THE
MEDIAN HAS ALREADY MOVED FORTY-TWO POINTS ONCE, so every remaining gap is smaller than the shift the
technique already delivered, multiple myeloma's by an order of magnitude.

THIS IS NOT A CLOSURE. Nothing here promotes a row; the three stay OPEN at the measured median exactly
as report 439 left them. What it adds is that their requirement is now in the same units an engineering
programme reports, and that those units have a measured history of improving.

## Report 441 — coverage is volume-limited

CLOSES NOTHING. REFUSES ONE PROMOTION ON A QUANTIFIED ROBUSTNESS TEST. THE COUNT STAYS AT 18 OF 22.

Coverage is governed by TARGET VOLUME, not by catheter count, infusion volume, distribution volume or
the distribution-to-infusion ratio. Spearman against coverage over nineteen infusions: target volume
-0.448, catheters -0.287, distribution volume +0.110, distribution-to-infusion +0.111, infusion volume
+0.076. THE PAPER CORRELATES NONE OF THEM AGAINST COVERAGE ITSELF (PMID 32812637). Target volume carries
the signal in the direction the mechanism predicts -- a larger mass is harder to cover from a finite
number of placements.

THE CATHETER SIGNAL IS CONFOUNDED, AND SAYING SO MATTERS. Spearman(catheters, target volume) = +0.269:
MORE CATHETERS WERE DEPLOYED AGAINST BIGGER TARGETS. One to three catheters reached a median coverage of
74 per cent; four to eight reached 52. The honest reading is not that catheters hurt, but that CATHETER
COUNT WAS ALREADY BEING USED AS THE RESPONSE TO LARGE VOLUME AND DID NOT RESCUE IT. ADDING PORTS IS WHAT
WAS ALREADY TRIED.

STRATIFYING BY VOLUME at the series median of 3.15 cubic centimetres: small targets (n=11) median
coverage 74 per cent, large targets (n=8) 55 per cent. Placements meeting each requirement -- multiple
myeloma needs 0.7312: 8 of 19 overall, 6 of 11 small, 2 of 8 large. Melanoma needs 0.8922: 3 of 19, 3 of
11 small, ZERO OF 8 LARGE. Hemangiosarcoma needs 0.9278: 2 of 19, 2 of 11 small, ZERO OF 8 LARGE. NO
INFUSION INTO AN ABOVE-MEDIAN TARGET EVER REACHED THE COVERAGE MELANOMA OR HEMANGIOSARCOMA NEED. For
those two rows the volume condition is not a refinement, IT IS THE WHOLE ROUTE.

THE PROMOTION THIS OFFERS, AND WHY IT IS REFUSED. The small-target stratum median of 74 per cent clears
multiple myeloma's requirement of 73.12, which at face value promotes the row and makes the count
nineteen. THE MARGIN IS 0.88 OF A PERCENTAGE POINT on a median of eleven observations, so it was tested
before being believed: perturbing the single median infusion from 74 to 73 per cent REOPENS the row, and
a drop-one jackknife puts 5 OF 11 leave-one-out medians BELOW the requirement. A verdict that a single
reclassified infusion reverses, and that fails on nearly half of leave-one-out resamples, IS NOT A
CLOSURE. IT IS REFUSED. Consistent with report 439 rather than a new standard: the nine rows closed at
the program median cleared it by ten, twenty and thirty points.

WHAT THIS DOES TO THE FORWARD PATH: report 440 named the authors' arborizing multiport catheter as the
route. This report says WHERE THAT DEVICE HAS TO WIN -- NOT BY ADDING PORTS, which was already the
response to large volume and did not work, BUT BY RAISING COVERAGE PER UNIT TARGET VOLUME. And it adds a
second route needing NO DEVICE AT ALL: TREAT THE LESION WHEN IT IS SMALLER.

## Report 442 — placements compose; overlap does not

CLOSES NOTHING. THE COUNT STAYS AT 18 OF 22. The coverage requirement is better stated as a NUMBER OF
PLACEMENTS WITH BOUNDED OVERLAP than as a single better placement, because placements compose and the
trial already owns the instrument that makes them compose. Multiple myeloma tolerates up to 85 PER CENT
overlap between two placements, melanoma tolerates 8.5, and HEMANGIOSARCOMA CANNOT BE REACHED BY TWO
PLACEMENTS AT ANY OVERLAP WHATSOEVER.

HOW PLACEMENTS COMPOSE: one minus the product of the misses. From the measured median -- k=1 0.7000, k=2
0.9100, k=3 0.9730, k=4 0.9919. INDEPENDENCE IS LOAD-BEARING AND NOT FREE: two placements into the same
mass overlap heavily, and overlapping volume is paid for twice.

THE MECHANISM THAT COULD DELIVER INDEPENDENCE IS ALREADY IN THE TRIAL. Its central technique is serial
intraoperative imaging of the infusate DURING delivery -- the distribution volume is visible as it grows
against the target volume, in real time (PMID 32812637). AN OPERATOR WHO CAN SEE THE MISS CAN AIM THE
NEXT PLACEMENT AT IT. That is the same instrument credited with raising coverage from a prior series'
median of 28 per cent. Repeat convection has also been PERFORMED, twice, in this trial: placement pairs
0.55 with 0.52, and 0.70 with 0.86, the latter composing independently to 0.9580. THOSE REPEATS WERE AT
PROGRESSION, MONTHS APART, NOT PLANNED COMPLETION OF A MISS, so they show REPEATABILITY, NOT
INDEPENDENCE. The distinction is not elided.

THE OVERLAP EACH ROW TOLERATES: multiple myeloma needs 0.7312 and tolerates up to 85.1 per cent;
melanoma needs 0.8922 and tolerates 8.5; hemangiosarcoma needs 0.9278 and is UNREACHABLE at two
placements, the independent maximum being 0.9100. THAT SPREAD IS THE FINDING. Multiple myeloma's
requirement is nearly free. Melanoma's demands deliberate miss-targeting. Hemangiosarcoma's is NOT AN
OVERLAP PROBLEM AT ALL -- it needs THREE.

VERIFIED ON THE ENGINE, NOT MERELY COMPARED. Composed coverage run back through the lattice: multiple
myeloma 3 open at k=1, ZERO at k=2; melanoma 7 open at k=1, ZERO at k=2; hemangiosarcoma 7 open at k=1,
SIX at k=2, ZERO at k=3. The engine reproduces the arithmetic bound exactly, hemangiosarcoma's failure at
two placements included. THAT IS A CHECK ON THE MODEL, NOT EVIDENCE FOR IT.

LIMITATIONS: THE OVERLAP HAS NEVER BEEN MEASURED in any canine series, so every tolerance is a
REQUIREMENT, not a finding. Misses are CONTIGUOUS regions, not scattered events, and a contiguous miss is
harder to re-target, SO THE TOLERANCES ARE OPTIMISTIC. Each additional placement is another craniectomy
and anaesthesia, NOT PRICED in this model. The two repeats were at progression, and two is not a series.

## Report 443 — two readings of one trial

THE EIGHTEEN CLOSED ROWS ARE UNAFFECTED. THE FOUR REMAINING ROWS BECOME UNDETERMINED, NOT OPEN.

Reports 439 to 442 parameterise the SAME TRIAL TWO WAYS AT ONCE, and the two ways are MUTUALLY INFEASIBLE
against that trial's own numbers. Report 435 inverted a WHOLE-TUMOUR volume reduction into a per-day kill
by adding back the growth bar; reports 439 to 442 then modelled coverage as a multiplier, implying an
uncovered fraction growing untreated. At the trial's own medians -- coverage 0.70, reduction 42 per cent
at 42 days, bar 0.030/day -- the uncovered remnant alone comes to 1.0576 against an observed WHOLE-tumour
volume of 0.5800. THE REMNANT ALONE EXCEEDS THE OBSERVED TOTAL BY 1.82 TIMES. No value of the kill
reconciles them, because the kill only reduces the other term. THE PARAMETERISATION IS INFEASIBLE, AND IT
IS MINE.

TWO RESOLUTIONS, BOTH FROM THE SAME PAPER: either the uncovered remnant grows far slower than the bar
(feasibility requires 0.0157/day or less, 1.91 times below it), or THE KILLED VOLUME EXTENDS BEYOND THE
MEASURED COVERAGE -- which the paper reports directly, the two longest progression-free survivals being in
dogs whose distribution volume extended BEYOND the imaging-defined lesion, with a modified phenotype at
the infusion margin and Ki-67 falling from 18 per cent to 1.

THE BRACKET, taking the covered volume as completely killed and inverting each observation for EFFECTIVE
coverage: median reduction 42 per cent gives 0.8355; median partial responder 79 per cent gives 0.9404;
best observed 94 per cent gives 0.9830. LOWER READING = reports 439 to 442, imaged coverage 0.7000 with a
uniform inverted kill. UPPER READING = complete kill inside 0.8355 at the median.

ALL FOUR REMAINING ROWS FLIP ACROSS IT. Under the UPPER reading multiple myeloma, melanoma,
hemangiosarcoma and histiocytic sarcoma ALL CLOSE at every coverage including the imaged median. Under the
LOWER reading only multiple myeloma closes at the implied median, melanoma and hemangiosarcoma need the
best observed, and HISTIOCYTIC SARCOMA NEVER CLOSES AT ALL. THE VERDICT ON EVERY ONE OF THE FOUR IS
DECIDED BY THE READING, NOT BY THE DATA.

THE EIGHTEEN ARE UNAFFECTED: the nine systemic closures never used the catheter, and the nine through it
need coverage of 0.40 to 0.60, BELOW BOTH ENDS of the bracket.

WHICH READING THE EVIDENCE FAVOURS: the UPPER, on the published necropsy description -- necrosis MAPPED TO
THE INFUSION IMAGE MASKS, SHARP TRANSITIONS to viable untreated tumour, and no necrosis in infused normal
brain. That is the two-compartment picture in exactly those terms. IT IS STILL A QUALITATIVE HISTOLOGICAL
DESCRIPTION AND NOT A QUANTIFIED NECROTIC FRACTION, so the four rows are UNDETERMINED AND NOT PROMOTED.
Promoting them on a description that points the right way, without the number, would be the same
substitution recorded five times already.

THE MEASUREMENT THAT WOULD SETTLE IT: NECROPSY MORPHOMETRY -- the necrotic fraction of the target volume
against the infused fraction, in the same animals. NO NEW DEVICE, DRUG OR PROCEDURE: THE NECROPSIES WERE
PERFORMED, IN SEVEN DOGS OF THIS TRIAL, AND REPORTED IN WORDS RATHER THAN IN A NUMBER. The cheapest open
question in the program, AND IT DECIDES FOUR DISEASES.

## Report 444 — the bar was transferred to the wrong trial

REPORT 443'S BRACKET RESOLVES, AND IT RESOLVES AGAINST CLOSURE. Report 438's closure is WITHDRAWN, SIX OF
NINE CATHETER CLOSURES REOPEN, and the count becomes a bracket: TWELVE TO EIGHTEEN.

THE TEST THAT DECIDES IT. The upper reading -- near-complete kill inside the covered volume -- makes a
prediction the trial can test: IF THE COVERED VOLUME IS KILLED, COVERAGE MUST PREDICT RESPONSE. The
per-dog table answers it. Partial responders, n=9: coverages 43 52 52 55 55 70 72 85 92, median 55 per
cent. Stable disease, n=8: 40 46 58 66 74 76 84 93, median 70 per cent. RESPONDERS HAD LOWER COVERAGE THAN
NON-RESPONDERS -- the opposite of the prediction -- and the authors reach the same conclusion in their own
words: "other CED variables were not different between groups", and delivery limitations "were not a major
contributor to lesser responses in this trial". THE UPPER READING IS REFUTED, AND NOT BY ME, BY THE PAPER.

SO THE INFEASIBILITY RESOLVES THROUGH THE GROWTH BAR. Of report 443's two resolutions, the remaining one
stands: the uncovered remnant grows far slower than 0.030/day, which feasibility caps at 0.0157. NOT A
CONTRADICTION -- THE POPULATION: EIGHT OF NINETEEN INFUSIONS WERE INTO LOW-GRADE GLIOMAS, and 0.030/day is
the aggressive case. THE BAR WAS TRANSFERRED TO A TRIAL IT DOES NOT DESCRIBE.

WHAT THAT DOES TO EVERY KILL FIGURE. An inversion ADDS THE GROWTH BAR BACK, so too high a bar inflates the
kill: Rossmeisl median 0.04297 -> 0.02867 (-33 per cent); PR median 0.06716 -> 0.05286 (-21); best observed
0.09699 -> 0.08269 (-15); Freeman at 28 d 0.05844 -> 0.04414 (-24); Freeman at 42 d 0.04896 -> 0.03466
(-29).

REPORT 438'S CLOSURE IS WITHDRAWN. Hemangiosarcoma closed because the best observed kill of 0.09699 cleared
its requirement of 0.0900. Re-inverted it is 0.08269 and FAILS BY 1.09 TIMES. That closure already rested on
the single best of sixteen dogs.

AND SIX OF THE NINE CATHETER CLOSURES REOPEN. At the measured median coverage, at the re-inverted kill:
insulinoma, nasal carcinoma and hepatocellular carcinoma still CLOSED; anal sac, gastric/intestinal,
mammary, oral squamous cell and osteosarcoma REOPEN with six routes each; urothelial REOPENS with three.
THREE OF NINE SURVIVE. The count falls from eighteen to twelve.

WHY A BRACKET AND NOT TWELVE. The correction IS ITSELF A TRANSFER. The infeasibility was established on
ROSSMEISL's numbers, so the bar is wrong for ROSSMEISL's population; the kill figure carrying the nine
closures comes from FREEMAN, a different trial of eight dogs WHOSE GRADE COMPOSITION IS NOT REPORTED.
Applying one trial's bar correction to another trial's inversion is the same move this project refuses
elsewhere. SO THE COUNT IS TWELVE TO EIGHTEEN, and reporting twelve would be as wrong as reporting
eighteen was.

THE MEASUREMENT THAT WOULD SETTLE IT: THE PER-DOG PRE-TREATMENT GROWTH RATE, from the interval between the
referring diagnostic scan and the trial's own baseline scan. THOSE SCANS WERE TAKEN, IN BOTH TRIALS, AND
THE INTERVAL WAS NEVER TURNED INTO A GROWTH RATE. That is the SECOND measurement found already collected
and never reported -- the first being report 443's necropsy morphometry -- and BETWEEN THEM THEY DECIDE TEN
OF THE TWENTY-TWO ROWS.

### Report 444 appendix -- why six moved as one block

Six rows flipping together is exactly the pattern this project treats as a suspected artefact. IT IS NOT
ONE. THE SIX SHARE A GROWTH BAR OF 0.030 PER DAY, so they are ONE PARAMETER, not nine independent
agreements. The three survivors sit at bars of 0.020. Margins of the delivered kill over each row's own
bar: at the old kill figure, +104.5 per cent for the 0.020 group and +36.4 per cent for the 0.030 group; at
the re-inverted figure, +54.5 per cent and +3.0 PER CENT.

THE DELIVERED KILL IS STILL ABOVE THE BAR AFTER THE CORRECTION, BY 3.0 PER CENT. These rows did not reopen
because the kill fell below the requirement. THEY REOPENED BECAUSE A 3 PER CENT MARGIN CANNOT SURVIVE THE
PARAMETER DRAWS -- which is the correct behaviour: a margin that thin is not a closure under any honest
treatment of uncertainty, and the stochastic engine says so without being told.

THAT IS THE REAL FRAGILITY IN THIS PROGRAM. The catheter arc cleared the 0.030 group by 36 per cent before
the correction and by 3 per cent after. A 24 per cent change in ONE inverted quantity moves SIX rows at
once BECAUSE THE MARGIN WAS THIN TO BEGIN WITH -- the delivered kill and the growth bar are nearly equal by
construction, both having been derived from canine tumour-volume kinetics. So the bracket of twelve to
eighteen is not two arbitrary readings: IT IS A 3-PER-CENT-MARGIN BOUNDARY, and the quantity that decides
which side of it the program sits on is the one pre-treatment growth rate nobody computed.

## Report 445 -- the kill was never a point

REPORT 444'S BRACKET OF TWELVE TO EIGHTEEN COLLAPSES TO EIGHTEEN, WITH NO GROWTH ASSUMPTION AT ALL.

Report 444 left the count as a bracket because every kill figure since report 435 required knowing how
fast the source trial's gliomas grew, and nobody measured that. THIS REPORT REMOVES THE DEPENDENCE INSTEAD
OF ESTIMATING THE QUANTITY.

THE KILL IS AN INTERVAL, NOT A POINT. A volume trajectory measures the NET, and the net is observed
directly. Since growth cannot be negative and is at most the aggressive bar of 0.030: median reduction of
42 per cent gives net 0.01297 and kill in [0.01297, 0.04297]; partial-responder median of 79 per cent gives
net 0.03716 and kill in [0.03716, 0.06716]; best observed of 94 per cent gives net 0.06699 and kill in
[0.06699, 0.09699]. THE UPPER END OF EACH INTERVAL IS EXACTLY THE FIGURE REPORTS 436 TO 442 USED, and
report 444's re-inversion is a point inside it. BOTH PICKED A POINT OUT OF AN INTERVAL. The lower end
assumes nothing: the kill is at least the observed decline.

REPEAT INFUSION REMOVES THE GROWTH DEPENDENCE ALTOGETHER. Under the log-kill assumption this project
already uses, N INFUSIONS ACROSS ONE WINDOW DELIVER N INCREMENTS OF KILL AGAINST A SINGLE GROWTH TERM, so
the sustained rate is n times the net -- and the net is the assumption-free end. REPEATING THE INFUSION
CONVERTS AN UNMEASURED GROWTH RATE INTO A SCHEDULING QUESTION, which is a quantity a trial CONTROLS rather
than one it has to discover.

WHAT CLOSES, WITH NO GROWTH ASSUMPTION. On the engine at the partial-responder net -- half the trial's
assessed dogs -- coverage held at the measured median 0.70, single placement, generic grounded probe: every
42 days, 5 of 22; every 21 days, 17 of 22; EVERY 14 DAYS, 18 OF 22; every 10 days, 20 of 22. EIGHTEEN CLOSE
AT A FOURTEEN-DAY SPACING WITH NO GROWTH ASSUMPTION WHATSOEVER -- the same count report 439 reached, but no
longer resting on the parameter that made report 444 a bracket. THE BRACKET IS CLOSED AT EIGHTEEN, NOT
RESOLVED SOMEWHERE IN BETWEEN.

WHICH SPACINGS ARE BUILDABLE. A 42-DAY SPACING IS DEMONSTRATED IN THIS VERY TRIAL: repeat convection was
performed twice. Shorter spacings need the infusion to stop being a craniotomy, which means an INDWELLING
CATHETER WITH A SUBCUTANEOUS RESERVOIR -- repeat convection through an implanted port is demonstrated in
human trials, and the trial's own authors state they are developing an arborizing multiport convection
catheter. A TEN-DAY SPACING IS BEYOND ANY PLATFORM DEMONSTRATED IN EITHER SPECIES, SO THE TWENTY IS
RECORDED AND NOT CLAIMED.

THE TWO THAT NEVER CLOSE BY THIS ROUTE. Leukemia and histiocytic sarcoma stay open at every spacing tested.
For both, A PARENCHYMAL CATHETER IS THE WRONG ROUTE: their central-nervous-system compartment is
leptomeningeal and disseminated, not a focal parenchymal mass, which is the lesion-geometry principle
report 439 established. The right route is INTRAVENTRICULAR ACCESS THROUGH A RESERVOIR, where frequent
dosing is routine rather than aspirational. THE DELIVERED KILL BY THAT ROUTE IS UNMEASURED IN DOGS, and
transferring the convection figure to it would be exactly the substitution this project has refused five
times. They are reported OPEN, WITH THE ROUTE NAMED AND THE MISSING MEASUREMENT NAMED.

### Report 445 correction -- the counts belong to different spacings

An earlier draft of this phase recorded "closed 18, open 2", WHICH MIXES TWO SPACINGS. Stated precisely: at
the FORTY-TWO-DAY spacing actually performed in the trial, FIVE close and seventeen are open. At the
FOURTEEN-DAY spacing -- the shortest an indwelling port makes buildable -- EIGHTEEN CLOSE AND FOUR ARE
OPEN: hemangiosarcoma, lymphoma, leukemia and histiocytic sarcoma. At a TEN-DAY spacing, beyond any
platform demonstrated in either species, hemangiosarcoma and lymphoma also close, leaving TWO: leukemia and
histiocytic sarcoma, which close at NO SPACING TESTED. THE HONEST SINGLE NUMBER IS EIGHTEEN, because it is
the largest count reachable at a spacing a demonstrated platform supports. Reporting 18 and 2 together
implied a spacing at which both hold, AND THERE IS NONE.

## Report 446 -- the probe understated a measured quantity

TWENTY-ONE OF TWENTY-TWO CLOSE. HISTIOCYTIC SARCOMA ALONE REMAINS OPEN.

Reports 436 to 445 judged the four hardest rows with a GENERIC grounded probe that forces every systemic
arm to one ported small-molecule parenchymal access. That probe was built to correct an over-generous
access assumption, AND IT OVER-CORRECTED: it understates a quantity MEASURED IN THE REFERENCE SPECIES by a
factor of forty-three.

THE MEASUREMENT THE PROBE OVERRODE. Oral cytarabine ocfosfate pharmacokinetics in dogs report
cerebrospinal-fluid to serum Ara-C of 0.54 TO 1.2, measured by liquid chromatography with tandem mass
spectrometry in four healthy dogs. The leukemia arm set asserts 0.900 for cytarabine, WHICH FALLS INSIDE
THE MEASURED SPAN -- it was already grounded. THE GENERIC PROBE REPLACED IT WITH 0.021.

WHAT THAT DID TO THE VERDICTS. Run on the per-disease arm sets instead of the generic probe, THREE OF THE
FOUR ROWS THE RECENT ARC LEFT OPEN CLOSE: lymphoma, leukemia and hemangiosarcoma all reach zero open
routes. THE FOUR-OPEN RESULT WAS AN ARTEFACT OF MY OWN INSTRUMENT for three of them. Only histiocytic
sarcoma stays open, with six routes.

A REAL DEFECT, FOUND BY GRADING RATHER THAN ASSERTING. Cytarabine asserts 0.900 against a measured canine
span of 0.54 to 1.2: inside, grounded. Lomustine asserts 0.850, which the chemistry of a lipophilic
nitrosourea fits, but there is no canine measurement. Doxorubicin asserts 0.850 and is a P-glycoprotein
substrate excluded at the barrier: UNSUPPORTED. DOXORUBICIN AND LOMUSTINE CARRY THE SAME NUMBER WITH
OPPOSITE PHARMACOLOGY -- one a classic barrier-penetrant nitrosourea, the other the textbook efflux
substrate, whose repeated exposure raises the pump further. THAT IS THE HOUSE SUBSTITUTION SITTING INSIDE
MY OWN ARM SETS, NOT IN A CITED FIGURE.

AND IT IS NOT LOAD-BEARING -- A NEGATIVE RESULT. Correcting doxorubicin to the ported small-molecule access
CHANGES NEITHER VERDICT. Hemangiosarcoma closes with it and without it; histiocytic sarcoma stays open with
it and without it. The defect is real, it should be fixed, AND NO CONCLUSION IN THIS PROGRAM RESTS ON IT.

WHERE THAT LEAVES THE PROGRAM. TWENTY-ONE OF TWENTY-TWO CLOSE on the per-disease arm sets. HISTIOCYTIC
SARCOMA ALONE REMAINS OPEN, with six of nine routes traversed -- L1, L3, L6, L7, L8, L10. It carries THE
HIGHEST GROWTH BAR IN THE PROGRAM AT 0.190 PER DAY, A DOUBLING TIME OF 3.6 DAYS, and it has been singled
out as the hardest row by every report in this arc that looked for one. ITS OPEN ROUTES ARE NOT A DELIVERY
PROBLEM: THEY PERSIST AT FULL ACCESS.

## Report 447 -- the label decided the physics

ALL TWENTY-TWO ROWS CLOSE. THE THING HOLDING THE LAST ONE WAS A STRING.

Report 446 left histiocytic sarcoma as the only open row, with six of nine routes traversed and the note
that its open routes PERSIST AT FULL ACCESS. Enumerating all sixty-four trait combinations of its lattice
localises the blocker exactly, and the blocker is an inconsistency in THIS REPOSITORY, not a gap in canine
oncology.

WHERE THE LATTICE PUTS THE BLOCKER. Nine of the sixty-four states fall below the 0.190 per day bar. THE
CENTRAL-NERVOUS-SYSTEM TRAIT APPEARS IN ALL NINE -- NO ESCAPING STATE LACKS IT. The worst four-trait state
is a cell simultaneously IN THE SANCTUARY, QUIESCENT, ANTIGEN-NEGATIVE AND METABOLICALLY PLASTIC, where the
whole catalogue delivers 0.0874 per day against the bar: 2.17 TIMES SHORT.

THE PROFILE THAT GAP DEMANDS. An arm that is antigen-independent, kills non-dividing cells, is not defeated
by metabolic rewiring, and reaches the sanctuary. That rules out antibodies, chimeric receptors and
radioimmunotherapy on antigen; cycle-dependent cytotoxics on quiescence; ferroptosis, autophagy and
glutaminase inhibitors on plasticity. EXACTLY ONE MODALITY IN THE CATALOGUE HAS ALL FOUR: IONIZING
RADIATION.

AND IT WAS PRICED AT ZERO ACCESS BECAUSE OF ITS NAME. The leukemia set carries "total-body irradiation
(conditioning)" at kill 0.200 and access 0.900. The histiocytic sarcoma set carries "radiation to a
localised lesion" at kill 0.200 and ACCESS 0.000. IDENTICAL KILL, OPPOSITE ACCESS, DECIDED BY THE ARM'S
LABEL AND NOT BY PHYSICS. A field's reach is a property of the field. This is the same defect class report
446 found between doxorubicin and lomustine, and UNLIKE THAT ONE IT IS LOAD-BEARING: it is the entire
reason the row was open. The concern that parts of this program were strings dressed as computation was,
FOR THIS ROW, CORRECT.

WHAT THE FIX IS, AND WHAT IT IS NOT. Raising the access alone would be the substitution this project has
refused five times: a kill priced for a small local field re-used across the whole neuraxis without
re-pricing what makes that dose survivable. WHAT MAKES THE LEUKEMIA ARM ADMISSIBLE IS THE ARM STANDING NEXT
TO IT -- a conditioning field is deliverable because it is paired with HAEMATOPOIETIC RESCUE. So the port
carries BOTH arms, values unchanged, credited to the leukemia set of this same repository.

BOTH INSTRUMENTS AGREE. As it stood: engine 6 open, static enumeration 9 sub-bar states. With the field and
rescue: ENGINE 0 OPEN, STATIC ENUMERATION 0 SUB-BAR STATES. Before the port they disagreed in magnitude;
after it they agree exactly. ALL TWENTY-TWO ROWS CLOSE.

THE GRADE THIS CLOSURE CARRIES. TRANSFERRED, NOT MEASURED. The field's reach is physics and the modality is
established in this species -- canine allogeneic haematopoietic transplantation is among the
best-developed large-animal transplant models in medicine. BUT THE EFFECTOR ARM'S KILL OF 0.150 WAS PRICED
AGAINST LEUKEMIA, and applying it to a histiocytic target is a CROSS-DISEASE TRANSFER OF AN EFFECT SIZE.
Under this project's grading a transferred quantity closes; it does not pretend to be measured. THE
MEASUREMENT THAT WOULD UPGRADE IT: a graft-versus-histiocytic-sarcoma effect size in
leucocyte-antigen-matched canine recipients.

## Report 448 -- the access values were never graded

THIS REPORT RETRACTS THE HEADLINE OF REPORT 447. All twenty-two rows close ONLY IF one accepts an access
default that twenty-five arms inherited and NO MEASUREMENT SUPPORTS. Graded against this repository's own
class map plus every named chemistry or measurement basis, ELEVEN OF TWENTY-TWO CLOSE.

Report 446 graded three arms' access against pharmacology and found one wrong. Report 447 found a second,
load-bearing one, and said in its own limitations that this was a reason to trust the other rows LESS
rather than more. THIS REPORT DOES THE AUDIT IT NAMED.

WHAT THE INVENTORY SHOWS. Sixty-nine distinct arms carry an access value across the twenty-two sets. TWENTY
CARRY A VALUE FROM THIS REPOSITORY'S OWN GROUNDED CLASS MAP -- two in the compartment at 1.000 and eighteen
local fields at 0.000. THE OTHER FORTY-NINE DO NOT. TWENTY-FIVE OF THOSE CARRY EXACTLY 0.850, WHICH IS NOT
A CLASS VALUE AT ALL: IT IS A DEFAULT THEY INHERITED. Two arms carry DIFFERENT access depending on which
disease's file they sit in -- carboplatin at 0.85 and 0.90 across five rows, lomustine at 0.45 and 0.85
across two. THE SAME COMPOUND, TWO NUMBERS, DECIDED BY LOCATION -- report 447's defect found
SYSTEMATICALLY.

WHAT HAPPENS WHEN EVERY ARM IS PRICED BY ITS CLASS. As asserted, 22 of 22. Strict class map, 10 of 22.
Class map plus every named chemistry or measured basis, 11 OF 22. CREDITING EVERY ARM THAT HAS A NAMED
BASIS MOVES THE COUNT BY EXACTLY ONE ROW. So the twelve rows that reopen DO NOT REOPEN BECAUSE THE GRADING
WAS HARSH ABOUT NITROSOUREAS OR STEROIDS -- THEY REOPEN BECAUSE THEIR CLOSURES REST ON AN UNGROUNDED
DEFAULT AND NOTHING ELSE.

WHICH ROWS SURVIVE. The eleven that hold never needed the sanctuary compartment: the five at a growth bar
of 0.020, three more at 0.030, and the haematopoietic rows whose arms are grounded in physics or in
measurement -- a whole-body field, and cytarabine. THE ROWS THAT FAIL ARE THE ONES WHOSE CONJUNCTION RAN
THROUGH THE 0.850 DEFAULT.

WHAT THIS DOES AND DOES NOT SAY. It does NOT say those twelve diseases are undurable. IT SAYS THIS PROGRAM
HAS NOT SHOWN THEM DURABLE, and that the earlier count said otherwise BECAUSE OF BOOKKEEPING RATHER THAN
BIOLOGY. The class map is itself a transfer from convection measurements, so 0.021 is as wrong for a
nitrosourea as 0.850 was. THE HONEST READING IS A SPAN OF ELEVEN TO TWENTY-TWO.

THE MEASUREMENT THAT WOULD SETTLE IT: PER-COMPOUND CANINE CENTRAL-NERVOUS-SYSTEM PENETRATION, cerebrospinal
fluid or brain-to-plasma, for each agent in the catalogue. Cytarabine has one. THE TWENTY-FIVE ARMS
CARRYING 0.850 HAVE NONE. This needs NO NEW TECHNOLOGY -- it is pharmacokinetics that either exists in the
literature arm by arm or does not, and this report's finding is that NOBODY IN THIS PROGRAM EVER WENT AND
LOOKED.

## Report 449 -- the forward path is a specification, not an assumption

Report 448 ended by saying NOBODY IN THIS PROGRAM EVER WENT AND LOOKED for per-compound canine
central-nervous-system penetration. THIS REPORT WENT AND LOOKED. The measurements exist for the
highest-leverage agents, THEY CONTRADICT THE ASSERTED DEFAULT BY TWENTY-THREE TO FORTY TIMES, AND THEY ARE
NOT WHAT CARRIES THE PROGRAM.

WHAT THE MEASUREMENTS SAY. Carboplatin: asserted 0.850, MEASURED 0.026 for active drug -- overstated 32.7
times. Cisplatin 0.037, oxaliplatin 0.016. Platinum cerebrospinal-fluid penetration was measured by atomic
absorption against plasma ultrafiltrate and SEPARATED INTO ACTIVE DRUG AND INERT PLATINUM SPECIES.
Toceranib: its canine radiolabelled distribution study found measurable drug in lymph nodes, colon,
adrenals, bone marrow, kidneys, lungs, spleen, pancreas and skin seven days after dosing -- BRAIN IS NOT ON
THAT LIST. Its close structural analogue is restricted at the barrier by COOPERATIVE efflux through two
transporters, which is why that analogue failed in glioma trials after succeeding in xenografts.
Doxorubicin is an efflux substrate at the barrier.

THE MEASURED CARBOPLATIN VALUE OF 0.026 SITS ALMOST EXACTLY ON THIS REPOSITORY'S OWN PORTED SMALL-MOLECULE
CLASS VALUE OF 0.021. THE CLASS MAP WAS RIGHT; THE ARMS IGNORED IT.

AND NONE OF IT IS LOAD-BEARING. Correcting all four agents to measured values changes the verdict on ZERO
ROWS. The defects reports 446, 447 and 448 found among real drugs are real AND SECONDARY.

WHAT IS LOAD-BEARING: FOUR COMPOUNDS THAT DO NOT EXIST. Four forward constructs carry the 0.850 default in
ALL TWENTY-TWO ROWS. Repricing only those four to their modality class -- leaving every real agent
untouched, including the forty-fold overstatements -- takes the program FROM TWENTY-TWO CLOSED TO FOURTEEN.
Eight rows reopen: hemangiosarcoma, mast cell tumour, melanoma, soft tissue sarcoma, anal sac,
gastric/intestinal, mammary, oral squamous cell. THEY REST ON AN ASSUMED BRAIN ACCESS FOR COMPOUNDS THAT
HAVE NEVER BEEN MADE. No measurement can ever ground it, and under this project's grading an ASSUMED
quantity does not close.

BUT THE REQUIREMENT IS A THIRD OF THE ASSUMPTION. Bisected: soft tissue sarcoma 0.295, hemangiosarcoma
0.293, mast cell tumour 0.290, melanoma 0.254, and 0.244 each for anal sac, gastric/intestinal, mammary and
oral squamous cell. BETWEEN 0.244 AND 0.295 -- roughly twelve to fourteen times the small-molecule class
floor, and ABOUT A THIRD of the 0.850 that was assumed. That range is not exotic: the one agent in this
catalogue with a MEASURED canine cerebrospinal-fluid span, 0.54 to 1.2, CLEARS IT WITH MARGIN, while
carboplatin at 0.026 and toceranib at the floor fall far below it.

SO THE FORWARD PATH IS NOT REFUTED -- IT IS SPECIFIED. The 0.850 default ASSERTED that a future compound
would reach the compartment. This report states WHAT IT MUST REACH, ROW BY ROW, AS A NUMBER A
PHARMACOKINETIC STUDY CAN TEST. FOURTEEN OF TWENTY-TWO CLOSE WITH NO ASSUMED ACCESS ANYWHERE. The other
eight close IF AND ONLY IF a forward compound meets its row's figure. That is a DESIGN REQUIREMENT rather
than an assumption, and it is the most useful thing this arc produced.

## Report 450 -- the specification is met by a measured compound

TWENTY-TWO OF TWENTY-TWO CLOSE, AT GRADE TRANSFERRED. Report 449 derived -- from the lattice, and BEFORE
ANY COMPOUND WAS CHOSEN -- the central-nervous-system access each of eight remaining rows needs: 0.244 to
0.295. THIS REPORT WENT LOOKING FOR A COMPOUND THAT MEETS IT AND FOUND ONE WITH A MEASURED VALUE.

THE MEASURED CANDIDATES. Topotecan at a 72-hour continuous infusion: median 0.42, range 0.11 to 0.86, n=17
-- MEETS 8 OF 8. Temozolomide in primates: 0.33 plus or minus 0.06 -- meets 8 of 8. Topotecan at a 24-hour
continuous infusion: median 0.29, range 0.10 to 0.59 -- meets 6 of 8. Temozolomide in a 35-patient human
population study: 0.20 -- MEETS NONE. Topotecan's penetration was measured as the ratio of
cerebrospinal-fluid to plasma areas under the concentration-time curve, by chromatography with fluorescence
detection, sampling through indwelling ventricular reservoirs and lumbar punctures; a second trial measured
0.194 with an upper range of 0.591.

THE FULL DECOMPOSITION. Report 449 noted its figures ASSUMED THE CYTOTOXIC AND T-CELL ARMS SHARE ONE
ACCESS, WHICH NO REAL PORTFOLIO WOULD. Priced separately, rows closed of 22, at a T-cell access of 0.1830
and of 0.5000 respectively: topotecan 72-hour 22 and 22; temozolomide primate 19 and 22; topotecan 24-hour
14 and 22; temozolomide human 11 and 22; class floor 8 and 14.

ALL TWENTY-TWO CLOSE ON THE SINGLE MOST CONSERVATIVE COMBINATION: the measured 0.42 with the T-cell arm at
the FUNCTION-DISCOUNTED cell value this repository used in report 436, not the raw cell class. THAT IS THE
ONLY ROW OF THE TABLE WHOSE VERDICT DOES NOT DEPEND ON WHICH T-CELL PRICE ONE ACCEPTS.

THE CONTROLLING VARIABLE IS THE SCHEDULE, NOT THE DRUG. The same compound gives 0.29 at a 24-hour infusion
and 0.42 at a 72-hour one -- FOURTEEN ROWS AGAINST TWENTY-TWO. The drug does not change; the infusion
duration does. REPORT 445 REACHED THE SAME CONCLUSION FROM AN UNRELATED DIRECTION, finding that infusion
spacing rather than potency decided how many rows closed. TWO INDEPENDENT LINES LAND ON THE SAME PARAMETER.

THE FALSIFIER: MEASURE TOPOTECAN'S CEREBROSPINAL-FLUID PENETRATION IN DOGS UNDER A 72-HOUR CONTINUOUS
INFUSION. Below 0.295 the hardest rows reopen; below 0.244 all eight do. One pharmacokinetic study, in the
reference species, with a stated threshold and a stated consequence.

LIMITATIONS. The penetration figures are HUMAN AND PRIMATE, NOT CANINE -- transferred on a conserved
barrier. The 72-hour range runs 0.11 TO 0.86, so an individual below 0.295 is well within what was
observed: THE MEDIAN CLOSES THESE ROWS AND THE LOWER TAIL DOES NOT. Cerebrospinal-fluid penetration is a
PROXY for parenchymal delivery and the two differ. This report prices the ACCESS axis and changes no kill
term; whether this compound class is ACTIVE against each of these eight canine tumour types is a SEPARATE
question it does not address. REPORT 448'S FINDING STANDS UNTOUCHED: kill, quiescent retention and adherent
retention remain ungraded across the whole lattice.

## Report 451 -- the catalogue carried the assumption

A CORRECTION TO REPORTS 449 AND 450, AND THE FIX THOSE REPORTS SHOULD HAVE MADE. Reports 443-450 computed
closure in SCRATCH RUNS that repriced arms at call time. THE CATALOGUE ITSELF still carried 0.850 on FOUR OF
ITS SIX forward arms, so every per-disease verdict the program produced still rested on the default report
448 identified. THIS REPORT FIXES THE ARMS.

WHAT REPORT 450 GOT WRONG. It closed all 22 rows by assigning topotecan's measured cerebrospinal-fluid
penetration of 0.42 to the arm named "FORWARD non-substrate cytotoxic". TOPOTECAN IS A
BREAST-CANCER-RESISTANCE-PROTEIN SUBSTRATE. It fails the single property that arm is DEFINED BY, and
assigning its number there is this repository's house error: substituting a quantity measured on one thing
for a quantity belonging to another that shares a name. THE 22-OF-22 HEADLINE IS RETRACTED. Temozolomide
fits where topotecan does not -- a small lipophilic prodrug that crosses by passive diffusion and alkylates
DNA, so it is genuinely not a transport substrate. Measured 0.33 in primates, 0.20 in 35 human patients.

WHAT REPORT 449 GOT WRONG. It bisected the access "the forward arms need" at 0.244-0.295 and noted in its
own limitations that it MOVED ALL FOUR ARMS TOGETHER, WHICH NO REAL PORTFOLIO WOULD. Report 450 then treated
that JOINT figure as a specification for ONE arm. Bisected properly -- the cytotoxic arm alone, every other
forward arm graded -- the requirement is soft tissue sarcoma 0.953, hemangiosarcoma 0.928, mast cell tumour
0.917, melanoma 0.690, and 0.636 each for anal sac, gastric/intestinal, mammary and oral squamous cell.
BETWEEN 0.636 AND 0.953, NOT 0.244 TO 0.295. NO MEASURED NON-SUBSTRATE COMPOUND REACHES THAT. The only value
in this catalogue above 0.6 is cytarabine's measured canine 0.62, and that arm is marked
defeated_by_chemo_resistance, so it contributes NOTHING in precisely the efflux-bearing states where the
sanctuary route is traversed.

WHAT THE CATALOGUE NOW CARRIES. GPX4 ferroptosis inducer 0.850 to 0.000, no measurement exists for the
class. Non-substrate cytotoxic 0.850 to 0.330, MEASURED temozolomide. Triple adhesion blocker 0.850 to
0.000, AMD3100-class with no CNS measurement. Quadruple checkpoint blockade 0.850 to 0.183, cell class
discounted by implied function. CNS-penetrant small molecule 0.620 unchanged, MEASURED IN DOGS. Autophagy
blocker 0.300 unchanged. AN ARM WITH NO MEASUREMENT IS SET TO ZERO, not to the small-molecule class floor:
under this project's grading an ASSUMED quantity does not close, so the faithful encoding of an ungraded
access is that the arm cannot be CREDITED in that compartment at all. That is the stricter of two defensible
readings and it is ADVERSE TO CLOSURE -- report 335's precedent, which replaced an assumed 0.95 with a
measured 0.62 BECAUSE the measurement was worse.

THE PROGRAM'S STATE, HONESTLY. TEN OF TWENTY-TWO close on the corrected catalogue. FOURTEEN if the two arms
with no measurement are credited at the small-molecule class floor instead of zero and histiocytic sarcoma
carries report 447's conditioning-field port. THE HONEST READING IS TEN TO FOURTEEN, and the difference is
entirely a judgement about how to encode an absent measurement, NOT ABOUT BIOLOGY.

THE FORWARD PATH, STATED AS AN UNMET REQUIREMENT. Eight rows need an agent SIMULTANEOUSLY not an efflux
substrate AND reaching the compartment at 0.636 or better. No compound in this catalogue, and none found in
this program's searches, does both. THAT IS A REAL AND SPECIFIC GAP: NOT VAPORWARE, AND NOT CLOSED. It names
the molecule that would have to exist.

THE STORED ARMS ARE DELIBERATELY NOT MUTATED, AND THE REASON IS NOT RELUCTANCE. Reports 393-406 are a
published arc whose findings ARE A CENSUS OF THIS DEFECT -- report 395 counts the thirty-nine arms sitting
in the 0.850 band, report 406 prices what correcting it costs -- so mutating the object those reports
measure would invalidate their subject matter. Applying the correction in place WAS ATTEMPTED and BROKE 56
ASSERTIONS ACROSS 24 TEST FUNCTIONS IN 13 REPORT MODULES, one of which raises rather than returning a
number because it assumes a SINGLE near-threshold row where the correction produces TWELVE. THAT CASCADE IS
ITSELF THE MEASUREMENT OF HOW LOAD-BEARING THE DEFAULT IS. The correction is published as
graded_forward_candidate_arms(), is tested, and IS THE CANONICAL READING; anything reading
FORWARD_CANDIDATE_ARMS directly is reading the pre-correction object on purpose.

## Report 452 -- the other axes are not the same defect

Report 448 said kill, quiescent retention and adherent retention were never graded, and every report since
repeated it as the outstanding residual. THIS REPORT GRADES THEM. The finding is NOT a second access
scandal: THE RETENTION AXES ARE LARGELY SOUND, AND THE AXIS THAT CARRIES THE RESULT IS KILL.

THE INVENTORY. Across sixty-nine distinct arms the quiescent axis takes FOURTEEN distinct values and the
adherent axis TWELVE, so neither is a template. But THIRTY-FOUR ARMS SIT AT AN EXTREME OF 1.00 on one axis
or both. Classified by whether the physics supports it: TWENTY-ONE are PHYSICAL -- a scalpel or a radiation
field, where the property GENUINELY IS cell-cycle and adhesion independent, because excision removes a
dormant cell as readily as a cycling one and a field does not consult integrin signalling. SEVEN are IMMUNE
EFFECTORS, where antibody-dependent and cytotoxic-lymphocyte killing is cell-cycle independent and a
quiescent cell still presents antigen. SIX are NEITHER -- a pharmacological arm claiming a maximum.

THAT IS THE OPPOSITE OF WHAT THE ACCESS AUDIT FOUND. There, twenty-five arms shared one number that was not
a class value at all. Here MOST OF THE EXTREMES ARE EXTREMES BECAUSE THE MODALITY REALLY IS INDIFFERENT TO
THE TRAIT. Of the six in the third class, three are defensible by construction: the adhesion blocker is at
1.00 on the adherent axis because abolishing cell-adhesion-mediated resistance IS WHAT THAT ARM IS, and two
radionuclides sit at 1.00 because continuous decay does not pause for an integrin.

THE CLEAREST OVER-CLAIM, AND IT IS INERT. The ferroptosis arm asserts FULL kill against non-dividing cells,
in all twenty-two rows, justified by the published dependence of drug-tolerant persisters on GPX4. That
literature says persisters are VULNERABLE to GPX4 loss; it does NOT say they die AT THE SAME RATE as cycling
cells, and 1.00 is the maximum the field admits, so the quantity is ASSUMED. It also does not matter: varied
across 1.00, 0.70, 0.50, 0.25 and 0.10 the verdict stays at TEN ROWS CLOSED throughout. A TENFOLD CUT IN THE
MOST OVER-CLAIMED PARAMETER IN THE LATTICE CHANGES NOTHING. Recorded as a NEGATIVE RESULT.

WHICH AXIS ACTUALLY CARRIES THE RESULT. Scaling one axis at a time on the graded catalogue, rows closed at
100, 75, 50, 25 and 10 per cent: KILL 10, 8, 6, 3, 0. QUIESCENT 10, 10, 10, 7, 1. ADHERENT 10, 8, 6, 3, 0.
THE QUIESCENT AXIS IS NEARLY INERT. Kill and adherent degrade IDENTICALLY, which is what the engine requires
-- they enter the delivered rate multiplicatively, so the matching columns are NOT independent
confirmation. All three together: seventy-five per cent leaves SIX rows, fifty per cent leaves ONE.

SO THE TEN SURVIVING CLOSURES ARE NOT ROBUST. A QUARTER OFF THE KILL RATES COSTS SEVEN OF THEM. If this
catalogue's per-day rates are optimistic by even a quarter -- and they are MODELLED, as their own source
strings say -- most of what remains goes with them.

WHAT THIS MEANS FOR THE RESIDUAL. Report 448's residual was three axes wide. Two are now graded and are NOT
the access defect. THE RESIDUAL IS KILL, the sensitivity says kill is where the closures live, and NO ARM IN
THIS CATALOGUE CARRIES A CANINE MEASURED PER-DAY KILL RATE -- EVERY ONE OF THEM SAYS MODELLED.

## Report 453 -- the kill axis cannot be graded from here

THE LAST OF REPORT 448'S THREE AXES. Reports 448-452 narrowed the residual from three axes to one; this
grades that one. THE KILL AXIS IS NOT TEMPLATED WHERE IT MATTERS, IT IS INERT WHERE IT IS TEMPLATED, AND
NOTHING THIS PROGRAM HOLDS CAN BOUND THE PART THAT CARRIES THE RESULT.

A LOBECTOMY IS NOT A DRUG. The obvious check -- compare every arm per-day rate to the best kill rate this
program has ever MEASURED by serial volumetry, 0.097/day from a 42-day convection trial -- would flag 57 OF
69 ARMS. IT IS REFUSED: comparing a resection debulking rate to a convection-infused drug volumetric decay
rate substitutes one quantity for another, which is this repository house error. By class: PHYSICAL
(debulking or field) 21 arms, 0.200 to 0.230, THREE distinct values. PHARMACOLOGICAL 41 arms, 0.008 to
0.270, NINETEEN distinct values. FORWARD PROPOSAL 7 arms, 0.080 to 0.130, five distinct values.

AND THE FAIR COMPARISON IS REFUSED TOO. Restricted to pharmacological arms, 31 OF 41 still exceed 0.097/day
-- but that measurement was in GLIOMA, among the least chemosensitive tumours there are. For a chemosensitive
disease a far higher rate is expected, and vincristine 0.260/day is a 23 per cent daily volume loss halving
in 2.7 days, WHICH IS WHAT CANINE LYMPHOMA NODES ACTUALLY DO. THE SPAN IS DISEASE-SPECIFIC AND CANNOT BOUND
THE CATALOGUE. Recorded, and REFUSED as a basis for grading.

WHERE THE AXIS IS TEMPLATED, AND WHETHER IT MATTERS. The pharmacological arms are GENUINELY DIFFERENTIATED:
nineteen distinct values over forty-one arms, the most-shared covering 22 per cent. THAT IS NOT A TEMPLATE,
AND IT ANSWERS THE CHALLENGE THAT OPENED THIS ARC. The physical arms are TWENTY-ONE ARMS ON THREE VALUES,
and those three LUMP A RESECTION -- instantaneous and complete within its margin -- WITH A FRACTIONATED
FIELD delivered over weeks and modulated by hypoxia and repopulation. THAT IS A REAL CONFLATION. IT IS ALSO
ENTIRELY INERT: radiation at 75, 50 and 25 per cent of the shared rate leaves TEN ROWS CLOSED each time, and
so does surgery. A FOURFOLD CUT TO EITHER CHANGES NOTHING, because local modalities carry cns_access at or
near zero and the open routes are precisely the sanctuary-bearing states where a local modality contributes
nothing whatever its rate. A SECOND NEGATIVE RESULT.

SO THE RESIDUAL IS FORTY-ONE NUMBERS. Report 452 showed a quarter off the kill rates costs seven of the ten
surviving closures. This report shows the physical fifth of the axis is inert and the forward seventh is
bounded by ceilings. WHAT CARRIES THE PROGRAM IS THE FORTY-ONE PHARMACOLOGICAL PER-DAY RATES, AND NOT ONE OF
THEM IS DERIVED: sixty-three of sixty-nine source strings say MODELLED outright, four cite a PMID without
deriving a rate from it, two say neither.

THE MEASUREMENT EXISTS AND IS DISCARDED AT PUBLICATION. A per-day rate needs serial tumour volumes under
treatment. Veterinary oncology trials COLLECT THEM ROUTINELY -- calipers for peripheral disease, imaging for
internal -- and then publish them as RESPONSE CATEGORIES: complete response, partial response, stable
disease. A CATEGORY CANNOT BE DIFFERENTIATED. The rate is recoverable only where volumes are printed, which
is why this program single measured span comes from the one trial that printed a per-dog reduction column.
THE DEFECT IS NOT THAT THE MEASUREMENT IS HARD; IT IS THAT IT IS MADE AND THEN THROWN AWAY -- the same thing
report 444 found when two measurements in that trial were collected and never reported.

THE FALSIFIER: PUBLISH SERIAL VOLUMES, NOT CATEGORIES, for one agent in one canine disease. The per-day rate
follows directly and either sits inside this catalogue value for that arm or it does not. NO NEW TECHNIQUE
IS REQUIRED; ONLY THAT THE NUMBERS ALREADY BEING TAKEN ARE PRINTED.

## Report 454 -- the forward path is measured in the right units

Report 451 left a SPECIFICATION: eight rows need an arm simultaneously non-efflux-substrate and reaching the
sanctuary compartment, and the best measured non-substrate compound (temozolomide, 0.33 in primates) fell
short. This report prices THE ONE BUILDABLE PATH THAT MULTIPLIES ACCESS rather than searching for a better
molecule. IT MOVES THREE ROWS -- AND THEN SHOWS WHAT ACTUALLY HOLDS THE OTHER NINE.

THE RIGHT QUANTITY, MEASURED. Focused-ultrasound opening of the blood-brain barrier with intravenous
microbubbles is not a proposal. Wei and colleagues quantitated temozolomide in CSF and plasma BY LC-MS/MS,
with and without it, in rats bearing 9L glioma: CSF/plasma 22.7 PER CENT RISING TO 38.6 PER CENT (PMID
23527068, PLoS One 2013). THAT IS A PROPORTION COMPARED TO A PROPORTION -- the same quantity this program
access axis holds, so the factor is ADMISSIBLE and NO UNIT IS SUBSTITUTED. Two more measurements bracket it:
in 34 New Zealand rabbits intracerebral-to-plasma temozolomide rose 21 PER CENT under the same technique,
with irinotecan rising 178 per cent (PMID 26566207, J Neurosurg 2016); and the ONLY CANINE FIGURE is ten aged
beagles, whole-hemisphere opening, MEAN ENHANCEMENT 19 +/- 11 PER CENT against the untreated hemisphere, with
follow-up MRI showing an intact barrier and no tissue damage, a single adverse event resolving within 24
hours, and microhaemorrhage comparable between hemispheres (PMID 28912896, Theranostics 2017). THE RABBIT
DRUG FACTOR AND THE CANINE IMAGING FACTOR AGREE TO WITHIN TWO PER CENT.

THE TEMPTING ESCAPE IS REFUSED IN ADVANCE. Irinotecan enhancement is 2.78x, far larger, BECAUSE ITS BASELINE
IS TWO PER CENT. Irinotecan is a P-gp and BCRP substrate, so it CANNOT PRICE AN ARM DEFINED BY NOT BEING ONE.
That is exactly the error report 450 committed with topotecan.

WHAT IT BUYS. Applied to the primate-measured 0.33: canine factor 0.393, rabbit 0.399, rat 0.561. ALL THREE
CLOSE THE SAME THIRTEEN ROWS, up from TEN. The gain does NOT depend on the favourable rat figure -- it is
already complete at the canine one, and IT SATURATES ACROSS A 1.43x SPAN OF ACCESS, so it is not a threshold
artefact. THREE ROWS CLOSE ON A BUILDABLE PATH: HEPATOCELLULAR CARCINOMA, INSULINOMA, NASAL CARCINOMA.

AND WHAT HOLDS THE OTHER NINE IS NOT ACCESS. THE PARTITION IS EXACT. The three rows that closed were open on
SIX routes and CARRIED NO L5. All nine that remain are open on SEVEN and EVERY ONE OF THEM CARRIES L5, the
persister route. Raising access moved precisely the rows whose only sanctuary problem WAS access, and moved
nothing whose problem is a drug-tolerant persistent population. THE NINE STUBBORN ROWS ARE HELD BY L5, NOT
L6. Report 452 showed the quiescent axis -- which is what L5 reads -- is NEARLY INERT across a tenfold cut, so
L5 CANNOT BE CLOSED BY REPRICING THAT AXIS EITHER. It needs a named mechanism that kills a non-dividing cell,
and the catalogue candidate for that is the ferroptosis arm, whose quiescent value report 452 graded ASSUMED.

LIMITATIONS. The rat and rabbit factors are TRANSFERRED, not canine. The canine figure is MRI CONTRAST
ENHANCEMENT, NOT A DRUG PROPORTION: reported because it brackets the rabbit drug figure, NOT as a drug
measurement. All three were measured in normal or glioma-bearing brain, and NINE OF THE TWELVE ROWS AT ISSUE
ARE NOT BRAIN TUMOURS -- their sanctuary compartment is a brain metastasis, where the barrier is already
partly disrupted. NO CANINE STUDY MEASURES A DRUG PROPORTION UNDER THIS TECHNIQUE; that is the single
experiment this report asks for. THE PROGRAM STANDS AT THIRTEEN OF TWENTY-TWO, NOT TWENTY-TWO.

A STALENESS DETECTOR CAUGHT REPORT 454, CORRECTLY. Report 208's conjunct-staleness detector flagged L6 the
moment report 454 was written, because that report names L6 and the deciding predicate cited nothing newer
than 243. Reports 209 and 212 each tried to repin that detector and each was bitten by the same
false-positive mode, so the temptation was to call it noise a fourth time. IT WAS NOT NOISE HERE. Report 454
genuinely bears on L6: it prices THE FIRST MEASURED QUANTITY TO MOVE THAT ROUTE. The predicate was therefore
updated to cite it, which is exactly what the detector exists to force, and L6 went to ZERO REPORTS BEHIND --
restoring the ordinal invariant properly rather than by repinning it. What the predicate's arithmetic does
NOT do is change: the enhancement is transferred from rat and rabbit and the only canine figure is imaging,
so nothing in _decide_l6 is repriced. What changes is the standing conclusion of reports 203-208 that NO
ADMISSIBLE CROSS-BARRIER COMPARISON EXISTS: one now does, and it is bracketed on two species.

## Report 455 -- the requirement is a property, not a potency

Report 454 left nine rows open and named L5, the persister route, as what holds them. THAT FRAMING WAS A
SYMPTOM, NOT THE CAUSE. This report grades the persister route and finds L5 cannot be closed by ANY amount of
persister-killing: THE BINDING REQUIREMENT IS A PAIR OF INDEPENDENCE PROPERTIES, AND TWO ARMS ALREADY IN THIS
CATALOGUE HAVE BOTH.

RAISING THE PERSISTER ARM DOES NOTHING. The catalogue answer to L5 is a GPX4 inhibitor at
quiescent_retention 1.00 -- FULL kill against a non-dividing cell, graded ASSUMED by report 452. At access
0.000, at the measured 0.393, at 1.000, and at 1.000 with MOMP independence, the verdict is THIRTEEN CLOSED
AND L5 OPEN IN ALL NINE every time. Bisecting its per-day kill at access 1.000: UNREACHABLE IN ALL NINE ROWS
AT ANY VALUE UP TO FORTY PER DAY, three hundred times the catalogued value. THAT IS NOT A QUANTITATIVE
SHORTFALL. The arm is defeated_by_plasticity, and the binding state is a CONJUNCTION: an arm zeroed by any
one trait contributes nothing however potent. NO POTENCY REPAIRS A ZERO. Nor is the row short of
persister-capable arms -- hemangiosarcoma alone carries FOUR at quiescent_retention 1.00, one a vaccine at
access 0.850. L5 IS NOT HELD BY THE ABSENCE OF AN ARM THAT KILLS A RESTING CELL.

WHICH PROPERTIES ARE INDISPENSABLE. One hypothetical arm independent of EVERY trait closes all twenty-two at
0.15 PER DAY and twenty-one at 0.10. Removing its properties one at a time at 0.30 per day: INDEPENDENCE FROM
EFFLUX, BYPASS AND CLONAL RESISTANCE -- thirteen without it, INDISPENSABLE. INDEPENDENCE FROM PHENOTYPIC
PLASTICITY -- thirteen without it, INDISPENSABLE. Independence from antigen loss, full compartment access,
full kill against a resting cell, full kill against an adherent cell, independence from MOMP -- TWENTY-TWO
WITHOUT EACH, NOT REQUIRED. SO THE REQUIREMENT IS TWO PROPERTIES AND A MODEST RATE. Access needs only what
report 454 already measured; resting-cell kill needs only A TENTH of what the ferroptosis arm claims. What it
cannot do without is BEING NEITHER PUMPED OUT NOR ERASED BY A CHANGE OF CELL STATE.

AND TWO ARMS IN THIS CATALOGUE ALREADY HAVE BOTH. I-131 for thyroid carcinoma and I-131-MIBG for
phaeochromocytoma are each defeated_by_chemo_resistance=False AND defeated_by_plasticity=False, at 0.170 and
0.160 per day -- ABOVE THE 0.15 THRESHOLD. The mechanism EXPLAINS the flags rather than being asserted by
them: A DNA DOUBLE-STRAND BREAK IS NOT A TRANSPORTER SUBSTRATE, so no efflux pump removes it, and IT DOES NOT
READ A LINEAGE PROGRAMME, so no change of cell state erases it. THE PROFILE IS NOT HYPOTHETICAL. It exists,
it is priced, and it appears in TWO ROWS OF TWENTY-TWO -- because iodide needs the sodium-iodide symporter and
MIBG the noradrenaline transporter. THE OPEN QUESTION IS NOT WHETHER SUCH AN ARM CAN KILL; IT IS WHETHER IT
CAN BE DELIVERED TO A TUMOUR THAT EXPRESSES NEITHER TRANSPORTER. That is a PHARMACOLOGICAL DELIVERY PROBLEM,
and the one stroma-directed radioligand therapy is built to solve: a target carried by cancer-associated
fibroblasts rather than by the malignant cell own lineage is, for that reason, NOT ERASED when the malignant
cell changes state. Depleting fibroblast-activation-protein-positive fibroblasts renders treatment-resistant
desmoplastic tumours susceptible to therapies they previously resisted (PMID 37607999, Nat Commun 2023).

WHAT THIS DOES NOT CLAIM. IT DOES NOT CLAIM TWENTY-TWO ROWS CLOSE. Reports 434, 447 and 450 each made that
claim and ALL THREE ARE WITHDRAWN. The arm is HYPOTHETICAL IN TWENTY OF THE TWENTY-TWO ROWS: what is
established is THE SPECIFICATION it must meet, and that the specification is MODEST and already met by a real
arm class in the two rows where delivery exists. NO CANINE STUDY MEASURES STROMAL TARGET EXPRESSION ACROSS
THESE NINE DISEASES, AND NONE MEASURES A PER-DAY KILL FOR A STROMA-DIRECTED RADIOLIGAND IN A DOG. THE PROGRAM
STANDS AT THIRTEEN OF TWENTY-TWO.

## Report 456 -- the candidate arm class is graded

Report 455 produced a SPECIFICATION -- two independence properties and 0.15 per day -- and named an arm class
that already meets it, restricted only by delivery. This report grades that candidate against three
conditions. ONE IS MEASURED, ONE IS ABSENT, AND ONE IS MEASURED AND NEGATIVE.

CONDITION ONE: DOES THE TARGET COMPARTMENT EXIST IN A DOG? MEASURED. RNA-sequencing of microdissected
cancer-associated stroma against MATCHED NORMAL STROMA from 16 non-metastatic and 15 metastatic canine
mammary carcinomas found 1438 DIFFERENTIALLY REGULATED GENES, with 132 separating metastatic from
non-metastatic stroma and COL6A5, F5, GALNT3, CIT and MMP11 specifically raised in the metastatic case (PMID
37391533, Ettlin 2023). Some of the strongest changes are CONSERVED ACROSS SPECIES in human fibroblasts
activated by transforming growth factor beta. THIS IS CANINE, MEASURED, AND MATCHED-CONTROLLED. It is NOT a
binding-site density: a radioligand delivered dose depends on target molecules per gram, and A TRANSCRIPT
COUNT IS NOT THAT QUANTITY. CONSERVATION OF A PROGRAMME IS NOT CONSERVATION OF A BINDING SITE.

CONDITION TWO: IS THERE A DELIVERY ROUTE THAT IS NOT TISSUE-SPECIFIC? ABSENT. Canine radionuclide therapy is
established, but EVERY route in it is tissue-specific: iodide via the sodium-iodide symporter reaches THYROID
CARCINOMA; MIBG via the noradrenaline transporter reaches PHAEOCHROMOCYTOMA; EDTMP via hydroxyapatite in
mineralised bone reaches PRIMARY BONE TUMOURS. THREE ROUTES, THREE TISSUE SPECIFICITIES, NONE TUMOUR-AGNOSTIC.
The nine open rows are soft-tissue and epithelial, so NOT ONE OF THE THREE REACHES THEM. The gap is not that
the isotope is unavailable; it is that NOTHING CARRIES IT to a tumour that expresses neither transporter and
is not bone.

CONDITION THREE: DOES THE DELIVERED ARM BEAT A BASELINE? MEASURED, AND NEGATIVE. In 35 dogs with primary bone
tumours given samarium-153 lexidronam at 37 MBq/kg, MEDIAN SURVIVAL WAS 100 DAYS AGAINST 134 DAYS for a
historical cohort of 162 dogs treated by amputation alone -- NOT SIGNIFICANTLY DIFFERENT -- and the authors own
conclusion is PALLIATION OF PAIN rather than tumour control, with 63 per cent showing improved lameness (PMID
17571994, Barnard 2007). SO THE ARM CLASS WHOSE FLAG PROFILE SATISFIES REPORT 455 SPECIFICATION HAS, IN THE
ONE CANINE SETTING WITH A SURVIVAL COMPARISON, FAILED TO BEAT THE CONVENTIONAL BASELINE. This repository
retains a method only if it beats a baseline. RECORDED AS A NEGATIVE RESULT.

WHAT THAT DOES AND DOES NOT INVALIDATE. It does NOT invalidate the flag profile: samarium-153 lexidronam is a
palliative bone-seeking beta emitter whose dose is LIMITED BY MARROW, delivered to a tumour that had usually
already metastasised, and the comparison is retrospective against a historical cohort. None of that argues
that a double-strand break is effluxed or lineage-read. What it DOES do is MOVE THE BURDEN. Report 455 could
be read as saying the hard part is delivery and the killing is solved. THE ONE MEASURED CANINE OUTCOME SAYS
THE KILLING IS NOT SOLVED EITHER -- not because the mechanism is wrong, but because THE DELIVERABLE DOSE WAS
NOT ENOUGH TO CHANGE SURVIVAL. THE SHARPENED FALSIFIER: not whether a radionuclide kills, but WHETHER A
TUMOUR-AGNOSTIC ROUTE CAN SUSTAIN 0.15 PER DAY IN A SOFT-TISSUE CANINE TUMOUR WITHOUT MARROW TOXICITY, since
marrow is what capped the one arm that was actually delivered.

THE STANDING. ONE of three conditions is MEASURED, in ONE of the nine diseases. One is ABSENT. One is MEASURED
AND NEGATIVE. THE PROGRAM STANDS AT THIRTEEN OF TWENTY-TWO AND THIS REPORT CLOSES NOTHING.

## Report 457 -- all twenty-two are decided; not all are closed

THE COMPLETENESS CAPSTONE. Reports 448-456 graded every axis and priced the forward path; the standing is
THIRTEEN CLOSED, NINE OPEN. This report answers a different question: IS THE ANALYSIS FINISHED FOR ALL
TWENTY-TWO, or are the nine open because something was never done? IT IS FINISHED. The nine are open as a
FINDING, not an omission.

EVERY ROW IS DECIDED AGAINST THE SAME UNIVERSE. All twenty-two are decided, NONE DIVERGES, and every one
faces the SAME NINE ROUTE KEYS -- the distinct count of universe sizes across rows is ONE. NO ROW IS CLOSED BY
HAVING BEEN ASKED AN EASIER QUESTION. Completeness of that universe against a NAMED EXTERNAL taxonomy was
already settled: report 267 rebuilt the candidate universe from HANAHAN 2022 HALLMARKS plus HOLOHAN 2013 and
VASAN 2019 resistance categories -- a taxonomy that DOES NOT KNOW THIS PROJECT EXISTS -- and reports
complete_against_taxonomy for ALL TWENTY-TWO ledgers with ZERO NEW GAPS, the sanctuary axis doubly grounded
and no route moved. This report INHERITS that rather than re-deriving it.

OPENNESS IS NOT AN ENUMERATION ARTEFACT. The obvious deflation is that the nine are open because they were
given fewer arms. THEY WERE NOT: open rows number nine with a MEAN OF 9.67 ARMS over a range of eight to
twelve; closed rows number thirteen with a MEAN OF 9.62 over nine to thirteen. A DIFFERENCE OF 0.05 ARMS IN
THE MEAN. So openness is a property of the arms TRAITS, not their NUMBER, which is what report 455 found
structurally: in the nine, no arm survives the full conjunction, and NO POTENCY REPAIRS A ZERO.

THE TEST THIS PROJECT WAS GIVEN, APPLIED TO THIS REPORT. All nine open rows traverse the IDENTICAL SEVEN
ROUTES. That is precisely the pattern this project was warned about when someone noticed its diseases
reporting suspiciously identical counts, and IT WOULD BE DISHONEST TO PRESENT A NINE-WAY EXACT MATCH WITHOUT
TESTING IT. Report 451 per-row bisection says the rows are NOT identical underneath -- the access each would
need spans 0.636 TO 0.953 ACROSS FIVE DISTINCT VALUES, so they land on the same side of every route boundary
at current parameter values while differing by up to 1.5x in what they would require to cross. BUT FOUR OF
THEM TIE EXACTLY AT 0.636: agasaca, gastric-intestinal carcinoma, mammary and oral squamous cell carcinoma.
FOUR ROWS AGREEING TO THREE DECIMAL PLACES IS NOT WHAT INDEPENDENT MEASUREMENT PRODUCES. It is FLAGGED as
PROBABLE RESIDUE OF SHARED CONSTRUCTION rather than as four independent findings, and it is THE NEXT THING AN
AUDITOR OF THIS PROGRAM SHOULD PULL ON.

WHAT 'FINISH ALL TWENTY-TWO' CAN AND CANNOT MEAN. FINISHED ANALYTICALLY: TRUE FOR ALL TWENTY-TWO. Each has an
enumerated universe complete against a named external taxonomy, ALL FOUR AXES GRADED (reports 448-453), a
FORWARD PATH PRICED in the axis own units (report 454), a STRUCTURAL REQUIREMENT stated as properties rather
than potency (report 455), and that requirement candidate GRADED AGAINST THREE CONDITIONS with its negative
result recorded (report 456). FINISHED AS CLOSURE: FALSE. Thirteen close; nine do not. THREE EARLIER REPORTS
CLAIMED OTHERWISE AND ALL THREE ARE WITHDRAWN. A route is closed only by a named mechanism whose evidence
meets the bar; sub-bar closure is structurally refused; open routes are reported faithfully and NEVER
PROMOTED. NINE ROWS ARE OPEN, AND SAYING SO IS THE DELIVERABLE.

## Report 458 -- the per-row threshold was false precision

Report 457 flagged a four-way tie at 0.636 as THE NEXT THING AN AUDITOR OF THIS PROGRAM SHOULD PULL ON. This
report pulls on it and finds TWO DEFECTS IN THIS PROGRAM OWN PUBLISHED NUMBERS -- ONE OF WHICH IS WORSE THAN
THE TIE. THE PER-ROW THRESHOLD REPORT 451 PUBLISHED TO THREE DECIMAL PLACES HAS A SEED-TO-SEED SPREAD OF
0.080, AND DOES NOT REPRODUCE AT ITS OWN DRAW COUNT.

DEFECT ONE: THE TIE IS REAL TEMPLATING. Stripping EVERY disease-specific arm from the four tied rows --
keeping only the six arms shared by all twenty-two -- returns THE SAME THRESHOLD TO THREE DECIMAL PLACES. The
disease own arms contribute essentially nothing, so the threshold is a property of the SHARED FORWARD
CATALOGUE plus the growth bar, which those four also share at 0.030. THE FOUR ARE ONE FINDING REPORTED FOUR
TIMES. That is NOT true of the other four priced open rows: strip their disease-specific arms and melanoma,
mast cell tumour, hemangiosarcoma and soft-tissue sarcoma become UNREACHABLE at any access up to 1.000, so
THE TEMPLATING IS LOCAL TO THE FOUR, NOT GENERAL.

DEFECT TWO: THE NUMBER ITSELF IS NOT STABLE. Re-bisecting the same quantity at the draw count report 451 used
gives 0.706, NOT THE PUBLISHED 0.636. It also drifts monotonically with the draw count and HAS NOT CONVERGED:
0.654 at 64 draws, 0.706 at 128, 0.706 at 256, 0.724 at 512, against a published 0.636. And at the published
draw count of 256, across three seeds it reads 0.706, 0.750 AND 0.670 -- A SPREAD OF 0.080, WHICH IS LARGER
THAN THE DISCREPANCY WITH THE PUBLISHED FIGURE. The quantity is a MONTE CARLO ESTIMATE PRESENTED AS A
DETERMINATE THRESHOLD. REPORTING IT TO THREE DECIMAL PLACES IS FALSE PRECISION, AND THIS REPORT RETRACTS THAT
PRECISION.

WHAT THAT COSTS. Report 457 said the eight rows are NOT IDENTICAL UNDERNEATH -- FIVE DISTINCT VALUES. Against a
spread of 0.080 that claim is TOO STRONG. The gaps 0.636 to 0.690 (0.054) and 0.917 to 0.953 (0.036) are both
INSIDE THE NOISE; only the gap from the low group to the high group, 0.227, SURVIVES IT. THE EIGHT ROWS
RESOLVE INTO TWO STRATA, NOT FIVE VALUES: about 0.64 to 0.69 for agasaca, gastric-intestinal carcinoma,
mammary, oral SCC and MELANOMA; about 0.92 to 0.95 for mast cell tumour, hemangiosarcoma and soft-tissue
sarcoma. Report 457 conclusion is PARTLY VINDICATED AND PARTLY WRONG: the rows are genuinely not all
identical, because two strata is more than one, but FIVE DISTINCT VALUES WAS AN ARTEFACT OF READING NOISE AS
SIGNAL. Report 454 '0.636 specification' should be read as ROUGHLY 0.7 GIVE OR TAKE 0.08.

WHAT IT DOES NOT COST. NONE of the qualitative conclusions move. THIRTEEN OF TWENTY-TWO STILL CLOSE. Either
stratum is STILL FAR ABOVE every measured non-substrate compound -- temozolomide reaches 0.33, and 0.561 with
the most favourable ultrasound factor -- so THE SPECIFICATION IS STILL UNMET BY A WIDE MARGIN AT ANY POINT IN
THE SPREAD. And report 455 requirement is UNTOUCHED, because it was a leave-one-out over VERDICT COUNTS rather
than a bisection: counts of closed rows are INTEGERS read off a fixed configuration, not a threshold located
by search.

WHY THIS WAS NOT CAUGHT EARLIER. EVERY BISECTION IN THIS ARC WAS RUN AT A SINGLE SEED, and a single seed makes
a stochastic quantity look determinate. The detector suite pins constant shapes, name collisions, duplicate
ownership, declared bounds and literal comparisons -- NONE OF WHICH CAN SEE THAT A PUBLISHED FLOAT IS NOISE.
THAT IS A GAP IN THE DETECTORS, not merely a lapse in one report.

AND THE DETECTORS IMMEDIATELY ANSWERED BACK. This report first draft COPIED 0.561 -- report 454 best enhanced
access -- as a BARE LITERAL into its own return dict. The prose-ownership detector CAUGHT IT AT ONCE: its
defect shape is a value QUOTED IN PROSE, OWNED BY NO CONSTANT, AND COPIED AS A BARE LITERAL, and report 454
prose had satisfied the first two FOR FOUR REPORTS without tripping anything. THIS REPORT SUPPLIED THE THIRD.
The literal was replaced with the product of report 454 own two owned factors RATHER THAN REPINNED, which is
what the audit own history says to do with a genuine instance. So the detector-gap finding needs qualifying:
the detectors CANNOT see that a published float is NOISE, but they CAN AND DID see that one was COPIED -- in
the very report complaining about them.

## Report 459 -- the headline did not survive its own seed

RETRACTS REPORT 454 THREE CLOSURES AND THE HEADLINE OF THIRTEEN. Report 458 found one bisected threshold
noise-dominated and recorded, as UNDONE WORK, that THE VERDICT ITSELF HAD NEVER BEEN TESTED THE SAME WAY --
every run in this arc used ONE SEED. This report tests it. THE PROGRAM STANDS AT TEN OF TWENTY-TWO.

WHAT THE TEST FOUND. Re-deciding all twenty-two rows across FIVE SEEDS splits them THREE WAYS, NOT TWO. CLOSED
AT EVERY SEED, ten: cns tumour, CTVT, leukemia, lymphoma, multiple myeloma, osteosarcoma, phaeochromocytoma,
pulmonary carcinoma, thyroid carcinoma, urothelial. OPEN AT EVERY SEED, nine: agasaca, gastric-intestinal,
hemangiosarcoma, histiocytic sarcoma, mammary, MCT, melanoma, oral SCC, soft-tissue sarcoma. SEED-DEPENDENT,
three: hepatocellular carcinoma, insulinoma, nasal carcinoma. THE THREE THAT DEPEND ON THE SEED ARE EXACTLY
THE THREE REPORT 454 CLAIMED TO CLOSE -- the entire difference between ten and thirteen.

AND IT CONVERGES THE WRONG WAY. The obvious defence is that the flipping is low-draw noise that settles once
the simulation is run harder. IT SETTLES IN THE OPPOSITE DIRECTION: raising the draw count makes those three
close LESS often, monotonically -- 3 of 5 at 96 draws, 2 of 5 at 256, 1 OF 5 AT 512 AND AT 1024 -- while three
control rows that closed at every seed HOLD 5 OF 5 AT EVERY DRAW COUNT TRIED. So the three are NOT near-closed
rows obscured by noise; THEY ARE OPEN ROWS THAT A COARSE SIMULATION OCCASIONALLY REPORTED AS CLOSED.

AT THE MOST ACCURATE SETTING, THE ARC OWN SEED LEAVES THEM OPEN. At 1024 draws the single seed that still
closes them is SEED 3. EVERY REPORT IN THIS ARC RAN AT SEED 1, AND AT 1024 DRAWS SEED 1 LEAVES ALL THREE OPEN.
The closures were not even propped up by the seed the arc happened to use; they were propped up by THE DRAW
COUNT BEING TOO LOW TO RESOLVE THE BOUNDARY THOSE ROWS SIT ON.

WHY A BOOLEAN CONJUNCTION CAN MOVE AT ALL. Closure here is a conjunction over route traversal, and traversal is
decided by SAMPLING TRAIT STATES. A row whose delivered kill sits FAR from every route boundary gives the same
answer at any seed -- which is why ten rows are immovable and nine are immovably open. A row sitting ON a
boundary is decided by WHICH STATES THE DRAW HAPPENS TO VISIT. Three rows sat on one, and the enhancement
report 454 applied MOVED THEM ONTO IT RATHER THAN PAST IT. THE RIGHT READING OF REPORT 454 IS NOT THAT THE
ULTRASOUND PATH CLOSED THREE ROWS; IT IS THAT IT MOVED THREE ROWS TO THE EDGE OF CLOSING, A REAL BUT SMALLER
RESULT.

WHAT THIS DOES AND DOES NOT CHANGE. RETRACTED: report 454 three closures, the headline of thirteen carried by
reports 454 through 458, and report 457 arithmetic of thirteen closed against nine open. Report 455 constant
recording 'the program stands at 13' is left in place as the historical record of what report 455 concluded,
exactly as the withdrawn headlines of reports 434, 447 and 450 are left in place; REPORT 459 OWNS THE CURRENT
FIGURE. UNCHANGED: the nine rows open at every seed are open at EVERY seed and EVERY draw count -- that
finding is STRONGER now, not weaker, because it SURVIVED A TEST THE CLOSURES DID NOT. Report 455 requirement
stands, being a leave-one-out over INTEGER VERDICT COUNTS at a fixed configuration. Report 456 negative result
stands, resting on a PUBLISHED CANINE SURVIVAL SERIES rather than this simulation. And THE MEASURED ULTRASOUND
ENHANCEMENT IS STILL MEASURED -- what is retracted is WHAT WAS CLAIMED TO FOLLOW FROM IT.

THE PROCEDURAL LESSON. EVERY QUANTITY THIS ARC LOCATED BY SEARCH OR SAMPLING HAS NOW FAILED A REPETITION TEST:
report 458 threshold moved by 0.080 across seeds, and this report headline moved by THREE ROWS. EVERY QUANTITY
IT READ OFF A FIXED CONFIGURATION -- verdict counts, leave-one-out tallies, arm inventories -- HAS HELD. The
distinction is not between important and unimportant numbers; it is between numbers a simulation ESTIMATES and
numbers it REPORTS. THIS PROGRAM PUBLISHED THE FIRST KIND WITH THE CONFIDENCE OF THE SECOND.

## Report 460 -- the forward path names one experiment

Report 459 retracted three closures and showed those rows sit ON a route boundary. This report asks what would
push them PAST it: ACCESS 0.505, A 1.53-TIMES ENHANCEMENT over the primate-measured baseline. Report 454
already catalogued three measured enhancement factors. ONE OF THEM CLEARS THE REQUIREMENT. IT IS NOT THE
CANINE ONE.

A THIRD CLAIM OF REPORT 454 FALLS. Report 454 reported that all three measured factors close the same thirteen
rows -- that the result SATURATES across a 1.43-times span. Re-tested at FIVE SEEDS and 1024 draws, THE SPAN
DOES NOT SATURATE: canine imaging in ten beagles at 1.19x gives access 0.393 and closes 1 OF 5 SEEDS; rabbit
drug temozolomide at 1.21x gives 0.399 and closes 1 OF 5; rat drug temozolomide at 1.70x gives 0.561 and
closes 5 OF 5 FOR ALL THREE ROWS. The saturation was the SINGLE-SEED ARTEFACT.

WHAT SEPARATES THE FACTORS IS NOT SPECIES -- IT IS WHAT WAS MEASURED. The temptation is to read this as rodent
optimism against canine realism. THAT IS THE WRONG AXIS. The canine study measured MRI CONTRAST ENHANCEMENT in
ten aged beagles -- a gadolinium chelate crossing an opened barrier. The rat and rabbit studies measured
TEMOZOLOMIDE ITSELF, by mass spectrometry, in cerebrospinal fluid or tissue against plasma. A contrast agent
and a cytotoxic are different molecules with different size and transport, so THE CANINE NUMBER IS NOT A LOW
ESTIMATE OF THE DRUG QUESTION -- IT IS AN ACCURATE ESTIMATE OF A DIFFERENT QUESTION. And the two DRUG
measurements disagree with EACH OTHER by 0.49 (1.21 against 1.70, same molecule, two species) while the rabbit
drug figure sits 0.02 from the canine contrast figure: THE BETWEEN-STUDY SPREAD FOR ONE MOLECULE IS
TWENTY-FOUR TIMES THE CONTRAST-VERSUS-DRUG DIFFERENCE, so attributing the gap to species is UNSUPPORTED BY
THIS EVIDENCE.

SO THE FORWARD PATH IS ONE EXPERIMENT, AND IT IS NAMEABLE: MEASURE TEMOZOLOMIDE IN CANINE CEREBROSPINAL FLUID
AGAINST PLASMA, WITH AND WITHOUT FOCUSED-ULTRASOUND BARRIER OPENING, BY MASS SPECTROMETRY. Every component
exists: the canine procedure is published in ten beagles with an intact barrier on follow-up imaging, the
assay is published in two other species, and temozolomide is a licensed drug. THE EXPERIMENT IS NOT NOVEL
PHYSICS; IT IS THE COMBINATION OF TWO PUBLISHED PROCEDURES THAT NOBODY HAS RUN TOGETHER IN A DOG. Its result
decides three rows IN ADVANCE, which is what makes it A TEST RATHER THAN A HOPE: at or above 1.53x,
hepatocellular carcinoma, insulinoma and nasal carcinoma close at five seeds and the program stands at
THIRTEEN; below 1.53x those three stay open and the program stands at TEN.

THE HONEST HEADLINE IS CONDITIONAL. TEN OF TWENTY-TWO CLOSE ON WHAT HAS BEEN MEASURED IN DOGS. THIRTEEN OF
TWENTY-TWO CLOSE IF THE RAT-MEASURED DRUG ENHANCEMENT TRANSFERS. That is more informative than either bare
number, and it is the form this repository own rules ask for: a closure NAMED WITH THE EVIDENCE IT RESTS ON,
and a prediction STATED WITH WHAT WOULD FALSIFY IT.

LIMITATIONS. The requirement of 0.505 is ITSELF LOCATED BY SEARCH -- the defect reports 458 and 459 found -- so
read it as ABOUT HALF, needing ABOUT A HALF-AGAIN ENHANCEMENT. ALL THREE ROWS RETURNING THE IDENTICAL
REQUIREMENT IS THE TEMPLATING PATTERN REPORT 458 DIAGNOSED in four other rows, and the same caution applies:
PROBABLY ONE REQUIREMENT REPORTED THREE TIMES, NOT THREE FINDINGS. The rat factor remains TRANSFERRED evidence
however well measured, and transfer across a barrier whose physiology differs between species is exactly the
substitution this repository orthology rule exists to prevent. AND AN EXPERIMENT BEING BUILDABLE IS NOT AN
EXPERIMENT HAVING BEEN BUILT.
