"""Escape-closure layer for ``canine_onc``.

Brings the durable-response branches' escape-closure rigour into the
combination-discovery platform. A therapeutic question is made *decidable* by
enumerating a complete escape universe (every way the tumour can survive the
program) and closing each route with evidence that meets the stated bar --
*real data OR a rigorous model* -- reported as a boolean conjunction, **never**
as odds.

Layers:

* :mod:`~canine_onc.escape.evidence` -- the honesty substrate: evidence grades
  (``MEASURED``/``TRANSFERRED``/``DERIVED``/``ASSUMED``/``CONTRADICTED``) and the
  bar.
* :mod:`~canine_onc.escape.routes` -- escape routes, per-route closure, and the
  ledger that ANDs them into a verdict; :func:`~canine_onc.escape.routes.forbid_odds`
  refuses a probability-as-verdict.
* :mod:`~canine_onc.escape.audit` -- independent audit that rebuilds the universe
  from an EXTERNAL taxonomy (Hanahan hallmarks + resistance reviews) and diffs.
* :mod:`~canine_onc.escape.standard_audit` -- grades load-bearing claims and
  names what actually fails vs. what is merely "not demonstrated in dogs".
* :mod:`~canine_onc.escape.methodological` -- the platform auditing its OWN
  spurious-success hatches as a conjunction.
* :mod:`~canine_onc.escape.lymphoma_escapes` -- the worked canine B-cell
  multicentric lymphoma escape universe, graded for CHOP and for a candidate
  program, with its honest OPEN routes.

Provenance: the method, grades, external-taxonomy audit and the "conjunction not
odds" rule are ported from ``claude/canine-hs-analysis-graft`` (the method
reference), with the lymphoma enumeration credited to
``claude/duplicate-codex-prefix-branch-lt1qh6``. See
``docs/CANINE_ONC_ESCAPE_STATUS.md`` for the per-rule inventory.
"""

from __future__ import annotations

