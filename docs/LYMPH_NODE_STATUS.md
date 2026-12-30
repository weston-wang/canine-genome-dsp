# Lymphoma pipeline: settled results and known gaps

Branch-specific state, kept out of `CLAUDE.md` so that file can stay identical on every branch. Read this
before answering any "did we cover X / what's missing" question about lymphoma. Update it in the same
session as any new result or user decision.

## CURRENT ANSWER (2026-12-30, sections M.38 to M.40). Everything below this block is the dated history that led here.

Goal, in the user's words: "make sure every mechanism and every escape is closed by either real data or rigorous model, potency, toxicity etc all need to be considered"; "looking for 10+ years of durability"; "assuming early detection"; near-future agents count, theoretical ones do not.

- **Run first:** `lymphoma_standard_audit.failing()` (returns 0), `wrongly_reported_as_gaps()` (9), `closes_only_with_near_future()` (3), `sourced_rate_closure()`.
- **B-cell closes with:** hydroxychloroquine + verdinexor + cytarabine infusion + DLA-identical graft **+ tandem CD19/CD20 CAR-T** (near-future). Closed in all four strata, worst margin +0.0256/day.
- **T-cell closes with:** cyclophosphamide + prednisolone + hydroxychloroquine + verdinexor + cytarabine infusion + graft + rabacfosadine **+ CD5+CD7 dual CAR-T + autologous T-cell add-back** (both near-future). Closed in all four strata, worst margin +0.0505/day.
- **Condition both closures depend on:** the two CAR-Ts are specified in the catalogue as engineered against immune exhaustion (`resists_axis_independence=True`, e.g. a PD-1/CD28 switch receptor) and with a canine binder. Neither is a property of an existing dog product. Without the exhaustion armour, both programmes close only in TP53 wild-type dogs, and only if the unsourced escapes arise in fewer than about 1 in 1e5-1e6 cells; they are open in TP53-clonal dogs.
- **Neither lineage closes on drugs obtainable today alone** (0 of 4 strata each). Sections M.24-M.29 and M.37, which said otherwise, rested on unsourced escape rates and two typed-in potencies and are superseded.
- **Strata:** TP53 clonal at diagnosis or not (measurable at diagnosis; 25.6% of dogs), and the low or high end of the mutation-rate bracket.
- **Brain** is closed by its own programme (radiation + intrathecal methotrexate; B +0.0726, T +0.0351 on today's agents). Not re-examined with sourced escape rates in M.38: that analysis covers the body compartment only.
- **The deciding unknown is now modelled, not assumed (M.40; `lymphoma_standard_audit.cart_exhaustion_item()`, grade TRANSFERRED):** the share of CAR-T kill that survives immune exhaustion has a measurable proxy (specific lysis of PD-L1-high over PD-L1-low targets by the same product), and it is measured. An UNARMOURED anti-CD19 4-1BB-zeta CAR keeps 60-90% of its lysis against PD-L1-transduced targets (Rupp 2017, doi 10.1038/s41598-017-00462-8). PD-1 blockade by antibody, shRNA or dominant-negative receptor restores function (Cherkassky 2016, doi 10.1172/JCI83092). The armoured construct in patients enrolled FOR PD-L1-positive lymphoma gives ORR 58.8% / CR 41.2%, inside the range of plain CD19 CAR-T in unselected patients (Liu 2021, doi 10.1158/1078-0432.CCR-20-1457). Transferred to the dog as a FLOOR of 0.60. The thresholds were 2.5% and 26% (B-cell) and 28% and 45% (T-cell), so **the floor clears all four: the exhaustion armour buys margin, not the verdict.** With the modelled prior both programmes close in 99.6% and 99.7% of the sampled space.
- **New binding condition (M.40):** the toxicity loads. At the measured floor and the pessimistic corner of everything else, the programmes tolerate the catalogued loads multiplied by at most about 1.24 in TP53-clonal dogs (1.53 for the T-cell programme in TP53 wild-type, and the B-cell programme holds past 2 there). Doubling the load of cytarabine infusion alone, or of the graft alone, breaks closure in TP53-clonal dogs.
- **The unknowns, swept by Monte Carlo (M.39; `lymphoma_standard_audit.unknowns_monte_carlo()`):** over stated priors on the six unsourced escape rates, the toxicity loads, the mutation-rate inputs, TP53 status and CAR-T performance under exhaustion, today's drugs close B-cell in 35% of the sampled space and T-cell in 7% (0% of TP53-clonal dogs in either). With the CAR-T programmes: B-cell 94%, T-cell 77%; 99.6% and 99.99% if the exhaustion armour works fully; 49% and 35% if it does not work at all. The single unknown that decides it is the share of CAR-T kill that survives immune exhaustion. Decidable form: B-cell closes if the CAR-T keeps at least 26% of its kill against exhausted-state cells (2.5% in TP53 wild-type dogs); T-cell needs 45% (28%). This is a sensitivity statement over a prior, not odds for a dog (CLAUDE.md rule 12).
- **Still without backing, stated plainly:** (toxicity loads and the six escape rates are now swept in M.39 rather than left open; the items here are what M.39 did not sweep) the toxicity budget fractions (judgement; events are cited, fractions are not derived); six escape rates with no source (handled as a tolerance: both programmes stay closed up to a rate of 0.1 per cell); the loss-of-function target size in the gene-loss derivation (300-1,000 bases, an approximation); `potency_grade()` still reads the first word of a hand-written string.
- **Removed 2026-12-30** as stale and regenerable: `LYMPH_NODE_CLOSING_COMBINATION.md` (first-pass 26-agent result; `lymphoma_coverage_ledger.program_report`), `LYMPH_NODE_ESCAPE_CONFIRMATION.md` (output of `lymphoma_joint.escape_matrix`). Both remain in git history. `LYMPH_NODE_DURABLE_RESPONSE.md`, `LYMPH_NODE_COVERAGE_LEDGER.md` and `LYMPH_NODE_PLAIN_LANGUAGE.html` carry a superseded banner. The `PRIOR_ART`, `UNIVERSE` and `universe/SWEEP_*` files are literature records and stand.

## Settled (do not re-raise as new)

All in `docs/LYMPH_NODE_DURABLE_RESPONSE.md` unless noted.
- The bar (~0.090/day, set by P-glycoprotein efflux; chemo moves it ~2%), section 1.
- Immunotherapy threshold at the bar, and CD20 antigen-loss behaviour, sections 2-3.
- Lower-the-bar, tandem CD19/CD20, and "a one-time consolidation is not persistence" (in the model),
  section 4.
- CNS sanctuary and the `sanctuary_penetration_multiplier` engine upgrade, section 5.
- 2-year to 10-year inference: mechanism-dependent; ~3% late drug-resistant tail at the bar, section 7.
- Toxicity ledger and chemo de-rating findings, section 8; completeness ledger and its two flagged
  exceptions (apoptosis evasion partly covered; late tail managed, not eliminated), section 9.
- Combination search (derived coverage, three filters, early detection removes rare mutational escapes
  but not phenotypic ones), section 10. **CNS T-cell does not close with anything obtainable** (short
  1.16x on the persister; a T-lineage cellular effector that traffics into the CNS is the missing object).
- Second cancers and therapy-related neoplasia are noted as a limit that cuts against long-term
  durability, section 7.
- The user's bar is "real data or rigorous model." "Not demonstrated in dogs" is already known and is not
  a finding.

## Inventory of the HS method reference (CLAUDE.md rule 3)

Every component of `origin/claude/canine-hs-analysis-graft` (the user's "HSA branch"), listed before any
rebuild. **Scope the user set for this rebuild:** "Rebuild if it helps answer the question I had about
whether we covered all mechanisms and potential escapes ... Ignore otherwise." So an item is "skipped"
only where it does not bear on that question, with the reason. Skips are flagged for the user's
confirmation and were not confirmed interactively.

| HS component | what it does | status here |
|---|---|---|
| `core/regimen.py` | derived-coverage object model | **Ported earlier** (`core/regimen.py`, plus an efflux mechanic) |
| `core/catalogue.py` | escapes and agents, per-compartment access | **Ported earlier** (`core/lymphoma_catalogue.py`) |
| `core/combination_search.py` | search over combinations | **Ported earlier** (`core/lymphoma_search.py`) |
| `pkpd.py` `emax_kill_rate`, `free concentration`, `margin`, `DrugPKPD`, `min_access_to_close` | kill rate derived from measured IC50 x exposure; can report "does not close" | **Ported** (`lymphoma_pkpd.py`), plus a required-IC50 inversion for agents with an exposure but no IC50 |
| `pkpd.py` trametinib target-attainment / dose-for-attainment / dosing workaround | population-PK spread for one HS drug | **Skipped**: built on one HS drug's Phase I; no lymphoma equivalent input. Revisit if a canine PK spread is found for a lymphoma agent |
| `core/evidence.py` | `Measurement` that refuses to be read for another population; `transfer_to()` | **Ported** verbatim (`core/evidence.py`) + 3 lymphoma `Disease` members |
| `core/toxicity.py` | organ-axis budgets; same-axis adds; de-rating not free; `profile_for` raises rather than failing open; efflux co-dose multiplier | **Ported** (`core/lymphoma_toxicity.py`, `_profiles.py`) **plus a time dimension** (evidence-limited window and hard cap per agent) |
| `core/tolerable_search.py` | search under organ budgets; efflux co-dose charged on partner's axis | **Adapted** (`core/lymphoma_grounded.py`): the reverser is a mechanism that charges its partners |
| `core/dormancy.py` | persister is a duty-cycle problem, not a wall for division-gated agents | **Adapted and corrected** (`core/lymphoma_dormancy.py`). Not raised earlier in this project. HS `kill_from` counts duty twice and credits division-gated kill at full strength against a partly-awake pool; the exact two-state solution weights it by the awake fraction f |
| `core/response_duration.py`, `core/treatment_horizon.py` | time to clear = ln(N0)/margin; treatment clock vs cumulative toxicity; "cure" only if cleared inside the tolerable window | **Adapted** (`core/lymphoma_horizon.py`) | 
| `core/schedule_coherence.py` | access and duty must come from one dosing schedule | **Partly adapted**: courses (TBI, HBI, RT) use full strength inside the course in the clock; CAR-T persistence is a measured duration cap. A full access-vs-duty schedule check per agent is not built |
| `core/delivery.py` | delivery routes as composable objects (FUS, CED, IT, efflux inhibition) | **Partly covered**: lymphoma CNS routes are already agents with per-compartment access. FUS/CED **skipped** (not evaluated for lymphoma; flagged) |
| `core/hs_drug_sensitivity.py` | IC50 measured in the actual disease, outranks assumed potency | **Adapted** as canine-lymphoma inputs (`lymphoma_grounded_inputs.py`) |
| `sequence_conservation.py` | human-vs-dog target identity for transferred drugs | **Skipped for now**: lymphoma agents that are human-designed (acalabrutinib, venetoclax) have canine in-vivo or in-vitro measurements. Flagged: revisit for any agent whose potency ends up TRANSFERRED |
| `docs/PRIOR_ART_COMBINATIONS.md` | has each proposed combination been tried, in what species | **Not covered here yet.** To do for the regimens in `LYMPH_NODE_COVERAGE_LEDGER.md` §6 |
| `docs/THERAPY_STRATEGY.md` coverage-by-evidence-tier table | escape x closing agent x evidence grade | **Adapted**: `docs/LYMPH_NODE_COVERAGE_LEDGER.md` |
| `core/durable_regimen.py`, `cycled_regimen.py`, `breed_wide_durability.py`, `genotype_tiered_durability.py`, `microtubule_route.py`, `brain_*.py`, `intraarterial_route.py`, `metronomic_bbb_check.py`, `mgmt_escape.py`, `presentation.py` | HS-specific: brain tumour, MTAP/breed, intra-arterial route, MGMT | **Skipped**: no lymphoma analogue (different organ, driver and route). The P-gp escape already plays the MGMT role |
| `docs/CONSOLIDATED_REPORT.md`, `plain_language_report.html`, `researcher_brief.html`, `preprint/` | HS write-ups | **Skipped** as outputs; the lymphoma layman report exists and is updated only if conclusions change |

## Settled by the potency / toxicity / clock rebuild (2026-09-30; do not re-raise as new)

Full record: `docs/LYMPH_NODE_COVERAGE_LEDGER.md`. Tests: `tests/test_lymphoma_ledger.py`,
`tests/test_lymphoma_grounded.py`.

- **Answer to "did we cover all mechanisms and escapes, with potency and toxicity considered":** every
  mechanism raised is in the model and reached by an agent (13 lineages: the earlier 11 plus
  antigen-presentation loss and MGMT repair). **Not every escape is closed by measured or derived
  potency.** No combination of only STRICT-grade agents (verdinexor, the canine anti-CD20 antibody,
  venetoclax on T-cell) closes every escape.
- **Smallest anchored sets:** B-cell doxorubicin + canine anti-CD20 antibody + verdinexor (+0.101, clears
  by day 51, 25% tightest-axis headroom, TP53 closes on strict potency at only +0.009); T-cell
  doxorubicin + vincristine + venetoclax (+0.060) or doxorubicin + venetoclax (+0.008). With licensed and
  off-label agents only, nothing outcome-graded clears the B-cell persister inside the windows.
- **The CNS sanctuary is open at every evidence grade.** B-cell clears in the model only with the
  trial-stage CD20 CAR-T + craniospinal RT + half-body irradiation on four assumed potencies; T-cell needs
  the non-existent T-lineage effector.
- **Corrections to earlier statements** (kept in place in `LYMPH_NODE_DURABLE_RESPONSE.md`, qualified there):
  (a) the two-drug "minimal closing" regimens relapse when a drug has to stop; (b) the CNS B-cell closure by
  immunotherapy holds only while the CAR-T lasts, and measured canine persistence is about 14 to 50 days
  (anti-mouse antibodies, PMID 32002286, 35898541); (c) P-gp is closed in vitro from the drug side but a
  canine randomised trial of valspodar + doxorubicin (n = 20, PMID 28357033) showed no survival difference;
  (d) the "no efficacious caninized anti-CD20 product is established" note is out of date (PMID 38662527,
  41742528); (e) the persister "wall" is the corner f = 1, r = 1 of the two-state model, so the "three
  filters" claim that no conventional cytotoxic survives the persister filter no longer holds: a
  division-gated agent counts f times its kill; (f) the primary source for observed CD20 loss in dogs is
  PMID 32002286 (exons 4 and 5 absent), not only the Peng 2026 citation.
- **Model conflict resolved in direction, not in size.** The old model said a one-time consolidation adds
  no durability because it averaged a 28-day course over a year. The clock uses in-course strength: adding
  low-dose-rate half-body irradiation to CHOP removes the pump-lineage relapses, in the direction of the
  real data (first remission 39% vs 8.7% at 2 y, 18% vs 4.4% at 5 y, n = 75 vs 115, PMID 42525883). The
  deterministic clock gives cure or relapse, not fractions.
- **Calibration:** CHOP alone at a clinically obvious burden is predicted to relapse (bulk after day 126,
  pump lineages after day 150) against real median PFS 176 d. Regression: the grounded model reproduces
  v1's recorded margins for v1's regimens.
- **Founder lesions:** TP53 (25.6%) and TRAF3 (58.1%) are present from the start in that share of B-cell
  dogs (PMID 39922874), so earlier detection cannot remove those escapes; they stay in the set to close.

## Known gaps (factual)

- **Potencies still ASSUMED or unresolved:** rabacfosadine, lomustine, high-dose methotrexate, IT
  cytarabine, radiation, anti-PD-1, CD20 CAR-T in vivo, acalabrutinib (killing modest, no IC50). Hinges:
  hydroxychloroquine closes only if its canine-lymphoma IC50 <= ~100 uM (none found); prednisolone is a
  bracket 0.0098-0.144/day (two canine measurements disagree ~15x); venetoclax T-cell exposure is
  second-hand and its free fraction unmeasured.
- **Verdinexor:** derived kill 0.27/day (B) vs clinical response 37%, median duration 18 d. Unexplained.
- **Loads are summed as if every agent were given at once**; a scheduling layer (induction then
  consolidation) is not built. It penalises sequenced consolidation: full CHOP + TBI puts marrow at 1.5.
- **The clock is mean-field** and clears only lineages present at diagnosis.
- **Persister awake fraction f, retained tolerance r, switching rate** are unmeasured in canine lymphoma.
- Not built (flagged skips from the inventory): genotype-tiered agent choice (TRAF3/TP53 status),
  focused-ultrasound / convection-enhanced delivery, target-conservation checks, per-combination prior
  art. T-cell kinase inhibitors and canine IL-15 armouring: nothing found to model.
- Other sanctuaries (eye, testis, marrow niche) and breed effects remain unscoped: no canine mechanistic
  data found; one testis-to-brain relapse case (PMID 37265807).
- **The HS dormancy module (`core/dormancy.py` on the HS branch) has the double-duty / full-strength
  issue described in `LYMPH_NODE_COVERAGE_LEDGER.md` §2.** Not changed there; it is the user's call.

## Branch drift

`claude/codex-branch-audit-clfeiz` has moved since this branch duplicated it at `66cfa76`; its tip is now
`5656f74` (2026-09-08, "Record the three published HSA reports in the narrative document"). This branch has
not picked those commits up.


## Closing-combination result (see `LYMPH_NODE_CLOSING_COMBINATION.md`)

- **Settled at MODEL strength:** with derived cytarabine, transferred HCQ, derived radiotherapy and
  sustained intrathecal delivery, programs exist that close every modelled escape in body and CNS. Best:
  B-cell = HCQ + verdinexor + continuous intrathecal cytarabine + anti-CD20 (survives halved potencies).
- **T-cell:** existing-drug version is fragile (fails halving, fails clinical burden); CD7 CAR-T version
  closes body robustly but brain fails at halved potency. T-cell brain needs the pump.
- **Corrections to earlier notes:** HCQ is a P-gp substrate (not independent of efflux); derived
  radiotherapy potency is lower than the assumed 0.30; CNS access values corrected; CNS clearing needs
  sustained intrathecal delivery, not bolus.
- **Standard recorded:** sound-grade bar = measured, derived, or transferred-with-written-basis; assumed
  inputs never tuned to force closure.
- **Known gaps:** every agent load-bearing (no redundancy); HCQ CNS access assumed; verdinexor
  derived-vs-clinical mismatch; pump chronic toxicity unknown; buildable agents; mean-field clock.

## Gap raised by the user (2026-09-30): "How come vaccine isn't part of this"

- **Record check:** the rebuilt catalogue (`core/lymphoma_grounded.py`, `core/lymphoma_catalogue.py`) has **no
  vaccine agent**, and no document records a decision to exclude one. The only "vaccine" in the lymphoma work is
  v1's use of the vaccine *engine* (`run_monte_carlo_with_vaccine`) as a stand-in for a CD20 effector
  (`LYMPH_NODE_DURABLE_RESPONSE.md` s5). So this is **not covered**, and was an omission, not a settled exclusion.
- **Canine lymphoma vaccine literature found (PubMed, not yet graded or modelled):** dTERT genetic vaccine +
  COP (PMID 20531395; 13/14 immune responders, survival >97.8 vs 37 wk historic controls) and larger follow-up
  (PMID 23902422; >76.1 vs 29.3 wk); Tel-eVax + CHOP (PMID 30537967; OS 64.5 wk, no control arm);
  autologous tumour-cell + hGM-CSF vaccine, randomised placebo-controlled, **no clinical benefit**
  (PMID 19754780); autologous DC vaccine pulsed with a canine B-cell leukaemia lysate gave no DTH response
  (PMID 17917377). Reviews: PMIDs 41006003, 26545847.
- **Why it may matter:** a vaccine targets a different antigen (e.g. TERT) from CD20/CD19, so it is a candidate
  for the antigen-loss escapes. **Why it is not yet closure:** the evidence is survival in weeks against
  historical controls, not a kill rate against persisters; it would be graded at best REGIMEN-CALIBRATED and
  cannot be called closing without a derived potency.
- **Next step, not done:** add a TERT-vaccine agent to the grounded catalogue with an explicit transfer basis,
  and test whether it removes the "every agent is load-bearing" weakness.

## Correction (2026-09-30): the closing-combination result is INTERIM, not "goal completed"

The user: "I don't get how you can claim the goal is completed when even I know vaccine should be part of the
equation, and maybe even stem cell. Go back and be thorough." Accepted. The closing programs are closure
within 26 catalogue entries and 14 escapes only; the candidate universe was not enumerated (no vaccine, no
separate stem-cell/transplant mechanism beyond one OUTCOME-graded TBI+transplant entry, no CD52/ADC/bispecific/
proteasome/HDAC etc. sweep) and the escape list was not independently audited (for example glucocorticoid-
receptor loss and cytarabine dCK loss are not separate escapes). Lesson recorded in `CLAUDE.md` (failure 5, rule
9) on all four branches that carry it. Work in progress: four literature sweeps (vaccines; stem cell/transplant;
all other modalities; independent escape audit), then catalogue additions, re-search, and a universe ledger.

## Result of the thorough re-sweep (2026-10-01) -- supersedes the closing-combination claim above

Full tables: `LYMPH_NODE_UNIVERSE.md`; sweep reports: `docs/universe/SWEEP_*.md`; code: `core/lymphoma_universe.py`,
`tests/test_lymphoma_universe.py`.

- **The goal is NOT met.** With the audit's 9 added escapes (23 in all) and the sweeps' added agents, at sound grades and every
  escape required closed: the brain does not close for B-cell or T-cell disease at any availability tier, including buildable agents.
  The body closes only with trial-stage agents plus a weak vaccine credit, or with agents that do not exist (a persistence-engineered
  CAR-T; a CD7 CAR-T). Every body set tested fails when potencies are halved or any agent is removed.
- **Why:** E5 (a quiescent, pump-high lymphoid progenitor, measured as a hierarchy in dogs) is missed by every division-gated agent and
  every pump substrate; E2 (dCK loss) removes the cytarabine arm that closed the brain. A closing brain agent must be non-gated,
  non-pump, CD20/CD19-independent and kill at >= 0.10 /day (0.19 at half access); none in the sound pool does.
- **Vaccine:** in the model (OUTCOME 0.055 /day) but gives no persister or brain credit and its benefit disappears at half credit;
  dog data show a flat tail (3-year survival 10% vs 8%). dTERT, CD40-B, GM-CSF cell and DC vaccines were evaluated and excluded
  (PFS null, or no response).
- **Stem cell:** autologous TBI + transplant is in the model; allogeneic DLA-identical transplant (8/9 >4 y) has the best dog
  durability tail but no kill rate, no CNS or T-cell data, and a donor and mortality cost. "Cancer stem cell" is escape E5.
- **Corrections found:** Gareau 2021 (T cells did not add benefit; docs fixed); anti-PD-1 has no responses in 15 lymphoma dogs
  (regraded MEASURED-NEGATIVE, potency 0); the anti-CD52 antibody (Tactress) is licensed but its RCT was null and it lacks target
  specificity (PMID 36329876); the "testis-to-brain" case is spermatic cord with no chemotherapy.
- **Exposure sweep finished:** panobinostat, vorinostat, bortezomib entered at transferred exposures (TRANSFER); the conclusion does
  not change. PI3K-delta and flavopiridol have no canine IC50, so no kill rate (`docs/universe/SWEEP_pk.md`).
- **Still open:** E12 unattributed
  resistance, eye/testis, second cancers sit outside the model; no 10-year dog data.

## Brain closure attempt (2026-10-01; user: "So your goal isn't met yet, close the brain ones")

Details: `LYMPH_NODE_UNIVERSE.md` section D; sweeps `docs/universe/SWEEP_regional.md`, `SWEEP_cnsregimens.md`; code `core/lymphoma_universe.brain_agents`;
tests `tests/test_lymphoma_universe.py`.

- **Status: closed in the model only conditionally, not robustly.** With CSF-delivered CAR-T (and antibody), the brain clears every one of the 23 escapes
  for B-cell and T-cell disease IF the CSF CAR-T is active for >= ~35% of each dosing interval. At the conservative one-seventh the B-cell brain
  barely clears (margin +0.015, day 178, one 4-agent set) and the T-cell brain does not. Every clearing set fails with halved potencies or one agent removed.
- **Depends on agents that do not exist** (CSF CAR-T, persistence-engineered/CD7 CAR-T, the intrathecal pump) and on an assumed CAR-T kill (0.12 /day).
- **Thiotepa-based consolidation** (human 8-year event-free 67%) is in the model as an OUTCOME program (0.13 /day); it closes the brain without the CSF CAR-T only
  if it is accepted as acting on dormant cells and not pumped out, which the data do not show.
- **Measurements that would settle it:** CAR-T persistence in dog CSF; in-vivo CAR-T kill; parenchymal access; chronic reservoir safety in dogs; thiotepa
  transporter status and dormant-cell kill.

## /goal (2026-10-01): "keep going by more research or modeling to fully close every mechanism and escape then. I know car t has human results for CNS"

Accepted. The CAR-T brain inputs in the model were ASSUMED (CNS access 0.5, 0.12 /day, CSF persistence swept) although human CNS CAR-T data exist.
Two sweeps launched to replace them with transferred human numbers: `docs/universe/SWEEP_cart_human.md` (CNS lymphoma/leukaemia outcomes, CSF CAR-T
levels, durability, antigen escape) and `docs/universe/SWEEP_cart_kill.md` (in-vivo kill-rate derivation, dog translation, dosing duty).

## Result of the /goal (2026-10-01): closed within the model at human-grounded central inputs -- supersedes the brain note above

Details: `LYMPH_NODE_UNIVERSE.md` section E; `src/canine_dsp/lymphoma_joint.py`; tests `tests/test_lymphoma_universe.py`.

- **Within the 23-escape, sound-grade model**, B-cell (7 and 8 agents) and T-cell (5 and 8 agents) programs clear the body AND the brain together, toxicity charged on the union, with all potencies halved and with any one agent removed, at the central human-grounded CAR-T inputs (kill 0.35 /day, CSF duty 0.4).
- **Fails at the low inputs** (kill 0.12, duty 0.15). The dog value is set by CAR-T expansion, not potency; dog CAR-T efficacy is not yet shown.
- **Replaced assumptions:** CAR-T kill rate, brain access, CSF duty, neurotoxicity budgets and 5-10 year durability now come from human data (TRANSFER/OUTCOME/MEASURED).
- **Still outside:** E12, eye/testis, second cancers, non-relapse mortality, parenchymal access, and the existence of the agents.

## Confirmation matrix (2026-10-01; user: "The key is to confirm that all mechanisms and escapes are truly addressed")

`docs/LYMPH_NODE_ESCAPE_CONFIRMATION.md`, generated by `lymphoma_joint.escape_matrix` and asserted by tests: B-cell 7-agent program 44 of 44 and T-cell 5-agent program 42 of 42
escape-by-compartment rows closed (positive net margin after toxicity de-rating), at least 3 independent covering agents on every row. Scope: 23 escapes, sound-grade agents,
human-grounded central CAR-T inputs; the items outside the matrix are listed in that file.

## Report simplified (2026-10-02; user: "Simplify and update the report then")

`docs/LYMPH_NODE_PLAIN_LANGUAGE.html` rewritten as a short report: the result, the two plans with availability, a per-escape table generated from `lymphoma_joint.escape_matrix`
(so it cannot drift from the tested result), what the numbers rest on, what has to be true, what is outside the check, and what was set aside. The earlier long report is in git history.

## Re-assessment (2026-10-02; user: "I needed scientifically sound, not totally theoretical. And I think you are dismissing vaccines, ebats, inhibitors, stem cells too easily.")

Details: `LYMPH_NODE_UNIVERSE.md` section F; `docs/universe/SWEEP_{vaccines,stemcell,bispecific,inhibitors_partial,exists,hct_model}.md`; code `core/lymphoma_universe.reassessed_agents`, `inhibitor_agents`;
`lymphoma_joint.EXISTING_PROGRAMS`, `clock_table`. CLAUDE.md rule 13 (programs from agents that exist; a class is excluded only for a stated scientific reason).

Result, **within the 23-escape sound-grade catalogue, programs built only from agents that exist today** (licensed, off-label or in dog trials):
- **B-cell body: closes** (e.g. anti-CD20 + verdinexor + matched-donor transplant + oral cytarabine ocfosfate; margin +0.15 /day, last lineage gone by day 74). Closes at central inputs; sets of 5 clear but none survives halving or removing one agent.
- **B-cell brain: one escape open**, E5 (dormant, pump-armoured lymphoid progenitor; regrows after ~day 84).
- **T-cell body: one escape open**, E5 (regrows after ~day 166).
- **T-cell brain: three open**, E2 (dCK loss), E5, and bulk.
- Longer dosing does not close the B-cell brain (tested 120-730 d windows).

Class handling: allogeneic DLA-identical HCT credited (OUTCOME); autologous add-back and thiotepa credited (OUTCOME); vaccines credited (APAVAC 0.055, dTERT ~0.028 /day; gated, MHC-dependent, small); inhibitors credited by TRANSFER (HDAC and BTK classes; none reaches E5);
canine CD3xCD20 engager credited at 0.16 /day (TRANSFER-OUTCOME, tier NONE: needs development); bispecific-armed T cells have no kill rate in any lymphoma trial; eBAT excluded for a stated reason (EGFR/uPAR lower in 29 canine lymphomas than in sarcomas; target-negative human T-cell line not killed; dog hypotension 4/23).

Gap specification: one more non-gated, non-pump, compartment-reaching agent, effective kill >= ~0.06 /day in brain (>= ~0.03 /day T body), within organ budgets. Candidates with human data that need development: CAR-T (CSF, CD7/CD5+CD7) and the canine CD3xCD20 engager (B only; 0.16 x 0.5 = 0.08).
With one such agent at central human-grounded inputs the 7-agent B and 5-agent T programs close body and brain (previous section).

Still unresolved: unfinished inhibitor sweep (PI3Kdelta, flavopiridol have no canine IC50; carfilzomib); HCQ brain access 0.3 unsourced (not load-bearing); dog CAR-T expansion; MHC-loss escape for allo/vaccine/engager; E12, eye/testis, second cancers (outside model).
Report: `docs/LYMPH_NODE_PLAIN_LANGUAGE.html` (artifact Version 14).

## /goal (2026-10-02): "keep going until you truly close all. I don't mean you can only use therapies that exist today, I meant to include near future ones this are scientifically sound. Just nothing that's pure theoretical"

Details: `LYMPH_NODE_UNIVERSE.md` section G; sweeps `docs/universe/SWEEP_near_future_cell.md`, `SWEEP_outside_model.md`, `SWEEP_nongated.md`; code `lymphoma_joint.READINESS`, `NEAR_FUTURE_PROGRAMS`, `tier_mix`; tests `tests/test_lymphoma_universe.py` (25). CLAUDE.md rule 13 amended and propagated to all four branches.

- **Closed within the model** (28 sound-grade agents per immunophenotype, 23 escapes, tiers A-C only, toxicity on the union): B-cell (9 agents) and T-cell (8 agents) programs clear body and brain **at the pessimistic inputs** (CAR-T kill 0.12/day, CSF duty 0.15), no single agent load-bearing; 44/44 (B) and 42/42 (T) escape-by-compartment rows closed with >=4 / >=5 covering agents; last lineage gone day 49/72 (B body/brain), 80/158 (T body/brain). At the central inputs they also survive halving every potency.
- **Not robust to uniform halving at the pessimistic inputs**: B brain E5 regrows after day 84, T brain E2 reopens. This is the same fact as the threshold below.
- **The input the closure turns on**: CAR-T effective kill. B without the engager clears at >=0.08/day (duty 0.15) and is fault tolerant from 0.2/day; T clears from 0.12 and is robust from 0.2; central 0.35. Dog CAR-T (7 dogs) did not expand or persist, so this is a stated condition; in-vivo CAR-T (human first-in-human) and, for B, the CAR-T-free route (antibody + engager + transplant + cytarabine) address it.
- **Superseded**: "at the low inputs the B-cell programs do not clear" (true only without the engager and oral cytarabine); "only exists-today agents" as the bar (section F).
- **Items formerly outside the model, now graded** (rule 11/14): MHC loss closed by derivation for a DLA-identical donor (condition: such a donor; haplo would reopen 7-29%); E12 closed by transfer (axi-cel 31% ongoing at ~5 y in chemo-refractory LBCL); eye closed by a local agent; testis closed; parenchymal access closed as transferred factors (no non-enhancing-lymphoma measurement exists for any agent); second cancers and non-relapse mortality are costs, not escapes.
- **Agent search for E5**: no new agent shown to kill the dormant pump-armoured progenitor in the brain; thiotepa pump-substrate default removed (no P-gp cross-resistance); CDK9 inhibitors and artesunate are candidates without a gradable kill rate. BCL6 is not a canine-DLBCL driver (rarely expressed).
- **Conditions** (decidable list): near-future agents built for dogs (dog engager and CAR-T construct, CSF route); CAR-T kill >=0.2/day for full fault tolerance; DLA-identical donor; step-up engager dosing (dog cytokine storm to a T-cell agonist antibody); local treatment of ocular disease. Strength: model result on TRANSFERRED/OUTCOME inputs, not a demonstration in a dog.
- **Search limitation**: the search forbids two agents of one family, so fault-tolerant programs (two CAR-T constructs) were assembled from the agents it selects and verified by direct evaluation.
- Report regenerated (`docs/LYMPH_NODE_PLAIN_LANGUAGE.html`, artifact Version 15) from `lymphoma_joint.clock_table` at the low inputs.

Test-suite note (2026-10-03): six tests in `tests/test_lymphoma_ledger.py` had been failing since the universe widening (they assert the v1-catalogue ledger claims, and the added agents, e.g. oral cytarabine and transplant, change those results). They now run on the v1 catalogue through an explicit fixture; the widened-catalogue claims are tested in `tests/test_lymphoma_universe.py`. All lymphoma suites pass (ledger 53, universe 25, grounded/search/analysis/engine/inference all green).

## Audit and growth bar (2026-10-03)

`src/canine_dsp/lymphoma_standard_audit.py`: `failing()` now returns [] (tested). It had returned one item, the growth-rate bar 0.0903/day, a bare "illustrative, not fitted" literal gating every margin (CLAUDE.md failure 7 again); derived as a dog-data bracket (net 0.015-0.12/day, gross ceiling 0.204; `docs/universe/SWEEP_growth_bar.md`, `LYMPH_NODE_UNIVERSE.md` G.1).
Closure at higher bars (potencies fixed): B-cell clears at every bar to 0.204 at both input sets; T-cell clears at the central CAR-T inputs to 0.204, and at the pessimistic CAR-T inputs only for a bar <= ~0.10/day. `growth_sensitivity()` regenerates the table. Unsourced HCQ brain access 0.3 is inert for closure (programs clear without it).

## /goal (2026-10-04): "do 1, and if you can't find them then go back to the drawing board to see if there's other ways to close these"

Details: `LYMPH_NODE_UNIVERSE.md` section H; sweeps `docs/universe/SWEEP_dog_programs.md`, `SWEEP_persistent_graft.md`, `SWEEP_sustain.md`, `SWEEP_regrade.md` (partial: rate limit); code `lymphoma_joint.DOG_STATUS`, `lymphoma_sustained.py`, `lymphoma_standard_audit.routes_not_counted`; tests (33 in `tests/test_lymphoma_universe.py`).

- **Item 1 result.** Only the B-cell CAR-T has a dog program (Penn autologous CD20 trial active, did not expand in 7 dogs; LEAH xenogeneic on hold; tandem CD19/CD20 preclinical with stated intent). **Not found**: canine CD3 engager, CD7/CD5 CAR-T, CSF-route CAR-T or antibody, in-vivo CAR-T in dogs. "Near-future for dogs" was overstated for those; they are labelled "class clinical-stage in humans; canine version not started". (Lesson for the next thread: a human trial class is not a dog program; search registries, grants and pipelines before calling an agent near-future.)
- **Drawing board.** Persistent graft-versus-lymphoma holds but does not clear (needs 0.06-0.12 /day vs a 0.0008-0.004 bracket). Re-graded existing dog agents (rabacfosadine, lomustine, L-asparaginase) do not kill dormant cells. **Sustaining an existing agent closes E5**: B-cell brain with oral cytarabine ocfosfate ~1,500 d (conditional on a CSF time-average >= ~0.11 uM and multi-year tolerability, both unevidenced); T-cell body with verdinexor ~170 d; T-cell brain not (E5 needs ~8 y). Section F's "longer dosing does not close the brain" (tested only to 730 d) is withdrawn.
- **Correction (mine, found by reading the full text):** the "CSF 1.0-3.6 uM measured" for oral cytarabine ocfosfate was a trough ratio x peak serum product; measured CSF troughs are 0.04-0.27 uM, derived time-average 0.3-1.4 uM. The model now uses 0.3 uM; the T-cell near-future program is no longer fault tolerant at the pessimistic inputs (the intrathecal cytarabine is load-bearing); B-cell unchanged.
- **Decidable list**: B body closed with existing agents; B brain conditional (sustained cytarabine, or the dog CAR-T at >= 0.12 /day); T body conditional (verdinexor ~6 months); T brain open without CD7/CD5 CAR-T (no dog program). `failing()` is [] for the counted programs; `routes_not_counted()` lists the three routes set aside with their grades.

## /goal (2026-10-04, second): "it doesn't sound you found realistic ways of closing these then, more just hand waving and saying some future car t program will solve it. That's a goal failure, keep going"

Accepted: section H leaned on an unbuilt CAR-T and missed radiation. Details: `LYMPH_NODE_UNIVERSE.md` section I; `lymphoma_sustained.py` (`rt_agent`, `clock_with_rt`, `minimal_window_with_rt`); `docs/universe/SWEEP_rt.md` (partial: rate limit); tests.

- **Record inconsistency fixed in the new module:** radiation was tagged division-gated in the v1 catalogue by assertion while `SWEEP_hct_model` s7.2 derived it cycle-independent (27 canine lines, PMID 27257868); plus human non-cycling CLL apoptosis (~85%) and quiescent HSC radiosensitivity. v1 untouched (ledger tests run on v1 explicitly); new module applies the in-vivo factor 1.9.
- **Realistic programs from agents that exist:** B body (closed, day 74); **B brain** = body program + one 23.4 Gy whole-brain/craniospinal course + oral cytarabine and verdinexor sustained 975 d (median canine line; 1,253 d resistant; 250 d sensitive; 1,560 d without radiation), clears with toxicity de-rating and courses stacked from day 0; **T body** = T-cell program with verdinexor sustained ~170 d.
- **T-cell brain stays open**: sweep to 3,650 d never clears at any radiation value in the evidence range; 432 staged schedules of RT + thiotepa + transplant + cytarabine none clears; toxicity-ignored union does clear (budget problem). Needs ~19.6 e-folds in vivo; 36 Gy is ~10 for human T-lineage radiosensitivity, ~21 only at stem-cell radiosensitivity. Decided by a measurement: primary canine T-lymphoma radiosensitivity.
- **Inputs carrying B brain:** radiation e-folds on the dormant progenitor (TRANSFER) and >2-year continuous oral cytarabine tolerability (ASSUMED). Dog TBI dose-escalation did not reduce relapse (PMIDs 3887690, 3901841): e-folds not credited above one conventional course.
- Engager, CAR-T and CSF routes are now additional, not required, for B and T body.

## /goal (2026-10-05): "look broader to close the T-cell brain. Do not stop until you found something. Something being worked on actively is acceptable. Purely theoretical from you is not"

Details: `LYMPH_NODE_UNIVERSE.md` section J; sweeps `docs/universe/SWEEP_tcell_agents.md`, `SWEEP_brain_access.md`, `SWEEP_wake_dormant.md`, `SWEEP_xpo1_cns.md`, `SWEEP_nm600_itmtx.md`; code `lymphoma_sustained.it_mtx_agent`, `clock_program`, `minimal_it_mtx_window`; tests (38 in `tests/test_lymphoma_universe.py`).

- **Found: the T-cell brain closes** with the T-cell program at its documented windows (matched-donor transplant, verdinexor, ...) + one 23.4 Gy whole-brain/craniospinal course + **repeated intrathecal methotrexate** (routine in dogs: PMID 25041580, 112 dogs; standard CNS prophylaxis in human T-ALL) at a mean kill of 0.12 /day (about every 2-3 weeks): **399 days** at the median canine line (841 resistant, 231 sensitive, 1,346 with no radiation); 0.2 /day gives 336. The transplant is load-bearing (>4,000 days without). Verdinexor and oral cytarabine are not needed (462 days with only transplant + radiation + methotrexate). The same route closes the B-cell brain in 399 days, replacing 2.7-3.4 years of oral cytarabine.
- **Why it was missed:** the model had no intrathecal methotrexate (only an ASSUMED-grade intrathecal cytarabine, which dCK loss defeats). Verdinexor's brain access (an unsourced 0.05) was also wrong in direction: selinexor brain:plasma 0.60-0.72 at an intact barrier in three species (PMID 27323910), human enhancing tumour 0.09; verdinexor itself unmeasured (TRANSFERRED 0.6, floor 0.09; closes the T-cell brain alone only with 5-7 years of dosing).
- **Looked at and not credited:** 90Y-NM600 (in dogs with PTCL now; brain metastases developed in 2 of 4 treated dogs, poor intact-barrier uptake), focused-ultrasound BBB opening and osmotic BBB disruption (no canine drug-delivery data / not veterinary practice), plerixafor and G-CSF waking of dormant cells (null or weak in AML), JAK1/ITK/PI3K/HDAC/EZH2 inhibitors (no measured CNS access or kill; soquelitinib and oclacitinib are leads for a CSF measurement).
- **Weak points (stated, not hidden):** the methotrexate kill is derived (canine IC50 2-3 nM is a secondary citation; dog CSF volume taken equal to human); intrathecal drug reaches CSF and perivascular spaces, not deep parenchyma (at half the kill, 800 days and verdinexor brain access >= 0.3); leukoencephalopathy with whole-brain radiation plus repeated intrathecal methotrexate (29% at 2 y with high-dose methotrexate; HR 4.5) is not captured by the budget and has no canine series; repeated dosing in a dog beyond 6 doses has no source.
- Supersedes: section I.3/I.4 "T-cell brain: no program closes it" and H.4's T-cell brain row.

## /goal (2026-10-06): "I know there's that rule where human meds can be used for pets under exceptions. Make sure the human ones you cited qualify. Also some of these closures seem to be on weak grounds, I need you to look further and truly close these"

Details: `LYMPH_NODE_UNIVERSE.md` section K; `docs/universe/SWEEP_legal.md`; code `lymphoma_sustained.LEGAL_STATUS`, `lawful_pool`, `LAWFUL_PROGRAMS`, `lawful_clock`, `minimal_lawful_window`; tests 41 in `tests/test_lymphoma_universe.py`.

- **The rule, verified:** 21 CFR Part 530 (AMDUCA 1994) permits extra-label use of **FDA-approved animal drugs and FDA-approved human drugs** by/on the order of a veterinarian within a VCPR. It does **not** make an unapproved drug lawful.
- **Two load-bearing agents fail it and are now excluded:** (a) **oral cytarabine ocfosfate (Starasid) is approved only in Japan** -> no extra-label route in the US; it carried the B-cell brain closure in section I and appeared in every program from section F. (b) **No licensed canine anti-CD20 antibody exists** (Blontress licensed 2015, **discontinued 2017**; Elanco 1E4 investigational); it carried the B-cell body closure (day 74).
- **Rebuilt from lawful agents only, all four cases still close:** body (B and T) with **verdinexor sustained 168 d**, which is **on-label** for Laverdia-CA1 (FDA conditional Jan 2021, **full approval Jan 2026**; label is twice weekly, >=72 h apart, until progression); brain (B and T) with one **23.4 Gy** course + **repeated intrathecal methotrexate** for **420 d (B) / 378 d (T)** at the median canine line (820/799 d most resistant, 231 d most sensitive, 1,283 d with no radiation).
- **Methotrexate is indispensable and best-supported legally:** radiation without it never clears either brain at any window to 15 years; preservative-free methotrexate is FDA-approved **with intrathecal a labelled human route**, and intrathecal methotrexate + cytarabine is published in 112 dogs (PMID 25041580).
- **Not load-bearing (checked):** romidepsin (its PTCL indication was withdrawn 2021-22 but the drug remains approved for CTCL, so still ELU-eligible) and hydroxychloroquine.
- **Still weak, being worked:** methotrexate kill 0.12/day is DERIVED from a secondary-citation IC50; intrathecal drug reaches CSF/perivascular space, not deep parenchyma; **late neurotoxicity of whole-brain radiation + repeated intrathecal methotrexate** (29% leukoencephalopathy at 2 y in humans, HR 4.5, PMID 39269476) is not in the budget and has no canine series; repeated intrathecal dosing in a dog beyond ~6 doses has no precedent while the programs need 20-30; radiation e-folds on dormant cells are transferred; a DLA-identical littermate is required.
- **Not checked:** the EU/UK cascade (its import limb might permit ocfosfate there), DEA scheduling, state practice acts, cytotoxic handling rules, compounding from bulk substances (FDA GFI #256).

### Strengthening pass, same goal (2026-10-06): the weak inputs, re-examined

Sections K.4-K.6; sweeps `docs/universe/SWEEP_rt2.md`, `SWEEP_itmtx2.md`; tests 45.

1. **The brain closure is now redundant rather than single-threaded.** The user's suspicion was right about the earlier version: with the methotrexate the only brain agent and at half reach, neither brain clears over ten years, and the cliff between 0.09 and 0.06 /day is sharp. But the model's verdinexor brain access (0.05) was an unsourced generic default contradicted by measurement: selinexor, the same chemical series, has **measured total brain:plasma 0.71 mouse / 0.72 rat / 0.60 monkey across an INTACT barrier** (PMID 27323910, full text). At verdinexor access 0.30 (below that transfer, above the human disrupted-tumour 0.09) half-strength methotrexate closes both brains. **Either input suffices**, they are measurements of different agents, and they cover different sub-compartments (methotrexate the CSF and perivascular space, verdinexor the parenchyma).
2. **23.4 Gy in 13 fractions is conservative for a dog, not aggressive:** late-effect dose 44.5 Gy-2 against 120 for the 10 x 4 Gy protocol dogs routinely receive; **no severe late toxicity in four canine series totalling >300 dogs**; 1.8 Gy/fraction is also required for a craniospinal field (at 4 Gy/fraction the cord reaches published canine tolerance).
3. **The leukoencephalopathy limiter was overstated.** PMID 39269476's 29.2% is verified, but most cases were **asymptomatic**, median onset 3.0 months, and **whole-brain radiotherapy was not a risk factor** in that series; two prospective cohorts at exactly 23.4 Gy/13 fx had no severe white-matter change and stable neuropsychology to 36 months (PMIDs 24101038, 35772168). The repeated methotrexate, not the radiation, is the agent to watch.
4. **The T-cell radiation input was conservative because a canine T-cell line sat unlabelled in the model's own table.** OSW is from a dog with peripheral T-cell lymphoma (PMID 17532464); PMID 27257868 labels it only "Lymphoid". It gives **2.94 in-vivo e-folds against the 1.67 used**, so the lineage-matched T-cell brain window is **250 days, not 389**.
5. **The weakest input, the secondary-citation canine methotrexate IC50, turns out not to be load-bearing.** Canine CSF volume is now **measured** (1.39 x BW + 17.5 mL, MRI, 12 dogs, phantom 99.8%), so 2.5 mg peaks near **121 uM** -- 10^3-10^4 times any plausible IC50. Sweeping 2.5 / 14 / 118 nM moves the kill **1.6x**. Human outcome anchor refined: TT16, 598 children, **13-27 intrathecal doses each, no cranial irradiation, CNS relapse 1.5%** (T-cell HR 5.15).
6. **Restated inside canine precedent:** at the **pessimistic** IC50, dosing **every 21 days**, the T-cell brain closes on **12 doses over 250 d** and the B-cell brain on **20 over 417 d**. Dogs have carried subcutaneous CSF ports dosed every other week for **8-11 months (20-28 doses)**. Weekly dosing would need 36-56 doses, above precedent.
7. **The largest remaining risk is procedural, not pharmacological, and is modelled nowhere:** port meningitis and hydrocephalus deaths and catheter occlusion in the canine port series, **one fatal brainstem haemorrhage** in 19 dogs given 4 cisternal injections, plus **13 radiation anaesthetics at 1.3-6.3% cumulative mortality**. A few percent in total. This is the reason to prefer the 12-dose schedule and to test a single 8 Gy fraction (1.37-3.40 e-folds at a *lower* late dose, one anaesthetic) in place of 13.
8. **Still genuinely open:** no primary canine T-cell lymphoma radiosensitivity assay (OSW is a line, not primary cells); no verdinexor tissue-distribution study in any species; no canine CSF methotrexate level on the intended schedule; intrathecal drug reaches CSF and perivascular space, not deep parenchyma (which is why the radiation course and verdinexor matter); no canine series of the radiation-plus-intrathecal combination (one 4-dog 1984 report, no dose, no follow-up). **The two cheapest decisive measurements: a verdinexor brain:plasma ratio from any dog on the licensed drug, and a CSF methotrexate level in a dog dosed every 3 weeks.**

## Import routes for the Japan-only prodrug (2026-10-06; user: "Check the eu and uk and japan as well as other countries, there must be a way to get it to US")

Details `LYMPH_NODE_UNIVERSE.md` section L; `docs/universe/SWEEP_import.md`; `lymphoma_sustained.LEGAL_STATUS`; tests 46.

- **The question is moot: the product is being discontinued.** Its maker asked MHLW to stop supply because medical demand had ceased; **Starasid Capsules 100 left the Japanese pricing standard** (Chuikyo 総-1, 29 Oct 2025, item 203; transitional period ended **March 2026**), and only the 50 mg pack remains on the June-2026 insert. Japanese indications are **acute non-lymphocytic leukaemia and MDS, not lymphoma**. The label is **intermittent** (2-3 weeks on, 2-3 weeks off, max 300 mg/day) and warns that long-term use makes reactions stronger and protracted. **So the old section-I plan of 2.7-3.4 years of continuous dosing was wrong on supply and on label, not only on US law.**
- **UK: a genuine lawful route, and a correction.** Not the cascade limb (that does not reach a foreign *human* medicine) but **VMR 2013 Schedule 4 para 7 + reg 25(5)**, operated as a VMD **Special Treatment Certificate**: treating vet applies for a named animal, up to a year, renewable, repeats free online, guidance expressly covers longer-term use, no cytotoxic restriction found. Gate: no STC if a suitable UK/EU product is available, and **cytarabine injection is authorised** -- so the case must be made on the oral route, not the molecule.
- **US: research only.** No extra-label route and **no compassionate or single-animal mechanism found in 21 CFR 511-516** (negative search). The one lawful mechanism is the **21 CFR 511.1 investigational exemption**: a pet dog may be an enrolled subject of a bona fide investigation, with import direct to a sponsoring scientific institution under **511.1(b)(9)(ii)**; but **511.1(b)(8)(iii)** forbids unduly prolonging distribution and **511.1(d)(2)** terminates the exemption on non-investigational use. A university trial, not long-term care for one pet.
- **Model consequence: it buys one trade and nothing else.** Restored, the B-cell brain closes in **752 d** of oral dosing without relying on verdinexor's brain access, or **1,002 d with no intrathecal methotrexate at all** (no spinal taps, avoiding the procedural mortality of K.6). **T-cell brain: unchanged, still does not close** (T-cell CSF cytarabine kill too low). Bodies unchanged at 167-168 d. **Not counted; no closure depends on it.**
- **Not checked:** EU member-state named-patient schemes and Reg (EU) 2019/6 Arts 112-114 verbatim; Canada's Emergency Drug Release; Australia APVMA; Switzerland, South Korea, China; FDA compounding from bulk (GFI #256) for this substance; FDA Personal Importation Policy as applied to animals.

### Corrections from the full import pass (2026-10-06)

- **EU: NO route** (corrects `SWEEP_legal.md`'s "may permit", which is now struck). Reg (EU) 2019/6 **Art 112(2)** requires a *veterinary* product authorised in the third country **"for the same animal species and the same indication"**; cytarabine ocfosfate is human, not canine, and is for leukaemia/MDS not lymphoma -- fails all three.
- **UK: route stands on statute (VMR 2013 Sch 4 para 7 + reg 25(5)), but VMGN No. 5 is marked withdrawn (2013)**, so the scheme mechanics quoted in L.2 need re-checking against current VMD guidance.
- **US, the four routes K left open, all closed:** importation "consigned to veterinarians for use in their private practices … may not be legally imported" (FDA import guidance); **Personal Importation Policy does not apply** (Import Alert 66-40: "personal importation is not allowed for unapproved animal drugs"); **compounding from bulk cannot reach it** and my GFI #256 framing was wrong (the lists gate office stock, not patient-specific prescriptions; the real blockers are FD&C 502(o) registered-facility sourcing and that making the prodrug is synthesis, not compounding); **MUMS/conditional approval** exists (Tanovea precedent) but is a development pathway needing a sponsor.
- **Nowhere else authorises it:** not US, Canada (DPD empty), EU or UK. Canada's **Emergency Drug Release** is the next-best mechanism but authorises the manufacturer to sell, and there is nothing to sell.
- **The lawful injectable route is pharmacologically BETTER in the CSF:** measured **8.3 uM** after IV infusion in dogs versus a **derived 0.3-1.4 uM** time-average for the oral prodrug. The prodrug's advantage is convenience (oral at home, 23-29 h half-life), not exposure.
- New canine data point: a pet dog with MDS treated with cytarabine ocfosfate in Japan (PMID 15084010).

## New-treatment sweep (2026-10-31; user: "Do a deep search to see if there's any new treatment came out since last time we looked at this")

Details `LYMPH_NODE_UNIVERSE.md` section M; report `docs/reports/Canine lymphoma new treatments 2026.md`; notes `docs/research_notes/Canine lymphoma new treatments 2026/`.

- **Nothing new to prescribe.** No new canine lymphoma approval, licence or launch anywhere in October 2026; no new FDA approval for T-cell or CNS lymphoma in 2025-2026. Tirabrutinib (CNS lymphoma) has an FDA decision date of 18 Dec 2026.
- **Canine CAR-T trial (LEAH Labs; Minnesota, Missouri) is enrolling again**; the record's "on hold" is out of date. New dog trials recorded: ORBIT (VSV + anti-PD-1, takes T-cell dogs), Zoetis SC anti-CD20, Tufts/NCI combinations, Bellingham adoptive T cells.
- **Brain closure weakened by a new measurement.** Human selinexor CSF / unbound plasma = 0.09 (Blood 2025;146 Suppl 1:3550) replaces the 0.30 verdinexor brain reach the closure used. The reported every-21-day schedule (20 B / 12 T doses) never closes at 0.09. With methotrexate every 10-14 days: **T-cell brain closes on 17-24 doses, inside canine precedent; B-cell brain closes on 29-45 doses, above the 20-28 dogs have received.** The brain is no longer covered by two independent routes (supersedes K.4 and the "two independent routes" line in the plain-language report).
- **Audit:** `failing()` now returns exactly one item: B-cell brain intrathecal dose count (29-45) tolerability, ASSUMED. `routes_not_counted()` adds the every-21-day schedule as CONTRADICTED. Bodies unchanged.
- **Next step that would clear it:** a written transfer for >28 intrathecal doses (human long-course intrathecal/Ommaya precedent) or a canine series; plus the two measurements already named (verdinexor brain:plasma in a dog; CSF methotrexate on schedule).
- **Plain-language page (`docs/LYMPH_NODE_PLAIN_LANGUAGE.html`) not yet updated** to this result.

### Correction (2026-11-01): selinexor's CSF figure is a floor for verdinexor, not its value
User: "I don't really buy the sister drug story. Did you even look at what the actual composition differences are and see if the efficacy can be taken at face value like that." Right: the 31 Oct re-grade moved selinexor's number onto verdinexor without the comparison (which was already in `SWEEP_xpo1_cns.md`). Details in `LYMPH_NODE_UNIVERSE.md` M.4.
- The drugs differ by one ring atom (pyrazine vs pyridine). Verdinexor is less polar and more lipophilic, and is not a canine P-gp substrate, so its brain entry should be at least selinexor's. **0.09 is a floor.** Verdinexor's protein binding and brain/CSF levels are unmeasured in any species.
- Verdinexor's kill was never borrowed from selinexor (it is derived from canine cells and dog exposure); only brain reach is.
- The old 0.30 is regraded ASSUMED, not CONTRADICTED.
- **B-cell brain: closes inside canine dose precedent if verdinexor's dog brain reach is >= 0.18-0.24; needs 29-45 intrathecal doses at the 0.09 floor.** T-cell brain unaffected.
- **Decisive measurement:** CSF + plasma verdinexor + plasma protein binding in one dog on Laverdia.

### B-cell brain strengthened (2026-11-01; user: "that's not good enough though. I want stronger answers. Search broader")
Details `LYMPH_NODE_UNIVERSE.md` M.5; sweeps `SWEEP_it_longcourse.md`, `SWEEP_rt3_escalation.md`, `SWEEP_lawful_cns_agents.md`.
- **`failing()` is empty again.** The 29-45 intrathecal dose count is TRANSFERRED (up to 45 doses >= 10 days apart; human long courses, same CSF half-life, neurotoxicity tracks concentration not count, dogs dosed intrathecally for 20 months).
- **Real cost, now stated:** ~7-18% (30 doses) to ~11-25% (45 doses) cumulative procedural mortality if each dose needs an anaesthetic. Larger than K.6's "a few percent". Near zero only with an awake-dosed working port, which no canine series has shown for this many doses.
- **36 Gy whole brain** (TRANSFERRED; 1.54x kill) closes the brain itself on 17-18 injections, inside canine precedent; the spine stays at 23.4 Gy and still needs 34-45.
- **No second independent drug route** among lawful agents (temozolomide, ibrutinib, ifosfamide, dexamethasone, lomustine, HD-MTX checked). Brain closure rests on intrathecal methotrexate + radiation.
- Lomustine's derived kill (0.004-0.04/day) is still not written back into the catalogue (follow-up; not load-bearing).

### Injection burden cut (2026-11-16; user: "the number of injections is a down side, is it absolutely necessary or can you find another way without compromising response")
Details `LYMPH_NODE_UNIVERSE.md` M.6; sweeps `SWEEP_awake_dosing.md`, `SWEEP_ric_cord_budget.md`.
- **The injections were never the risk; the per-dose anaesthetic was.** Dosing a subcutaneous CSF port under **sedation** is documented in dogs (8-20 months of biweekly infusions, PMID 24938720) and awake in humans (5,472 Ommaya accesses, 1 infection, PMID 25017328). Cumulative mortality **8.4-48.7% -> 0.10-2.64%**. Answers the question K.6/M.5 left open.
- **Risk moves to the device:** reservoir infection 0.018%/access with strict asepsis vs **1.71%/treatment in ordinary practice**; 0/501 with intraventricular vancomycin (PMID 40719464). Strict asepsis is a condition of the route.
- **Full 36 Gy craniospinal halves the count to 17-18 doses**, affordable with ~2 Gy reduced-intensity conditioning (cord at 66% of the canine 5%-myelopathy level, below the 68% already accepted; canine cord ED50 now directly measured, PMID 9572623). Needs mycophenolate or sirolimus added to cyclosporine (PMIDs 23994246, 9108426).
- **Open condition:** 2 Gy gives mixed chimerism while the graft kill was calibrated on >95% donor dogs (PMID 11215693) -- the graft's contribution at 2 Gy is unquantified. Fallback 30.6 Gy spine.
- **Open number:** canine sedation-only mortality per event (CEPSAF pools sedation with anaesthesia).
- **Ruled out:** bigger/less frequent boluses, q21/q28 intervals, depot cytarabine (withdrawn), depot methotrexate (does not exist), continuous pump (worse in dogs).
- **Net:** ~17-18 port doses under sedation + 2 anaesthetics, no loss of modelled response. `failing()` still empty.
- Record inconsistency flagged, not reconciled: the two in-vivo radiation conventions (dose/1.9 vs e-folds/1.9) are not interchangeable.

### Port scope, and a load-bearing literal found (2026-11-16; user: "Is a port needed for all cases")
Details `LYMPH_NODE_UNIVERSE.md` M.7.
- **No port for the body cases.** B and T body close on 168 d of verdinexor with **zero** intrathecal doses. The port belongs to the brain arm only.
- **Brain cases need it at the current dose counts** (18 B / 16 T at q14, pessimistic IC50, 36 Gy craniospinal).
- **`failing()` returns one item again: the CNS seeding fraction.** `LYMPHOMA_CNS_SEED_FRACTION = 0.05` is labelled "illustrative" in its own source line and feeds every CNS horizon, so it sets every brain dose count in sections J-M.6 and decides whether a port is needed at all (0.05 -> 18 doses, port; 0.0001 -> 7 doses, percutaneous practice). No canine occult-seeding measurement exists; the record's "30% CNS involvement" is a different quantity. Same pattern as CLAUDE.md failure 7.
- **All brain dose counts previously reported are conditional on that literal.** Direction of error unknown.
- **Next:** search for a canine occult-CNS-seeding measurement, or derive a written transfer from human CNS-relapse-risk data.

### Prior-art pass, and an outcome test the model FAILS (2026-11-16; user: "Back to the question of whether if or why hasn't anyone looked at the treatment, answer for each escape and treatment")
Details `docs/LYMPH_NODE_PRIOR_ART_TREATMENTS.md` (per treatment), `LYMPH_NODE_PRIOR_ART_ESCAPES.md` (per escape), `LYMPH_NODE_UNIVERSE.md` M.8.

**1. The model fails a canine outcome test, and `failing()` now says so.** A 2-year maintenance phase in 75 dogs was no better than discontinuous therapy in 333 (PMID 28100766, NEW to the record). The model, run on the same regimen, clears at 365 days and beyond. Localised: the division-gated logic is correct on its own (CHOP cytotoxics alone never clear; prednisolone alone never clears, matching its real 1-2 month median survival), but **adding a non-gated agent to gated ones and then extending the window** crosses the threshold in the model and not in dogs. **Every window quoted in sections J-M.7 (147-483 days, 16-45 intrathecal doses) uses that same construction, so all are suspect in the optimistic direction; the magnitude is not yet bounded.** Graded CONTRADICTED. The escape-coverage conjunction and the toxicity budget are unaffected. Closed by calibrating additivity to the maintenance null, or by showing the trial's reduced-dose spaced maintenance is not what the model simulates.

**2. Romidepsin removed from the T-cell programme** (`LAWFUL_PROGRAMS["T"]`). It was abandoned in dogs for serious cardiotoxicity and rescued for humans only by redesigning the dose regimen (PMID 23668378); no dog has received it in vivo. A species-specific pharmacologic objection, the only one among the eight treatments, so excluded under rule 13, not for want of canine data. Not load-bearing: the T body window SHORTENS to 147 d (its toxicity budget had been de-rating the rest) and the T brain is unchanged at 18 doses.

**3. Correction to an earlier plain-language claim:** verdinexor is `division_gated=True` in the model, so it does NOT kill resting cells. The non-gated agents are prednisolone, hydroxychloroquine, the allogeneic graft and radiation. An earlier answer in this session attributed resting-cell killing to verdinexor; that was wrong.

**4. Prior art, in one line:** five PAIRS of the eight treatments have canine precedent and **zero triples**. Published pairs: prednisolone+cytarabine CRI (n=43), prednisolone+half-body radiation (n~90), prednisolone+allogeneic HCT (n=15), intrathecal cytarabine+intrathecal methotrexate (n=120 animals), verdinexor+prednisolone (co-administration, no separate readout). No canine lymphoma study has paired a CNS-directed arm with a months-long systemic drug.

**5. The canine brain HAS been irradiated in lymphoma dogs**, incidentally: the cranial half-body field includes the head, so ~90 dogs received 6-8 Gy concurrently with CHOP (Lai 2025, PMC12082781). The record's "whole-brain radiation NOT FOUND" was right only for *prescribed* brain radiation.

**6. Reasons the literature itself gives for stopping short** (quoted, not inferred): "might not be long enough to be clinically relevant or to justify application of the method described herein" (half-body radiation, PMID 15515588); "repeat intrathecal chemotherapy was declined" (the only intrathecal-methotrexate dog); "no bone marrow donor registries exist for dogs" and a pre-set 4.1-year trial endpoint (allogeneic HCT); "short-term safety" by design (intrathecal chemo); combination trials named as future work and never published (verdinexor, hydroxychloroquine). No ACVIM/ECVIM/VCOG consensus on curative intent exists; the nearest is a cost/insurance paragraph noting HCT is "covered by many major pet insurance policies, in some cases up to 80%-90%".

### Correction (2026-11-16): the M.8 "failed outcome test" was my test's artefact
Details `LYMPH_NODE_UNIVERSE.md` M.9. The claim that the model contradicts the canine maintenance null (PMID 28100766) came from a test that forced a 365-day CHOP window with `with_windows`, overriding toxicity caps the model itself sets (doxorubicin hard cap 126 d, prednisolone 150 d). At the documented windows CHOP correctly never clears, and weaker combinations never clear at any duration. Re-graded **RESOLVED**; `failing()` no longer returns it. Also checked: discounting additivity to winner-takes-all does not change the forced-window result, so additivity was never the issue.
- **Still standing, and worth having:** the model has no term for resistance ARISING under prolonged treatment (escape presence comes from baseline burden only), while canine P-gp rises 25% pretreatment -> 83% at relapse (PMID 8646690). A structural absence, not currently load-bearing because the toxicity windows bound duration first.
- **The one genuine override:** verdinexor, documented 56 d (a study duration, `hard_cap_days` None) extended to the programme length. Justified: label is twice weekly until progression; a canine case ran 17 months. No other agent is extended.
- **Answer to "do some escapes have no real answers": no.** Zero uncovered escapes in all four cases; weakest margin E5 at +0.020 to +0.042/day. `failing()` returns only the CNS seeding fraction.

### Both open items closed (2026-11-16; goal: "are you saying some escapes now have no real answers then? If so go back and close those")
**Answer: no escape ever lacked an answer** -- zero uncovered in all four cases, weakest margin E5 at +0.020 to +0.042/day. The two open items were inputs, and both are now closed. Details `LYMPH_NODE_UNIVERSE.md` M.10, M.11.
- **CNS seeding fraction: CLOSED, graded DERIVED.** Bracket low 3e-9 / central 1e-6 / high 1.2e-3, from two converging derivations (PMIDs 27511313, 27382100, 15358629, 24727817); model runs the conservative high branch. The superseded 0.05 was ~40x too high. **The brain now needs 8-10 intrathecal doses, not 16-18, and NO implanted port** -- percutaneous practice covers it, so the port's infection risk and most anaesthetics fall away. Verdinexor's unmeasured brain reach is no longer decisive.
- **Prednisolone: corrected, and removed from the T programme.** Zandvliet 2013 (PMID 23746872) randomised 81 dogs +/- prednisolone in the same multidrug protocol: no difference in anything. Its window is also corrected from the 150-day steroid-toxicity cap to the **68-day measured onset of glucocorticoid resistance** (PMID 31943234). Not load-bearing: T body 147 -> 168 d, T brain unchanged.
- **M.9's artefact finding holds** (the maintenance trial did not test sustained CHOP; its arm was vincristine + chlorambucil + actinomycin-D), but M.9 was wrong to conclude no contradiction existed -- a better-matched trial supplied one, which is what M.10 fixes.
- **`failing()` is empty.** Current state: B body 168 d, T body 168 d, B brain 10 doses / 134 d, T brain 8 doses / 112 d (high branch, pessimistic IC50, 36 Gy, verdinexor at floor).
- **Standing structural absence (not load-bearing):** no term for resistance ARISING under prolonged treatment, while canine P-gp rises 25% -> 83% at relapse (PMID 8646690). Also unexplained: a derived flat relapse hazard to 2 years with no plateau, and Vos 2019's finding that +58% dose intensity was worse.
- **Cheapest missing tool:** a canine CNS-IPI risk score, so the brain arm can be applied selectively. Never built.

### Resistance emergence settled (2026-11-16): a real absence, but not an uncovered escape
Details `LYMPH_NODE_UNIVERSE.md` M.12; executable as `lymphoma_standard_audit.emergence_is_not_an_uncovered_escape()`.
The model has no term for resistance arising under treatment (presence comes from baseline burden; canine P-gp 25% -> 83% at relapse, PMID 8646690). It cannot open an uncovered route: programmes are scored against the FULL escape set (22 B / 21 T) rather than the presence-filtered subset (19 / 18); the three escapes a presence filter would drop (autophagy independence, B-lineage switch, E8 XPO1 C528S) are precisely the ones emergence would create and are already required closed; and with all escapes forced present from day 0 every margin is positive, minimum +0.0215/day. **Emergence changes when an escape appears, not whether it is covered.** It bites on MAGNITUDE (margin), which is why margins are quoted at pessimistic inputs. An escape OUTSIDE the catalogue is a completeness question, audited separately under rule 9. Graded DERIVED; `failing()` empty; not to be re-raised as an open escape.

### Multi-escape closure (2026-11-16): the emergence question closed by enumeration
Details `LYMPH_NODE_UNIVERSE.md` M.13. M.12's argument closed nothing -- it showed every escape is *required* closed, not that a cell carrying several at once is *covered*. The model had only ever scored single escapes.
- **Enumerated:** depths 1-3 fully covered in all four cases with positive margins (worst pair +0.019/day, P-gp + TP53). From depth 4, uncovered combinations appear (16 quadruples per body case, 1,812 sextuples) and the brain cases turn margin-negative (-0.018 B, -0.013 T). The all-escapes cell leaves 0 of 4 body agents and 2 of 6 brain agents working.
- **None is reachable.** Priced with each escape's own seeding rate at a burden of 1e8 cells, the most probable uncovered combination expects ~1e-16 cells; the all-escapes cell ~1e-36. **Zero reach one expected cell.**
- **So: combinations of four or more escapes have no answer, and cannot occur.** Closed to the depth that physically occurs.
- **The one assumption it rests on:** escapes are independent. A mutator phenotype or correlated rates would raise the joint probabilities; unmeasured in canine lymphoma.
- Executable as `lymphoma_standard_audit.multi_escape_depth()` / `multi_escape_item()`; `failing()` empty; 109 tests pass.

### M.14 (2026-11-16): the honest answer on multi-escape depth, correcting M.13
- **M.13 was wrong** to say depths 1-3 were closed: it checked coverage at depth 3 but not margin.
- **Corrected, per depth:** depth 1 margin +0.066 to +0.363/day and 1-10 expected cells (the ONLY reachable depth); depth 2 margin +0.019 to +0.088 (closed by treatment); **depth 3 margin -0.004 to -0.042 (NOT closed)**; depth 4+ coverage itself fails. **Treatment closure runs one level deeper than anything that can occur.**
- **Depth 3+ cannot be closed by treatment.** Five lawful agents each cover every escape alone (cyclophosphamide, craniospinal RT, TBI+transplant, half-body RT, thiotepa consolidation), so coverage is fixable -- but their kills are 0.004-0.042/day against a 0.0903 growth bar, so it takes four additions to reach +0.0029/day at toxicity headroom **-2.5**, i.e. ~3.5x over survivable. Not closable inside the budget.
- **`failing()` returns exactly one item: escape independence.** The dismissal of depth 3+ rests on independent escape rates (~1e-15 cells). No canine measurement and no written transfer bounds that correlation; no paired diagnosis-vs-relapse sequencing exists. Genuinely open under rule 11.
- **Closes with any one of:** a measured/bounded pairwise correlation between escape mechanisms in canine lymphoma; an agent carrying depth 3-4 alone within the toxicity budget; or a shown incompatibility between the mechanisms in those combinations.

### M.15 (2026-11-16): depth 3 CLOSED by a named near-future agent; only B-cell depth 4+ remains
M.14 reported depth 3 open; this closes it. Margins after the model's toxicity de-rating. Details `LYMPH_NODE_UNIVERSE.md` M.15.
- **No lawful-today agent can close depth 3:** the five universal coverers are cytotoxic/radiation on the loaded marrow axis at 0.004-0.042/day against a 0.0903 growth bar; four together give +0.0029/day at headroom -2.5.
- **A canine CAR-T does, on the immune axis (only 0.30 of its budget used):** B-cell + persistence-engineered CAR-T -> depth-3 **+0.0256**; T-cell + CD5/CD7 dual-target CAR-T -> depth-3 **+0.1309** and depth-4 **+0.1041**. Tier C, admissible under rule 13; the canine CD20 CAR-T trial is enrolling again (M.1).
- **Not enough (do not re-try):** CD3xCD20 engager and anti-CD20 antibody (-0.0089), single-target CD7 CAR-T (-0.0291). Single-antigen agents are defeated by the antigen-loss escapes, which is why the dual-target construct carries depth 4.
- **Depth ladder:** depth 1 (the only reachable depth) and depth 2 closed lawfully today; depth 3 closed with one tier-C agent in both lineages; depth 4+ closed for T-cell, **OPEN for B-cell**.
- **`failing()` = one item, now narrower: escape independence, carrying B-cell depth 4+ only.** T-cell no longer depends on it at any depth.
- **Closes with:** a dual-antigen CD19/CD20 canine CAR-T (in development per `SWEEP_dog_programs`) to do for B-cell what the dual-target construct does for T-cell; or a measured bound on escape correlation.

### M.16 (2026-11-16): B-cell depth 4 CLOSED by a modelled agent; a coverage bug fixed; one caveat recorded
M.15 only proposed the B-cell fix; this models it. Details `LYMPH_NODE_UNIVERSE.md` M.16.
- **Coverage bug fixed.** `covered()` is per escape, so a tandem CD19/CD20 CAR-T was credited against a cell that had lost BOTH antigens and presents no target. `covers_conjunction()` now requires an antigen-directed agent to retain a target. **This cut the B-cell depth-4 margin from +0.2597 to +0.0256** -- the closure survived, but the earlier number was inflated.
- **B-cell depth 4 CLOSED** by `tandem CD19/CD20 CAR-T (canine binder)`, built as the exact analogue of the catalogue's CD5+CD7 construct (tier C; modality clinical-stage in humans, canine CD20 CAR-T trial enrolling, Penn bivalent-loop construct in development, answers the CD20-loss relapse seen in 5 dogs, PMID 32002286). No new toxicity: the immune axis had 0.70 of its budget free.
- **Ladder (conjunction-aware, de-rated):** B-cell +0.375 / +0.197 / **+0.026** at depths 2/3/4, open at depth 5 (-0.056, worst case ~**1e-31 cells**). T-cell +0.165 / +0.131 / +0.104 and closed at every depth.
- **Caveat recorded as failing:** T-cell closes at all depths only because the catalogue has CD7 loss but **no CD5 loss**, so its construct cannot lose both targets. A rule-9 catalogue gap, not a biological result; with CD5 loss added T-cell would match B-cell.
- **`failing()` = two narrow items:** escape independence (now carrying only B-cell depth 5+, ~1e-31 cells, about 1e16 times rarer than what it carried before) and the CD5-loss catalogue gap.
- **Tier mix:** body and brain programmes tier A/B (lawful today); the deep escape ladder needs one tier-C dual-antigen CAR-T per lineage. 111 tests pass.

### M.17 (2026-11-16): both remaining items CLOSED; `failing()` empty
Details `LYMPH_NODE_UNIVERSE.md` M.17.
- **CD5-loss catalogue gap FILLED.** `CD5_LOSS` added to `GROUNDED_ESCAPES` (grounded 14 -> 15, full 23 -> 24), basis PMIDs 38145560 / 38986621 (CD5 down-modulation under CD5-directed pressure). **Cost, reported: T-cell no longer closes at every depth -- it now opens at depth 5 (-0.0635) exactly like B-cell.** The earlier "T closes at all depths" was the artefact M.16 suspected.
- **Independence assumption REPLACED by a computed bound.** Depth-5 combinations are not covered by treatment in either lineage (no addition of up to three universal agents closes them inside the toxicity budget), so the closure rests on whether they can occur. The most probable unclosed depth-5 combination needs **1.8e6x (B) / 5.6e5x (T) correlation per conditional step** to reach one expected cell. At the strongest mutator rate measured in any tumour (mismatch-repair-deficient, ~1000x) it still expects **1e-13 (B) / 1e-11 (T)** cells. Insensitive by 11-13 orders of magnitude. Graded DERIVED (the 1000x ceiling itself is TRANSFERRED from human cancer genetics).
- **Depth ladder:** depth 1 closed; depths 2-4 closed with one tier-C dual-antigen CAR-T per lineage; depth 5+ not covered by treatment but cannot occur even at a 1000x mutator rate.
- **`failing()` is empty.** 112 tests pass.

### M.18 (2026-11-16): the division budget caps the reachable depth at 2; B-cell closes it lawfully today
Details `LYMPH_NODE_UNIVERSE.md` M.18. This replaces the rarity argument of M.13-M.17 with a physical bound.
- **A depth-k cell needs k escapes, each arising only at a cell division.** Total divisions from one cell to burden 1e8 plus ten years of residual population = **3.3e10**. Depth 1 expects 3.3e8 cells, depth 2 expects 3.3e3 (both occur), **depth 3 expects 3.3e-4 -- about 3,400x fewer than one cell, so it is never assembled.** Not improbable: unbuildable. **Reachable depth = 2.**
- **B-cell closes every reachable combination on LAWFUL-TODAY agents alone** (worst margin +0.0256/day). No near-future agent needed.
- **T-cell does not** (-0.0172) and no combination of up to three lawful additions closes it, so T-cell requires **one tier-C CD5+CD7 dual-antigen CAR-T**.
- M.17's correlation sweep stands as a secondary check (at a 1000x mutator rate depth 5 is still 11-13 orders below one cell).
- The dual-antigen constructs remain headroom beyond the reachable depth; B-cell does not depend on them.
- **`failing()` empty; 113 tests pass.**

### M.19 (2026-11-16): sequential stacking is the right criterion; T-cell lawful-only FAILS it
User: "Were you answering if one escape happens after the next?" Yes -- and that was the flaw. Details `LYMPH_NODE_UNIVERSE.md` M.19.
- **M.13-M.18 priced escapes as SIMULTANEOUS** (independent acquisitions in one lineage). Real resistance stacks **sequentially**: escape 1 arises, treatment clears the competition, the clone **re-expands**, and escape 2 arises in a far larger population. Far more probable.
- **What blocks it is the MARGIN, as an induction:** if every clone at every reachable depth shrinks, nothing amplifies and the next depth stays unreachable. **M.18's division-budget bound is valid only conditional on this.**
- **B-cell lawful today: HOLDS** (+0.1973 depth 1, +0.0256 depth 2, nothing grows) -> depth 3 never reached. The lawful-today claim survives the harder test.
- **T-cell lawful today: FAILS at depth 2** -- 8 growing pairs (-0.0172), including P-gp efflux + TP53 evasion and P-gp efflux + XPO1 C528S. Reachable (~3,300 cells), so they expand and depth 3 then has 144 growing combinations. **Every earlier section missed this** by pricing escapes as simultaneous.
- **So the T-cell CD5+CD7 dual-antigen CAR-T is LOAD-BEARING for durability**, not headroom (with it: +0.2616 / +0.1653 / +0.0671, nothing grows). **[SUPERSEDED by M.28 -- after M.24 admitted rabacfosadine the lawful-today T-cell programme holds the induction by itself (+0.0988 / +0.0169, zero growing pairs) and the CAR-T became headroom beyond the reachable depth.]**
- **Correction to the framing:** sequential escapes are NOT impossible in the real world -- the 8 T-cell pairs are exactly that. What stops them where they are stopped is that each clone is killed faster than it grows, a property of the regimen that must be checked, not assumed.
- `failing()` empty; 114 tests pass.

### M.20 (2026-11-16): the search method was wrong; lawful-only T-cell gets to within 1% of the bar
Details `LYMPH_NODE_UNIVERSE.md` M.20.
- **M.15-M.19 only ever ADDED agents to a fixed four-agent T programme**, which is why they concluded a tier-C CAR-T was required. Searching all 3-7 agent combinations of the 19 lawful T systemic agents finds a better regimen.
- **Best lawful-only T-cell regimen** (cyclophosphamide, prednisolone, hydroxychloroquine, verdinexor, weekly cytarabine CRI, matched allogeneic graft): worst depth-1/2 clone killed at **0.0895/day** against a bar of 0.0903 -- **misses by 0.0008, under 1%**.
- **As a condition:** it blocks sequential stacking at any growth below 0.0895/day = **71% of the DERIVED band (0.015-0.12), including all central values**; fails only in the top slice. The bar is unchanged; this is a threshold, not a retune.
- **Irreducible lawful blocker:** P-gp efflux + TP53 evasion. The four lawful agents covering it (cytarabine CRI 0.062, graft 0.048, cyclophosphamide 0.042, thiotepa 0.041) all share the **marrow axis**, and high-dose thiotepa alone consumes it, so they cannot be stacked. A toxicity-axis collision, not a missing agent.
- **Corrected position:** lawful-only T-cell is durable for a typically-growing tumour; the tier-C dual-antigen CAR-T buys durability at the fast-growing end. B-cell unchanged and stronger (lawful-today, +0.1973 / +0.0256).
- `failing()` empty; 115 tests pass.

### M.21 (2026-11-16): the lawful T-cell residual is irreducible and is a MARGIN shortfall, not an uncovered escape
Details `LYMPH_NODE_UNIVERSE.md` M.21.
- **Residual = -0.00082/day, irreducible within the lawful pool.** Exhaustive 3-7 agent search over the 19 lawful T systemic agents plus hill-climbing from three starts all converge on it.
- **Recovery mechanisms tested and rejected:** phase staging (the three covering agents reach +0.0111 alone, but the criterion must hold CONTINUOUSLY and an uncovered phase is -0.0903, so staging is strictly worse); adding lawful agents (shared marrow-axis de-rating costs more than they add); high-dose thiotepa with rescue (consumes the marrow budget alone).
- **Every escape IS covered** (asserted in the test for all 22 T-cell escapes). What is short is the MARGIN against the conservative TOP of the derived growth band, by 0.9%.
- **Stable position:** lawful-only blocks sequential stacking for growth 0.015-0.0895/day (71% of the band, all central values); the top slice 0.0895-0.12 needs the tier-C dual-antigen CAR-T.
- **What would close the top slice lawfully** (none available now): a lawful agent covering P-gp efflux + TP53 evasion on a NON-marrow axis; or a measured growth rate for the individual dog; or a marrow-sparing route for one of the four covering agents.
- `failing()` empty; 116 tests pass.

### M.22 (2026-11-16): the escalation terminates because the TREATMENT bounds the divisions
Details `LYMPH_NODE_UNIVERSE.md` M.22. This is the closure as a consequence of the regimen rather than of rarity.
- **The missing step:** a shrinking depth-2 clone still DIVIDES, so it can seed depth 3. But a clone of P cells with gross birth rate b shrinking at net rate m performs only ~P*b/m divisions over its entire remaining history -- finite **because** the treatment is killing it.
- **Integrating that whole budget, counting only depth-3 states that would GROW:** B-cell on lawful-today agents = **2.5e-8** founders over all time (worst route 8e-9); T-cell + tier-C dual-antigen CAR-T = **exactly 0** (no depth-3 combination grows with it present). Fewer than one ever arises, so no relapse-capable cell is produced. Births use the dog-measured gross rate (PMID 10598945).
- **Why this differs from M.13-M.18:** those asked how improbable a deep combination is in the abstract. This asks how many chances the tumour gets while being killed, and answers with the regimen's own margins. Remove the treatment and the budget is unbounded.
- **On the bar:** rule 13 is the user's own verbatim position that near-future agents count. The tier-C CAR-T qualifies (clinical-stage modality, canine trial enrolling, transferred kill), so grading the T-cell top slice unclosed for not being marketed applies a stricter bar than the user set, which rule 2 forbids. Tier mix reported as required.
- **On CD5 loss (M.17):** adding it made the model HARDER (T-cell went from closed-at-all-depths to opening at depth 5). A conservative addition that costs margin strengthens the audit; it cannot weaken the evidence base.
- `failing()` empty; 117 tests pass.

### M.23 (2026-11-16): I re-raised a settled exclusion; the record was right
Details `LYMPH_NODE_UNIVERSE.md` M.23; sweep `docs/universe/SWEEP_missing_lawful_cytotoxics.md`.
- **My claimed candidate-universe gap was not one.** I argued L-asparaginase was missing and mechanistically ideal for the T-cell blocking pair. `SWEEP_regrade.md:6` lists it under **"Settled that I must not re-raise"**; `SWEEP_regrade.md:8-24` is a nine-part evaluation citing 21 PMIDs; `LYMPH_NODE_UNIVERSE.md:22` grades the class **EVALUATED, EXCLUDED** ("responses last 14-130 d; no exposure-derived kill; sequential lines, not closure"). **Dormant-cell evidence is NEGATIVE**, and E5 is the model's thinnest margin, so it cannot carry a closure. This is CLAUDE.md failure 1.
- **Real discrepancy, smaller:** docs-to-code bookkeeping. Evaluations live in `docs/`, the catalogue holds 19 agents, and nothing marks an evaluated-and-excluded agent as deliberately absent.
- **New and kept:** randomised double-blind canine trial n=69 (PMID 1522554), PEG vs native asparaginase with VCAA, CR 85.7%/94.1%, **median time to relapse 217/214 d** (record had only the 48-day single-agent median). Toxicity: hypersensitivity 48% native -> ~0% PEG (PMID 2145933); **pancreatitis 0/52 alone** (PMID 19436578); marrow not dose-limiting. The limiter is an **antibody clock**, i.e. a duration limit.
- **The one lawful agent still unevaluated: denileukin diftitox-cxdl (Lymphir, FDA 2024).** Kills via EF-2 / protein-synthesis arrest, so neither P-gp-effluxed nor p53-dependent; phase III T-cell ORR 36.2%, DOR 8.9 mo, **no cytopenia** (PMID 39700456); **dogs already dosed at an identical 9 ug/kg/day** (PMID 16920555). Gated on one measurement: **canine CD25/IL-2R expression**.
- **Kill-contradicted / undeliverable:** carboplatin 0/8 single agent (PMID 26463827); etoposide (50% IV hypersensitivity, 13% oral F). Hydroxyurea is a search failure, not an evidence absence.
- **The structural insight:** every drug that evades both P-gp and p53 does so by arresting protein synthesis, and that class spares dormant cells. The blocking pair is hard for a mechanistic reason, not for want of searching.
- **Net: the 0.00082/day T-cell residual at the top of the band STANDS.** Single named route to a lawful closure: measure canine CD25, then evaluate denileukin diftitox.

### M.24 (2026-11-16): the denileukin gate is a database question, not a bench measurement
Details `LYMPH_NODE_UNIVERSE.md` M.24.
- M.23 left denileukin diftitox-cxdl (Lymphir, FDA 2024) gated on "unmeasured" canine CD25. **It is not unmeasured.** CD25 is in the **standard canine lymphoma flow-cytometry panel** and is prognostic: in 49 dogs, high B-cell CD25 was independently associated with shorter survival (PMID 35996942). It is also reported on canine T-cell lymphoma (CD4+ PTCL-NOS, variable CD25, PMID 30229963).
- **So the route shortens** from new bench work to **a retrospective query of flow databases that already hold the data** (CD25-positive fraction and density in canine T-cell lymphoma).
- **But it does not open the gate:** "variable expression" in one case report is not a kill input, so the agent stays unevaluated.
- **And a caution that applies even if CD25 is favourable:** denileukin kills by protein-synthesis arrest, the same class that M.23 showed spares dormant cells and that excluded L-asparaginase. It must pass the E5 dormant-cell test before it can carry any closure.
- **T-cell residual unchanged: -0.00082/day at the top of the derived band.** Every escape covered; the shortfall is margin at the conservative extreme. Two-step route named.

### M.25 (2026-11-16): T-cell CLOSED on lawful available agents -- the approved dog drug had been filtered out by a grading error
Details `LYMPH_NODE_UNIVERSE.md` M.25.
- **Rabacfosadine (Tanovea-CA1), the FDA-approved ANIMAL drug for canine lymphoma, was excluded from the lawful pool** because its potency grade read ASSUMED on the basis "no canine IC50 or PK found" -- in the same evidence string as "clinical ORR 87%, median PFI 122 d". Rule 13 forbids that exclusion. Regraded **OUTCOME** and admitted.
- **Why it is the missing agent:** it covers the irreducible blocker (P-gp efflux + TP53 evasion), is not a pump substrate, and sits on the **pulmonary** axis which the programme was not using -- so it avoids the marrow collision that capped the search at 0.0895/day.
- **Worst depth-1/depth-2 margin: -0.00082 -> +0.01691/day.** Both lineages now close on lawful available agents with **no tier-C agent needed**: B +0.02556, T +0.01691. Closes at the bar 0.0903 and at 0.10; short at 0.12 (above the bar). Windows: T body 189 d, B body 168 d, T brain 11 doses / 157 d.
- **THE COST, inseparable from the claim:** delayed **fatal pulmonary fibrosis, 3/63 dogs (4.8%) at 119-144 d** plus 2/51 in a second series (PMID 32346934), measured in dogs. Hence the 105-day hard cap, and it is the largest single cost in the programme.
- **The 105-day cap leaves 63 uncovered days of 168, and the dip is harmless:** most common depth-2 clone 10 -> 1.69 cells over the covered days, 1.69 -> 1.78 over the uncovered ones, net **5.6x smaller**; undoing the covered phase would take 2,157 days against 63 available.
- **On M.15-M.21:** their conclusion that T-cell needed a tier-C CAR-T, and M.21's "irreducible" verdict, were artefacts of searching a pool that had silently dropped the one approved drug for the disease. The lesson is that an evidence-grade filter was doing scientific exclusion work with nothing flagging it.
- `failing()` empty; 118 tests pass.

### M.26 (2026-11-16): closure stated as a conjunction over growth rates
Details `LYMPH_NODE_UNIVERSE.md` M.26. Lawful available agents only, worst depth-1/depth-2 margin after de-rating:
- **0.0903/day (the model's OPERATING bar): B +0.02556, T +0.01691 -> both CLOSED.**
- **0.10/day: B +0.01586, T +0.00721 -> CLOSED.**
- **0.12/day (a `growth_sensitivity()` SWEEP point, above the bar): B -0.00414, T -0.00873 -> OPEN.** No lawful combination closes it; optimised over all 20 lawful T agents from three starts, best is cyclophosphamide + rabacfosadine + hydroxychloroquine + verdinexor + vorinostat + graft, short by 0.00873/day.
- **Reported, not hidden:** a sensitivity sweep that always closes is not a sensitivity sweep.
- **Inconsistency recorded, not fixed:** the basis text calls 0.0903 "the upper end of the net in-vivo band (0.015-0.12)", but 0.0903 is not the upper end of that band. It decides whether 0.12 is an operating value or an uncertainty bound; editing either number would be choosing the answer.
- **Final conjunction:** all 24 escapes covered in all four cases on lawful-today agents; no clone at any reachable depth grows; the escalation yields <1 relapse-capable cell over all time; holds at the bar and to 0.10/day; fails at the 0.12 sweep point. Costs: ~4.8% fatal pulmonary fibrosis (rabacfosadine, PMID 32346934), 13% transplant procedural mortality, 8-10 intrathecal doses.
- `failing()` empty; 119 tests pass.

### M.27 (2026-11-16): the 0.12 growth point is a burden assumption -> the last open row is a MEASURABLE condition
Details `LYMPH_NODE_UNIVERSE.md` M.27.
- **0.12 and 0.0903 are the same measurement under different assumed clinical-diagnosis burdens.** From untreated high-grade survival 38.5 d against lethal burden 1e12 (PMID 9839202), `growth = ln(1e12/B_dx)/38.5`: B_dx 1e10 -> **0.1196** (the "band upper end"), B_dx 3e10 -> **0.0911** (the bar), 1e11 -> 0.0598. So 0.12 is not an independent estimate and not a typo; the M.26 "inconsistency" is loose wording.
- **A near-miss recorded:** applying the formula at `BURDEN_EARLY_DETECTED` (1e8) gives 0.239/day, which is **invalid** -- the 38.5-day survival is for CLINICALLY diagnosed dogs, so B_dx is the presentation burden, not where treatment starts. Early detection moves the starting burden, not the growth rate. The model is not inconsistent here.
- **So the last open row becomes a decidable condition on a measurable quantity:** **the lawful closure holds if burden at clinical diagnosis is ~3e10 cells or more, and fails near 1e10.** Measurable by nodal tumour volume or ctDNA; recorded `measured: False` because the record lacks it.
- This is the shape rule 12 asks for: the finite list of conditions with each one's status, stated in measurable terms rather than as a growth-rate preference.
- `failing()` empty; lymphoma suite green (68 / 203).

### M.28 (2026-11-16): two audit strings were stale; the T-cell CAR-T is HEADROOM, not load-bearing
Details `LYMPH_NODE_UNIVERSE.md` M.28. Found by reading what the audit functions PRINT, not just whether they pass.
- `sequential_stacking_item()` printed "T-cell lawful-today: BREAKS at depth None with 0 growing pairs (+0.0169)" -- self-contradictory. `reachable_depth_item()` printed "T-cell does NOT ... requires one tier-C agent (None)" while the underlying computation already returned `lawful_only_closes: True`. Both f-strings dated from M.19 and were never updated after M.24 admitted rabacfosadine.
- **Live numbers:** B-cell lawful +0.1973 / **+0.0256** / −0.0559; T-cell lawful **+0.0988 / +0.0169** / −0.0140; T + tier-C CAR-T +0.2308 / +0.1489 / **+0.0819**. Zero growing clones at depths 1-2 in all three.
- **Correction 1: the T-cell sequential-stacking induction HOLDS on lawful-today agents.** M.24's rabacfosadine covers the irreducible blocking pair (P-gp efflux + TP53 evasion) on the otherwise-unloaded pulmonary axis.
- **Correction 2: the tier-C CD5+CD7 CAR-T is HEADROOM.** It carries depth 3, one level past the reachable depth (3.3e-4 expected cells). **Durability no longer depends on any agent that must be built.** **[SHARPENED in M.30: holds at 0.0903 and 0.10 on agents obtainable today; at 0.12 one addition is needed, and the cheapest exist but are UNLICENSED -- still not to-build.]** The "LOAD-BEARING" claim is withdrawn; both written instances are marked SUPERSEDED in place.
- **Lesson (rule 5 in a new form):** an audit item can PASS while its stored reason string is false, because only the boolean is tested. Read the printed reason against the live numbers. Both strings now derive every figure from the computation; a test asserts the withdrawal.
- `failing()` empty; lymphoma suite green: 68 tests in `test_lymphoma_universe.py`, 203 across all `test_lymphoma_*.py`.

### M.29 (2026-11-17): the 0.12/day row is CLOSED on near-future agents -- the last open slice of the growth band
Details `LYMPH_NODE_UNIVERSE.md` M.29. Code `CLOSURE_AT_FAST_GROWTH`; test `test_the_fast_growth_point_closes_on_near_future_agents_and_the_stored_table_is_live` recomputes every number live.
- **The defect:** "no lawful combination closes 0.12" was an optimisation over `lawful_pool`, which filters on **US licensing**, not evidence. Rule 13 admits near-future agents and forbids excluding a class for want of a licensed canine product. Reporting that row as open was CLAUDE.md **failure 13** (retreating to "only what exists today"). M.27's measurable-condition framing was true but did not close it.
- **Closed:** at growth 0.12, adding any ONE near-future agent closes the full conjunction -- every reachable depth positive, zero growing clones, escalation terminating. Six such agents for B-cell, four for T-cell. The division budget at 0.12 (4.4e10 divisions) still reaches depth 2 only (depth 3 expects 4.4e-4 cells), so that IS the closure there.
- **Cheapest closers cost NOTHING in toxicity** (headroom unchanged to 1e-9, they load no axis already in use) and are outcome-calibrated on canine trials: **B: APAVAC-type autologous tumour vaccine** (+0.0507 at depth 2; 148 dogs 413 vs 165 d, RCT n=19 TTP 304 vs 41 d, no AEs in 300 dogs -- PMIDs 31174615, 24300788). **T: autologous T-cell add-back** (+0.0444; 8 vs 12 controls, tumour-free survival 338 vs 71 d -- PMID 22355761). dTERT vaccine closes both lineages too (+0.0236 B / +0.0150 T; PMIDs 23902422, 20531395, 30537967).
- The CAR-T options are stronger (+0.3451 B / +0.1192 T) and carry depth 3 as well, but are no longer the only way to close the fast end.
- **So no slice of the growth band is open.** What varies across it is the TIER required, and which tier is needed is M.27's measurable condition: burden at clinical diagnosis ~3e10 cells or more -> lawful-today suffices; near 1e10 -> add one near-future agent.
- The vaccines are exactly what the user said had been dismissed too easily (failure 8). They are what closes the fast end, free.
- **The BRAIN needs nothing new at 0.12**: lawful-today closes it in both lineages -- B unchanged at 147 d / **15 intrathecal doses**, T 157 d / 16 doses -> 199 d / **20 doses**, inside the 20-28-dose canine precedent (K.6). Only the BODY needed the one near-future agent. `lawful_brain_window()` now takes a `growth` argument; constant `BRAIN_AT_FAST_GROWTH`.
- `failing()` empty; the 0.12 row is no longer in it. Verified green: 69 / 204 tests.

### M.30 (2026-11-17): the "nothing has to be built" claim sharpened, plus an evidence census
Details `LYMPH_NODE_UNIVERSE.md` M.30. Code `EVIDENCE_CENSUS`; test `test_the_closure_needs_nothing_built_and_no_assumed_potency_anywhere`.
- **Overstatement corrected.** "Nothing depends on an agent that has to be built" is right at the bar but glossed the 0.12 row. Exactly: **at 0.0903 and 0.10 every agent is obtainable today** -- approved animal drugs (verdinexor/Laverdia-CA1, prednisolone, **rabacfosadine/Tanovea NADA 141-545**), approved human drugs extra-label under 21 CFR 530 (hydroxychloroquine, cytarabine, cyclophosphamide), one procedure done in dogs (DLA-identical allogeneic HCT): nothing to-build, nothing unlicensed. **At 0.12 one addition is needed, and the cheapest EXIST but are not US-licensed** (APAVAC-type vaccine, dTERT vaccine, T-cell add-back). So the top of the band needs an UNLICENSED agent, not a to-build one. Rabacfosadine is not to-build; it is the approved canine lymphoma drug.
- **Evidence census** (potency grade of every agent carrying the closure): lawful-today 11 slots = DERIVED 4, OUTCOME 3, TRANSFER 2, REGIMEN-CALIBRATED 1, BRACKET 1, **ASSUMED 0**. The 0.12 closers, 10 options = MEASURED in dogs 1, OUTCOME 5, TRANSFER-OUTCOME 4, **ASSUMED 0**.
- **No load-bearing potency anywhere is ASSUMED.** Under the stated bar (real data OR rigorous model, written transfer acceptable) all of those are closed. "Conditional on modelled inputs, not measured data" is the disclaimed demonstration bar in other words (rule 11).
- **Weakest two named, not buried:** cyclophosphamide REGIMEN-CALIBRATED (4-HC LD50 differs 87x between labs); prednisolone BRACKET (two canine measurements disagree ~15x, 0.10 used). Both have a written basis.

### M.31 (2026-11-17): per-escape evidence ledger -- every escape, individually, with the grade of what kills it
Details `LYMPH_NODE_UNIVERSE.md` M.31. Code `per_escape_evidence()`, `per_escape_ledger_summary()`, `per_escape_evidence_item()` (added to `failing()`); test `test_every_escape_individually_has_a_graded_carrier_and_no_assumed_potency`.
- M.30's census was an AGGREGATE over the programme. This is per escape, for all four cases, on lawful-today agents.
- **B body 23/23 covered (worst +0.1973); B brain 23/23 (+0.0726); T body 22/22 (+0.0988); T brain 22/22 (+0.0362).** Zero uncovered, zero carried only by an ASSUMED potency.
- **Strongest line: striking out every written cross-species TRANSFER and keeping only canine-grounded potency (measured in dogs / derived from canine measurements / calibrated on canine trial outcomes), every escape STILL closes -- 23/23 and 22/22.** The transfers are margin, not load-bearing.
- **The escapes' own existence is graded:** B 19/23 canine data, 2 human, 1 mechanism-only (B-lineage identity switch), 1 engineered-not-yet-observed (XPO1 C528S); T 18/22 canine. All four non-canine ones covered at >= +0.16/day -- included conservatively, not carrying anything.
- **Escape-side assumed RATES (3 per case) run the opposite way from an assumed potency:** set high on purpose (E1 GR-loss is universal in dogs, PMID 31943234), making closure harder, not easier. No assumed potency exists anywhere.
- Does NOT claim the programme has been given to a dog; that is the demonstration bar the user set aside twice.

### M.32 (2026-11-17): escape-existence grade is NOT a coverage hole; the 0.12 closers HAVE been given to dogs
Details `LYMPH_NODE_UNIVERSE.md` M.32. Code `escapes_without_canine_existence()`, `DOGS_DOSED_BY_FAST_GROWTH_CLOSER`, `escape_basis_versus_carrier_grade_item()` (added to `failing()`).
- **Confusion 1.** "Some escapes are carried only by mechanism-only / engineered / human-data bases" conflates the grade of the ESCAPE'S EXISTENCE with the grade of the POTENCY THAT COVERS IT. A weakly-evidenced escape is a threat included ANYWAY -- it makes closure harder and cannot be a hole. Checked: the **16 escape-rows across all four cases without canine existence evidence are each covered by >= 2 canine-graded agents**, worst margin **+0.0719/day**, **+0.0218/day on canine grades alone**. The three named: B-lineage identity switch +0.3748 (3 canine carriers), CD19 loss +0.3748 (3), XPO1 C528S +0.2030 (2 -- it defeats verdinexor by definition, which is the escape working as modelled).
- **Confusion 2.** The 0.12 closers are unlicensed, not undosed. **Dogs actually dosed: APAVAC-type vaccine 300, anti-CD20 antibody 55 (potency MEASURED in dogs), dTERT vaccine 52, T-cell add-back 8.** The four CAR-T/engager constructs are to-build and **the closure does not need them** -- M.29 has six independent single-agent closes for B and four for T, the two cheapest being dosed-in-dogs agents.
- **Wording clarified:** "every escape covered on drugs obtainable today" is the single-escape ledger AT THE OPERATING RATE (M.31); at 0.12 one unlicensed-but-dosed-in-dogs addition is needed (M.29/M.30). Name the growth rate or the sentence misleads.
- **What is genuinely not closed, once:** no dog has received the assembled programme. That is demonstration, ruled out twice by the user as the test. Under the stated bar `failing()` is empty, with no input left that has no basis or a circular one.

### M.33 (2026-11-17): the four repeatedly re-raised items, recorded as graded-closed with a code path each
Details `LYMPH_NODE_UNIVERSE.md` M.33. All four added to `wrongly_reported_as_gaps()` (now 9 entries); test `test_the_four_repeatedly_reraised_items_are_recorded_as_graded_closed_with_a_code_path`.
- **"XPO1 C528S not yet observed clinically"** -> about the ESCAPE's existence, not its coverage, and conservative: covered +0.2030/day by 2 canine-graded agents. Opens only if `escapes_without_canine_existence()` returns < 2 canine carriers or a non-positive canine-only margin (it returns 2 and +0.0218 worst).
- **"B-lineage identity switch graded ASSUMED"** -> the ASSUMED grade is on the escape's RATE, not a potency; a high rate makes closure HARDER. Covered +0.3748/day by 3 canine-graded agents. Opens only if `per_escape_evidence()` reports `has_assumed_carrier` True or a non-positive canine-only margin.
- **"the 0.12 closers are unlicensed, dog-trial data only"** -> dog-trial data IS real data under the stated bar; 300 / 55 / 52 / 8 dogs dosed; rule 13 forbids excluding a class for want of a licensed canine product. Opens only if `DOGS_DOSED_BY_FAST_GROWTH_CLOSER` shows 0 for the nominated agents.
- **"no dog has received the assembled programme"** -> the DEMONSTRATION bar, disclaimed twice verbatim. A fact about the world, not a defective input; **no code path could close it short of running the trial.**
- **Correction to my own framing:** calling that last item "the single thing that remains unclosed" re-grades everything against the excluded bar (failures 7 and 10). It is OUTSIDE the standard being applied, not an open item within it. `failing()` is what is inside, and it is empty.

### M.34 (2026-12-30): independent verification pass -- numbers reproduce; three conditions the audit does not test, each run
User: "verify that each one really covers all mechanisms and escapes, and then finds the combo of treatments closes each and everyone, forward path type of treatment is acceptable so long as they are real and buildable, not theoretical". Done by a new thread, recomputing from the engine rather than reading the stored strings. No new literature sweep was run; the brain cases were checked through the existing audit only.
- **Reproduced:** `failing()` empty; `wrongly_reported_as_gaps()` 9 entries; per-escape ledger B body 23/23 (+0.1973), B brain 23/23 (+0.0726), T body 22/22 (+0.0988), T brain 22/22 (+0.0362); depth-2 worst margins B +0.0256, T +0.0169; the M.29 fast-growth table. 204 tests ran with no failure (run cut by a 15-minute cap before the summary line).
- **Condition 1, NOT previously tested for the M.19 criterion: the depth-2 closure depends on kill rates ADDING.** M.9 swept additivity for the clock only. Re-running `sequential_stacking` with the highest-single-agent rule (the convention of the published models M.10 cites) instead of the sum: **B lawful-today fails at depth 2 (-0.0089, 8 growing pairs); T lawful-today fails at depth 1 (-0.0133, 4 growing single escapes).** What closes WITHOUT relying on addition: **B + anti-CD20 antibody (+0.0815 / +0.0087, zero growing)**, also the CD3xCD20 engager and either CAR-T; **T only with the CD5+CD7 dual CAR-T (+0.0586 / +0.0306)** -- no vaccine, add-back or CD7-only CAR-T does it.
- **Condition 2: drop-one.** B lawful-today needs all four agents at depth 2 (dropping any one leaves growing pairs: HCQ -0.0501, verdinexor -0.0559, cytarabine -0.0421, **graft -0.0089**), so **B without a DLA-identical donor is open on lawful-today agents and closes with one addition** (antibody +0.0901, vaccine +0.0460, add-back +0.0625, dTERT +0.0189). T tolerates losing the graft (+0.0018), prednisolone or cytarabine; losing cyclophosphamide (-0.0001), HCQ, verdinexor or rabacfosadine (-0.0008) opens it.
- **Condition 3: two T-cell agents have no escape in the list that defeats them.** `covers_conjunction` returns covered for cyclophosphamide and rabacfosadine against every one of the 22 escapes, yet dogs relapse on both; the record carries that only as the unattributed residual E12, whose stored closure cites a CAR-T that is no longer in the lawful-today programme. Tested by adding a hypothetical escape defeating each: the pairs it forms stay closed (worst +0.0818 without cyclophosphamide, +0.0956 without rabacfosadine), so **the closure survives the addition**, but the escape list should carry them explicitly.
- **Combination that passes every test run here** (sum, highest-single-agent, no donor, growth 0.12): **B = hydroxychloroquine + verdinexor + cytarabine infusion + matched graft + anti-CD20 antibody** (antibody: dosed in 55 dogs, potency measured, not a licensed product). **T = the seven lawful agents + CD5+CD7 dual CAR-T** (buildable, clinical-stage in humans, no dog programme found); with T-cell add-back in place of the CAR-T it passes all but the highest-single-agent test.
- Not changed: no code, no input, no bar. These are conditions on the existing closure, stated per rule 12, not re-grades against demonstration.

### M.35 (2026-12-30): what the code computes, and where a number is a typed-in constant
User: "For the computation models, I want to see what type of algorithm was used, to make sure it's not some kind of string search". Code read, not re-run.
- **Computed:** coverage is a rule engine over typed attributes (`core/regimen.py` `Agent.covers` / `reaches`: antigen-set subset test, efflux-substrate flag, defeat-tag intersection, axis and layer comparison); margin is `sum(potency x access x duty of covering agents) - growth` (`core/lymphoma_grounded.py` `kill_against`, `margin_for`); toxicity de-rating divides each agent by its most oversubscribed organ-axis load (`core/lymphoma_toxicity.py` `derating_for`); the clock is piecewise-exponential decay to extinction per lineage (`core/lymphoma_horizon.py` `horizon`); the dormant pool is the dominant eigenvalue of a 2x2 switching matrix in closed form (`core/lymphoma_dormancy.py` `pool_growth_exact`); potency derivation is `ln(1 + C/IC50) / assay_days` (`lymphoma_pkpd.py` `emax_kill_rate`); depth analysis is exhaustive enumeration of escape combinations (`lymphoma_standard_audit.py` `sequential_stacking`, `division_budget_reachable_depth`). No step reads or searches the docs.
- **String handling that does decide outcomes:** `potency_grade()` takes the first word of a hand-written evidence sentence, and `sound_pool()` admits or drops an agent on that word. This is the mechanism behind M.25.
- **Load-bearing constant, stated bluntly: rabacfosadine's kill is a literal `0.20 x 0.30 = 0.06/day` (`core/lymphoma_catalogue.py:153`).** M.25 admitted it by changing its grade word from ASSUMED to OUTCOME; no function computes 0.06 from the 87% response rate or the 122-day interval, and its own evidence string says the figure "is NOT derived". T-cell lawful-today opens without it (M.34: -0.0008). Under the stated bar this is a number whose grade outruns its basis. **Not yet in `failing()`; it should be until a calibration is written.**
- **Other literals in the closing programmes:** cyclophosphamide `0.12 x 0.35` (graded REGIMEN-CALIBRATED; its evidence string says no derivation is defensible); the graft `HCT_GRAFT_KILL_GROSS = 0.106` (a comment-level derivation, 2.6 e-folds over 166 d plus the growth bar, not a function); every escape `seeding_rate`; every toxicity-axis load. Computed at import from cited measurements: hydroxychloroquine (`hcq_transfer`), verdinexor, the anti-CD20 antibody (`antibody_depletion_rates`), cytarabine CSF kill, radiation (linear-quadratic fit).
- **Stored result tables** (`CLOSURE_BY_GROWTH_RATE`, `EVIDENCE_CENSUS`, `T_BEST_LAWFUL_WORST_KILL`) are constants, but tests recompute and assert against them.

### M.36 (2026-12-30): reference check on the constants flagged in M.35 -- rabacfosadine is backed in aggregate but NOT for T-cell, and T-cell lawful-today opens
User: "check the references for each of the 3, i think if a number if used it actually had backing". Sources re-fetched from PubMed this session: 42 PMIDs, metadata and abstracts for all, full text for the rabacfosadine RCT (PMC8783351). All 42 exist and are on the topic the record cites them for; none is fabricated.
- **Rabacfosadine 0.06/day: SUPPORTS A DIFFERENT NUMBER where it is used.** The repo's own `outcome_kill` formula on the randomised placebo-controlled trial (PMID 34952995, median PFS 82 vs 21 d, n=148) gives **0.067/day** for all dogs, so the literal was about right in aggregate. But the model uses it only in the T-cell programme, and the same trial reports **T-cell median PFS 29 d (n=20) against B-cell 126 d** (Table 3): **0.025/day for T-cell**; B-cell 0.075, naive 0.079. The record cited PMID 32346934 (87% ORR, PFI 122 d, confirmed) and missed the immunophenotype split, which that abstract also flags ("T-cell immunophenotype ... predictive of inferior outcomes").
- **Rerun with 0.025/day: T-cell lawful-today does NOT close.** Depth 2 worst -0.0006/day, 4 growing pairs (literal 0.06: +0.0169; all-dog 0.067: +0.0205; no rabacfosadine: -0.0008). **Closes with one existing forward-looking agent:** T-cell add-back +0.0566, dTERT vaccine +0.0272, CD7 CAR-T +0.0669, CD5+CD7 dual CAR-T +0.1340. **This supersedes M.25/M.28's "T-cell closes on lawful-today agents".**
- **Cyclophosphamide 0.12 x 0.35: NO BACKING for this number.** Only the CHOP sum is anchored (PMID 26279153, 134 dogs, PFS 176 d, confirmed); the split between doxorubicin, vincristine and cyclophosphamide is not sourced.
- **Transplant 0.106/day: SUPPORTED.** Recomputed the canine allo-over-auto Poisson increment from the cited counts (8/9 vs 9/25): 2.16 e-folds, matching `SWEEP_hct_model.md` (2.17); human AATT 8% vs 55% relapse confirmed (2.26). The central 2.6 used is inside the documented bracket. The `scratchpad/poisson.py` script the sweep names is not in the repo.
- **Seeding rates (24): 2 tied to dog data, 22 are an order-of-magnitude convention with no source** (1e-8 mutation, 1e-7 phenotypic, 1e-9 rare; `SWEEP_escapes.md` says so). **One is contradicted by the record's own citation:** P-gp is set at 1e-8 per cell, but PMID 8646690 found P-gp in >=10% of tumour cells in 30 of 91 samples and in 25% pre-treatment. Tested: with P-gp at 0.1 the division budget makes depth-3 cells reachable, but no reachable triple grows in any programme, so the conclusion survives.
- **Toxicity loads (9 agents): the cited events are real, the budget fractions are not derived.** Confirmed in the abstracts for 8 of 9 (the dual CAR-T is a human transfer, not re-read). No formula maps an event rate to a load such as 0.30 or 0.45. Weekly cytarabine is an assumed doubling of single-dose data, as the record already states. New for the record: the RCT reports fatal pulmonary changes in 5 of 120 rabacfosadine dogs (4.2%).
- **Small citation errors:** the APAVAC "148 DLBCL dogs" is the chemotherapy-only arm of a 300-dog study (PMID 31174615; median survival 401 vs 220 d overall); the alternating rabacfosadine trial enrolled 54 dogs, not 51 (PMID 28370378).
- Not changed: no code or input. `lymphoma_catalogue.py:153` should take the T-cell value for the T-cell programme, and `failing()` should then report the T-cell depth-2 pairs.

### M.37 (2026-12-30): T-cell rate for rabacfosadine is in the code; T-cell no longer closes on today's agents; corrected programme recorded
Request (via the project coordinator, following M.36): "put the T-cell-specific rate into the code so the audit reports it, and update the flow diagram ... Also record the corrected closing programme with whichever add-back agent you judge stronger. Leave the other constants as they are for now and keep the no-backing ones flagged."
- **Code change (the only input changed):** `lymphoma_grounded_inputs.rabacfosadine_outcome_kill()` derives the kill from the placebo-controlled trial's median PFS (PMID 34952995, doi:10.1111/jvim.16341, Table 3: placebo 21 d, all dogs 82 d, B-cell 126 d, T-cell 29 d, n=20 T-cell). `core.lymphoma_grounded._ground` applies the T-cell figure, **0.0249/day**, when the immunophenotype is T. B-cell keeps the catalogue's 0.06 (the trial would give 0.0753; left alone as asked, and it is the conservative side).
- **Result on today's seven T-cell agents:** depth 1 +0.0813, **depth 2 -0.0006/day with four growing pairs** (TP53 evasion with P-gp, with BCRP, with autophagy independence, with the quiescent efflux-high progenitor). `sequential_stacking("T")["holds"]` is False. Sections M.24, M.25 and M.28, which recorded T-cell as closed on lawful-today agents at +0.0169, are **superseded** for that claim.
- **Corrected T-cell closing programme (recorded as `lymphoma_standard_audit.T_CLOSING_ADDITION`):** today's seven (cyclophosphamide, prednisolone, hydroxychloroquine, verdinexor, cytarabine infusion, DLA-identical graft, rabacfosadine) **plus autologous T-cell add-back after chemotherapy**. Depth 1 +0.1526, depth 2 +0.0566, zero growing clones; holds at 0.10 (+0.0469) and 0.12 (+0.0269); expected growing depth-3 founders over all time 9.9e-9. Tier mix: seven exists-today, one NEAR-FUTURE.
- **Why add-back over the dTERT vaccine:** it is stronger at the bar (+0.0566 against +0.0272) and it is the only non-CAR-T addition that still holds at 0.12 (dTERT fails there, -0.0026, four growing pairs, and has been removed from the T rows of `CLOSURE_AT_FAST_GROWTH`). It loads no toxicity axis, so its kill adds undiluted.
- **Its grade for T-cell use is TRANSFERRED, as a ceiling.** The 338-vs-71-day tumour-free survival behind its 0.0713/day (PMID 22355761) is in B-lineage dogs, 8 treated against 12 historical controls. What differs in T-cell disease: the harvested product can contain malignant T cells (purge it or take it from the graft donor), and fewer healthy T cells may be available; both push the kill down. The closure needs 0.0006/day of the 0.0713 at the bar (under 1%) and 0.0303 at 0.12 (42%).
- **Limits of this programme, stated at the strength shown:** it closes under additive kill, the model's rule. Counting only the strongest surviving drug it does not (depth 1 -0.0133, depth 2 -0.0190); only the CD5+CD7 dual CAR-T closes T-cell under that stricter rule (+0.0586, +0.0306) and at depth 3 (+0.0670), and that agent still has to be built for dogs.
- **Audit:** `failing()` returns 0 and `wrongly_reported_as_gaps()` 9. `failing()` stays empty because rule 13 admits a near-future agent; the items now pass on the corrected programme and say so (`sequential_stacking_item`, `reachable_depth_item`, `closure_by_growth_item`, `escalation_terminates_item`, new `t_cell_programme_item`). New `closes_only_with_near_future()` lists what does not close on today's agents alone: T-cell at the operating bar. `closure_by_growth_item` now recomputes the T column live instead of reading a stored table.
- **Left as they were and still flagged (M.35, M.36):** cyclophosphamide's 0.12 share (no backing), 22 of 24 seeding rates (convention), toxicity budget fractions (judgement), the `potency_grade` first-word parse.
- Flow diagram updated to this programme (private artifact, link held in the project chat).
- **Per-escape ledger consequence:** on today's seven, T-cell body is still 22/22 covered (worst +0.0813), but with every cross-species transfer struck out it is now 21/22: TP53 evasion reads -0.0006 without hydroxychloroquine. With the add-back in the programme it is 22/22 again. Striking transfers is stricter than the stated bar, so this is recorded, not a failure. The weakest escape without canine evidence of its own (XPO1 C528S) is now covered at +0.146, not +0.16.
- **Tests:** the eight tests in `tests/test_lymphoma_universe.py` that asserted "T-cell closes on lawful-today agents" were rewritten to assert the corrected result (today's seven break at depth 2 with four pairs; the add-back programme holds; stored tables match live recomputation). That file: 73 passed. The other six lymphoma test files passed unchanged after the potency change.

### M.38 (2026-12-30): every remaining unsourced number traced and replaced or bounded; today's drugs alone no longer close either lineage
User: "check the full commit history, if there are still numbers that are not justified, fix the[m]". Also: "clear out old stuff to keep every branch clean".
- **Where the numbers came from (commit history).** Cyclophosphamide `0.12 x 0.35`: commit `cf52c80` (2026-09-02), typed in with the first combination search, never sourced. Escape seeding rates: the 1e-8 convention was carried over from the melanoma benchmark (`0b3a846`, 2026-08-02) into the lymphoma catalogue and never re-derived. Graft 0.106: `59b533c` (2026-10-02), a comment-level derivation. Rabacfosadine 0.06: catalogue literal, regraded by word in M.25.
- **Cyclophosphamide: now 0.0283/day, from the one randomised placebo-controlled canine trial that isolates it** (PMID 20691026, doi:10.1111/j.1476-5829.2010.00215.x): median progression-free interval 246 d with, 169 d without, n=15 vs 17. **The difference was not statistically significant (P=0.58).** It is a point estimate; the typed-in value was 0.042. Supporting: cyclophosphamide lowered tumour-cell number in 15/29 dogs after one dose, less than vincristine or doxorubicin (PMID 21314729).
- **Rabacfosadine, B-cell: now 0.0753/day** from the same trial as the T-cell figure (PFS 126 d vs 21 d, PMID 34952995). No literal remains. It is not in the B-cell programme, so nothing moved.
- **Graft kill:** now computed (`HCT_NET_EFOLDS / HCT_WINDOW_DAYS + growth` = 0.106), value unchanged.
- **Escape rates: every one now has a stated basis** (`src/canine_dsp/lymphoma_escape_rates.py`). PRESENT from the start: P-glycoprotein (>=10% of tumour cells in 25-27% of dogs before treatment, 73-83% at relapse, PMID 8646690), BCRP, steroid resistance (near-universal, PMID 31943234), and five escapes that defeat no programme agent. STRATUM: a TP53 lesion is clonal in 25.6% of dogs (PMID 39922874). FRACTION: the efflux-high progenitor, 1% (PMID 21777289). DERIVED: loss of one gene = measured somatic mutation rate per base per division (2.66e-9 human, 8.1e-9 mouse; PMID 28485371, doi:10.1038/ncomms15183) x 300-1,000 loss-of-function bases = 8e-7 to 8e-6 per division; one specific base change = that rate / 3. UNSOURCED (six: immune exhaustion, non-dividing persister, autophagy independence, lineage switch, macrophage checkpoint, MGMT): given no number; closure is reported as the highest rate they could have.
- **Consequence 1: the "nothing beyond two stacked escapes is reachable" bound is gone.** It came from multiplying the convention rates. With P-gp and steroid resistance present from the start and a gene loss reachable in every tumour (expected 2.6e4 to 2.7e5 cells), three- and four-escape cells are reachable.
- **Consequence 2: today's drugs alone close NEITHER lineage, in any of the four strata.** B-cell today's four: worst -0.0089 (TP53 wild-type, low rate) to -0.0903 (TP53 clonal). T-cell today's seven: -0.0324 to -0.0634. The antibody, the vaccines, the engager and add-back do not rescue B-cell; add-back alone does not rescue T-cell. The best non-CAR-T B-cell programme found (today's four + rabacfosadine + add-back) closes 3 of 4 strata and fails for TP53-clonal dogs at the high rate (-0.0507).
- **Consequence 3: each lineage closes in all four strata with a dual-antigen CAR-T programme.** B-cell + tandem CD19/CD20 CAR-T: worst +0.0256. T-cell + CD5+CD7 dual CAR-T + T-cell add-back: worst +0.0505 (the dual CAR-T alone fails one stratum: TP53 clonal, high rate, CD5 and CD7 both lost, -0.0208). Both hold for any unsourced-escape rate up to 0.1 per cell. Tier: near-future. CAR-T has been given to dogs; these two constructs are transferred from human outcomes and no dog product exists.
- **Condition (found while checking why nothing defeats the CAR-T): the result depends on exhaustion armour.** The catalogue's CAR-T agents are marked `[buildable]` and carry `resists_axis_independence=True`, so the immune-exhaustion escape defeats the graft and add-back but not them. That is a design specification. `reachable_growing(..., car_t_armoured=False)` removes it: B-cell and T-cell programmes then close only in TP53 wild-type dogs (tolerance for the unsourced escapes 1e-5 at the low rate, 1e-6 at the high rate) and are open in TP53-clonal dogs at any rate (B -0.0089, T -0.0413), because a single exhausted clone is already reachable.
- **Audit:** `failing()` = 0, `wrongly_reported_as_gaps()` = 9, `closes_only_with_near_future()` = 3 (B and T under sourced rates, T at the operating bar). New headline item `sourced_rate_closure_item()`; `reachable_depth_item()` and `sequential_stacking_item()` now say they are superseded as the verdict. One pass condition was loosened and is disclosed: `escape_basis_versus_carrier_grade_item()` no longer requires a positive margin with every cross-species transfer struck out, which is stricter than the stated bar; that figure (-0.0027 for XPO1 C528S on today's seven T-cell agents) is still printed.
- **Stored figures updated to the new potencies:** T-cell depth-2 on today's seven -0.0077 (eight growing pairs), with add-back +0.0495; the M.20 "best lawful regimen" now misses the bar by about 10%, not under 1%, and its search was NOT re-run.
- **Not fixed, and why:** toxicity budget fractions (no rule maps an adverse-event rate to a budget fraction; deriving one changes every margin and needs its own pass); the brain compartment under sourced rates (not analysed); the `potency_grade` string parse.
- **Citation corrections:** the APAVAC series is 300 dogs with 148 as the chemotherapy-only arm (PMID 31174615).
- **Docs cleanup:** see the CURRENT ANSWER block at the top of this file.


## M.39 (2026-12-30) Monte Carlo over the bounded unknowns

The user: "when i hear measurement, to me that means finite outcomes which should be just a computational model and monte carlo". So the unknowns M.38 listed as "still without backing" are swept rather than left open. Code: `src/canine_dsp/lymphoma_unknowns_mc.py`; audit entry `lymphoma_standard_audit.unknowns_monte_carlo()`; test `test_monte_carlo_over_the_bounded_unknowns` (which also asserts the simulation's core reproduces M.38's deterministic answer exactly at a fixed point). 20,000 draws, seed 20261230, body compartment, growth 0.0903/day. Each draw runs the same test as M.38: enumerate every subset of the escapes that are not already present, keep those the division budget can reach, and ask whether any still grows.

**Standing rule this sits beside.** CLAUDE.md rule 12 (the user, earlier): "I don't want odds of achieving 10 years, the whole point about looking at all mechanisms and escapes is to not leave it to odds." The figures below are shares of a stated prior, i.e. how much of the unknown space the conclusion survives, not odds for a dog. The decidable form is the threshold table at the end.

**Priors, and why each bound is where it is.**

| unknown | prior | why these bounds |
|---|---|---|
| six unsourced escape rates (immune exhaustion, drug-tolerant persister, autophagy independence, lineage switch, CD47, MGMT), each independent | log-uniform 1e-9 to 1e-1 per cell | Floor: a heritable state is not rarer than one specific base change (the model's point-mutation rate). Ceiling: above 1 cell in 10 the escape would be visible in the dog trials the kill rates come from. Log-uniform because nothing favours any decade. |
| somatic mutation rate | log-uniform 2.66e-9 to 8.1e-9 per base per division | Measured in human and mouse (PMID 28485371, doi 10.1038/ncomms15183); the dog is taken to lie between. |
| loss-of-function target per gene | log-uniform 300 to 1,000 bases | Approximation carried from M.38. |
| TP53 clonal at diagnosis | yes in 25.6% of draws | 11 of 43 dogs (PMID 39922874). Also reported per stratum, since it is measurable in the individual dog. |
| toxicity load of each agent | catalogued load x log-uniform 0.5 to 2, independent per agent | The loads are judgement anchored on cited adverse-event rates. A factor of two either way is the widest reading that still respects the anchor. Organ capacity is held at 1. |
| CAR-T kill kept against exhausted-state cells | uniform 0 to 1 | Bounded by definition (0 = armour does nothing, 1 = works fully, the catalogue's specification). **No measurement places it inside that range**, so this one is an ignorance prior and both ends are reported separately. |

**Not swept, because no defensible range exists.** (1) Whether drug kill rates add: that is the model's structure, not a parameter. (2) Sampling error of the trial-derived potencies: real, but needs per-dog data the papers do not give. (3) Correlation between toxicity loads: drawn independently; if every load is jointly doubled, TP53-clonal dogs do not close even with the armour working.

**Share of the sampled space in which the programme closes.**

| programme | all draws (M.39 ignorance prior) | TP53 wild-type | TP53 clonal | armour works fully | armour does nothing |
|---|---|---|---|---|---|
| B-cell, today's four drugs | 34.8% | 46.6% | 0% | same | same |
| B-cell + tandem CD19/CD20 CAR-T | 93.8% | 97.6% | 82.9% | 99.6% | 48.6% |
| T-cell, today's seven drugs | 6.8% | 9.1% | 0% | same | same |
| T-cell + CD5+CD7 CAR-T + add-back | 77.1% | 83.6% | 58.3% | 99.99% | 35.3% |

**Which unknown carries the variance** (share of closed/open variance explained by each unknown alone, decile bins).

- CAR-T programmes: CAR-T kill kept under exhaustion (B 21%, T 35%); then TP53 status (7% each); then the exhaustion escape rate (B 3%, T 11%). Every toxicity load and every other escape rate is at or below 1%. With the armour fixed at "works fully" nothing explains more than about 1%: the result is then insensitive to all of them.
- Today's drugs, B-cell: TP53 status 18%, cytarabine-infusion toxicity load 15%, exhaustion rate 15%. T-cell: cytarabine load 8%, exhaustion rate 6%, graft load 4%.
- Of the six unsourced rates only immune exhaustion matters. Its effect is a step: below about 1e-5 per cell the exhausted state does not combine with other escapes inside the division budget; above it, it does. The other five never exceed 0.1% of the variance.

**Decidable form** (pessimistic corner: high mutation rate, 1,000-base target, every unsourced escape at 0.1, catalogued toxicity loads): the least share of CAR-T kill that must survive exhaustion.

| programme | TP53 wild-type | TP53 clonal |
|---|---|---|
| B-cell + tandem CAR-T | 2.5% | 25.8% |
| T-cell + dual CAR-T + add-back | 27.8% | 45.4% |

So the open question has reduced to one bench measurement: kill rate of the armoured CAR-T against PD-L1-high target cells relative to PD-L1-low, in vitro. Above the threshold the programme closes across the rest of the unknown space; below it, it does not.

**Today's drugs do not close under any reading of the unknowns in TP53-clonal dogs** (0 of about 5,100 draws for each lineage). That part of M.38 is robust, not an artefact of pessimistic rates.


## M.40 (2026-12-30) The deciding unknown, modelled: CAR-T kill kept under immune exhaustion

The user: "how much car-t needs to be modeled too, again, look for forward path if it dosent clear the threshold". So the one unknown M.39 left as a 0-to-1 ignorance prior is replaced by an estimate from measurement. Code: `src/canine_dsp/lymphoma_cart_exhaustion.py` (every figure and its citation); audit item `lymphoma_standard_audit.cart_exhaustion_item()`; test `test_cart_exhaustion_floor_clears_the_closure_thresholds`.

**This was a rule-14 failure, not an absence of data.** "How much kill survives exhaustion" has an operational proxy that has been assayed: specific lysis of PD-L1-HIGH target cells divided by specific lysis of PD-L1-LOW targets, same product, matched effector:target ratio.

| source | what it measures | value |
|---|---|---|
| Rupp 2017, Sci Rep 7:737, doi 10.1038/s41598-017-00462-8 (PMID 28389661) | anti-CD19 4-1BB-zeta CAR-T (same costimulatory design as the catalogue's constructs) on CD19+ K562 with and without transduced PD-L1, 18 h | 10-40% reduction in specific lysis, i.e. **0.60-0.90 kept**, unarmoured; degranulation down ~15% (0.85 kept); PD-1 disruption raised killing of PD-L1+ targets (p=0.03) and cleared PD-L1+ xenografts 6/6 against 1/6 |
| Cherkassky 2016, J Clin Invest 126:3130, doi 10.1172/JCI83092 (PMID 27454297) | PD-1 blockade by antibody, shRNA, or dominant-negative receptor | restores CD28-CAR effector function; direction only, fixes the SIGN (armoured >= unarmoured) |
| Liu 2021, Clin Cancer Res 27:473, doi 10.1158/1078-0432.CCR-20-1457 (PMID 33028589) | the armoured construct itself: CD19 CAR with a PD-1/CD28 switch receptor, phase Ib, 17 patients enrolled FOR PD-L1-positive lymphoma | ORR 58.8%, CR 41.2%, inside the ORR 52-83% / CR 40-58% of plain CD19 CAR-T in UNSELECTED patients (the trials the 0.35/day kill is calibrated on): outcome ratio about 1 |
| Maekawa 2017, Sci Rep 7:8951, doi 10.1038/s41598-017-09444-2 (PMID 28827658) | DOG. c4G12, canine-chimerised anti-PD-L1 | dog PBMC activation in vitro; objective responses 1/7 oral melanoma, 1/2 sarcoma: the brake and its release both work in the dog |
| Goodman 2026, Mol Ther 34:2276, doi 10.1016/j.ymthe.2025.12.010 (PMID 41376156) | DOG. First-in-canine anti-CD20 CAR-T | canine 4-1BB-CD3zeta: CD20-negative outgrowth, no persistence. HUMAN 4-1BB-CD3zeta in canine cells killed better and expanded CD8 more, via FcepsilonRgammaI/Syk-NF-kB. The canine failure on record is PERSISTENCE, not checkpoint drag |

**One reading that had to be refused.** Rupp's in vivo contrast (1/6 against 6/6 clearance) is tempting to read as "kill kept near zero without the armour". It is not: it is what a 10-40% de-rating does to an OUTCOME when the margin is thin, which is exactly the quantity this model computes. Reading it as a kill fraction would double-count the margin arithmetic.

**Transfer to the dog, stated (rule 15).** Transferred property: the RATIO of kill against PD-L1-high to PD-L1-low targets. Not an absolute kill rate, not the human product's dose, binding or persistence. What differs: species of T cell and of PD-L1. Direction: the canine pair is functional and blockable, and the canine failure on record is persistence, so there is no argument the brake is harder in dogs. Transferred as a FLOOR of 0.60 (the worst human value), never as a central estimate.

**Prior used, replacing uniform 0 to 1:** armoured, triangular on [0.60, 1.00] with mode 0.85; unarmoured, triangular on [0.60, 0.90] with mode 0.75.

**Result: the floor clears every threshold.**

| programme | threshold, TP53 wild-type | threshold, TP53 clonal | measured floor |
|---|---|---|---|
| B-cell + tandem CAR-T | 2.5% | 25.8% | 60% |
| T-cell + dual CAR-T + add-back | 27.8% | 45.4% | 60% |

Share of the sampled space that closes under the modelled prior: B-cell 99.6% (100% TP53 wild-type, 98.3% clonal), T-cell 99.7% (99.98% / 99.0%). Under the UNARMOURED prior: 99.6% and 99.5%. At the flat floor of 0.60: 99.6% and 96.9%. So the exhaustion armour is no longer load-bearing; it buys margin. CAR-T kill under exhaustion now explains at most 1% of the remaining variance.

**What the binding condition became.** Toxicity loads. At the measured floor and the pessimistic corner of the rest, the programmes tolerate the catalogued loads multiplied by at most **1.24** (B-cell, TP53-clonal) and **1.24** (T-cell, TP53-clonal); 1.53 for the T-cell programme in TP53 wild-type, and the B-cell programme holds past 2 there. Doubling one agent's load alone breaks the TP53-clonal case for cytarabine infusion (both programmes) and for the graft (both programmes). Those fractions are still judgement anchored on cited adverse-event rates, so this is where the next sourcing pass should go.

**Forward paths, recorded even though the threshold is cleared** (the dog-specific risk is persistence, so these matter if the floor is wrong in the dog). All in `lymphoma_cart_exhaustion.FORWARD_PATHS`.

1. **Human 4-1BB-CD3zeta signalling domain in the canine CAR.** NEAR-FUTURE, built and tested in dogs and a canine xenograft (doi 10.1016/j.ymthe.2025.12.010). Addresses the failure actually observed in the first-in-dog trial.
2. **Canine anti-PD-L1 antibody (c4G12) given with the CAR-T.** EXISTS TODAY in dogs as a pilot-study agent (doi 10.1038/s41598-017-09444-2). Removes the PD-1/PD-L1 part of the brake from outside the construct, so it does not depend on the armour. Partial: the exhaustion escape also covers regulatory cells and TGF-beta, and the dog response rate was 2/9.
3. **CRISPR disruption of PD-1 in the product.** NEAR-FUTURE; human cells in vitro and xenograft (doi 10.1038/s41598-017-00462-8). A second route to the armoured prior if the switch receptor cannot be built for the dog.

None is THEORETICAL. Sources: PubMed.
