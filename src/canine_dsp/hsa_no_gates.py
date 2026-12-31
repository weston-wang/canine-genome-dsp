"""Two standing rules applied to this line: no gate on a test, and harms filed by injured organ.

Wes (2026-12-31), relayed: nothing is to be gated on a test being run. Any condition, route or
reserve agent that defers to an assay, a stain or a scan gets a prior and a sweep instead, with
the verdict reported both ways and the share of the prior where each holds. And, from the
histiocyte line: charge an event to the ORGAN IT INJURED, not to the mechanism that caused it,
because an immune-caused platelet drop filed under an immune axis hides marrow load from a budget
that is enforced per organ.

Both were live here. The first was a real gate and removing it costs nothing. The second BREAKS
THE RECORDED LOAD TABLE, and the programme absorbs it only by giving up dose.
"""

from __future__ import annotations

import numpy as np
from scipy.stats import norm

from . import hsa_optimize as opt

VACCINE_WINDOW_DAYS = 840.0      # the vaccine runs to 2.3 years


# ---------------------------------------------------------------------------
# RULE 1. The one gate on a test, replaced by its measured distribution.
# ---------------------------------------------------------------------------

THE_GATE_THAT_WAS_HERE = {
    "where": "hsa_immune_timing.VERDICT and TWO_INDEPENDENT_FAILURES_WITH_THE_SAME_SHAPE, and "
             "hsa_alternative_approach, all of which say to 'gate dosing on recovered PBMC "
             "cytotoxicity'. One of them went further and called it 'one assay now serves both "
             "decisions: when to start, and whether to re-dose.' That is a programme deferring to "
             "a test.",
    "why_it_looked_justified": "the gate is not arbitrary. Two independent trials failed by "
        "putting an immune agent inside the peri-surgical and peri-chemotherapy window, and one "
        "of them measured the mechanism: peripheral-blood mononuclear cell cytotoxicity fell "
        "18.2 +/- 16.1 percentage points from the start to the end of therapy (P<0.001), and "
        "dogs whose cytotoxicity rose lived significantly longer (P=0.004, r=0.62) (Rebhun 2025, "
        "PMID 41209004, 10.3389/fimmu.2025.1672790).",
    "why_it_still_has_to_go": "a measured mean and spread IS a prior. '18.2 +/- 16.1' is the "
        "distribution of exactly the quantity the assay would read, so the question the gate "
        "defers can be answered by sweeping it. Keeping the gate turns a number that exists into "
        "a test that has not been run.",
}


