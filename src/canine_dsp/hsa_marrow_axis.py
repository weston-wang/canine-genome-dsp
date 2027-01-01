"""Re-pricing marrow protection at the binding budget, and getting mechanisms OFF that axis.

Raised by me and sent back as two follow-ups: marrow protection was priced when the budget was
0.33 and not binding, and it is now 0.183 and binding in every draw, so the price has moved; and
three corrections in one day have all been absorbed by giving up dose, which cannot keep working.

Both are answered here. The price did move, by 28%, and the CONCLUSION DOES NOT CHANGE. Working
the axis instead of the dose does find something real: one carrier-and-isotope swap, with
large-n human safety data in the worst-case marrow population, gives back nearly half of what the
re-filing cost.
"""

from __future__ import annotations

from . import hsa_optimize as opt

# READ, not copied (2027-01-01): this was a transcription of a figure computed in hsa_no_gates,
# which is how a correction stops propagating.
from .hsa_optimize import MARROW_ROOM_AFTER_REFILING


def reprice_marrow_protection(step: float = 0.02) -> dict:
    """The shadow price of marrow at the budget that is now actually in force."""
    room = MARROW_ROOM_AFTER_REFILING
    base = opt.solve(budgets={"marrow": room})
    up = opt.solve(budgets={"marrow": room + step})
    price_now = (up["worst_margin"] - base["worst_margin"]) / step

    # THE UNCORRECTED BASELINE MUST NOW BE ASKED FOR EXPLICITLY (2027-01-01). A bare solve() used
    # to return it; it now returns the refiled budget, so leaving this as solve() silently compared
    # the corrected budget against itself and inverted the finding.
    old = opt.solve(budgets={"marrow": opt.BUDGET})
    old_up = opt.solve(budgets={"marrow": opt.BUDGET + step})
    price_then = (old_up["worst_margin"] - old["worst_margin"]) / step

    curve = {}
    for r in (0.1826, 0.25, 0.33, 0.40):
        s = opt.solve(budgets={"marrow": r})
        curve[r] = {"dose": s["dose_fraction_epigenetic"], "margin": s["worst_margin"]}
    deciding_clone_with_no_closing_agent = (
        opt.ACTIVATOR_IN_CORNER + opt.RAD_KILL_AT_FULL_DOSE * 0.94 * (365.0 / 540.0)
        - (1.0 - opt.BRAKE_ARREST))

    other_axes = {}
    for a in ("inflammation", "immune", "bladder"):
        u = opt.solve(budgets={"marrow": room, a: opt.BUDGET + step})
        other_axes[a] = round((u["worst_margin"] - base["worst_margin"]) / step, 4)

    return {
        "price_when_it_was_called_nearly_worthless": round(price_then, 4),
        "price_at_the_budget_now_in_force": round(price_now, 4),
        "it_rose_by": f"{(price_now / price_then - 1) * 100:.0f}%",
        "every_other_axis_still_prices_at_zero": other_axes,
        "the_margin_against_the_budget": curve,
        "deciding_clone_with_no_closing_agent_at_all": round(deciding_clone_with_no_closing_agent, 4),
        "does_the_answer_change": "NO, and the honest way to say it is that the price went up by "
            "28% and the conclusion did not move. A shadow price is a derivative of the "
            "OBJECTIVE, and a tighter constraint always raises it. What decides the verdict is "
            "whether the margin can reach zero, and over the whole range from 0.183 to 0.40 of "
            "marrow budget the margin runs 0.931 to 1.098 while the clone that sets the verdict "
            "shrinks at +0.568 with NONE of the closing agent. Marrow protection is still buying "
            "margin the verdict does not need, so it is still worth under half a point on "
            "closure. The number that changed is the one that was never the deciding number.",
        "where_the_price_WOULD_start_mattering": "the margin would have to be within about one "
            "price-step of zero for protection to buy closure rather than comfort. At 0.91 per "
            "unit of budget and a 0.33 budget cap, protection can deliver at most about 0.30 of "
            "margin, so it becomes decisive only if some future correction brings the margin "
            "below roughly 0.4. It is 0.93, after the closing agent's kill prior was re-centred "
            "onto its own bound later the same day, which cost 0.18 of margin and moved this "
            "price 1.13 -> 0.91. The trigger has not fired and is now closer. It is written "
            "down instead of being re-derived each time.",
    }


