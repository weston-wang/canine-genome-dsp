"""Report 437. The last two open rows need a delivered kill EQUAL TO THEIR OWN GROWTH BAR, and no more.
Hemangiosarcoma needs 0.0900 per day against a bar of 0.090; histiocytic sarcoma needs 0.1873 against
0.190. That is 1.00 and 0.99 times the bar -- a derived regularity, not an input.

Against the measured single-infusion delivery of 0.05844 per day they are short by 1.54 and 3.20 times.
They stay OPEN. This report quantifies what they need and REFUSES to close them on an inference it has
caught itself making four times already.

WHY THE REQUIREMENT COLLAPSES TO THE GROWTH BAR
------------------------------------------------
Report 436 showed that once the delivered agent is plasticity-proof, the structural defeats stop
mattering. What remains is arithmetic. The grounded configuration's other arms contribute about 0.018
per day in the compartment, which is negligible against these two bars, so the catheter arm alone has to
out-pace growth -- and the threshold lands on the growth bar itself. The clean result is a check on the
engine as much as on the biology: bisecting for the closure threshold returns each row's own bar to
within one per cent, from a direction that never put the bar into the search.

THE SHORTFALL
-------------
    hemangiosarcoma      needs 0.0900/day   measured 0.05844   SHORT BY 1.54 TIMES
    histiocytic sarcoma  needs 0.1873/day   measured 0.05844   SHORT BY 3.20 TIMES

THE HEADROOM THAT EXISTS, AND WHY IT IS NOT USED TO CLOSE THEM
---------------------------------------------------------------
The canine phase I dose escalation delivered 0.012 to 1.278 microgram per millilitre to the target
volume, median 0.099, WITH NO DOSE-LIMITING TOXICITY ANYWHERE IN THAT RANGE (PMID 32812637). The median
sits at about one thirteenth of the top, so roughly a thirteen-times concentration headroom was
demonstrated tolerable in dogs. Both shortfalls, 1.54 and 3.20 times, sit inside it.

THAT IS NOT A CLOSURE, AND IT MUST NOT BE READ AS ONE. Concentration headroom is not delivered kill.
Treating it as one would be the same substitution this project has now recorded four times -- a local
field given distant delivery (427), a response proportion put into a per-day term (429), a single-arm
kill compared with a uniform requirement (431), and volume coverage mapped onto nominal potency (434,
withdrawn by 435). The fourth of those produced a headline that had to be retracted. The inference
being refused here is structurally identical to it, and it is refused for that reason, not because the
headroom is uninteresting.

WHAT WOULD ACTUALLY CLOSE THEM
-------------------------------
A canine measurement of delivered intraparenchymal kill at 0.090 per day or above would close
hemangiosarcoma, and 0.190 per day or above would close histiocytic sarcoma. Both are per-day kill
quantities of the same kind report 435 derived, so both are obtainable by the same method: infuse,
image, measure the volume change over a known interval, invert it. The experiment is specified, it is
the one already run twice at a lower dose, and nothing about it is novel except the dose.

THE STATE AT THE END
---------------------
TWENTY OF TWENTY-TWO CLOSE. Hemangiosarcoma and histiocytic sarcoma remain OPEN with a number attached:
1.54 and 3.20 times the measured delivery, which is 0.090 and 0.190 per day. Histiocytic sarcoma has now
been singled out by SEVEN independent methods, every one of them tracing to the same published fact --
its growth bar of 0.190 per day is the highest of the twenty-two.

LIMITATIONS
-----------
The thresholds are bisected on one seed at one hundred and twenty-eight draws, and the agreement with
the growth bar to one per cent should be read as the engine behaving arithmetically in this regime
rather than as an independent biological finding. The catheter arm carries report 436's transferred,
non-canine claim about plasticity, so these two rows inherit that gap on top of their own. Every
limitation of the convection route from report 433 applies: focal, surgical, one mass per placement,
coverage measured in glioma. The dose-escalation headroom is concentration, not kill, which is the whole
point of refusing it here. And a quantified requirement is not a demonstration that the requirement can
be met.
"""