from canine_onc.escape.antibody_pharmacodynamics import (
    ANTIBODY_DEPLETION_TIMEPOINTS,
    DAY_196_RECOVERY,
    NO_RELIEF_CEILING_PER_DAY,
    REPO_FIGURE_IN_USE_PER_DAY,
    AntibodyCeiling,
    cdc_fraction_requirement,
    depletion_rate_per_day,
    l9_closes_on_measured_ceiling,
    measured_ceiling_claim,
    obtainable_after_measured_ceiling,
    sweep_l9_on_measured_depletion,
)
from canine_onc.escape.antigen_independent_stack import (
    ONCOLYTIC_MEASURED_KILL_PER_DAY,
    STACK_CONSTRAINTS,
    StackRequirement,
    obtainable_antigen_independent_stack,
    oncolytic_obtainability_correction,
    required_mitotic_catastrophe_fraction,
    stack_requirement,
    sweep_stack_closes,
)
from canine_onc.escape.apoptotic_priming import (
    ApoptoticPriming,
    apoptosis_closure,
    committed_to_apoptosis,
    kill_rate,
    min_added_neutralisation,
)
from canine_onc.escape.audit import (
    EXTERNAL_TAXONOMY,
    AuditOutcome,
    Candidate,
    audit_universe,
)
from canine_onc.escape.bypass_kinetics import (
    BypassKinetics,
    bypass_closure,
    min_bypass_suppression,
    monotherapy_floor,
    proliferation_rate,
)
from canine_onc.escape.calibration import (
    CalibrationCell,
    CalibrationState,
    RevisitRow,
    calibration_summary,
    disease_calibration,
    open_route_revisit_ledger,
)
from canine_onc.escape.cell_therapy import (
    LYMPHOMA_EFFECTORS,
    EffectorArm,
    antigen_negative_takeover_days,
    effector_ledger,
    logs_delivered,
    required_persistence_days,
)
from canine_onc.escape.clonal_coverage import (
    Subclone,
    clonal_closure,
    population_rate,
    uncovered_subclones,
)
from canine_onc.escape.closure_guard_audit import (
    GUARD_PROBES_EXPECTED_TO_REFUSE,
    GuardProbe,
    audit_closure_guards,
    probe_route_closure_guards,
    probe_route_decision_guards,
    the_guards_that_do_not_hold,
    what_actually_blocks_a_false_closure,
)
from canine_onc.escape.cns_kinetics import (
    BRAIN_EQUILIBRATION_MINUTES,
    DECOMPOSITION_HALF_LIFE_MINUTES,
    CnsPenetration,
    cns_penetration,
    l6_kinetic_ledger,
    penetration_fraction,
    pivot_equilibration_minutes,
    required_penetration,
)
from canine_onc.escape.cohort_prevalence_vs_clonality import (
    COHORT_N_DOGS,
    LESION_PREVALENCE,
    acquisition_defeats_the_wild_type_stratum,
    clonality_makes_the_carrier_stratum_worse,
    prevalence_is_not_a_cell_fraction,
)
from canine_onc.escape.combination_exhaustion import (
    AXIS_BY_ROUTE,
    AgentAxis,
    Coverage,
    RouteCoverage,
    agent_axes,
    combination_space_size,
    route_coverage,
    uncoverable_routes,
)
from canine_onc.escape.coupled_escape import (
    PersisterSubclone,
    achievable_bypass_suppression,
    clonal_persister_cap,
    clonal_persister_closure,
    coupled_closure,
    coupled_efflux_bypass_closure,
    coupled_eradication_cap,
    coupled_immune_sanctuary_kill,
    immune_sanctuary_closure,
    min_efflux_inhibition_for_bypass,
    min_neutralisation_in_niche,
    min_sanctuary_checkpoint_relief,
    min_sanctuary_persister_kill,
    sanctuary_clonal_persister_cap,
    triple_persister_sanctuary_clonal_closure,
    uncovered_antigen_subclones,
    uncovered_persister_subclones,
    uncovered_sanctuary_persister_subclones,
)
from canine_onc.escape.ctvt_escapes import ctvt_ledger
from canine_onc.escape.cyclical_interception import (
    MRD_LEAD_TIME_DAYS,
    CycleOutcome,
    assess_cycling,
    cycle_log_change,
    cycles_accumulate_depth,
    depth_for_last_cell,
    kill_for_eradication,
    logs_below_clinical,
    nadir_cells,
)
from canine_onc.escape.delivery_calibration import (
    CHOP_ADDITIVE_KILL_PER_DAY,
    CHOP_PFS_DAYS,
    DESIGNED_ADDITIVE_KILL_PER_DAY,
    DeliveryCalibration,
    calibrate,
    delivery_efficiency,
    eta_bracket,
    induction_bracket,
    recalibrated_backbone_ledger,
)
from canine_onc.escape.derived_closure import (
    DerivationResult,
    DerivedParameter,
    MeasuredInput,
    decide,
    derive_closing_parameter,
    derived_claim,
)
from canine_onc.escape.designed_lymphoma_ledger import (
    DESIGNED_PROGRAM,
    designed_conjunction,
    designed_ledger,
    shared_assumption_audit,
)
from canine_onc.escape.driver_addiction import (
    DriverAddiction,
    driver_closure,
    growth_under_inhibition,
    min_dependence_for_closure,
    residual_growth_floor,
)
from canine_onc.escape.ec50_family_discrimination import (
    FAMILIES,
    MOMENT_TOLERANCE,
    SENSITIVE_THRESHOLD_UM,
    FamilySample,
    draw_bimodal_mixture,
    draw_gamma,
    draw_lognormal,
    gamma_shape_is_below_one,
    sample_family,
    the_family_decides_the_verdict,
    values_needed_to_discriminate,
)
from canine_onc.escape.effector_transfer import (
    CONSTRUCT_QUALITY_SWEEP,
    CR_DEPTH_LOGS,
    MOMP_INDEPENDENT_RETENTION,
    TIME_TO_CR_DAYS,
    EffectorTransfer,
    antigen_retention_requirement,
    construct_discount_pivot,
    effector_augmented_program,
    effector_kill_bracket,
    effector_route_ledger,
    no_relief_ceiling_per_day,
    transferred_effector_kill,
)
from canine_onc.escape.efflux_irrelevance import (
    close_efflux_by_irrelevance,
    efflux_irrelevance_applies,
)
from canine_onc.escape.efflux_kinetics import (
    EffluxKinetics,
    achievable_intracellular,
    efflux_closure,
    intracellular_fraction,
    min_efflux_inhibition,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance, meets_bar
from canine_onc.escape.glucocorticoid_p53_independence import (
    GLUCOCORTICOID_P53_INDEPENDENCE,
    RESOLVED_P53_INDEPENDENT_SHARE,
    l4_reduces_to_one_scalar,
    p53_independent_share_claim,
    radiation_apoptosis_is_p53_dependent,
)
from canine_onc.escape.hemangiosarcoma_escapes import hemangiosarcoma_ledger
from canine_onc.escape.histiocytic_sarcoma_escapes import histiocytic_sarcoma_ledger
from canine_onc.escape.identifiability import (
    IdentifiabilityVerdict,
    ObservableStatus,
    ParameterSupport,
    RouteIdentifiability,
    computable_closures,
    off_therapy_rate,
    persister_identifiability,
    required_observable,
    route_identifiability,
)
from canine_onc.escape.immune_coupling import (
    CouplingRow,
    ImmuneEvidence,
    coupling_analysis,
    coupling_summary,
)
from canine_onc.escape.immune_dynamics import (
    ImmuneControl,
    immune_closure,
    immune_kill_rate,
    max_immune_kill,
    min_checkpoint_relief,
)
from canine_onc.escape.l3_flux_fraction_audit import (
    JointBox,
    a_point_value_is_not_conservative,
    clonality_raises_the_requirement,
    l3_foundation_corrected,
    sample_joint_pc,
    the_parameter_is_a_different_quantity,
)
from canine_onc.escape.l4_closure_region import (
    MARCONATO_TRIAL,
    PREDNISONE_MST_DAYS,
    RegionSample,
    a_large_survival_ratio_is_a_small_rate,
    combined_floor,
    crossover_depth_logs,
    l4_closure_region,
    lethal_burden_upper_bound_logs,
    prednisolone_time_averaged_kill,
    required_p53_independent_share,
    sample_closure_region,
    vaccine_added_kill,
)
from canine_onc.escape.l4_effector_completeness import (
    DOCUMENTED_ABSENCES,
    depth_independent_deficit,
    eligible_catalogue_effectors,
    l4_depth_dependence_is_irreducible,
    why_the_immune_route_fails_this_disease_specifically,
)
from canine_onc.escape.l4_identifiability import (
    EC50_MEAN_UM,
    EC50_N_DOGS,
    EC50_SD_UM,
    TCELL_EC50_UM,
    FeasibleSensitiveFraction,
    feasible_sensitive_fraction,
    l4_is_structurally_non_identifiable,
    max_sensitive_count,
    sd_convention_ambiguity,
)
from canine_onc.escape.l4_joint_feasible_set import (
    JointSample,
    L4Arm,
    combined_rate,
    eligible_arms,
    l4_arms,
    measured_floor,
    required_from_the_unmeasured_arms,
    sample_joint_set,
    the_floor_not_the_ceiling_is_the_obstacle,
    the_joint_set_does_not_close_l4,
)
from canine_onc.escape.l4_residual_identifiability import (
    POST_INFUSION_SAMPLING,
    l4_is_identifiable_and_unmeasured,
    l4_residual_routes,
)
from canine_onc.escape.l7_stratification import (
    ASSUMED_RETAINED_SENSITIVITY,
    BACKBONE_SWEEP,
    LYMPHOMA_BAR,
    StratumEstimate,
    closeable_stratum,
    point_value_is_the_artifact,
    required_retained_sensitivity,
    sweep_l7_by_retained_sensitivity,
    the_citation_refutes_a_constant,
)
from canine_onc.escape.lymphoma_closure_program import (
    BACKBONE_KILL_SWEEP,
    CNS_ANCHOR,
    MARGIN_GUARD,
    PROGRAM_ARMS,
    ProgramArm,
    RouteDecision,
    decide_all_routes,
    dominant_unknown,
    program_closure_summary,
)
from canine_onc.escape.lymphoma_escapes import (
    CANDIDATE_PROGRAM,
    CHOP_PROGRAM,
    ESCAPE_UNIVERSE,
    candidate_ledger,
    candidate_margin_checks,
    chop_ledger,
)
from canine_onc.escape.mammary_escapes import mammary_ledger
from canine_onc.escape.margin import (
    LYMPHOMA_GROWTH_BAR,
    GrowthBar,
    KillModel,
    MarginResult,
    derive_margin,
    margin_closure,
)
from canine_onc.escape.mct_escapes import mct_ledger
from canine_onc.escape.melanoma_escapes import melanoma_ledger
from canine_onc.escape.metabolic_dependency import (
    MetabolicDependency,
    growth_under_starvation,
    metabolic_closure,
    min_compensatory_inhibition,
    plasticity_floor,
)
from canine_onc.escape.methodological import methodological_ledger
from canine_onc.escape.model_closure import (
    LETHAL_EXPANSION_LOGS,
    ModelMargin,
    achieved_kill_per_day,
    fold_kill_required,
    growth_bar_per_day,
    model_margin,
    model_margin_ledger,
    sweep_model_margin,
)
from canine_onc.escape.momp_independence import (
    COUPLED_ROUTES,
    MOMP_INDEPENDENT_ARMS,
    TP53_FOUNDER_FRACTION,
    MompRequirement,
    coupled_route_claim,
    coupled_state_founder_count,
    momp_independent_kill,
    momp_requirement,
    obtainable_momp_independent_kill,
    required_momp_independent_fraction,
    sweep_momp_independence,
    why_radiation_does_not_close_l7_by_irrelevance,
)
from canine_onc.escape.mutation_supply import (
    ANTIGEN_LOSS_RATE_PER_DIVISION,
    FounderPool,
    double_mutant_count,
    escape_founder_count,
    founder_pool,
    l7_mutation_supply_ledger,
    mutant_fraction_mean,
    mutant_fraction_median,
    pivot_mutation_rate,
    single_mutant_count,
)
from canine_onc.escape.niche_protection import (
    NicheProtection,
    effective_kill,
    min_niche_disruption,
    niche_closure,
    protected_kill_ceiling,
)
from canine_onc.escape.nk_effector_arm import (
    ASSAY_DURATION_SWEEP_DAYS,
    CANINE_NK_CLINICAL,
    CANINE_NK_KILL_FRACTIONS,
    CANINE_NK_TRIAL_PROTOCOL,
    NkRequirement,
    nk_arm_does_not_close_l4,
    nk_requirement,
    peak_kill_bracket,
    peak_kill_per_day,
    required_persistence_for_deficit,
    requirement_at_the_trial_protocol,
    sustained_rate_with_repeat_dosing,
    sweep_nk_closes_l4,
    the_sweep_verdict_is_not_a_closure,
)
from canine_onc.escape.obtainable_with_radiotherapy import (
    OBTAINABLE_ARMS_ADDED,
    PERSISTER_LOGS_REQUIRED,
    RadiotherapyRouteEffect,
    l5_with_radiotherapy,
    l6_with_radiotherapy,
    l8_is_worsened_by_radiotherapy,
    obtainable_with_radiotherapy_summary,
    routes_radiotherapy_does_not_reach,
    sweep_l5_persister_clearance,
)
from canine_onc.escape.osteosarcoma_escapes import osteosarcoma_ledger
from canine_onc.escape.p53_independent_induction import (
    CLSO_TRIAL,
    PREDNISONE_MONOTHERAPY_MST_DAYS,
    l4_requirement_correction,
    p53_independent_arms_for_l4,
    prednisolone_is_a_measured_canine_negative,
    why_a_finite_median_survival_refutes_a_bar_clearing_arm,
)
from canine_onc.escape.persister import (
    PersisterKinetics,
    eradication_rate_cap,
    min_persister_kill,
    on_therapy_rate,
    persister_closure,
)
from canine_onc.escape.personalization import (
    ASSAY_GUIDED_RESCUE,
    EX_VIVO_PLATFORM,
    PatientScope,
    PersonalizationEffect,
    admissible_sensitive_fraction,
    personalization_effect,
    scope_is_expressible,
)
from canine_onc.escape.premise_check import (
    ProgramComposition,
    analyse_program,
    verify_apoptosis_premise,
    verify_efflux_premise,
)
from canine_onc.escape.program_simulation import (
    ANTIGEN_LOSS_SWEEP,
    ARM_TABLE,
    ONCOLYTIC_KILL_READINGS,
    ONCOLYTIC_NET_RATE_PER_DAY,
    TRAITS,
    Arm,
    EnsembleVerdict,
    ProgramArmSet,
    SimulationResult,
    deepest_state_requirement,
    eradication_ledger,
    last_survivor,
    missing_arm,
    oncolytic_arm,
    simulate_ensemble,
    simulate_program,
    simulated_route_status,
    state_kill_per_day,
    trait_states,
    two_by_two_expm,
)
from canine_onc.escape.radiation_orthogonality import (
    CARRIED_CLAIM_NOT_VERIFIED,
    DUAL_RESISTANT_FOUNDERS_WORST_CASE,
    HBRT_PFS_CONTROL_DAYS,
    HBRT_PFS_TREATED_DAYS,
    INTER_FRACTION_WINDOW_DAYS,
    OXYGEN_ENHANCEMENT_RATIO,
    RadiationArmPrice,
    added_depth_logs,
    closure_condition,
    combined_program_ensemble,
    founder_reduction_factor,
    hbrt_kill_bracket,
    orthogonal_stack,
    pivot_pfs_ratio,
    pivot_presenting_burden,
    price_radiation_arm,
    rate_framing_is_an_artifact,
    required_depth_logs,
    sweep_founder_pool_emptied,
    sweep_hbrt_clears_bar,
)
from canine_onc.escape.regimen_margin import (
    PRICED_CATALOGUE,
    PricedAgent,
    PricedRegimen,
    access_shortfall,
    best_tolerable_regimen,
    quantitative_margin_ledger,
)
from canine_onc.escape.registry import (
    ESCAPE_REGISTRY,
    available_cancers,
    ledgers_for,
)
from canine_onc.escape.robustness import (
    RobustnessResult,
    RobustVerdict,
    robust_verdict,
    sweep,
)
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
    forbid_odds,
)
from canine_onc.escape.sanctuary import (
    SanctuaryReach,
    delivered_kill,
    sanctuary_closure,
)
from canine_onc.escape.soft_tissue_sarcoma_escapes import soft_tissue_sarcoma_ledger
from canine_onc.escape.specification_audit import (
    Specificity,
    SpecificityRow,
    specification_audit,
    specification_debt,
    specification_summary,
)
from canine_onc.escape.standard_audit import (
    audit_claims,
    failing,
    wrongly_reported_as_gaps,
)
from canine_onc.escape.stratum_closure import (
    ACHIEVABLE_VENETOCLAX_UM,
    QUIESCENT_KILL_RATIO,
    T_LINEAGE_EC50_MEAN_UM,
    T_LINEAGE_SHARE_SWEEP,
    VENETOCLAX_CANINE_B_CELL_MEAN_UM,
    VENETOCLAX_CANINE_B_CELL_SD_UM,
    LineageFit,
    StratumClosure,
    l4_stratified_verdict,
    lineage_stratum,
    lognormal_params,
    lognormal_quantile,
    nitrosourea_persister_kill,
    persister_transfer_ledger,
    t_lineage_stratum,
    venetoclax_stratum,
)
from canine_onc.escape.survival_margin import (
    ANCHORED_SURVIVAL,
    SurvivalArm,
    SurvivalSuppression,
    survival_margin_status,
    survival_rate_suppression,
)
from canine_onc.escape.trafficking_checkpoint import (
    DCELYVIR_RESPONSES,
    CombinationVerdict,
    combination_analysis,
    days_to_clear,
    eradication_rate_required,
    min_relief_for_non_responder,
    net_on_therapy_rate,
    robustness_sweeps,
)
from canine_onc.escape.trafficking_checkpoint import (
    required_observable as trafficking_checkpoint_observable,
)
from canine_onc.escape.urothelial_escapes import urothelial_ledger
from canine_onc.escape.valency_closure import (
    CANINE_PRESENTING_BURDEN_RANGE,
    CANINE_TOTAL_NUCLEATED_CELLS,
    ValencyClosure,
    designed_program_route_basis,
    designed_program_verdict,
    equivalent_bivalent_mu,
    founder_count_for_valency,
    independence_is_the_load_bearing_assumption,
    marginal_gain_per_added_antigen,
    pivot_burden_for_valency,
    sweep_valency_closes,
    valency_closure,
    valency_required_for_physical_closure,
)