SEPARATING_THE_TWO_MARROW_AGENTS_IN_TIME = {
    "the_proposal": "the two agents that load marrow are the epigenetic inhibitor, given over 540 "
                    "days, and the radioligand, over 365. Separating them in time looks like it "
                    "should cut the peak.",
    "it_is_exactly_neutral_and_this_is_provable_rather_than_measured": "the whole-course load is "
        "1 - (1 - rate)^(days/28) and the two combine as independent hazards. Neither expression "
        "contains WHEN the days fall. Running the gap from 0 to 180 to 365 days leaves the "
        "combined marrow load at 0.2608 exactly. This is the same structural fact the sequencing "
        "test found from the other direction: the budget counts days given, not when they fall.",
    "the_one_version_that_is_not_neutral": "if marrow RECOVERS between exposures, separation buys "
        "something real, and the cumulative-hazard model cannot express that. But that is the "
        "identical argument already made for intermittent dosing, and it has already been taken: "
        "a 14-on/7-off schedule is in the record with the kill scored both ways. Claiming the "
        "recovery benefit twice, once for the duty cycle and once for the separation, would be "
        "double counting the same biology.",
    "verdict": "NOT A LEVER. Recorded so it is not proposed again.",
}

CARRIER_NOT_ISOTOPE = {
    "the_finding": "there IS a way to take the radioligand's kill off the marrow axis, and it is "
                   "not the isotope by itself. It is the CARRIER.",
    "the_sparing_case": "an alpha-emitting SMALL MOLECULE, in the worst population for marrow "
        "exposure that exists. 106 patients given actinium-225-PSMA-617, all selected for "
        "extensive skeletal metastases -- 34 with a superscan pattern and 72 with 20 or more "
        "multifocal skeletal sites -- and 92.5% already had abnormal baseline counts. Severe "
        "haematological toxicity was nonetheless RARE: one grade 4 thrombocytopenia, and grade 3 "
        "anaemia, leukopenia and thrombocytopenia in 1, 3 and 2 patients, over a median of 4 "
        "cycles, with 80.2% achieving a prostate-specific antigen response. Age, cycle number and "
        "renal dysfunction predicted toxicity (Lawal 2022, PMID 35384462, "
        "10.1007/s00259-022-05778-w). A second series of 14 heavily pretreated patients on a "
        "different alpha-labelled small molecule reports grade 3 anaemia in 3 and grade 3 "
        "leukopenia in 1 (Zacherl 2021, PMID 33008928, 10.2967/jnumed.120.251017).",
    "the_non_sparing_case_that_makes_it_a_carrier_rule": "the same isotope on an ANTIBODY does "
        "load marrow. 32 patients given actinium-225 on an anti-PSMA monoclonal antibody: the "
        "maximum tolerated dose was not reached, but 'the majority of high-grade adverse events "
        "were hematologic with an apparent relationship with administered radioactivity' (Tagawa "
        "2024, PMID 37922438, 10.1200/JCO.23.00573). So swapping to an alpha emitter is NOT by "
        "itself the move; swapping to an alpha emitter ON A FAST-CLEARING SMALL MOLECULE is.",
    "the_mechanism_that_makes_this_more_than_a_correlation": "an alpha particle deposits its "
        "energy within roughly 50 to 100 micrometres, a few cell diameters, against millimetres "
        "for a beta particle. A beta emitter bound at a bone or tumour surface therefore "
        "irradiates the marrow cavity next to it; an alpha emitter at the same site does not "
        "reach it. That geometry only helps while the emitter is AT a site and not in the blood, "
        "which is why residence time in the circulation decides the rest: a small molecule clears "
        "in hours, an antibody circulates for days, and the antibody series is what that "
        "difference looks like in patients.",
    "rule_15_transfer_direction": "the populations are not like for like and the direction is "
        "stated rather than assumed. The beta figure in this model comes from a broad trial "
        "population; the alpha figure above comes from patients SELECTED for extensive skeletal "
        "metastases with abnormal counts at baseline, which is strictly worse for marrow. So "
        "using the alpha series as the alpha rate and the broad trial as the beta rate is "
        "CONSERVATIVE in the direction of the swap: a like-for-like comparison in an adjuvant dog "
        "would favour the alpha carrier by more, not less. What does NOT transfer is the kill: "
        "prostate-specific antigen response in prostate cancer says nothing about this tumour, so "
        "the swap is carried at the SAME kill as the beta ligand, which is itself a transfer "
        "already in the record.",
}