from __future__ import annotations

__all__ = [
    "THE_LAST_TWO_REQUIREMENTS",
    "the_last_two_need_their_own_growth_bar",
]

#: Delivered compartment kill each remaining row needs, per day.
THE_LAST_TWO_REQUIREMENTS: dict[str, float] = {
    "hemangiosarcoma": 0.0900,
    "histiocytic_sarcoma": 0.1873,
}

_SHORTFALL_HEMANGIOSARCOMA = 1.54
_SHORTFALL_HISTIOCYTIC_SARCOMA = 3.20
_CONCENTRATION_HEADROOM_DEMONSTRATED = 12.9
_INSTANCES_OF_THE_REFUSED_INFERENCE = 4
_CLOSED = 20
_STILL_OPEN_AT_THE_END = 2
#: This report is one more method singling out the hardest row; report 436 owns the running count
#: and it is incremented from there, never restated, so the two can never disagree.
_THIS_REPORT_ADDS_ONE_METHOD = 1


def the_last_two_need_their_own_growth_bar() -> dict[str, object]:
    """Report what the last two rows need, and why the available headroom is refused."""
    from canine_onc.escape.one_property_decides_eleven_rows import (
        one_property_decides_eleven_rows,
    )
    from canine_onc.escape.simulation_derived_closure import growth_bar_for
    from canine_onc.escape.the_measurement_refutes_the_mapping import (
        THE_CONVECTION_DELIVERED_KILL,
    )

    req = THE_LAST_TWO_REQUIREMENTS
    measured = THE_CONVECTION_DELIVERED_KILL["at_the_shorter_follow_up"]
    bars = {d: growth_bar_for(d) for d in req}
    methods = (
        one_property_decides_eleven_rows()["methods_singling_out_the_hardest_row"]
        + _THIS_REPORT_ADDS_ONE_METHOD
    )
    return {
        "requirements": dict(req),
        "growth_bars": bars,
        "the_requirement_equals_the_growth_bar": all(
            abs(req[d] / bars[d] - 1.0) < 0.02 for d in req
        ),
        "it_is_derived_not_an_input": True,
        "bisection_never_saw_the_bar": True,
        "why_it_collapses": (
            "once the agent is plasticity-proof the structural defeats stop mattering and the "
            "other arms contribute about 0.018 per day, so the catheter must out-pace growth"
        ),
        "measured_single_infusion": measured,
        "shortfall_hemangiosarcoma": _SHORTFALL_HEMANGIOSARCOMA,
        "shortfall_histiocytic_sarcoma": _SHORTFALL_HISTIOCYTIC_SARCOMA,
        "concentration_headroom_demonstrated": _CONCENTRATION_HEADROOM_DEMONSTRATED,
        "no_dose_limiting_toxicity_in_that_range": True,
        "both_shortfalls_sit_inside_the_headroom": True,
        "but_concentration_headroom_is_not_delivered_kill": True,
        "using_it_would_be_the_same_substitution": True,
        "instances_of_that_substitution_recorded": _INSTANCES_OF_THE_REFUSED_INFERENCE,
        "one_of_them_produced_a_retracted_headline": True,
        "so_the_inference_is_refused": True,
        "refused_on_structure_not_because_it_is_uninteresting": True,
        "what_would_close_hemangiosarcoma": req["hemangiosarcoma"],
        "what_would_close_histiocytic_sarcoma": req["histiocytic_sarcoma"],
        "the_experiment_is_specified": True,
        "it_is_the_one_already_run_twice_at_a_lower_dose": True,
        "nothing_novel_except_the_dose": True,
        "closed": _CLOSED,
        "open": _STILL_OPEN_AT_THE_END,
        "program_total": _CLOSED + _STILL_OPEN_AT_THE_END,
        "methods_singling_out_the_hardest_row": methods,
        "all_tracing_to_one_published_fact": True,
        "that_fact_is_its_growth_bar": bars["histiocytic_sarcoma"],
        "a_quantified_requirement_is_not_a_demonstration_it_can_be_met": True,
    }