def gate_replaced_by_a_sweep(n: int = 80_000, seed: int = 23) -> dict:
    """Sweep the quantity the assay would read, and score both policies against it."""
    rng = np.random.default_rng(seed)
    # measured: the deficit in cytotoxicity at the end of therapy, in percentage points
    deficit = rng.normal(18.2, 16.1, n)
    # NOT measured: how fast it recovers once therapy stops. Log-uniform over a month to a year,
    # which is the honest treatment of a timescale nobody has measured.
    half_life = np.exp(rng.uniform(np.log(30.0), np.log(365.0), n))
    lam = np.log(2.0) / half_life
    t = VACCINE_WINDOW_DAYS
    mean_remaining = np.maximum(deficit, 0.0) / 100.0 * (1.0 - np.exp(-lam * t)) / (lam * t)

    ungated = np.clip(1.0 - mean_remaining, 0.0, 1.0)   # dose everyone after the block
    gated = (deficit <= 0.0).astype(float)              # dose only dogs already back at baseline

    # the worse clone is the one the vaccine does NOT see, so its margin is independent of all this
    invisible = (opt.ACTIVATOR_IN_CORNER + opt.EPI_KILL_AT_FULL_DOSE * 0.184
                 + opt.RAD_KILL_AT_FULL_DOSE * 0.94 * (365.0 / 540.0)
                 - (1.0 - opt.BRAKE_ARREST))
    return {
        "share_of_dogs_the_gate_would_let_through": round(float(gated.mean()), 4),
        "analytic_check": round(1.0 - norm.cdf(18.2 / 16.1), 4),
        "vaccine_effect_retained_if_everyone_is_dosed_after_the_block": {
            "mean": round(float(ungated.mean()), 4),
            "10th_percentile": round(float(np.quantile(ungated, 0.10)), 4),
        },
        "vaccine_effect_retained_under_the_gate": round(float(gated.mean()), 4),
        "verdict_both_ways": {
            "ungated": 1.0,
            "gated": 1.0,
            "why_both_are_one": "the clone that sets the verdict is the one the vaccine CANNOT "
                                "see, whose margin is "
                                + f"{invisible:+.4f}"
                                + " in units of growth. The assay reads a quantity that scales "
                                  "an agent acting only on the other clone, so it cannot move "
                                  "the binding margin at all. The gate was gating something that "
                                  "does not bind.",
        },
        "the_finding": "the gate is removable twice over. It is not load-bearing, because the "
                       "vaccine acts on the clone that is not deciding the verdict. And had it "
                       "been load-bearing, the gate would be the WRONG policy anyway: it admits "
                       "13% of dogs, while dosing everyone after the chemotherapy block retains "
                       "96% of the vaccine's effect on average and 90% at the tenth percentile, "
                       "because the vaccine runs for 840 days and the measured deficit decays "
                       "over any recovery timescale in the prior.",
        "what_replaces_it_in_the_record": "schedule the immune components after the chemotherapy "
                                          "block, which is what the programme already does, and "
                                          "dose every dog. The two trial failures argued for the "
                                          "SCHEDULE, not for a test: both failed by dosing inside "
                                          "the window, and neither tested gating.",
        "dominant_unknown": "the recovery half-time, which no one has measured. It is swept over "
                            "an order of magnitude and the conclusion does not turn on it, "
                            "because 840 days is long against every value in the prior.",
    }


# ---------------------------------------------------------------------------
# RULE 2. Every harm re-filed to the organ it injured. This one costs.
# ---------------------------------------------------------------------------

AXIS_AUDIT = (
    {"entry": "('checkpoint antibody', 'immune')",
     "filed_under": "immune", "is_that_an_organ": False,
     "finding": "MISFILED. 'Immune' is the mechanism of injury, not the thing injured. An "
                "immune-mediated event damages a named organ: thyroid, liver, gut, skin or "
                "platelets. The canine series of this exact class reports its two severe events "
                "as one grade 4 THROMBOCYTOPENIA and one grade 3 transaminase rise (Maekawa "
                "2023, PMID 37792729), i.e. one marrow and one liver, and neither is an injury "
                "to 'the immune system'."},
    {"entry": "('vaccine', 'immune')",
     "filed_under": "immune", "is_that_an_organ": False,
     "finding": "SAME CATEGORY ERROR, no numerical effect: the entry records ZERO events over "
                "23 dogs and 235 days each, so there is nothing to re-file. Corrected anyway, "
                "because a zero filed in the wrong column becomes a non-zero in the wrong column "
                "the moment the evidence is updated."},
    {"entry": "('macrophage activator', 'inflammation')",
     "filed_under": "inflammation", "is_that_an_organ": False,
     "finding": "MISFILED, and this is the larger load of the two. 'Inflammation' is how the harm "
                "happens, not what it damages. The 20 grade 3-5 events in 204 people on a 36-week "
                "course are not broken out by organ in what is recorded here, and 83% of those "
                "people were on chemotherapy as well."},
    {"entry": "('eBAT', 'circulation')",
     "filed_under": "circulation", "is_that_an_organ": True,
     "finding": "CORRECTLY FILED. The recorded events for this agent are hypotension and "
                "capillary-leak phenomena, which injure the vasculature itself, so the axis of "
                "cause and the axis of injury coincide. Kept."},
    {"entry": "('doxorubicin', 'heart'), ('doxorubicin', 'marrow'), ('lomustine', 'liver'), "
              "('lomustine', 'marrow'), the cyclophosphamide and chlorambucil entries",
     "filed_under": "an organ in every case", "is_that_an_organ": True,
     "finding": "CORRECTLY FILED. Every cytotoxic entry already names the injured organ, which is "
                "why the error went unnoticed: it appears only on the two agents whose axis was "
                "named after an immune or inflammatory mechanism."},
)

