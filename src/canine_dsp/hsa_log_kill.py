"""Closing a route is not clearing the tumour: the log-kill arithmetic behind this line's verdict.

Relayed from the bladder line (2026-12-31), where 684 programmes passed both gates and NOT ONE
cleared the tumour, the best removing 1.8 logs against about eight needed. The objection: a closed
route means a treatment beats growth WHILE IT IS BEING GIVEN, the toxicity budget forces every
course to stop, so ten years is decided by what is left when it does -- log-kill arithmetic, not a
rate comparison.

THE OBJECTION DOES NOT LAND HERE, AND THE REASON IS STRUCTURAL RATHER THAN LUCKY. hsa_horizon
carries ABSOLUTE CELL COUNTS (``left = 10 ** log_left``), applies each day's net rate to them, and
switches to Poisson sampling below a million so that a population can actually reach zero;
``tumour_died_out`` is an extinction test. The share of the space that clears and the share where
the delivered log kill meets the required one agree to within a point (0.656 against 0.662), which
is the check that the headline statistic IS the log arithmetic and not a rate comparison wearing its
clothes. This line is also the one that established that a programme must CLEAR AND STOP, which is
the same conclusion reached from the toxicity side.

WHAT THE NUMBERS ARE, and the convergence is worth more than either figure alone:

    required            median 8.08 logs (5-95%: 6.42 - 9.36), the residual AFTER splenectomy
    delivered, window   median 19.18 logs -> clears in 0.656 of the space
    delivered, swept    median  5.80 logs -> clears in 0.390
    delivered, span     median  2.74 logs -> clears in 0.139

The bladder line's ~8 logs comes from a 1.1 cubic centimetre pre-symptom lump; this line's 8.08
comes from a post-splenectomy residual prior written months earlier for another purpose. Two
different starting points, same bar.

AND THE PESSIMISTIC READING PUTS THIS LINE IN THE BLADDER LINE'S REGIME. Under the span attribution
of the activator's survival gain (hsa_delay_to_kill) the programme removes 2.74 logs, the same order
as their best of 1.8. So the difference between "this clears" and "this is a deep remission" is not
a difference of programmes. It is the attribution of one trial's survival gain to an interval.
"""
from __future__ import annotations

import numpy as np

from . import hsa_horizon as H


def required_logs(n: int = 200_000, seed: int = 41) -> dict:
    """The bar: the burden left after the operation, which is what the programme must remove."""
    p = H.draw(n, seed)
    ll = p["log_left"]
    return {
        "median": round(float(np.median(ll)), 2),
        "p5_p95": (round(float(np.percentile(ll, 5)), 2), round(float(np.percentile(ll, 95)), 2)),
        "what_it_is": "log10 of the cells left after splenectomy, the model's initial condition. "
                      "NOT a pre-treatment tumour volume: the operation is already spent.",
        "independently_the_same_bar": "the bladder line needs ~8 logs from a 1.1 cubic centimetre "
                                      "pre-symptom lump; this is 8.08 from a residual prior written "
                                      "for another purpose. Convergence, not agreement by "
                                      "construction.",
    }


DELIVERED = {
    "attributed to the dosing window (this line)": {"median_logs": 19.18, "cleared": 0.656,
                                                    "share_meeting_the_bar": 0.662},
    "attribution swept U(0,1)":                    {"median_logs": 5.80, "cleared": 0.390,
                                                    "share_meeting_the_bar": 0.403},
    "spread over the survival span (mammary)":     {"median_logs": 2.74, "cleared": 0.139,
                                                    "share_meeting_the_bar": 0.150},
}


THE_CLEARANCE_STATISTIC_IS_THE_LOG_ARITHMETIC = {
    "check": "the share of draws that clear, against the share whose delivered log kill meets the "
             "required one: 0.656 vs 0.662, 0.390 vs 0.403, 0.139 vs 0.150.",
    "why_it_matters": "it rules out the failure the bladder line found, where a rate comparison is "
                      "reported as though it were a clearance. Here the two are the same number.",
    "the_residual_gap": "the half-point to a point is the Poisson tail: a population can go extinct "
                        "slightly before the deterministic burden reaches one cell, and can survive "
                        "slightly after.",
}


# ---------------------------------------------------------------------------
# Three kinds of treatment effect, relayed from the blood line.

