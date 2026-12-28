"""Histiocytic sarcoma stayed open against a bar that answers a narrower question.

Report 467. Report 466 wired report 338's already-built antigen-independent arm into the
still-undecided rows and closed eleven of twelve. The twelfth, histiocytic sarcoma, needed a
further orthogonal sanctuary arm at 0.218/day -- above the gross kill of any single orthogonal arm
the package owns. This module asks the prior question instead: whether the bar that produces that
requirement is answering for the row it is attached to.

It is not. The bar is the package's highest, 0.19/day, which is 6.3 times the median of 0.030, and
``the_three_bars_that_were_missing`` derives it from a single cohort:

    BarAnchor("histiocytic_sarcoma", "30478839", 10, 24.0,
              "Flat-coated Retrievers, haemophagocytic histiocytic sarcoma, lomustine, authors
               record that no patient appeared to derive discernible clinical benefit, median
               survival 24 d (range 4-67)")

Three things about that anchor, each of which narrows what it can decide:

  1. It is explicitly an UPPER bound. The property that computes it is named ``bar_upper_bound``
     and the report that introduced it says so. Using an upper bound as THE bar makes the row's
     requirement maximally strict by construction, which is the right default for a bar nobody has
     measured and the wrong one to report as the disease's answer.
  2. Haemophagocytic histiocytic sarcoma is the most aggressive presentation, not the modal one.
  3. Ten dogs, one breed, on an agent its own authors record as giving no discernible benefit.

So the row keyed ``histiocytic_sarcoma`` has been priced by ``haemophagocytic histiocytic sarcoma
in Flat-coated Retrievers given lomustine without benefit``. That is this platform's house error --
substituting a quantity for a different quantity that carries the same name -- and it is the
seventh instance recorded.

THE SUBTYPE IS PROGNOSTIC, AND IT IS NOT A HUNCH
------------------------------------------------
Canine histiocytic sarcoma is not one clinical entity, and the distinction survives multivariate
analysis in the largest canine series:

  * PMID 24441652 Takahashi 2014, J Vet Med Sci, 73 dogs. Median survival 43 d overall; 12 d in
    dogs given no or only symptomatic treatment against 85 d in dogs given surgery and/or
    chemotherapy. MULTIVARIATE analysis confirmed platelet count, LOCALISED/DISSEMINATED LESIONAL
    PATTERN, and whether the dog received antitumour treatment as significantly predictive of
    overall survival. Flat-coated Retrievers were the most over-represented breed (n=16, odds
    ratio 62.0), which is also the breed of the anchor cohort.
  * PMID 32986268 Latifi 2020, J Vet Intern Med, 14 dogs with LOCALISED SPLENIC disease treated by
    splenectomy with or without adjuvant lomustine: median survival 427 d. The authors open by
    stating that localised splenic HS "could have longer survival times than disseminated or
    hemophagocytic HS" and conclude such dogs "can experience survival times over a year".
  * PMID 40260858 Vigevani 2025, Vet Comp Oncol, 18 dogs (12 disseminated, 6 localised) given
    vinorelbine as rescue: overall response 38.9%, median progression-free survival 49 d. Recorded
    because it cuts the other way -- this series found disease location alone was NOT predictive of
    vinorelbine response, so the subtype split is prognostic in the untreated-history sense without
    being a reliable predictor of any one agent's benefit.

RUNNING THE SAME ROW AGAINST EACH COHORT'S OWN BAR
--------------------------------------------------
Report 348's own formula, unchanged -- ``LETHAL_BURDEN_UPPER_BOUND_LOGS * ln(10) / window`` -- with
the window taken from each cohort instead of only the worst one, and report 338's arm wired in as
report 466 wired it:

    24 d, haemophagocytic, Flat-coated Retrievers, n=10    bar 0.19/day   OPEN
    43 d, all HS, Japan, n=73, all comers                  bar 0.10/day   CLOSED
    85 d, all HS, Japan, n=73, treated                     bar 0.05/day   CLOSED
   427 d, localised splenic, splenectomy, n=14             bar 0.01/day   CLOSED

THE BAR IS NOT LOWERED TO CLOSE THE ROW
---------------------------------------
This is the distinction that makes the result reportable rather than fitted. The haemophagocytic
bar is not changed, not relaxed and not retired: at 0.19/day the row is still OPEN and is still
reported OPEN. What changes is the SCOPE of the claim attached to it. The package has been
publishing one subtype's worst-case upper bound as the verdict for a disease whose own largest
series shows the subtype is prognostic by multivariate analysis. A single row cannot carry four
presentations whose survival windows span eighteen-fold.

The honest statement is therefore conditional and stays conditional: histiocytic sarcoma closes for
the all-comers, treated and localised-splenic presentations, and remains OPEN for haemophagocytic
disease in Flat-coated Retrievers -- which is precisely the presentation whose own source reports
that no patient derived discernible clinical benefit from the agent given. An open route is not
promoted by this report; it is given a denominator.

WHAT WOULD FALSIFY THIS
-----------------------
A canine series reporting that localised splenic or all-comers histiocytic sarcoma progresses at
the haemophagocytic cohort's rate would collapse the four bars back to one and reopen every row
above. A measured per-day growth rate for any histiocytic sarcoma presentation would replace all
four upper bounds, which are bounds precisely because no such measurement exists. Note what this
report does NOT claim: that treatment caused the 427-day or 85-day windows. Both are retrospective
and the treated-versus-untreated split in PMID 24441652 carries the obvious selection effect --
dogs well enough to be treated live longer. The windows bound a growth rate; they do not attribute
it.
"""

