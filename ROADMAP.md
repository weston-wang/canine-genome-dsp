# ROADMAP

Phase gates with **measurable** acceptance criteria. A phase advances only when
its criteria are met — not because code was written. Status is mirrored in
`RESEARCH_STATUS.json`.

## Phase 0 — Epidemiology, data discovery, architecture — ✅ completed
- [x] Multi-axis canine-cancer ranking; lymphoma chosen from evidence.
- [x] Public resources catalogued with honest access tiers (`DATA_CATALOG.json`).
- [x] Architecture recorded (`ARCHITECTURE.md`), report `reports/001`.

## Phase 1 — Lymphoma infrastructure + network — 🔶 in progress
- [x] Curated molecular knowledge with provenance (`canine_onc.lymphoma`).
- [x] Therapy catalog with real ChEMBL IDs/mechanisms/toxicity.
- [x] Combination engine; recovers CHOP pairs on Pareto frontier.
- [ ] STRING/Reactome interaction network mapped to canine via orthology.
- [ ] Ingest ≥1 verified canine lymphoma transcriptome **with checksum**.
- **Gate to Phase 2:** real dataset ingested + expression-informed targets.

## Phase 2 — Single-agent response modelling + retrospective validation — ⬜ proposed
- [ ] Fit monotherapy dose-response from ingested canine data.
- [ ] Patient-level train/test separation; leave-one-study-out.
- **Gate:** beat differential-expression / ssGSEA baselines on a held-out cohort.

## Phase 3 — Pairwise synergy benchmarking — 🔶 math complete, biology blocked
- [x] Bliss/HSA/Loewe/ZIP/Chou-Talalay implemented and software-validated.
- [ ] Benchmark against measured canine combination response.
- **Gate:** metrics computed on real canine dose matrices with CIs; honest
  report that clinical CHOP efficacy need not equal formal synergy.

## Phase 4 — DSP biological signal extraction — ⬜ proposed
- [ ] Apply SVD/NMF/ICA/graph-spectral methods to ingested lymphoma omics.
- **Gate:** beat PCA/plain-NMF/limma baselines on a defined task (BENCHMARKS B3).

## Phase 5 — AI-assisted prediction + uncertainty-aware optimization — ⬜ proposed
- [ ] GNN/knowledge-graph or GP models with calibrated uncertainty.
- [ ] Bayesian/active-learning search over the combinatorial space.
- **Gate:** beat mechanistic + simple-ML baselines; calibration verified; no
  leakage/memorisation; human→canine transfer confirmed on independent canine data.

## Phase 6 — Higher-order combinations + resistance — ⬜ proposed
- [ ] ≥3-agent combinations once pairwise methods are validated.
- [ ] Evolutionary resistance modelling; sequence-dependent effects.
- **Gate:** higher-order predictions outperform best pairwise on held-out data.

## Phase 7 — Next cancer(s) — 🔶 breadth scaffolded, depth proposed
- [x] **Breadth:** 22 common + uncommon canine cancers curated with provenance
      in `CANCER_CATALOG.json` (`canine-onc cancers`, `reports/003`); 100%
      therapy-coverage audit against `THERAPY_CATALOG.json`.
- [ ] **Depth:** promote each cancer from registry knowledge to a full engine
      run — build its interaction network (STRING/Reactome via orthology) and
      ingest a canine dataset. Priority order by data availability: mast cell
      tumour (KIT), urothelial (BRAF V595E), hemangiosarcoma; osteosarcoma &
      melanoma already scaffolded in `canine_dsp`.
- **Gate (per cancer):** Phase-1 criteria met without regressing lymphoma.

## Escape-closure methodology — ✅ completed (method), 🔶 depth outstanding
- [x] Durability as a decidable boolean conjunction over a complete,
      externally-audited escape universe, never odds (`canine_onc.escape`,
      `docs/ESCAPE_METHODOLOGY.md`, `reports/004`). Method ported/credited from
      `claude/canine-hs-analysis-graft`; lymphoma enumeration credited to
      `claude/duplicate-codex-prefix-branch-lt1qh6`.
- [x] Evidence grading to a "real data OR rigorous model" bar; structural refusal
      to grade a route CLOSED on sub-bar evidence; independent external-taxonomy
      audit; methodological self-audit of the platform's own spurious-success
      hatches.
- [x] Worked for canine B-cell multicentric lymphoma: CHOP and a candidate
      anchored program are **both OPEN** (CNS sanctuary + persister not closed
      with obtainable agents) — the honest negative result.
- [ ] Port the derived-margin PK/PD clock into `canine_onc` so grades are
      recomputed here rather than cited from the branch.
- [x] Generalise beyond lymphoma to the six systemically-aggressive common
      cancers, dispatched via `canine_onc.escape.registry`: mast cell tumour
      (KIT MEASURED-partial, PMID 19470739/18823406), urothelial carcinoma (BRAF
      V595E driver OPEN, PMID 38659202), osteosarcoma (carboplatin partial,
      pulmonary metastasis OPEN, PMID 21488959/23663234), oral melanoma (Oncept
      immune PARTIAL/contested, PMID 36356074), and hemangiosarcoma (doxorubicin
      modest partial; credits `codex-branch-audit-clfeiz`).
- [x] Enumerate escape universes for the remaining 16 catalogued cancers
      (mammary + soft-tissue sarcoma, then the 14 uncommon) — all 22 enumerated and
      taxonomy-complete; interactive layman artifact built from the live ledgers
      (`scripts/build_disease_explorer.py`).
- [x] Combination / creative re-examination of every OPEN route (report 006):
      treat each OPEN route as a possible wrong combination and look again, within
      the bar. Four measured non-durable OPEN→PARTIAL upgrades (OSA L8
      losartan+toceranib; HSA L9 doxorubicin+eVim; mammary L6 desmopressin; thyroid
      L6 I-131); frontier routes (L5/L10) actively tested — sirolimus 324-dog RCT
      and HCQ phase I both target-engaged-but-no-durable-closure — and reported
      OPEN; no route forced closed.
- [ ] Close the platform's own methodological routes: leakage holdouts (M1),
      multiple-hypothesis correction (M6), biological ranking baseline (M3),
      drug-universe-vs-ATC-L01 audit (M7).