__all__ = [  # noqa: RUF022 -- grouped by layer for readability, not isort-sorted
    # evidence
    "Grade",
    "Provenance",
    "Claim",
    "meets_bar",
    # routes / ledger
    "ClosureStatus",
    "EscapeRoute",
    "RouteClosure",
    "ClosureLedger",
    "forbid_odds",
    # audits
    "AuditOutcome",
    "Candidate",
    "EXTERNAL_TAXONOMY",
    "audit_universe",
    "failing",
    "wrongly_reported_as_gaps",
    "audit_claims",
    "methodological_ledger",
    # lymphoma worked example
    "ESCAPE_UNIVERSE",
    "CHOP_PROGRAM",
    "CANDIDATE_PROGRAM",
    "chop_ledger",
    "candidate_ledger",
    "candidate_margin_checks",
    # derived kill-vs-bar margins
    "GrowthBar",
    "KillModel",
    "MarginResult",
    "LYMPHOMA_GROWTH_BAR",
    "derive_margin",
    "margin_closure",
    # higher-fidelity two-state persister/dormancy model (L5)
    "PersisterKinetics",
    "on_therapy_rate",
    "eradication_rate_cap",
    "min_persister_kill",
    "persister_closure",
    # higher-fidelity coupled persister-in-sanctuary model (L5 x L6)
    "coupled_closure",
    "coupled_eradication_cap",
    "min_sanctuary_persister_kill",
    # higher-fidelity coupled clonal-persister model (L5 x L7)
    "PersisterSubclone",
    "clonal_persister_cap",
    "clonal_persister_closure",
    "uncovered_persister_subclones",
    # higher-fidelity coupled sanctuary-immune model (L6 x L9)
    "coupled_immune_sanctuary_kill",
    "immune_sanctuary_closure",
    "min_sanctuary_checkpoint_relief",
    # higher-fidelity coupled efflux-bypass model (L1 x L3)
    "achievable_bypass_suppression",
    "coupled_efflux_bypass_closure",
    "min_efflux_inhibition_for_bypass",
    # higher-fidelity coupled niche-apoptosis (CAM-DR) model (L8 x L4)
    "cam_dr_buffer",
    "coupled_niche_apoptosis_closure",
    "min_neutralisation_in_niche",
    # higher-fidelity coupled immune-clonal (antigen-loss) model (L9 x L7)
    "ImmuneSubclone",
    "clonal_immune_closure",
    "uncovered_antigen_subclones",
    # triple persister-sanctuary-clonal model (L5 x L6 x L7; never odds)
    "sanctuary_clonal_persister_cap",
    "triple_persister_sanctuary_clonal_closure",
    "uncovered_sanctuary_persister_subclones",
    # higher-fidelity two-compartment sanctuary/distant-reservoir model (L6)
    "SanctuaryReach",
    "delivered_kill",
    "sanctuary_closure",
    # higher-fidelity two-node compensatory-bypass model (L3)
    "BypassKinetics",
    "proliferation_rate",
    "monotherapy_floor",
    "min_bypass_suppression",
    "bypass_closure",
    # higher-fidelity mitochondrial apoptotic-priming model (L4)
    "ApoptoticPriming",
    "committed_to_apoptosis",
    "kill_rate",
    "min_added_neutralisation",
    "apoptosis_closure",
    # higher-fidelity pump-vs-influx efflux/MDR model (L1)
    "EffluxKinetics",
    "intracellular_fraction",
    "achievable_intracellular",
    "min_efflux_inhibition",
    "efflux_closure",
    # per-disease route-model calibration map (fidelity without fabrication)
    "CalibrationCell",
    "CalibrationState",
    "RevisitRow",
    "disease_calibration",
    "calibration_summary",
    "open_route_revisit_ledger",
    # higher-fidelity clonal-coverage conjunction model (L7; never odds)
    "Subclone",
    "population_rate",
    "uncovered_subclones",
    "clonal_closure",
    # higher-fidelity saturating-ceiling immune model (L9)
    "ImmuneControl",
    "immune_kill_rate",
    "max_immune_kill",
    "min_checkpoint_relief",
    "immune_closure",
    # higher-fidelity oncogene-addiction driver model (L2)
    "DriverAddiction",
    "growth_under_inhibition",
    "residual_growth_floor",
    "min_dependence_for_closure",
    "driver_closure",
    # higher-fidelity CAM-DR niche-protection model (L8)
    "NicheProtection",
    "effective_kill",
    "protected_kill_ceiling",
    "min_niche_disruption",
    "niche_closure",
    # higher-fidelity metabolic-dependency model (L10)
    "MetabolicDependency",
    "growth_under_starvation",
    "plasticity_floor",
    "min_compensatory_inhibition",
    "metabolic_closure",
    # survival-derived net-rate margins (ratio-only; finite MST => OPEN)
    "SurvivalArm",
    "SurvivalSuppression",
    "survival_rate_suppression",
    "survival_margin_status",
    "ANCHORED_SURVIVAL",
    # priced regimen-search engine (ported; abstains where ungrounded)
    "PricedAgent",
    "PricedRegimen",
    "best_tolerable_regimen",
    "access_shortfall",
    "quantitative_margin_ledger",
    "PRICED_CATALOGUE",
    # other worked cancers + dispatch registry
    "mct_ledger",
    "urothelial_ledger",
    "osteosarcoma_ledger",
    "melanoma_ledger",
    "hemangiosarcoma_ledger",
    "mammary_ledger",
    "soft_tissue_sarcoma_ledger",
    "histiocytic_sarcoma_ledger",
    "ctvt_ledger",
    "ESCAPE_REGISTRY",
    "available_cancers",
    "ledgers_for",
    # exhaustive combination coverage (union-closure over the armamentarium)
    "AXIS_BY_ROUTE",
    "AgentAxis",
    "Coverage",
    "RouteCoverage",
    "agent_axes",
    "combination_space_size",
    "route_coverage",
    "uncoverable_routes",
    # efflux closed by irrelevance (no P-gp substrate in the program)
    "close_efflux_by_irrelevance",
    "ProgramComposition",
    "analyse_program",
    "CouplingRow",
    "CombinationVerdict",
    "LETHAL_EXPANSION_LOGS",
    "ModelMargin",
    "ASSAY_GUIDED_RESCUE",
    "EX_VIVO_PLATFORM",
    "PatientScope",
    "PersonalizationEffect",
    "DCELYVIR_RESPONSES",
    "ImmuneEvidence",
    "coupling_analysis",
    "coupling_summary",
    "combination_analysis",
    "achieved_kill_per_day",
    "fold_kill_required",
    "growth_bar_per_day",
    "model_margin",
    "model_margin_ledger",
    "sweep_model_margin",
    "admissible_sensitive_fraction",
    "personalization_effect",
    "scope_is_expressible",
    "days_to_clear",
    "eradication_rate_required",
    "min_relief_for_non_responder",
    "net_on_therapy_rate",
    "robustness_sweeps",
    "trafficking_checkpoint_observable",
    "RobustVerdict",
    "RobustnessResult",
    "robust_verdict",
    "sweep",
    "IdentifiabilityVerdict",
    "ObservableStatus",
    "RouteIdentifiability",
    "computable_closures",
    "route_identifiability",
    "ParameterSupport",
    "off_therapy_rate",
    "persister_identifiability",
    "required_observable",
    "verify_apoptosis_premise",
    "verify_efflux_premise",
    "efflux_irrelevance_applies",
    # model-based closure: derive the closing parameter, let the data decide
    "DerivationResult",
    "DerivedParameter",
    "MeasuredInput",
    "decide",
    "derive_closing_parameter",
    "derived_claim",
    # mechanism specification audit (identification debt vs data gaps)
    "Specificity",
    "SpecificityRow",
    "specification_audit",
    "specification_debt",
    "specification_summary",
    # persistence-limited immune effectors priced at the bar (CAR-T / antibody / NK)
    "LYMPHOMA_EFFECTORS",
    "EffectorArm",
    "antigen_negative_takeover_days",
    "effector_ledger",
    "logs_delivered",
    "required_persistence_days",
    # the designed lymphoma program, decided route by route against the bar
    "BACKBONE_KILL_SWEEP",
    "CNS_ANCHOR",
    "MARGIN_GUARD",
    "PROGRAM_ARMS",
    "ProgramArm",
    "RouteDecision",
    "decide_all_routes",
    "dominant_unknown",
    "program_closure_summary",
    # in-vivo delivery calibration against CHOP's measured durability
    "CHOP_ADDITIVE_KILL_PER_DAY",
    "CHOP_PFS_DAYS",
    "DESIGNED_ADDITIVE_KILL_PER_DAY",
    "DeliveryCalibration",
    "calibrate",
    "delivery_efficiency",
    "eta_bracket",
    "induction_bracket",
    "recalibrated_backbone_ledger",
    # cyclical MRD-guided interception: scheduling is not a substitute for potency
    "MRD_LEAD_TIME_DAYS",
    "CycleOutcome",
    "assess_cycling",
    "cycle_log_change",
    "cycles_accumulate_depth",
    "depth_for_last_cell",
    "kill_for_eradication",
    "logs_below_clinical",
    "nadir_cells",
    # stratum-scoped closure and transfer-derived kill (report 040)
    "ACHIEVABLE_VENETOCLAX_UM",
    "QUIESCENT_KILL_RATIO",
    "T_LINEAGE_EC50_MEAN_UM",
    "T_LINEAGE_SHARE_SWEEP",
    "VENETOCLAX_CANINE_B_CELL_MEAN_UM",
    "VENETOCLAX_CANINE_B_CELL_SD_UM",
    "LineageFit",
    "StratumClosure",
    "l4_stratified_verdict",
    "lineage_stratum",
    "lognormal_params",
    "lognormal_quantile",
    "nitrosourea_persister_kill",
    "persister_transfer_ledger",
    "t_lineage_stratum",
    "venetoclax_stratum",
    # effector-potency transfer: three open routes collapse onto one number (report 041)
    "CONSTRUCT_QUALITY_SWEEP",
    "CR_DEPTH_LOGS",
    "MOMP_INDEPENDENT_RETENTION",
    "TIME_TO_CR_DAYS",
    "EffectorTransfer",
    "antigen_retention_requirement",
    "construct_discount_pivot",
    "effector_augmented_program",
    "effector_kill_bracket",
    "effector_route_ledger",
    "no_relief_ceiling_per_day",
    "transferred_effector_kill",
    # mechanistic sub-models replacing swept placeholders (report 042)
    "ANTIGEN_LOSS_RATE_PER_DIVISION",
    "BRAIN_EQUILIBRATION_MINUTES",
    "DECOMPOSITION_HALF_LIFE_MINUTES",
    "CnsPenetration",
    "FounderPool",
    "cns_penetration",
    "double_mutant_count",
    "escape_founder_count",
    "founder_pool",
    "l6_kinetic_ledger",
    "l7_mutation_supply_ledger",
    "mutant_fraction_mean",
    "mutant_fraction_median",
    "penetration_fraction",
    "pivot_equilibration_minutes",
    "pivot_mutation_rate",
    "required_penetration",
    "single_mutant_count",
    # whole-program 64-state simulation: does the last cell die? (report 043)
    "ANTIGEN_LOSS_SWEEP",
    "ARM_TABLE",
    "TRAITS",
    "Arm",
    "EnsembleVerdict",
    "ProgramArmSet",
    "SimulationResult",
    "eradication_ledger",
    "last_survivor",
    "missing_arm",
    "simulate_ensemble",
    "simulate_program",
    "state_kill_per_day",
    "trait_states",
    "two_by_two_expm",
    # report 044: the orthogonal (oncolytic) arm that fills the 64-state hole
    "ONCOLYTIC_KILL_READINGS",
    "ONCOLYTIC_NET_RATE_PER_DAY",
    "deepest_state_requirement",
    "oncolytic_arm",
    "simulated_route_status",
    # report 045: radiotherapy as the second orthogonal arm (depth, not rate)
    "CARRIED_CLAIM_NOT_VERIFIED",
    "DUAL_RESISTANT_FOUNDERS_WORST_CASE",
    "HBRT_PFS_CONTROL_DAYS",
    "HBRT_PFS_TREATED_DAYS",
    "INTER_FRACTION_WINDOW_DAYS",
    "OXYGEN_ENHANCEMENT_RATIO",
    "RadiationArmPrice",
    "added_depth_logs",
    "closure_condition",
    "combined_program_ensemble",
    "founder_reduction_factor",
    "hbrt_kill_bracket",
    "orthogonal_stack",
    "pivot_pfs_ratio",
    "pivot_presenting_burden",
    "price_radiation_arm",
    "rate_framing_is_an_artifact",
    "required_depth_logs",
    "sweep_founder_pool_emptied",
    "sweep_hbrt_clears_bar",
    # report 046: construct valency as an unconditional founder closure
    "CANINE_PRESENTING_BURDEN_RANGE",
    "CANINE_TOTAL_NUCLEATED_CELLS",
    "ValencyClosure",
    "designed_program_route_basis",
    "designed_program_verdict",
    "equivalent_bivalent_mu",
    "founder_count_for_valency",
    "independence_is_the_load_bearing_assumption",
    "marginal_gain_per_added_antigen",
    "pivot_burden_for_valency",
    "sweep_valency_closes",
    "valency_closure",
    "valency_required_for_physical_closure",
    # report 047: the three OPEN routes are one coupled MOMP requirement
    "COUPLED_ROUTES",
    "MOMP_INDEPENDENT_ARMS",
    "MompRequirement",
    "TP53_FOUNDER_FRACTION",
    "coupled_route_claim",
    "coupled_state_founder_count",
    "momp_independent_kill",
    "momp_requirement",
    "obtainable_momp_independent_kill",
    "required_momp_independent_fraction",
    "sweep_momp_independence",
    "why_radiation_does_not_close_l7_by_irrelevance",
    # report 048: the designed program's ledger, adjudicated by ClosureLedger itself
    "DESIGNED_PROGRAM",
    "designed_conjunction",
    "designed_ledger",
    "shared_assumption_audit",
    # report 049: the obtainable program with the radiotherapy arm it was missing
    "OBTAINABLE_ARMS_ADDED",
    "PERSISTER_LOGS_REQUIRED",
    "RadiotherapyRouteEffect",
    "l5_with_radiotherapy",
    "l6_with_radiotherapy",
    "l8_is_worsened_by_radiotherapy",
    "obtainable_with_radiotherapy_summary",
    "routes_radiotherapy_does_not_reach",
    "sweep_l5_persister_clearance",
    # report 050: the measured canine anti-CD20 depletion rate, and L9's closure
    "ANTIBODY_DEPLETION_TIMEPOINTS",
    "AntibodyCeiling",
    "DAY_196_RECOVERY",
    "NO_RELIEF_CEILING_PER_DAY",
    "REPO_FIGURE_IN_USE_PER_DAY",
    "cdc_fraction_requirement",
    "depletion_rate_per_day",
    "l9_closes_on_measured_ceiling",
    "measured_ceiling_claim",
    "obtainable_after_measured_ceiling",
    "sweep_l9_on_measured_depletion",
    # Report 052: the antigen-independent, MOMP-independent stack.
    "ONCOLYTIC_MEASURED_KILL_PER_DAY",
    "STACK_CONSTRAINTS",
    "StackRequirement",
    "obtainable_antigen_independent_stack",
    "oncolytic_obtainability_correction",
    "required_mitotic_catastrophe_fraction",
    "stack_requirement",
    "sweep_stack_closes",
    "antigen_loss_defeats_cdc_closure",
    "DRUG_RESISTANT_TAIL_FRACTION",
    # Report 053: L4's requirement is p53-independence, and prednisolone's measured negative.
    "CLSO_TRIAL",
    "PREDNISONE_MONOTHERAPY_MST_DAYS",
    "l4_requirement_correction",
    "p53_independent_arms_for_l4",
    "prednisolone_is_a_measured_canine_negative",
    "why_a_finite_median_survival_refutes_a_bar_clearing_arm",
    # Report 054: L4 is non-identifiable from the published EC50 summary.
    "EC50_MEAN_UM",
    "EC50_N_DOGS",
    "EC50_SD_UM",
    "TCELL_EC50_UM",
    "FeasibleSensitiveFraction",
    "feasible_sensitive_fraction",
    "l4_is_structurally_non_identifiable",
    "max_sensitive_count",
    "sd_convention_ambiguity",
    # Report 055: Monte Carlo over the feasible EC50 set and the power to decide L4.
    "FAMILIES",
    "MOMENT_TOLERANCE",
    "SENSITIVE_THRESHOLD_UM",
    "FamilySample",
    "draw_bimodal_mixture",
    "draw_gamma",
    "draw_lognormal",
    "gamma_shape_is_below_one",
    "sample_family",
    "the_family_decides_the_verdict",
    "values_needed_to_discriminate",
    # Report 056: L7's point-value artifact and its closeable stratum.
    "ASSUMED_RETAINED_SENSITIVITY",
    "BACKBONE_SWEEP",
    "LYMPHOMA_BAR",
    "StratumEstimate",
    "closeable_stratum",
    "point_value_is_the_artifact",
    "required_retained_sensitivity",
    "sweep_l7_by_retained_sensitivity",
    "the_citation_refutes_a_constant",
    # Report 057: cohort prevalence vs within-tumour clonality.
    "COHORT_N_DOGS",
    "LESION_PREVALENCE",
    "acquisition_defeats_the_wild_type_stratum",
    "clonality_makes_the_carrier_stratum_worse",
    "prevalence_is_not_a_cell_fraction",
    # report 058 -- joint feasible set for L4
    "L4Arm",
    "JointSample",
    "combined_rate",
    "eligible_arms",
    "l4_arms",
    "measured_floor",
    "required_from_the_unmeasured_arms",
    "sample_joint_set",
    "the_floor_not_the_ceiling_is_the_obstacle",
    "the_joint_set_does_not_close_l4",
    # report 059 -- L4 closure region from canine survival inversion
    "MARCONATO_TRIAL",
    "PREDNISONE_MST_DAYS",
    "RegionSample",
    "a_large_survival_ratio_is_a_small_rate",
    "combined_floor",
    "crossover_depth_logs",
    "l4_closure_region",
    "lethal_burden_upper_bound_logs",
    "prednisolone_time_averaged_kill",
    "required_p53_independent_share",
    "sample_closure_region",
    "vaccine_added_kill",
    # report 060 -- phi resolved; L4 reduces to one scalar
    "GLUCOCORTICOID_P53_INDEPENDENCE",
    "RESOLVED_P53_INDEPENDENT_SHARE",
    "l4_reduces_to_one_scalar",
    "p53_independent_share_claim",
    "radiation_apoptosis_is_p53_dependent",
    # reports 061-062 -- L4 effector completeness and the canine NK arm
    "DOCUMENTED_ABSENCES",
    "depth_independent_deficit",
    "eligible_catalogue_effectors",
    "l4_depth_dependence_is_irreducible",
    "why_the_immune_route_fails_this_disease_specifically",
    "ASSAY_DURATION_SWEEP_DAYS",
    "CANINE_NK_CLINICAL",
    "CANINE_NK_KILL_FRACTIONS",
    "NkRequirement",
    "nk_arm_does_not_close_l4",
    "nk_requirement",
    "peak_kill_bracket",
    "peak_kill_per_day",
    "required_persistence_for_deficit",
    "sustained_rate_with_repeat_dosing",
    "sweep_nk_closes_l4",
    "the_sweep_verdict_is_not_a_closure",
    # report 063 -- the canine NK trial protocol
    "CANINE_NK_TRIAL_PROTOCOL",
    "requirement_at_the_trial_protocol",
    # report 064 -- L4 residual identifiability
    "POST_INFUSION_SAMPLING",
    "l4_is_identifiable_and_unmeasured",
    "l4_residual_routes",
    # report 065 -- L3 flux-fraction audit
    "JointBox",
    "a_point_value_is_not_conservative",
    "clonality_raises_the_requirement",
    "l3_foundation_corrected",
    "sample_joint_pc",
    "the_parameter_is_a_different_quantity",
    # report 066: the closure guards, executed rather than inspected
    "GUARD_PROBES_EXPECTED_TO_REFUSE",
    "GuardProbe",
    "audit_closure_guards",
    "probe_route_closure_guards",
    "probe_route_decision_guards",
    "the_guards_that_do_not_hold",
    "what_actually_blocks_a_false_closure",
]