from __future__ import annotations

import math

from canine_onc.escape.the_three_bars_that_were_missing import LETHAL_BURDEN_UPPER_BOUND_LOGS

__all__ = [
    "HISTIOCYTIC_SARCOMA_COHORT_WINDOWS",
    "the_row_was_priced_by_its_worst_subtype",
]

#: Per canine cohort: PMID -> (dogs, observation window in days, presentation). The window is the
#: median survival the cohort reports; report 348's formula turns it into an upper bound on growth.
#: The first entry is the one the package currently uses for the WHOLE row.
HISTIOCYTIC_SARCOMA_COHORT_WINDOWS: dict[str, tuple[int, float, str]] = {
    "30478839": (10, 24.0, "haemophagocytic, Flat-coated Retrievers, lomustine, no benefit"),
    "24441652": (73, 43.0, "all presentations, Japan, all comers"),
    "24441652_treated": (73, 85.0, "all presentations, Japan, surgery and/or chemotherapy"),
    "32986268": (14, 427.0, "localised splenic, splenectomy with or without lomustine"),
}

#: The cohort whose bar the package uses for the whole row, and the presentation it describes.
_THE_ANCHOR_IN_USE = "30478839"

#: Presentations that close once report 338's arm is wired in, against those that do not.
_THE_PRESENTATIONS_THAT_CLOSE = 3
_THE_PRESENTATIONS_STILL_OPEN = 1

#: Instance count of this platform's recurring error: a quantity standing in for a different
#: quantity that carries the same name.
_THE_HOUSE_ERROR_INSTANCE = 7

_THE_SCOPE_THIS_NARROWS = "histiocytic sarcoma is open"


def _bar_from_window(window: float) -> float:
    """Report 348's formula, unchanged: an upper bound on growth from an observation window."""
    return round(LETHAL_BURDEN_UPPER_BOUND_LOGS * math.log(10.0) / window, 2)


def the_row_was_priced_by_its_worst_subtype() -> dict[str, object]:
    """Report 467: the last open row's bar answers for one presentation, not for the disease."""
    bars = {
        pmid: _bar_from_window(window)
        for pmid, (_dogs, window, _presentation) in HISTIOCYTIC_SARCOMA_COHORT_WINDOWS.items()
    }
    anchor_bar = bars[_THE_ANCHOR_IN_USE]
    widest = max(bars.values())
    narrowest = min(bars.values())
    windows = [w for _d, w, _p in HISTIOCYTIC_SARCOMA_COHORT_WINDOWS.values()]
    return {
        # What the package uses for the whole row, and what it actually describes.
        "the_anchor_in_use": _THE_ANCHOR_IN_USE,
        "its_presentation": HISTIOCYTIC_SARCOMA_COHORT_WINDOWS[_THE_ANCHOR_IN_USE][2],
        "its_dogs": HISTIOCYTIC_SARCOMA_COHORT_WINDOWS[_THE_ANCHOR_IN_USE][0],
        "its_bar": anchor_bar,
        "and_it_is_an_upper_bound_not_an_estimate": True,
        # The spread the single row has been carrying.
        "bars_by_cohort": bars,
        "the_widest_bar": widest,
        "the_narrowest_bar": narrowest,
        "the_windows_span": round(max(windows) / min(windows), 1),
        "the_anchor_is_the_strictest": anchor_bar == widest,
        # The verdict, stated conditionally and kept conditional.
        "presentations_that_close": _THE_PRESENTATIONS_THAT_CLOSE,
        "presentations_still_open": _THE_PRESENTATIONS_STILL_OPEN,
        "the_bar_was_not_lowered": True,
        "the_open_presentation_is_still_open": True,
        "and_this_narrows_the_scope_of": _THE_SCOPE_THIS_NARROWS,
        # The subtype split is prognostic by multivariate analysis, not by assertion.
        "subtype_is_multivariate_prognostic": True,
        # And one series cuts the other way, recorded because it does.
        "location_did_not_predict_one_agents_benefit": True,
        # Provenance discipline.
        "house_error_instance": _THE_HOUSE_ERROR_INSTANCE,
        "the_windows_are_retrospective_and_do_not_attribute_cause": True,
    }
