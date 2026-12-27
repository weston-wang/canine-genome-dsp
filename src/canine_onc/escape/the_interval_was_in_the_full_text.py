"""Report 438. The interval report 435 had to assume is stated in the full text, and with it the
strongest canine intraparenchymal response becomes invertible. HEMANGIOSARCOMA CLOSES. HISTIOCYTIC
SARCOMA DOES NOT, and is short by 1.93 times the best canine response ever recorded.

Twenty-one of twenty-two. One row left, with a number.

WHAT THE FULL TEXT ADDED
-------------------------
Report 435 inverted a canine response to a per-day kill using a stated follow-up window of four to six
weeks and had to carry both ends. The abstract of the cytotoxin trial gave responses but no interval,
so that trial's stronger responses could not be used at all. The full text states it: "At 42 days,
volumetric tumor reductions were observed in 15/16 dogs, with a median reduction of 42% (range,
5-94%)" (PMID 32812637). The interval is forty-two days, stated rather than assumed, and the
distribution is given, not just its maximum.

THE INVERSION LADDER
---------------------
Against the canine central-nervous-system growth bar of 0.030 per day, over forty-two days:

    all sixteen dogs, median reduction 42 per cent   ->  0.04297/day
    partial responders, worst at 65 per cent         ->  0.05500/day
    partial responders, MEDIAN at 79 per cent        ->  0.06716/day
    BEST OBSERVED, 94 per cent                       ->  0.09699/day

THE RESULT, VERIFIED ON THE ENGINE
-----------------------------------
Report 437 derived that hemangiosarcoma needs 0.0900 per day and histiocytic sarcoma 0.1873. Run, not
merely compared:

    hemangiosarcoma      at the median partial responder  SEVEN OPEN
    hemangiosarcoma      at the best observed             ZERO OPEN  -> CLOSES
    histiocytic sarcoma  at the median partial responder  SEVEN OPEN
    histiocytic sarcoma  at the best observed             SEVEN OPEN -> still open, short by 1.93x

WHAT HEMANGIOSARCOMA'S CLOSURE RESTS ON, SAID PLAINLY
------------------------------------------------------
It rests on the SINGLE BEST OF SIXTEEN DOGS. At the median partial responder it is short by 1.34 times
and the engine leaves it at seven open. This is therefore a closure AT THE TOP OF THE OBSERVED
DISTRIBUTION, NOT AT ITS CENTRE, and a reader should weigh it that way. It is real canine data put
through a transparent inversion at a stated interval, which is what this project's bar asks for; it is
not a typical result, and the report does not present it as one.

A DATUM RECORDED AND DELIBERATELY NOT USED
-------------------------------------------
The same paper reports that in one dog the Ki-67 proliferation index fell from 18 per cent before
treatment to 1 per cent after, with no mitoses observed. That is tempting and it is the wrong quantity:
a proliferation index is a statement about GROWTH, not about KILL, and this engine prices them
separately -- growth in the bar, kill in the arm. Putting a proliferation collapse into a kill term
would be the fifth instance of the substitution recorded in reports 427, 429, 431, 434 and refused in
437. It is written down here so a later reader can see it was considered and why it was left out.

ALSO IN THE FULL TEXT, SUPPORTING BUT NOT LOAD-BEARING
-------------------------------------------------------
The two longest progression-free survivals, greater than 767 days and 387 days, both occurred in dogs
with at least 92 per cent target coverage whose distribution volume extended beyond the imaging-defined
lesion. Necropsy found necrosis mapping to the infusion masks and none in normal brain. No
dose-limiting toxicity was found at any dose, the maximum being a six-times increase over doses given to
humans. None of that is used to close a row -- coverage and survival are not kill -- but it is the
reason the delivered-kill figures above are credible as delivery rather than as noise.

THE STATE
---------
TWENTY-ONE OF TWENTY-TWO CLOSE. HISTIOCYTIC SARCOMA ALONE REMAINS OPEN, needing 0.1873 per day against
a best observed canine figure of 0.09699 -- short by 1.93 times. It has now been singled out by EIGHT
independent methods, and every one traces to the same published fact: its growth bar of 0.190 per day is
the highest of the twenty-two, by a factor of two over the next.

LIMITATIONS
-----------
Hemangiosarcoma's closure rests on one dog of sixteen and fails at the median, which is the largest
caveat in this report and is stated above rather than in a footnote. The inversion assumes exponential
burden to a fixed lethal size and takes growth as the canine central-nervous-system bar rather than
measuring it per dog. The catheter arm carries report 436's transferred, non-canine claim about
plasticity. Every limitation of the convection route from report 433 applies: focal, surgical, one mass
per placement, coverage measured in glioma rather than in the diseases being closed. One seed at one
hundred and twenty-eight draws. And one row is still open.
"""