- **Gate (per cancer):** every enumerated route CLOSED with bar-meeting evidence
  and the universe complete against a named external taxonomy, or the OPEN routes
  reported faithfully. A probability is never the verdict.

## Named and not built (carried forward; report 226)

- [ ] **A gate-semantics audit** comparing every `ClosureConjunct`'s `met` expression against its
      own statement. Named at report 225, which checked exactly one conjunct and found it wrong.
      Until it exists, every other conjunct's `met` expression in the package is unverified.
- [ ] **A derived-identity perturbation audit.** Report 226 found that the binding
      sub-compartment's identity moved when a delivery boolean it should not have depended on was
      corrected, taking the access table's deciding cell with it. The invariance is now tested for
      that one identity; every other derived selector (governing arm, binding corner, deciding
      cell) is unverified in this respect.
- [ ] **An `arm` dimension** on `ClosureConjunct` and on `SubCompartment`'s reaching/clearing
      booleans. Named at reports 218, 221, 222, 224, 225 and 226; report 225 showed its absence
      costing a correctness guarantee and 226 showed the same absence one level down.
- [ ] **A fifth `ReachState`** for "refuted for two of three transport terms, the third unowned"
      (report 223's gap). The access table's peripheral-nerve-from-CSF cell stays `UNTESTED` until
      it exists.
- [ ] **Report 208's molecule-class detector.** Report 227 demonstrated the class on a cell that
      types a route: a protein tracer's exclusion was standing in for a small molecule's. One
      instance is inventoried; no audit would find the next.
- [ ] **A kind inference that checks a constant holds a number** before assigning it a kind.
      Report 227 found a prose string typed `POPULATION_FRACTION` because `_fraction` matched the
      last word of a sentence used as a constant name — a shape no dimensionless-kind table fixes.
- [ ] **Price the solute arm into L6's binding stratum.** Report 227 lifted both a priori bars on
      this route for small lipophilic permeants. The one quantity needed is a canine lymphoma kill
      rate for a taxane arm against the 0.099/day guarded bar; administrability is already owned
      (MTD 120 mg/m² IV, 90 mg/m² oral with encequidar).
- [ ] **Resolve whether the nerve stratum belongs under L6 at all.** PMID 24419974 gave lomustine
      with irradiation and it was ineffective. A nitrosourea is the most brain-penetrant class the
      package carries and PMID 38331886 says nerve admits small molecules at least as well as
      brain, so that failure points at pharmacodynamics rather than access — i.e. at L5 or L8,
      both of which are closed, with the scope question that raises.

- [ ] **Re-read reports 122 and 123** and check whether the intraparenchymal stratum's clearance
      evidence carries the same necropsy-ascertainment weakness report 228 found in the nerve
      stratum's. If it does, a second stratum's clearance evidence is weaker than recorded.
- [ ] **Show whether L5's and L8's closure scope reaches the endoneurium.** Report 228 left the
      nerve stratum's character UNDETERMINED between a sanctuary, an inadequate regimen and an
      L5/L8 route. If the classification resolves toward L5 or L8, each closure's `scope_fraction`
      and `scope_basis` must be shown to cover that sub-population; neither was written with it in
      mind.
- [ ] **A kind inference that checks a constant holds a SCALAR**, not merely a number. Report 228
      typed a two-tuple bracket with a scalar kind; the kind was right, so the gap is latent rather
      than wrong, but the same shape with the wrong kind would pass unnoticed.
- [ ] **The systematic citation audit**, now offered four times. Report 228 read five papers in
      full that a hundred reports had cited by abstract fragment, and they said materially less
      than the citations implied. 360+ distinct PMIDs in `canine_onc` have never been checked this
      way.

- [ ] **Own the intracellular step for a lymphoma cell.** Report 229 showed the factor that
      would price L6's solute route (`K_p,uu,cell,SN` = 0.55) was measured on nerve parenchymal
      cells. The quantity needed is an unbound intracellular-to-interstitial ratio for a taxane
      in a canine lymphoma cell — CLBL-1 or CL-1 — against a canine lymphoma potency.
- [ ] **A cell-type-class transfer detector**, the eighth named class and the eighth with no
      enforcement. A quantity measured in one cell type must not price an arm acting on
      another, even in the same anatomical compartment.
- [ ] **Split report 226's "peripheral nerve" partition into DRG and distal nerve.** Report 229
      found the two differ 2.5-fold in composite taxane enrichment (6.16 vs 2.42), and the
      partition names neither.
- [ ] **Extend the kind table to dimensionless ratios.** Report 224 named this; report 229 added
      six more untyped ratio constants.

- [ ] **Reconcile the two bars.** Report 230 found `required_penetration` defaults to
      `cns_kinetics._BAR` = 0.090/day while `guard_consistency_audit` lists L6 among the routes
      applying the 10% guard (0.099/day). Two helpers price the same route against different
      thresholds and no detector compares them.
- [ ] **Decide report 228's three-way with an owned quantity.** Report 230 moved weight off the
      sanctuary branch but resolved nothing. The discriminating observation is still a
      prospective canine cohort with per-compartment response assessment.
- [ ] **A detector for a conservative helper used outside its regime.** `required_penetration`
      is conservative for φ < 1 and anti-conservative for φ > 1, and nothing marks the domain.

- [ ] **Adjudicate the seven ungated routes** against the candidate conjuncts report 231
      proposes (L3 flux-vs-prevalence, L4 depth, L5 scope, L7 worst clone, L8 scope, L9 arm
      identity, L10 `s`). The gate is monotone downward, so this can only lower statuses — which
      is the point: it tests "nine closed" at the resolution that produced L6's PARTIAL.
- [ ] **Audit gate parity across the other 21 disease universes.** They share this decision
      structure and have never been checked.
- [ ] **Decide whether L6's third conjunct is itself miscalibrated.** Report 231 explicitly does
      not justify L6's gate, only observes that its siblings lack one.

- [ ] **Unify the two arm registries.** Report 232 found the arm closing L5, L7 and L10 is
      absent from `ARM_TABLE` at a rate above the whole backbone sweep. Adding it reprices
      `state_kill_per_day` for every route and every disease, so it needs its own cycle.
- [ ] **Re-run report 230's backbone sweep against a regimen that includes the phagocytic arm**,
      and apply its `cns_access = 0.002` in the `in_cns` state.
- [ ] **Trace L4 and L8**, which mention the phagocytic arm without closing on it, for exposure
      to the registry gap.
- [ ] **Check the other 21 disease universes for the same registry split**; they consume the same
      `ARM_TABLE`.

- [ ] **Patch `SanctuaryReach` so the type can express saturating reach.** Report 233 showed the
      linear `phi * kill` product L6's refusal is computed from is forbidden for a blockade arm by
      the package's own `THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM`, which declined to
      patch the type. Four consumers still compute it.
- [ ] **Own a canine pharmacokinetic profile for CV1-hIgG4.** Report 233's sweep is
      PARAMETER_SENSITIVE only because the volume of distribution is stipulated; a measured V_d
      would settle the occupancy argument in one direction or the other.
- [ ] **Build the report 209 compartment-class detector.** Report 233 applies a CSF:serum ratio to
      the endoneurium, the instance the class names, and no detector exists.
- [ ] **Split report 226's peripheral-nerve partition into ganglion and distal trunk**, recording
      that the split relocates the binding sub-site rather than removing it (report 233).

- [ ] **Change `l6_combination_pivot.cns_delivered_rate` from a sum to a conjunction** where the
      mechanism is one. Report 234 showed the CD47/anti-CD20 pair has both single agents measured
      inert, so the sum is qualitatively wrong and wrong in the direction that refuses L6.
- [ ] **Add an opsonising antibody to `PROPHAGOCYTIC_PARTNERS`.** It is the one candidate that
      defeats the list's stated reason for pricing no partner, and it already has an `ARM_TABLE` row.
- [ ] **Own 1E4's canine CD20 affinity** from PMID 27856424's supplementary panel, which would
      settle report 234's sweep.
- [ ] **Reprice `ARM_TABLE`'s antibody arms under the occupancy model**, where the forbidden linear
      product currently understates retention by 150x per arm and compounds multiplicatively.

- [ ] **Own a canine pharmacokinetic profile for CV1-hIgG4.** After report 235 it is the
      conjunction's binding term: the opsonin side has a canine affinity, dose, interval, half-life
      and pharmacodynamic readout, and the blockade side has a murine dose into an assumed volume.
- [ ] **Own 1E4-cIgGB's own canine CD20 K_D** from PMID 25764941's flow-cytometric ranking, which
      would remove the molecule-class transfer report 235 declares. (Supersedes the earlier item
      pointing at PMID 27856424's supplementary panel -- that was the wrong paper.)
- [ ] **Own a distribution volume for a caninised IgG in a dog.** One number decides report 235's
      1.306x weekly margin, and the sweep over 1-3x plasma is what makes the result sensitive.
- [ ] **Add a provenance field to `ClosureConjunct`** so a refusal can carry a grade, then build the
      refutation-provenance census. Report 235's structural count is zero fields and zero graded
      refusals across every universe; report 222 named the comparison.
- [ ] **Price the 6C8 clone**, the other anti-canine CD20 antibody reported to have ADCP activity,
      against the five-clone taxonomy PMID 40577406 names.

- [ ] **Own a canine half-life for a canine-Fc SIRPalpha construct.** This is the corrected form of
      report 235's next act 1, which report 236 withdrew as worded after finding report 153 had
      already owned the dose model 82 reports earlier.
- [ ] **Adjudicate the two plasma-requirement estimators** — 624.63 nM (blocked-fraction space) vs
      1421.20 nM (occupancy-retention space), a measured 2.275-fold disagreement (report 236).
- [ ] **Build the scalar check report 227 named**: kind inference should verify a constant holds a
      number. Five instances of evidence now, across reports 228, 234, 235 and 236.

- [ ] **Measure the endoneurial target density** — cells per unit mass of infiltrated canine
      endoneurium, obtainable from existing necropsy material (PMID 27511313's 37-dog cohort). This
      is now the deciding quantity for L6's from-blood cellular cell (report 237).
- [ ] **Extend `KIND_PATTERNS` with a dimensionless-geometry kind.** Reports 224 and 229 named the
      extension; report 237 supplies its first WRONG-KIND instance rather than another
      unchecked-shape one.
- [ ] **Build the unit-within-dimension detector** report 178 named. It would have caught report
      237's use of the 3-D Kepler constant for a 2-D monolayer bound before the arithmetic ran.
- [ ] **Replace report 224's target-diameter sweep with PMID 25044888's measured bracket** in
      `l6_perfusion_owned_arrival` itself. Report 237 reads the measurement alongside the sweep
      rather than rewriting report 224's arithmetic, which is a deliberate act for its own report.

- [ ] **Measure the endoneurial fibre areal fraction in infiltrated canine nerve.** Report 238
      reduces L6's deciding unknown to one number on existing material: the fraction of endoneurial
      area occupied by myelinated fibres in neurolymphomatous nerve (PMID 27511313's 37-dog archival
      cohort) against intact controls (PMID 26254046: 1.64-1.92% degenerated). Threshold **28.76%**;
      the multiple is 15.0x-17.5x. Below it, a cellular effector's required extraction falls under
      report 237's assay ceiling and the route to `binding_stratum_served` reopens; at or above it,
      no cellular effector can serve the stratum at any expressible extraction. **The readout must be
      an areal fraction, not a degeneration count** — nerve enlargement makes a count understate the
      tumour fraction, in the direction that flatters the route.
- [x] **Build report 227's scalar check.** DONE in report 239
      (`canine_onc.escape.typed_constant_shape_audit`). AST-based, resolved to a fixed point, nothing
      left undecidable; 124 of 300 typed constant names hold no scalar and **zero** bare references
      to one reach an arithmetic operand or an ordering comparison. A negative result that retires
      the risk five reports deferred.
- [ ] **Withhold the numeric kind from the 20 prose constants.** Report 239 built the detector and
      deliberately did not change the thing it detects in the same report: `classify_name` still
      types twenty English sentences as `POPULATION_FRACTION`, `RATE_PER_DAY` and the rest. Doing so
      will move `kind_agreement_audit`'s pinned census from 300 to 280 and must be repinned honestly.
- [ ] **Give `REQUIRED_HALF_LIFE_MINUTES` one owner.** Report 239 found 19 constant names with more
      than one module-level definition, 17 definitions silently collapsed by `constant_kinds()`'s
      bare-name keying, and this one name defined as arithmetic in `l6_measured_population` and as an
      opaque call in `l6_pivot_bracket`, differing in value at the fifteenth figure. Nothing is
      sensitive to the difference; the defect is that the constant has no owner.
- [ ] **Make the shape check interprocedural, or declare the limit permanent.** A non-scalar constant
      passed into a function and compared there is invisible to report 239's detector, exactly as it
      is to report 172's kind detector.
- [ ] **Extend `KIND_PATTERNS` with a dimensionless-geometry kind** (reports 224, 229, 237, 238).
      `HEXAGONAL_INTERSTICE_FACTOR` and `HEXAGONAL_MONOLAYER_PACKING_FRACTION` are both geometry, not
      population fractions.

- [ ] **Decide whether `cns_delivered_rate` should become a conjunction, now that there is data.**
      Report 234 named the change; report 240 shows the current additive sum already under-predicts
      the one canine CSF measurement (0.130/day predicted against 0.173 measured net and >=0.263
      derived gross, on two of four agents). A conjunction is smaller than a sum, so the named
      correction moves further from the data. Either the arms are under-priced, or the sum is
      compensating for a missing arm, or both; this is now decidable rather than a matter of taste.
- [ ] **Price cytarabine and vincristine.** Report 240 found that two of the four agents in the only
      canine regimen with a per-compartment readout are priced nowhere in this package, which makes
      every comparison against that regimen a comparison against a subset.
- [ ] **Test the suspension-versus-packed-sheet mechanism in vitro.** Report 240's reading of why a
      regimen clears CSF and fails in nerve -- a CSF cell is in suspension and fully exposed, an
      endoneurial cell is one of a packed sheet displacing 2.24-2.45 fibre profiles (report 238) --
      is consistent with reports 126, 133 and 238 and demonstrated by none. The test is the same
      canine line, suspended and packed, at equal bulk concentration. Not a dog study.
- [ ] **Audit every CaseRecord and every cited case against its full text, not its abstract.** Report
      240 found that report 228 recorded PMID 40702997 from its abstract while claiming to have read
      it in full, and that the error inverted that report's headline. This is the sixth time a
      systematic citation audit has been named and the first time one is known to have changed a
      finding. The 365+ distinct PMIDs in `canine_onc` are the scope.

- [ ] **Add a provenance field to `SubCompartment` and `ClosureConjunct`.** Report 241 shows this is
      a precondition for anything else: the predicate that decides the programme verdict is the only
      closure decision in the package that does not run through `Grade`, so a rigorous model cannot
      reach it at any quality. Report 235 named the field for `ClosureConjunct`; report 241 adds
      `SubCompartment` and the reason it matters most there. **Do not rewire the gate in the same
      report that adds the field, and not in a report that also claims a closure.**
- [ ] **Gate the seven ungated lymphoma routes, or declare the asymmetry permanent.** Report 231 found
      that L3, L4, L5, L7, L8, L9 and L10 close on a sweep and carry no `ClosureConjunct` at all, and
      report 241 declines to examine whether their closures would survive a gate. That is the
      direction that would COST the programme standing rather than gain it, which is exactly why it
      should be done rather than left.

- [ ] **Refresh the PubMed record fixture when citations are added, and extend the audit to
      prose attributions.** Report 242's detector covers 261 anchored citation sites of 855.
      The remaining sites attribute a source in prose several sentences from the PMID, where
      author, journal and year are currently unchecked. The fixture also needs refreshing
      whenever a new PMID is cited, which `MISSING_FROM_FIXTURE` will announce.
- [ ] **Measure the endoneurial fibre areal fraction in PMID 36899719's archive, not only
      PMID 27511313's.** Report 238 named the experiment and pointed at Sisó's 37 dogs; report
      242 found a second, larger canine series with 13 neurolymphomatosis cases, 7 of them
      sciatic, and a published micrograph of exactly the morphology (Figure 6C, H&E, bar =
      100 µm). Two independent archives make the measurement more answerable and give it a
      replication.
- [ ] **Separate ganglion from root in the peripheral-nerve partition.** Report 242 pays part of
      report 226's debt with a measured 7/4/2 canine split, but the source bins roots, spinal
      nerves and ganglia together. Report 240 showed the dorsal root ganglion is the structure
      that matters — no blood-nerve barrier, severely infiltrated anyway — so a partition that
      cannot see it cannot carry report 240's finding.

- [ ] **Own report 203's engagement fraction or report 207's expansion duration with a rigorous
      model, now that one would count.** Report 243 made the deciding gate bar-conformant, so a
      DERIVED clearance value reaches it. The measured canine inputs the package already holds
      are the endoneurial geometry (reports 238, 237), nerve-root perfusion (report 224, PMID
      7899983), the 21-day CSF clearance anchor (report 240, PMID 40702997) and the stratum's
      grade mix (report 242, PMID 36899719). **A model built from those is the first thing in
      forty-three reports that could legitimately close L6** -- and it must be built in a report
      that states plainly whether it meets the bar, not one that assumes it does.
- [x] **Decide whether report 245's chain may set a clearance value on the binding stratum.**
      DONE at report 246, and refused. Both of report 245's deferred questions came back admissible
      -- the barrier transfer does not exist (PMID 8202551 measured both barriers in the same
      animals; the 111-349x enhancement is measured at nerve) and the sub-site minimum does not
      arise (the PS is measured on normal nerve, the sealed trunk). The closure is refused on a
      third ground: a molecule-class transfer, the enhancement measured on generic IgG and applied
      to a functional blocking antibody whose binding after covalent modification was never assayed.
- [x] **Assay retained CD47-blocking activity of polyamine-modified CV1-hIgG4.** ANSWERED at
      report 247 from structure instead, and report 246's framing of it corrected. Cationisation
      converts superficial carboxyl groups of the ADMINISTERED protein (PMID 11833458), so it is an
      affinity shift that saturates through blocked_fraction_at, not an inactivation that scales
      linearly. Of the eight cross-interface ion pairs the package owns, six are anchored on a CD47
      carboxylate (on the target cell, out of reach) and of the two on a SIRPalpha carboxylate one
      does not form against canine CD47. Complete loss of the single reachable bond at the top of
      the package's own 0.5-2.0 kcal/mol stipulation moves the dose from 15.6710 to 18.5598 mg/kg
      against a 30 mg/kg ceiling. No modification extent and no assay were needed.
- [x] **Measure the calreticulin dose-response against compartment-achievable alkylator
      concentration.** WITHDRAWN at report 249: the titration is not needed and report 248's second
      factor was a DOUBLE CHARGE. Report 164 had already taken the same delivered-concentration
      dependence up and placed it in the induction RATE, where report 162's activation model puts it
      (delivered concentration governs how fast the activated state switches on, not how large the
      per-cell increase is once it is on -- the measured increase was read with the state on),
      charging the worst region a 3.1441441441 x induction slowdown, exactly 349/111. Report 164's
      composed worst-region mean activation 0.6014867787 clears the same 0.4996897648 requirement
      with 1.2037 x headroom; it fails (0.1346892857, short by 3.7099444271 x) only once the same
      dependence is charged a second time on the index magnitude. Report 245 is restored.
- [x] **Model the effector induction half-time.** DONE at report 250. It is not a free parameter
      and not a measurement gap: it is the fast end of ONE coupled timescale. Report 162's induction
      rate u and decay rate lam are the switch-on and switch-off of one state, and a primed state
      switches on faster than it decays, so report 164's dangerous corner (slow induction + short
      persistence) is anti-correlated and empty. Rewritten, the clearance condition is one bounded
      dimensionless ratio -- switch on 21.9993x faster than decay at long persistence, 64.9613x at
      the 7-day floor -- met by the acute LRP1/calreticulin axis (1-4 h induction clears persistence
      >= 6.34-7.65 d, below report 165's 7-30 d measured floor) and the trained axis (whole declared
      bracket clears at >=180 d). Coupled cleared fraction 0.907 vs report 164's uncoupled 0.3175.
      Single residual corner: 7-day persistence + acute induction slower than 2.586 h (marginal).
- [x] **Reduce the stage attribution to one biophysical quantity.** DONE at report 251. Composing
      report 250's induction resolution with report 169's attributions, the whole priming-arm residue
      reduces to ONE dimensionless unmeasured quantity: does the trained capacity increase raise the
      basal myosin-independent engulfment THROUGHPUT (scaffold, sigma=1, clears the governing stratum
      at report 250's sub-day realised induction) or only the braked myosin ATPase (myosin, sigma
      0.16-0.25, 0/5 governing rows)? The scaffold branch clears the three governing rows at induction
      <= 1.0 d, exactly where report 250's acute induction (1-4 h) lands. Report 169's conservative
      reading (basal contact-limited, PMID 18332220) is the sub-bar one, so L6 stays PARTIAL.
- [x] **Model the basal myosin-independent engulfment throughput: capacity-limited or contact-limited?**
      DONE at report 252. A flux model rules out the CONTACT leg: bond capture by 2-D receptor
      diffusion (`s²/4D_R`) is faster than pseudopod advance (`s/v`) by one to two orders of magnitude
      at any opsonin density yielding a measurable phagocytic index (crossover `4 D_R/v = 0.27-4.0 µm`
      vs opsonin spacing 10-100 nm; 20x mid-box). F-actin localisation invariance (PMID 18332220) is a
      stock, not a flow, so it set no throughput ceiling. The model LEANS to the capacity-reachable
      (scaffold) reading but on transferred constants and one unresolved quantity, so it is sub-bar:
      L6 stays PARTIAL, no clearance value set.
- [x] **Model the leading-edge barbed-end/membrane-crowding saturation.** DONE at report 254.
      Neither saturation mode holds: steric headroom is one to two orders (observed ~1e2-1e3/um^2 vs
      ceiling ~2e4/um^2 for 7 nm filaments), and monomer competition is relieved because the
      trained-capacity axis raises the G-actin pool as well as Arp2/3 nucleation (Bieling et al. 2016;
      PMID 34740960). With report 252's below-stall result the residual resolves in the SCAFFOLD
      direction: capacity reaches throughput. This completes the flux chain -- every biophysical leg
      of report 169's conservative reading (induction 250, contact 252, saturation 254) now leans
      scaffold. It does NOT close the route (see next item): the flux-modelling line's terminal state
      is favourable-but-sub-bar.
- [ ] **The flux chain is favourable but cannot close L6 from modelling alone (terminal state).**
      Report 254 recorded this. The chain does not meet the bar for two reasons that are not
      measurement-deferrals: (1) every constant is transferred human/in-vitro, none canine, and the
      governing stratum's canine opsonin density is unmeasured; (2) report 169's attribution is
      weighted by counted MEASURED convertibility titrations (two myosin, zero actin), and a modelled
      convertibility argument does not overturn a measured balance under report 169's own rule.
      L6 stays PARTIAL faithfully.
- [ ] **The residue is a modelling target, not a measurement gap (report 257 reframe).** The quantity
      that holds L6 open is the actin stage's convertibility *magnitude* relative to myosin (the split
      p on report 255's continuum). Report 257 recasts the earlier "needs a measured titration"
      language as the modelling target it is: the route clears a governing row when the actin stage
      absorbs at least 1 - p* of the trained capacity increase, which for the fast governing rows is a
      low portion (~0.29-0.42). A model placing both stages on one non-stage-selective biosynthetic
      channel (myosin measured, actin modelled from 252/254) gives a natural expectation (~0.5) that
      clears — but fixes only the existence and channel of actin convertibility, not its magnitude, so
      the failing region is not excluded. The open modelling step is to derive the stage-specific
      magnitude (the trained proteome's split between G-actin/Arp2/3 and NMM IIA abundance) rather than
      assume it; ClosureLedger refuses the assumed value. L6 stays PARTIAL.
- [x] **Price report 169's limit-4 mixed-enhancement continuum.** DONE at report 255. The three
      attribution branches are three points on one continuum in the split p (fraction of the capacity
      increase on the myosin component): p=1 myosin, p=0 basal, p=0.5 scaffold (ratio 1). The ratio
      falls monotonically with p; the three fast governing rows clear for any split up to p~0.58-0.71
      (a majority of the range, analytic thresholds, no bisection). But report 169's measured
      titration balance (two myosin titrations, zero actin) places the evidence-weighted split near
      p=1, above every fast-row threshold, in the failing region. The family is priced rather than
      bracketed; the conservative reading still fails; L6 stays PARTIAL.
- [ ] **The binding stratum carries a MEASURED canine refutation of the direct arm (PMID 40702997).**
      A BBB-penetrant lomustine-containing regimen cleared the CSF 38-fold while the dog died with
      complete intraneural infiltration. This is real data that the direct-penetration arm does not
      serve the compartment; it does NOT bind the CD47-primed arm (that regimen lacked CD47 blockade).
      Closing the stratum requires an immunophagocytic arm whose rigorous model clears the governing
      stratum -- which, per the stage-attribution item above, it does not yet do.
- [x] **Read report 160's limit 4: the THP-1-to-microglia magnitude transfer.** DONE at report 253.

### CTVT (positive control) — report 260
- [x] **Re-ground CTVT's three PARTIAL routes (L1, L6, L9) in 2025-26 evidence.** DONE at report 260.
      The salvage/combination angle (non-ABCB1-substrate lomustine/radiation; toceranib synergy) is
      favourable but explicitly unconfirmed in resistant cases (PMID 39805316, 42001618, 36061122),
      L6 carries a MEASURED CNS/ocular metastatic refutation (PMID 10812546), and L9's immune evasion
      is unaddressed by an obtainable agent (PMID 29508538). No route closes; the positive control
      holds at 7/10, verdict OPEN. Surfaces the cross-disease pattern that L6 (the sanctuary) is the
      recurring irreducible route in both lymphoma and CTVT. A faithful negative result.

### Cross-disease atlas — report 261
- [x] **Tally non-closure per escape axis across all 22 ledgers.** DONE at report 261. Immune and
      sanctuary are the only two axes non-closed in every disease (22/22); the positive control (CTVT,
      7/10 closed) isolates them cleanly. Mechanistic reading: both resist better drugs (sanctuary is a
      delivery/compartment barrier, immune a host-state barrier), unlike every other axis. These two are
      the atlas-wide highest-priority targets. A DERIVED meta-analysis; moves no route.
- [ ] **Open: can any single disease's immune or sanctuary axis be closed to the bar?** This is the
      falsifier for report 261 and the next frontier — a durable programme requires it.
- [x] **Attempt to close the most tractable immune axis (osteosarcoma).** DONE at report 262. Returns
      PARTIAL: two independent obtainable immune agents (L-MTP-PE randomized trial, VSV-IFNb-NIS
      virotherapy) converge on the same ~one-in-three durable-tail ceiling with an uncontrolled
      metastatic majority. Corroborates report 261's host-state-barrier reading of the immune axis.
      An honest negative result.
- [x] **Attempt to close the most tractable sanctuary axis (thyroid carcinoma).** DONE at report 263.
      Returns PARTIAL: radioiodine (I-131) defeats the compartment by NIS-mediated biological targeting
      but is gated by tumour subtype, closing the sanctuary for the iodine-avid subtype only. With
      report 262, both universal axes (immune, sanctuary) close only in a subset on their most tractable
      cases, for mechanistically distinct reasons (host-state; compartment-access-by-subtype).
- [x] **Capstone: stratify the atlas by the two-axis blockade.** DONE at report 264. Counting how many
      universal axes (immune, sanctuary) each disease has begun (PARTIAL not OPEN) stratifies the 22
      diseases 1/5/16: CTVT alone has begun on both (the mechanism of its positive-control status), five
      on one, sixteen on neither. Distance to a durable programme is set by these two host-state /
      compartment-access axes, not the potency-answerable ones; no disease closes both for the
      population. A DERIVED capstone; moves no route.
- [x] **Refine: is the sanctuary axis one barrier or a family?** DONE at report 265. The five
      sanctuary-PARTIAL diseases reach PARTIAL by four mechanistically distinct routes (escape-by-rarity;
      systemic cytostatic interval-control; perioperative-window antimetastatic prophylaxis;
      biological-targeting delivery), all unified by one wall: none eradicates the established
      macrometastatic reservoir for the population. The sanctuary axis's irreducibility is
      mechanism-independent — the explicit falsifier is a modality that eradicates established distant
      disease subtype-agnostically. A DERIVED cross-cut; moves no route.
- [x] **Close the arc: characterise the immune axis and compare the two universal axes.** DONE at report
      266. The immune axis is PARTIAL in only two diseases (CTVT, host-competence-gated clearance;
      osteosarcoma, subset durable-tail immunotherapy) versus five for sanctuary, both expressing one wall
      — closure for the responding/immunocompetent subset only. Begun in fewer diseases and by a narrower
      mechanism set (2 families vs 4), the immune axis is the MORE RESISTANT universal axis; its wall is a
      single host-state barrier. Falsifier: an agent that converts the immune-cold majority. A DERIVED
      comparison; moves no route. The universal-axis arc (261-266) is complete.
- [x] **Robustness-check the arc's foundation against the named external taxonomy.** DONE at report 267.
      The independent audit (audit_universe; Hanahan 2022 hallmarks + Holohan 2013 / Vasan 2019 resistance)
      confirms the two universal axes are enumerated in all 22 ledgers with zero NEW_GAP (not an
      enumeration artifact) and both map to named taxonomy entries — immune to H7, sanctuary to H6 + R7
      (doubly grounded, hallmark and resistance category). Report 261's universal blockers are the
      canonical escape categories, not an artifact of the 10-route scheme. A DERIVED robustness check;
      moves no route.
- [x] **Map the open frontier: rank the 16 neither-begun diseases by nearest-miss.** DONE at report 268.
      Of the 16 diseases that have begun neither universal axis, four carry a MEASURED-but-sub-bar
      nearest-miss on one axis (immune: hemangiosarcoma, mct, melanoma; sanctuary: urothelial) — the
      highest-value targets, where an agent already engages the axis measurably — and twelve have nothing
      engaged on either, needing a de-novo effector. Three of four footholds are immune. All 16 remain OPEN
      on both axes. A DERIVED cross-cut; moves no route. The two-axis atlas (264/265/266/268) is complete.
- [x] **Re-examine the four nearest-miss targets against 2026 literature.** DONE at report 269 (negative
      result). A targeted 2025-2026 PubMed re-examination of the four report-268 targets finds no obtainable
      agent meeting the closure bar: all four remain OPEN and sub-bar, no route moves. Two saw new 2026
      escalations (radiotherapy + anti-PD-1 for MCT; radiotherapy for urothelial) that improved a proximal
      endpoint but explicitly failed durable/distant control. The two-axis blockade is not relieved by the
      latest evidence. A DERIVED negative result; moves no route. Citations with DOIs in reports/269.
- [x] **Harden the platform's own self-audit: close selection-bias hatch M7.** DONE at report 270. The
      methodological self-audit's route M7 (selection bias) was PARTIAL because only the ESCAPE universe
      was diffed against an external taxonomy. Report 270 diffs the DRUG universe by mechanism against the
      WHO ATC L01 antineoplastic taxonomy: all seven level-2 families are populated, so the drug
      categories are externally anchored. M7 PARTIAL -> CLOSED; verdict stays honestly OPEN (M1 leakage,
      M6 multiplicity). A MEASURED control; moves no escape route.
- [x] **Harden the platform's own self-audit: control selection inflation (hatch M6).** DONE at report
      271. The methodological self-audit's route M6 (multiple-hypothesis inflation) was OPEN with no
      control. Report 271 builds the mission-mandated randomized-label null: it permutes each objective
      column across pairs and shows the observed Pareto frontier (8 pairs) is smaller than the null
      (median 19, one-sided p=0.026) -- selective, not high-dimensional inflation. M6 OPEN -> PARTIAL
      (live facet controlled; p-value correction open). Verdict stays OPEN with M1 the lone open hatch;
      ledger 6 CLOSED / 2 PARTIAL / 1 OPEN. A MEASURED control; moves no escape route.
- [x] **Harden the M6 control: null-robustness of the frontier selectivity.** DONE at report 272. Report
      271's selectivity result rested on one null; report 272 re-tests it under a structurally different
      null (bootstrap-independence) across three seeds each. The observed frontier (8 pairs) is below the
      null median in all six cells at one-sided p <= 0.030 -- selective regardless of null construction or
      seed. Hardens the M6 control without changing its grade (M6 stays PARTIAL); ledger unchanged. A
      MEASURED control; moves no escape route.
- [x] **Run invariant 6 on the platform's own RWR objective.** DONE at report 273. Tested the combination
      engine's RWR mechanistic_complementarity objective against a conventional 1-hop-neighbour baseline:
      it is non-redundant (Spearman 0.67; reaches 58 vs 26 nonzero pairs) and decision-relevant (changes
      the Pareto frontier), but UNVALIDATED -- without canine combination ground-truth its changes cannot
      be shown to be improvements. Gives methodological route M3's PARTIAL grade teeth (the missing
      baseline is decision-relevant, not a formality); moves no route, changes no grade.
- [x] **No-tuning control: is the RWR objective gamed by its restart parameter?** DONE at report 274.
      Swept the RWR restart parameter over {0.1..0.5}: the complementarity ranking is essentially
      invariant (Spearman >= 0.9995 vs default) and the novel frontier is identical across the low-restart
      regime containing the default (restart <= 0.3), +2 pairs only at high restart. Restart is not a
      ranking-gaming lever and the default 0.3 is not cherry-picked. Supports M5 (already CLOSED); moves no
      route, changes no grade.
- [x] **Invariant-6 redundancy audit of the objective vector.** DONE at report 275. The engine's five
      ranking objectives are not independent: evidence_quality and uncertainty are near-collinear (Spearman
      -0.936, redundant by construction) and the objective correlation matrix has participation ratio
      ~3.24 of 5. The vector double-counts the evidence axis; by invariant 6 uncertainty is a candidate to
      drop or merge. Flagged, not fixed (objective set is a separate contract decision); refines report 271
      without overturning; does not reopen M5; moves no route, changes no grade.
- [x] **Objective-drop swap test (the follow-up report 275 named).** DONE at report 277. The Pareto front-0
      and novel frontier are unchanged when either collinear evidence objective (uncertainty or
      evidence_quality) is dropped (Jaccard 1.0), but change materially when both are dropped (Jaccard
      0.46). The evidence axis is over-represented, not idle: drop exactly one of the pair, never both.
      Substantiates report 275's flag as a falsification test; does not reopen M5; moves no route, changes
      no grade.
- [x] **Multiplicity of the emitted selectivity p-values (M6's latent facet).** DONE at report 278. The 7
      emitted p-values (271 + 272's 2 nulls x 3 seeds) are one correlated family testing one hypothesis
      (seeds are MC replicates; nulls correlated), so distinct-hypothesis correction does not apply and the
      honest report is a single marginal result (primary p ~0.026). A reusable Holm instrument is provided;
      under a wrong distinct-family Holm the claim would not survive. Resolves the treatment question but
      does NOT close M6 (marginal, correction-fragile) -- M6 stays PARTIAL; moves no route, changes no grade.
- [ ] **M6 -> CLOSED** remains blocked on a non-marginal selectivity result (more combination data / a
      stronger frontier signal), not on the multiplicity instrument, which now exists (report 278).
- [x] **A forward layer: strict today, real paths tomorrow (the /goal synthesis).** DONE at report 279.
      path_to_closure grades each OPEN route CLOSABLE_NOW / REAL_PATH / SPECULATIVE / NO_PATH, never
      emitting CLOSED; a non-existent agent is REAL_PATH at best and an unprecedented milestone forces
      SPECULATIVE. Applied to lymphoma: all 9 CHOP-open routes have a bar-meeting path (6 closable now, 3
      real paths), 0 speculative -- the disciplined opposite of the sibling branch. Moves no route.
- [ ] **Extend the forward layer to the other 21 diseases** (each needs a designed ledger or per-route
      forward paths); lymphoma is the worked first example.
- [x] **Invariant-6 baseline characterization of the synergy metrics.** DONE at report 276. On 192
      synthetic dose-additive (same-mechanism) combinations the dose-based metrics (Loewe/Chou-Talalay)
      misclassify 0%, while shape-blind nulls misclassify HSA 100% / Bliss 84% / ZIP 100%. Establishes that
      the valid synergy null is mechanism-dependent and justifies reporting all metrics (M5). Recorded in
      BENCHMARKS.md B5 (PASS). Module canine_onc.synergy_validity; synergy module unchanged; no escape
      bearing.
      Built the first effector-cell-class detector (sibling of report 246's molecule-class one) and
      ran it against the bracket. Result: the phenomenon's EXISTENCE is CLEAN (measured in primary
      microglia, PMID 32198351) but the MAGNITUDE (0.15-0.70) is CLASS_CHANGED (a differentiated-THP-1
      number applied to microglia). Direction unmeasured; a fractional-index framing mitigates while
      microglia's high constitutive phagocytosis argues it could be adverse. No route moved; L6 stays
      PARTIAL. The arm's numeric foundation is a cell-class transfer the PARTIAL status already carries.
- [x] **Examine report 211's load-bearing additivity assumption.** DONE at report 248 and retired.
      The addition is competing risks, where hazards add exactly, not an independence assumption;
      and the interaction's sign is measured positive (PMID 32198351, calreticulin translocation
      raising phagocytosis), the opposite of the "worse phagocytic target" report 211 feared. Open
      for 37 reports.
- [ ] **Own a measured per-ion-pair free energy, or narrow the stipulation.** Report 247's
      conclusion survives to 2.9675 kcal/mol total, 1.4838x the top of l6_interface_resolution's
      stipulated 0.5-2.0 kcal/mol, and its two-bond corner fails at 4.0. The stipulation is now
      load-bearing for the blockade arm as well as for the brake magnitude, and it has never been
      measured for this interface.
- [ ] **Settle canine CD47 position 24 against a reviewed annotation or a canine sequence.** Report
      247's one-bond bound rests on canine CD47 24 being isoleucine where human carries lysine --
      one residue in an unreviewed automatic annotation. If it is in fact basic, the count is two
      and report 247's adversarial corner becomes the operating one.
- [ ] **Decide whether the polyamine delivery route is saturable at a therapeutic dose.** PMID
      8627316's authors infer a POLYAMINE TRANSPORTER, not simple electrostatics, because the
      permeability FELL as the polyamines' charge rose (putrescine > spermidine > spermine). A
      carrier is saturable, and the 111x was measured at tracer dose with radioiodinated protein.
      The only measured kinetics in hand are for FREE putrescine at the blood-brain barrier (PMID
      3973604: Km 4-5 mM, Vmax 30 nmol/min/g, 66 % of influx passive at 1 mM), which is a
      molecule-class transfer report 246's detector flags. At report 247's worst-case corner the
      package's own total plasma concentration is 891.65 nM = 0.00089165 mM, which that Km exceeds
      by 4486x to 5608x; and the required protein flux at the 111x permeability-surface-area product
      is 0.00046913 nmol/min/g, so the putrescine-equivalent flux is 1066x to 6395x below that Vmax
      at 10-60 polyamines per molecule. The objection is therefore not supported by the only
      kinetics available. Owning a Km for a polyamine-PROTEIN conjugate would retire it properly.
- [ ] **Price the delivery route that modifies nothing.** PMID 8202551 measures, at the blood-nerve
      barrier in the same animals by the same method, an insulin permeability-surface-area product
      of 33.190e-6 ml.g-1.s-1 against native IgG's 0.079e-6 -- 420.13x, where report 246's pivot
      needs 103.76x, a 4.05x ceiling. Transferrin reaches 32.6x and NGF 20.6x, so only the
      insulin-receptor route clears the requirement. Receptor-mediated transcytosis leaves the
      paratope chemically untouched, so report 246's molecule-class defect does not arise for it at
      all. What is unowned is the delivered product for a 150 kDa cargo on that carrier, which is
      bounded below by 1x and above by 420.13x.
- [ ] **Sweep the package for the other molecule-class transfers report 246's detector can now
      find.** The detector is built and applied to one step; report 235's 1E4 half-life is a known
      instance and there are likely others.
- [x] **Build report 208's molecule-class transfer detector.** DONE at report 246,
      `molecule_class_transfer_audit`: a `ClassTransfer` must name its molecule class and its
      barrier from closed vocabularies, and reports CLEAN / BARRIER_CHANGED / CLASS_CHANGED /
      BOTH_CHANGED. Its first act was to refute report 245's own account of its weakest link --
      the barrier transfer report 245 flagged does not exist -- and to find the real defect one
      step along: the 111-349x enhancement was measured on generic IgG, not on a blocking antibody.
      Named and unbuilt for 38 reports; three modules had recorded that it was missing.
- [ ] **Read PMID 36899719's and PMID 27511313's archives for SPATIAL structure.** Report 244
      shows that intra-endoneurial transit is decided by the patch structure of fibre loss --
      whether loss is uniform rarefaction or focal -- and that nothing in the package owns it. A
      nearest-neighbour or pair-correlation analysis of residual myelinated fibres in canine
      neurolymphomatosis sections is now **the single measurement that decides whether report
      244's bound means anything**, and neither archive was collected for it.
- [ ] **Own a canine endoneurial bulk-flow velocity.** Report 223 named it; report 244 showed it
      is necessary but no longer sufficient, since convection cannot carry a 7.15 um nucleus
      through a 2.4 um pore. Settling it would close the first of report 223's two conjuncts.
- [ ] **Give `ClosureConjunct` a grade field too.** Report 235 named it, report 243 paid only the
      `SubCompartment` half, and a conjunct's own evidence is still ungraded prose.
- [ ] **Re-grade the three transcribed clearance grades against their primary sources.** Report
      243 checked that each grade was written in its record's evidence, not that it was right.
      The MEASURED on the nerve stratum's systemic route now rests on report 240's single
      corrected case and deserves a direct re-read.

## Continuous (every cycle)
Review new literature/datasets; record negative results; challenge prior
assumptions; update catalogs, `RESEARCH_STATUS.json`, and these gates.

- **Report 283** — upgrade the 19 taxonomy-tier diseases to per-disease forward paths; each
  disease now has its own module naming real canine veterinary agents (toceranib, piroxicam,
  Oncept vaccine, melphalan+bortezomib+anti-CD38, I-131, L-asparaginase+HD-ara-C, sorafenib+TACE,
  etc.) with cited precedents; a shared engine (`the_aggressive_forward_program`) keeps the
  scaffolding DRY; honest discrimination preserved — 9 durable-if-every-real-path-delivered,
  13 not-durable-even-aggressively; the taxonomy-tier shared bar/kill is stated as a limit
  with per-disease measured bars named as the next refinement.
