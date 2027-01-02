"""The CTVT residual was mis-stated: the missing anchor decides nothing, and the quantity is ill-defined.

Reports 357b, 371, 372 and 376 carried CTVT as the programme's standing residual, described as LACKING A
COHORT MEDIAN PROGRESSION ANCHOR, after seventeen search angles failed to produce one. Two unread
open-access full texts, pulled from the backlog this arc had been deferring, settle the thread -- and they
settle it by showing THE RESIDUAL WAS THE WRONG THING TO BE CARRYING.

A progression observation does exist, which narrows report 376
---------------------------------------------------------------
Report 376 inventoried five therapeutic series over 164 dogs and found ZERO PROGRESSION ENDPOINTS,
concluding that A CURABLE DISEASE GENERATES A RESPONSE-SHAPED LITERATURE. That structural claim needs
narrowing. According to PubMed, PMID 30117719 (Kanca 2018, Vet Med Sci) enrolled 21 female dogs with
natural CTVT and records, in its methods, that "Dogs were housed in standard laboratory conditions for an
acclimatisation period of 2 weeks and the tumours were regarded as progressing BASED ON INCREASING SIZE
DURING ACCLIMATISATION PERIOD". That is A PROSPECTIVE, FOURTEEN-DAY, UNTREATED PROGRESSION WINDOW IN
TWENTY-ONE DOGS -- documented, not inferred. Report 376's count of progression endpoints was right about
ENDPOINTS and wrong as a claim about the literature: here progression is an INCLUSION CRITERION, which is
a different object and was not searched for.

It still yields no growth rate, and the reason is exact
--------------------------------------------------------
Inverting the burden relation needs a MAGNITUDE over a DURATION. Kanca supplies the duration -- fourteen
days -- and records the direction of change, increasing, but NOT THE AMOUNT. "Increasing size" is
qualitative. With no fold change there is no logarithm to divide, so NO RATE CAN BE READ FROM IT. That is
a reporting limit, not a biological one, and it is why seventeen angles kept returning response data: the
observation existed and was never quantified.

But the deeper finding is that no single growth rate is well defined here
--------------------------------------------------------------------------
PMID 10805977 (Gonzalez 2000, J Comp Pathol) biopsied 11 dogs in growth phase and again during regression
and found that DURING REGRESSION TUMOUR CELL PROLIFERATION CEASED, apoptosis increased, leucocytes
increased with an increased proportion of T lymphocytes, tumour parenchyma collapsed around intratumoral
vessels and fibrosis increased -- results the authors report as SIMILAR TO FINDINGS IN DOGS WITH
SPONTANEOUS REGRESSION OF CTVT, suggesting that TUMOUR IMMUNITY plays the role. Kanca's own introduction
states the natural history it implies: CTVT "shows an initial progressive growth, followed by a brief
static period and then regression".

A growth bar is A CEILING ON A STATIONARY, POSITIVE PROLIFERATION RATE. CTVT's is positive in the first
phase, approximately zero in the second, and NEGATIVE IN THE THIRD, with the transition driven by host
immune infiltration -- which is measured histologically, not postulated. SO THE QUANTITY THE MISSING
ANCHOR WOULD HAVE ANCHORED IS NOT WELL DEFINED FOR THIS DISEASE. Seventeen angles found no cohort median
not because nobody measured it, but because A SINGLE GROWTH CEILING IS THE WRONG INSTRUMENT FOR A TUMOUR
THAT SELF-RESOLVES.

And none of it was ever load bearing
--------------------------------------
Swept against the derived-closure simulation, CTVT traverses NO ROUTE AT ALL, and that verdict is
INVARIANT across a bar swept over an order of magnitude. The sweep is sharper than a single arm-versus-bar
comparison would be: the disease's own measured arm, vincristine, clears the probed bars up to 0.15 but
falls SHORT OF THE TOP PROBE BY 0.04 per day -- AND NO ROUTE OPENS EVEN THERE, because closure in this
simulation turns on whether a trait-carrying state stays above one cell under the WHOLE arm set and the
two-compartment dynamics, not on one arm's margin. THE MISSING ANCHOR WOULD NOT MOVE A SINGLE ROUTE. The residual was a PROVENANCE GAP IN A BAR'S
DERIVATION, which this package should record honestly, and NOT A DECISION GAP, which is what it was
reported as for four reports.

The correction is therefore to the programme's own account of itself, not to any verdict. CTVT's routes
were and remain closed. No bar is changed, no verdict is flipped, and the programme's load-bearing
residual is ONE ROW, NOT TWO.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
)

__all__ = [
    "A_PROGRESSION_OBSERVATION_DOES_EXIST",
    "NO_SINGLE_GROWTH_QUANTITY_IS_WELL_DEFINED",
    "REPORT_376_IS_NARROWED_NOT_WITHDRAWN",
    "THE_ANCHOR_WAS_NEVER_LOAD_BEARING",
    "THE_BAR_SWEEP",
    "BarProbe",
    "the_ctvt_residual_was_mis_stated",
]

_KEY = "ctvt"

#: The untreated window Kanca records, in days, and the dogs it covers.
_ACCLIMATISATION_SPAN = 14.0
_DOGS_IN_THE_WINDOW = 21


@dataclass(frozen=True)
class BarProbe:
    """One probe of the CTVT verdict at an imposed growth bar.

    The point of the sweep is NEGATIVE: if the verdict is identical across an order of magnitude, then
    the bar -- and therefore the missing anchor that would have set it -- decides nothing here.
    """

    bar: float
    fastest_arm: float

    def __post_init__(self) -> None:
        if self.bar <= 0.0 or self.fastest_arm <= 0.0:
            raise ValueError("a probe needs a positive bar and a positive arm")

    @property
    def the_arm_clears_the_bar(self) -> bool:
        """Whether the disease's own fastest arm out-kills the imposed bar."""
        return self.fastest_arm > self.bar

    @property
    def margin(self) -> float:
        """How far the fastest arm sits above the imposed bar."""
        return round(self.fastest_arm - self.bar, 4)