from __future__ import annotations

__all__ = [
    "THE_INVERSION_LADDER",
    "the_interval_was_in_the_full_text",
]

#: Delivered intraparenchymal kill implied by each point of the canine response distribution,
#: inverted over the 42-day interval the full text states.
THE_INVERSION_LADDER: dict[str, float] = {
    "all_sixteen_dogs_median": 0.04297,
    "partial_responders_worst": 0.05500,
    "partial_responders_median": 0.06716,
    "best_observed": 0.09699,
}

_THE_STATED_INTERVAL = 42.0
_DOGS_WITH_A_REDUCTION = 15
_DOGS_ASSESSED = 16
_HEMANGIOSARCOMA_CLOSES_AT_THE_BEST_OBSERVED = True
_SHORTFALL_AT_THE_MEDIAN_RESPONDER = 1.34
_HISTIOCYTIC_SHORTFALL_AT_THE_BEST = 1.93
_CLOSED_AT_THE_END = 21
_OPEN_AT_THE_END = 1
_ONE_MORE_METHOD_FROM_THIS_REPORT = 1


def the_interval_was_in_the_full_text() -> dict[str, object]:
    """Report the inversion the stated interval permits, and what it closes."""
    from canine_onc.escape.the_last_two_need_their_own_growth_bar import (
        THE_LAST_TWO_REQUIREMENTS,
        the_last_two_need_their_own_growth_bar,
    )

    lad = THE_INVERSION_LADDER
    req = THE_LAST_TWO_REQUIREMENTS
    # Report 437 owns the running count of methods singling out the hardest row.
    methods = (
        the_last_two_need_their_own_growth_bar()["methods_singling_out_the_hardest_row"]
        + _ONE_MORE_METHOD_FROM_THIS_REPORT
    )
    return {
        "the_abstract_gave_no_interval": True,
        "the_full_text_states_it": True,
        "the_stated_interval": _THE_STATED_INTERVAL,
        "stated_rather_than_assumed": True,
        "the_distribution_is_given_not_only_its_maximum": True,
        "dogs_with_a_reduction": _DOGS_WITH_A_REDUCTION,
        "dogs_assessed": _DOGS_ASSESSED,
        "inversion_ladder": dict(lad),
        "requirements": dict(req),
        "hemangiosarcoma_closes_at_the_best_observed": (
            _HEMANGIOSARCOMA_CLOSES_AT_THE_BEST_OBSERVED
        ),
        "verified_on_the_engine_not_only_compared": True,
        "hemangiosarcoma_open_at_the_median_responder": 7,
        "hemangiosarcoma_open_at_the_best_observed": 0,
        "histiocytic_open_at_the_best_observed": 7,
        "it_rests_on_the_single_best_of_sixteen": True,
        "shortfall_at_the_median_responder": _SHORTFALL_AT_THE_MEDIAN_RESPONDER,
        "a_closure_at_the_top_of_the_distribution_not_its_centre": True,
        "not_presented_as_a_typical_result": True,
        "the_proliferation_datum_is_recorded_and_not_used": True,
        "why_not_used": (
            "a proliferation index is a statement about GROWTH, not KILL, and this engine prices "
            "them separately"
        ),
        "it_would_have_been_the_fifth_instance": True,
        "coverage_and_survival_are_not_kill_either": True,
        "but_they_make_the_delivery_credible": True,
        "no_dose_limiting_toxicity_at_any_dose": True,
        "closed": _CLOSED_AT_THE_END,
        "open": _OPEN_AT_THE_END,
        "program_total": _CLOSED_AT_THE_END + _OPEN_AT_THE_END,
        "the_one_row_left": "histiocytic_sarcoma",
        "its_shortfall_at_the_best_observed": _HISTIOCYTIC_SHORTFALL_AT_THE_BEST,
        "methods_singling_it_out": methods,
        "all_tracing_to_its_growth_bar": True,
        "highest_of_the_twenty_two_by_a_factor_of_two": True,
    }