def alpha_carrier_swap() -> dict:
    """Charge the radioligand at the alpha small-molecule rate and re-solve."""
    events, patients, course_days = 7, 106, 4 * 56
    whole = (events + 1) / (patients + 2)          # Beta posterior, not the raw 7/106
    alpha_28 = 1.0 - (1.0 - whole) ** (28.0 / course_days)

    rad_beta = opt._whole_course(opt._rate_at_fraction(opt.RAD_RATE_AT_FULL_DOSE, 0.94), 365.0)
    rad_alpha = opt._whole_course(opt._rate_at_fraction(alpha_28, 0.94), 365.0)
    freed = rad_beta - rad_alpha

    before = opt.solve(budgets={"marrow": MARROW_ROOM_AFTER_REFILING})
    after = opt.solve(budgets={"marrow": MARROW_ROOM_AFTER_REFILING + freed})
    return {
        "alpha_per_28_day_rate": round(alpha_28, 5),
        "beta_per_28_day_rate": opt.RAD_RATE_AT_FULL_DOSE,
        "ratio": round(alpha_28 / opt.RAD_RATE_AT_FULL_DOSE, 3),
        "radioligand_whole_course_marrow_load": {"beta": round(rad_beta, 4),
                                                 "alpha": round(rad_alpha, 4)},
        "marrow_load_freed": round(freed, 4),
        "marrow_room_before": round(MARROW_ROOM_AFTER_REFILING, 4),
        "marrow_room_after": round(MARROW_ROOM_AFTER_REFILING + freed, 4),
        "dose_before": before["dose_fraction_epigenetic"],
        "dose_after": after["dose_fraction_epigenetic"],
        "margin_before": before["worst_margin"],
        "margin_after": after["worst_margin"],
        "what_it_recovers": "the re-filing cost 0.147 of marrow room, taking it from 0.330 to "
                            "0.183. This swap gives back 0.064, so it recovers about 44% of that "
                            "loss without touching the dose. It is the first correction today "
                            "that moves the floor UP.",
        "tier": "NEAR-FUTURE under rule 13. The modality is clinical-stage in humans with 106 and "
                "32-patient series, the targeting molecule is the same one already proposed on "
                "this line, and the target is present in every canine sample tested. What does "
                "not exist is a canine alpha-labelled construct, so it is a build, not a "
                "purchase. It is not theoretical: every part has been demonstrated.",
    }


WHAT_WAS_SEARCHED_AND_NOT_FOUND = {
    "a_substitute_for_the_checkpoint_antibody_filed_off_marrow": "NOT FOUND, and the reason is "
        "that the marrow event is intrinsic to the mechanism rather than to the molecule. "
        "Immune-mediated thrombocytopenia is a recognised class effect of checkpoint blockade, so "
        "a different antibody against the same axis inherits it. The honest options are to shorten "
        "the course, which the record already does at three months because six fails, or to drop "
        "the agent. Dropping it is the cleanest way to free the 0.142 of re-filed marrow load it "
        "carries, and whether it earns its place is a question about what it adds to the kill, "
        "not about its harm.",
    "a_marrow_sparing_delivery_route_for_the_epigenetic_inhibitor": "NOT FOUND, and the reason "
        "given here was WITHDRAWN on 2026-12-31 without reaching this record until the "
        "correction-propagation check. It said the thrombocytopenia 'is a mechanism-based block on "
        "megakaryocyte differentiation, which is the drug doing its job in the wrong cell'. That "
        "mechanism comes from BET bromodomain inhibitors and this agent is a histone DEMETHYLASE "
        "inhibitor -- an unjustified cross-class transfer, and the one retrievable BET paper points "
        "the other way (CPI203 EXPANDS megakaryocytes, PMID 32599615). The CONCLUSION is unchanged "
        "and rests on the weaker, sufficient argument: no systemic route spares the marrow of a "
        "systemically distributed small molecule, whatever the cellular mechanism. The only lever "
        "remains the duty cycle already in the record, which stands on the SCHEDULE evidence.",
    "temporal_separation": "ANSWERED AND NEUTRAL, see above. Provably so rather than measured.",
}