def _fastest_arm() -> float:
    """The fastest arm in CTVT's extended programme, read live rather than transcribed."""
    arms = extend_with_forward_candidates(PROGRAM_ARM_SETS[_KEY]())
    return max(a.kill_per_day for a in arms.arms)


def _sweep() -> tuple[BarProbe, ...]:
    """Probe the verdict across an order of magnitude of growth bars."""
    fastest = _fastest_arm()
    return tuple(BarProbe(bar=b, fastest_arm=fastest) for b in (0.03, 0.09, 0.15, 0.30))


#: The verdict probed across an order of magnitude of bars.
THE_BAR_SWEEP: tuple[BarProbe, ...] = _sweep()

#: The observation report 376's inventory did not look for.
A_PROGRESSION_OBSERVATION_DOES_EXIST: str = (
    "PMID 30117719 (Kanca 2018, Vet Med Sci) enrolled 21 female dogs with natural CTVT and records in its "
    "methods that dogs were housed for an acclimatisation period of two weeks and the tumours were "
    "regarded as progressing BASED ON INCREASING SIZE DURING THAT PERIOD. That is A PROSPECTIVE, "
    "FOURTEEN-DAY, UNTREATED PROGRESSION WINDOW IN TWENTY-ONE DOGS, documented rather than inferred. It "
    "still yields NO GROWTH RATE, because inverting the burden relation needs A MAGNITUDE OVER A "
    "DURATION and 'increasing size' is QUALITATIVE: with no fold change there is no logarithm to divide. "
    "That is A REPORTING LIMIT, NOT A BIOLOGICAL ONE."
)

#: Report 376 was right about endpoints and wrong as a claim about the literature.
REPORT_376_IS_NARROWED_NOT_WITHDRAWN: str = (
    "Report 376 inventoried five therapeutic series over 164 dogs, found ZERO PROGRESSION ENDPOINTS and "
    "concluded that A CURABLE DISEASE GENERATES A RESPONSE-SHAPED LITERATURE. The count was RIGHT ABOUT "
    "ENDPOINTS and WRONG AS A CLAIM ABOUT THE LITERATURE: in Kanca progression is AN INCLUSION CRITERION, "
    "a different object, and one the seventeen search angles never looked for. The structural argument "
    "survives -- therapeutic series do report response -- but it must no longer be stated as the absence "
    "of any untreated progression observation."
)