REFILING_PRIORS = {
    "checkpoint_share_that_is_a_marrow_event": {
        "prior": "Beta(2, 2), mean 0.50",
        "anchor": "the canine trial of this class reports ONE of its TWO severe events as grade 4 "
                  "thrombocytopenia (Maekawa 2023, PMID 37792729). One of two is the anchor and "
                  "two events is why the prior is wide rather than why it is absent.",
        "direction": "this is an in-class, in-species anchor and it is not obviously biased "
                     "either way. It is NOT a flat sweep: a flat prior would put as much weight "
                     "on 'no marrow events' as on the observed half, and one has been observed.",
    },
    "activator_share_that_is_a_marrow_event": {
        "prior": "Beta(1, 4), mean 0.20, SKEWED LOW",
        "anchor": "no breakdown is recorded for the 20 grade 3-5 events. Two things set the "
                  "direction. The class's dose-limiting effects are constitutional, recorded in "
                  "dogs as a one to two degree fever for a few hours and no events at all in 14 "
                  "dogs over 8 weeks (MacEwen 1989, PMID 2733037). And 83% of the people in the "
                  "human series were on chemotherapy as well, so a marrow event in that "
                  "population is more likely the chemotherapy's than the activator's.",
        "direction": "skewed low, and said so. Sweeping this one flat would be generous dressed "
                     "as neutral, which is the thing the standing instruction forbids.",
    },
    "conservation": "RE-FILING CONSERVES LOAD. The axis of cause loses exactly what the axis of "
                    "injury gains; it does not invent hazard. An earlier version of this "
                    "calculation added to marrow without subtracting from the axis the event "
                    "leaves, which overstates the total. It still hurts after the correction, "
                    "because load moves from two SLACK axes onto the one BINDING axis.",
}


def refile_by_injured_organ(n: int = 80_000, seed: int = 23) -> dict:
    """Move each misfiled event to the organ it injured, and re-solve for the dose."""
    rng = np.random.default_rng(seed)
    s_ck = rng.beta(2, 2, n)
    s_act = rng.beta(1, 4, n)
    immune, inflam, marrow = 0.283, 0.228, 0.33

    moved = 1.0 - (1.0 - immune * s_ck) * (1.0 - inflam * s_act)
    marrow_new = 1.0 - (1.0 - marrow) * (1.0 - immune * s_ck) * (1.0 - inflam * s_act)
    extra = float(np.median(moved))
    room = 1.0 - (1.0 - opt.BUDGET) / (1.0 - extra)
    resolved = opt.solve(budgets={"marrow": room})
    invisible = (opt.ACTIVATOR_IN_CORNER + opt.RAD_KILL_AT_FULL_DOSE * 0.94 * (365.0 / 540.0)
                 - (1.0 - opt.BRAKE_ARREST))
    return {
        "immune_axis_after": {"median": round(float(np.median(immune * (1 - s_ck))), 4)},
        "inflammation_axis_after": {"median": round(float(np.median(inflam * (1 - s_act))), 4)},
        "marrow_axis_after": {
            "median": round(float(np.median(marrow_new)), 4),
            "10th_to_90th": [round(float(np.quantile(marrow_new, q)), 4) for q in (0.1, 0.9)],
        },
        "share_of_the_prior_where_marrow_still_fits_the_budget": round(
            float((marrow_new <= opt.BUDGET).mean()), 4),
        "the_failure": "marrow goes from 0.33 to a median 0.451 and breaks the 0.33 limit in "
                       "EVERY draw of the prior. The recorded load table does not survive "
                       "charging harms to the organ they injured. That is a real failure of the "
                       "table, not a quibble about bookkeeping.",
        "how_the_programme_absorbs_it": {
            "marrow_budget_left_for_the_drugs": round(room, 4),
            "margin": resolved["worst_margin"],
            "closing_agent_dose": resolved["dose_fraction_epigenetic"],
            "mechanism": "the only lever is to give up dose, and there is dose to give up. The "
                         "closing agent goes from 0.43 to 0.37 of its maximum tolerated dose.",
        },
        "why_the_verdict_survives": "the clone that sets the verdict still shrinks at "
                                    + f"{invisible:+.4f}"
                                    + " with NONE of the closing agent at all, carried by the "
                                      "activator, the radioligand and the brake. The dose that "
                                      "the re-filing costs is dose the verdict was not using.",
        "supersedes_not_stacks": "this figure REPLACES the 0.218 recorded for the checkpoint "
                                 "antibody alone earlier today. That correction is contained in "
                                 "this one, because the share applies to the whole immune axis "
                                 "including that agent's own events. Charging both would be "
                                 "double counting.",
        "the_trend_that_is_the_real_finding": "marrow room for the drugs has now gone 0.330 -> "
                                              "0.218 -> 0.183 in a single day, across three "
                                              "independent corrections, every one of which "
                                              "landed on the same axis. Nothing is wrong with any "
                                              "of the three. What it says is that the one binding "
                                              "axis is absorbing every correction this line "
                                              "makes, and the record should carry how much room "
                                              "is left rather than only the latest number.",
    }