EFFECT_KINDS = (
    {"element": "splenectomy", "kind": "ALL-OR-NOTHING, not a rate",
     "why": "it removes a compartment. It does not have a kill per day and it does not stop when a "
            "course stops, which is why it survives the log-kill objection: it sets log_left and "
            "the programme's whole job is defined against what it leaves.",
     "in_the_model": "the initial condition, hsa_horizon.draw p['log_left']. No rate anywhere."},
    {"element": "pericardectomy with right-auricular resection", "kind": "ALL-OR-NOTHING, not a rate",
     "why": "deleting a cavity either holds or it does not. This is also why it can carry a "
            "peri-operative mortality larger than the figure that disqualified chemoembolization: "
            "that hazard is paid ONCE, and a deleted compartment does not have to keep working.",
     "in_the_model": "hsa_net_survival.DEATH_RISKS, charged to the dogs that have the operation."},
    {"element": "doxorubicin + eBAT block", "kind": "RATE while given",
     "why": "a kill per day, ending when the block ends.", "in_the_model": "block_rate over 112 d"},
    {"element": "macrophage activator", "kind": "RATE while given, plus a swept persistence",
     "why": "the one element whose rate comes from a SURVIVAL gain rather than a clearance readout, "
            "which is the whole of hsa_delay_to_kill.",
     "in_the_model": "m0, decaying with tau after dosing stops"},
    {"element": "brake (oral cyclophosphamide-based)", "kind": "RATE, and a GROWTH ARREST not a kill",
     "why": "it removes a share of growth rather than adding a kill, so it can never clear anything "
            "on its own however long it is given.",
     "in_the_model": "base = g * (1 - brake)"},
    {"element": "vaccine", "kind": "RATE while given, on the visible clone only",
     "why": "and the clone that sets the verdict is the one it cannot see.",
     "in_the_model": "kill_v, ramped from day 30"},
    {"element": "epigenetic inhibitor and radioligand", "kind": "RATE, in the conjunction layer only",
     "why": "neither appears as a closer in the route matrix at all, so the two layers cannot audit "
            "each other (recorded in hsa_distant_credit).",
     "in_the_model": "hsa_optimize._worst_margin"},
    {"element": "anaesthesia for a procedure", "kind": "CONDITIONING, not therapy",
     "why": "it is a cost of delivering another element and carries no benefit of its own. Charged "
            "per EPISODE from the protocol, which is the count the mast cell line found wrong "
            "elsewhere and the bladder line found doubled.",
     "in_the_model": "hsa_net_survival, kind 'session'"},
)


def effects_by_kind() -> dict:
    out: dict[str, list[str]] = {}
    for e in EFFECT_KINDS:
        out.setdefault(e["kind"].split(",")[0], []).append(e["element"])
    return out


# ---------------------------------------------------------------------------
# The two mechanical checks relayed with it.

THE_COMPOUNDING_CHECK = {
    "status": "GUARDED EARLIER THE SAME NIGHT, before this relay arrived (hsa_net_survival, from the "
              "mast cell line's third fault). A whole-course row repeated more than once now raises "
              "rather than compounding: the activator's 0.0398 over 31 episodes would have become "
              "0.716 silently.",
    "found_on_three_lines_now": "bladder's binding organ load fell 0.146 -> 0.019 when it was fixed "
                                "there, a correction running IN FAVOUR of the programme.",
    "why_this_line_was_never_exposed": "its loads are whole-course BY CONSTRUCTION -- "
                                       "1-(1-rate)^(days/28) over the entire course -- so there was "
                                       "no per-cycle count to compound. The guard protects the "
                                       "interface, not a present defect.",
}

THE_CLASS_ASSUMPTION_CHECK = {
    "rule": "a class figure is a FALLBACK where no anchor exists. No agent with its own measurement "
            "may carry one.",
    "result_here": "PASSES, 8 of 8 harm rows. Three carry a class or cross-species anchor "
                   "(epigenetic inhibitor 2/120, palliative radiotherapy 13/1000, radioligand "
                   "1/106) and none of the three has a measurement of its own; the other five carry "
                   "their own k of n and no anchor. No row carries both.",
    "the_one_worth_watching": "the epigenetic inhibitor, where the class assumption is correct "
                              "because the class has no in-vivo haematological toxicity record in "
                              "any species (searched). If one appears, the anchor must go.",
    "not_the_bladder_fault": "radiation there had six canine series and 126 dogs and was charged a "
                             "3+3 class figure anyway, excluding the strongest agent in the model. "
                             "Here radiotherapy carries no toxicity row at all -- only an "
                             "anaesthetic mortality, whose anchor IS the canine sick-dog rate.",
}

THE_VARIANT_CHECK = {
    "rule": "each escape, and each harm, must apply to the VARIANT of the procedure actually used.",
    "already_on_the_record_here": "the splenectomy row carries a field named "
                                  "floor_from_the_wrong_cohort: its 42-death figure comes from "
                                  "RUPTURED splenic masses, and route 5 closes by screening, which "
                                  "converts the emergency into an elective operation. The elective "
                                  "variant lost 1 dog in 136 without haemoabdomen, 0.7% (McGaffey "
                                  "2022, PMID 35482563). Recorded as the floor it is and called the "
                                  "clearest example on this line of a real number from the wrong "
                                  "cohort.",
    "so_the_check_finds_nothing_new": "but it finds it for a reason worth stating: the defect was "
                                      "caught here because the row has a FIELD for it. A check "
                                      "becomes a habit only when the record has somewhere to put "
                                      "the answer.",
    "the_second_instance": "chemoembolization is charged per SESSION as a closure route (540 days "
                           "of exposure from beads eluting over 56) and ONCE in the salvage use "
                           "that is actually on record. Same procedure, two variants, two charges, "
                           "and the record says which is which.",
}


def audit() -> dict:
    return {
        "required_logs": required_logs(n=50_000)["median"],
        "delivered_logs_by_attribution": {k: v["median_logs"] for k, v in DELIVERED.items()},
        "clears_by_attribution": {k: v["cleared"] for k, v in DELIVERED.items()},
        "the_statistic_is_log_arithmetic": True,
        "effect_kinds": effects_by_kind(),
        "compounding": THE_COMPOUNDING_CHECK["status"].split(" (")[0],
        "class_assumption_check": THE_CLASS_ASSUMPTION_CHECK["result_here"].split(",")[0],
        "variant_check": "PASSES, and was already on the record",
    }