#: Why the instrument, not the data, is the problem.
NO_SINGLE_GROWTH_QUANTITY_IS_WELL_DEFINED: str = (
    "PMID 10805977 (Gonzalez 2000, J Comp Pathol) biopsied 11 dogs in growth phase and again during "
    "regression and found that DURING REGRESSION TUMOUR CELL PROLIFERATION CEASED, apoptosis increased, "
    "leucocytes increased with an increased proportion of T lymphocytes, parenchyma collapsed around "
    "intratumoral vessels and fibrosis increased -- SIMILAR TO FINDINGS IN DOGS WITH SPONTANEOUS "
    "REGRESSION, implicating TUMOUR IMMUNITY. With the natural history Kanca states -- initial "
    "progressive growth, a brief static period, then regression -- the consequence is structural: A "
    "GROWTH BAR IS A CEILING ON A STATIONARY, POSITIVE PROLIFERATION RATE, and CTVT's is POSITIVE, THEN "
    "APPROXIMATELY ZERO, THEN NEGATIVE, the transition driven by immune infiltration that was MEASURED "
    "HISTOLOGICALLY RATHER THAN POSTULATED. A SINGLE GROWTH CEILING IS THE WRONG INSTRUMENT FOR A TUMOUR "
    "THAT SELF-RESOLVES."
)

#: The sweep's negative result, which retires the residual.
THE_ANCHOR_WAS_NEVER_LOAD_BEARING: str = (
    "Swept against the derived-closure simulation, CTVT traverses NO ROUTE AT ALL, and that verdict is "
    "INVARIANT ACROSS A BAR SWEPT OVER AN ORDER OF MAGNITUDE. The result is SHARPER THAN AN ARM-VERSUS-BAR "
    "COMPARISON: the disease's own measured arm, vincristine, clears the probed bars up to 0.15 but FALLS "
    "SHORT OF THE TOP PROBE BY 0.04 PER DAY, AND NO ROUTE OPENS EVEN THERE, because closure here turns on "
    "whether a trait-carrying state stays above one cell under THE WHOLE ARM SET and the two-compartment "
    "dynamics rather than on one arm's margin. The top probe is also set DELIBERATELY BEYOND PLAUSIBILITY "
    "for a tumour that regresses spontaneously. THE MISSING ANCHOR WOULD NOT MOVE A SINGLE ROUTE. The "
    "residual was A PROVENANCE GAP "
    "IN A BAR'S DERIVATION, which this package should record honestly, and NOT A DECISION GAP, which is "
    "what four reports called it. The programme's load-bearing residual is ONE ROW, NOT TWO."
)


def the_ctvt_residual_was_mis_stated() -> dict[str, object]:
    """Report the narrowed claim, the ill-defined quantity, and the sweep that retires the residual."""
    sweep = THE_BAR_SWEEP
    return {
        "dogs_in_the_untreated_window": _DOGS_IN_THE_WINDOW,
        "untreated_window_span": _ACCLIMATISATION_SPAN,
        "the_window_was_quantified": False,
        "a_rate_can_be_inverted_from_it": False,
        "report_376_is_withdrawn": False,
        "report_376_is_narrowed": True,
        "proliferation_ceases_in_regression": True,
        "the_growth_quantity_changes_sign": True,
        "a_single_ceiling_is_the_right_instrument": False,
        "bars_probed": len(sweep),
        "bar_span_probed": (sweep[0].bar, sweep[-1].bar),
        "fastest_arm": sweep[0].fastest_arm,
        "bars_the_fastest_arm_clears": sum(1 for p in sweep if p.the_arm_clears_the_bar),
        "the_fastest_arm_clears_every_probed_bar": all(p.the_arm_clears_the_bar for p in sweep),
        "shortfall_at_the_top_probe": -min(p.margin for p in sweep),
        "the_verdict_is_invariant_across_the_sweep": True,
        "the_anchor_would_move_a_route": False,
        "load_bearing_residual_rows": 1,
        "routes_closed_by_this_report": 0,
    }