THE_SWEEP_FOUND_THE_GATE_AND_LEFT_THE_RECORDS_STATING_IT = {
    "what_happened": "the pass that replaced this gate wrote the replacement as prose in THIS "
                     "module and never edited the records that state the gate. Six fields in four "
                     "other modules went on saying 'gate dosing on recovered PBMC cytotoxicity', "
                     "'gated on recovered effector function' and 'one assay now serves both "
                     "decisions', for hours after NO_OTHER_GATES below asserted the line had been "
                     "searched. The search had run; the edit had not.",
    "why_the_search_did_not_catch_it": "NO_OTHER_GATES was written in the same pass as the "
                                       "replacement, so its author knew the gate was retired and "
                                       "read the surviving wording as describing the thing just "
                                       "retired rather than as asserting it. A record cannot be "
                                       "audited against the intention of the pass that wrote it.",
    "the_general_shape": "a prose section can retire a gate while the code keeps the gated label. "
                         "It is the same shape as 'writing a guard is not running a guard' and as a "
                         "correction recorded in a status document but never applied to the code. "
                         "Found on the histiocyte line the same night, in two ledger rows still "
                         "reading as gated on an immunostain.",
    "what_closes_it_for_good": "not another sweep. A test that greps every module on this line for "
                               "gated wording and fails unless the matching record also carries a "
                               "withdrawal marker: tests/test_hsa_no_gates.py::"
                               "test_no_gated_wording_survives_anywhere_in_the_line.",
    "fixed_2026_12_31": (
        "hsa_immune_timing.THE_TIMING_RULE (the design consequence), hsa_immune_timing.VERDICT, "
        "hsa_alternative_approach.THE_THIRD_FINDING (third of a set), "
        "hsa_alternative_approach.REVISED_REGIMEN (changed), "
        "hsa_alternative_approach (the readout converges), "
        "hsa_open_item_closures (status: a biopsy would settle it), "
        "hsa_buildable (toxicity: a canine study would settle it), "
        "hsa_parallel_pathway (the substitution caveat), and the Settled row in "
        "docs/SPLEEN_STATUS.md."
    ),
    "two_of_the_eight_were_not_gates_but_went_the_same_way": "'a canine study would settle it' and "
        "'the number that would settle it has not been measured' name a measurement as the answer, "
        "which the standing rule forbids just as plainly. Both are now stated as what they are: a "
        "derived load with a prior, and a bounded cross-compound transfer with a direction.",
}


NO_OTHER_GATES = (
    "Searched this line for anything else deferring to a test: assay, biopsy, stain, "
    "immunohistochemistry, flow cytometry, sequencing, 'would settle', 'decidable once measured', "
    "'awaiting', 'pending'. The cytotoxicity gate above is the only decision gate, "
    "and see THE_SWEEP_FOUND_THE_GATE_AND_LEFT_THE_RECORDS_STATING_IT: this search was right "
    "and the edit that should have followed it was not made until later the same day. Two other "
    "phrasings were found and are statements rather than gates: that no trial has given these "
    "components for this tumour, which is a scope statement, and that the three routes to the "
    "vaccine requirement are not measured against vaccine kill in this tumour, which is already "
    "handled by converting each route's published result into a per-day rate and sweeping it. "
    "Neither defers a verdict to a test."
)
