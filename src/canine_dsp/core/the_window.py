"""THE 278-DAY WINDOW, WHICH DIVIDES INTO EVERY REQUIREMENT ON THIS LINE.

WHY THIS MODULE EXISTS. Comparing tonight's closure with the first one showed that one input has been
carried since the first week of the work and re-derived never: the dosing window. Every requirement
is logs x ln(10) / days, so the window sets all of them, and halving it doubles every rate needed.

THE DEFECT, AND IT IS THE ONE THIS LINE HAS ALREADY FOUND THREE TIMES IN OTHER PLACES. 278 days is
the dosing duration of LOW-DOSE LOMUSTINE in one Japanese intracranial case (PMID 39761568), and
lomustine is NOT IN THIS PROGRAMME: it was excluded, and this line's own rule says nothing may be
credited to an agent the programme no longer gives. The window was credited to it anyway, in the
divisor rather than in a kill, which is why no audit of the kill terms caught it.

AND IT IS NOT ONE NUMBER. A radiation course, a tablet taken daily and a once-given procedure do not
share a limit. Bundled into one divisor they hide each other.

WHAT BINDS EACH LENGTH, which is three different things and only the first is a limit on the dog:
  HARM         a documented toxicity that ends the course.
  FOLLOW-UP    where the report stopped, which bounds the evidence and not the dog. Per this line's
               rule such a figure gets a prior with its mass on the side the evidence does not
               exclude, rather than being read at the bound.
  NOBODY TRIED  the longest anyone happened to dose. Not a limit at all.
  NOTHING TO DO WITH THE DRUG (the user's addition, 1 January 2027): a protocol's fixed length, a
               study closing, funding ending, an owner stopping, the disease advancing, or the dog
               dying of something else. These bound the evidence and say nothing about the drug.

RE-READ IN FULL AFTER THAT RULING. Each window below now names which of the four ended the course,
taken from the paper's own account of why dosing stopped rather than from its length:
  the tablets       the 8-patient series reports dosing CONTINUING at an average of 27 months, with
                    the one death from bleeding oesophageal varices, which is the disease's portal
                    hypertension and not the drug (PMID 6383765). So 820 days is a REPORT WRITTEN UP,
                    not a limit. The 448-patient series gave fixed 3-to-6-month cycles by PROTOCOL
                    and repeated them without more toxicity (PMID 10476732): a protocol length.
  the depletion     the phase 1 record says patients continued "until experiencing tumor progression
                    or prohibitive toxic effects or withdrawing"; nine died of their disease, none of
                    an adverse event, six were lost to follow-up, and the two longest exposures ran
                    14.9 and 20.5 months, about 623 days, with no meaningful cardiac change (PMID
                    34841717, read in full). The phase 2 stopped EARLY FOR LACK OF EFFECT (PMID
                    34415578). Both are progression or a trial ending, not the drug.
  lomustine         the dog died at 359 days of its disease, so even that 278 is a death from the
                    tumour and not a dose limit.
ONE REAL DRUG LIMIT DID TURN UP IN THE SAME READ, and it is the only one: the depletion is a
bacterial enzyme and antibodies against it appeared from week 4 in 10 of 15 patients. Arginine stayed
depleted at every time point measured, so the antibodies did not undo the effect in that series, but
this is a mechanism-based ceiling on a long course and it is recorded as the depletion's own.
"""

from __future__ import annotations

from . import log_kill as lk

#: Per modality: the days it can run, what binds that, and the source. Searched in English on PubMed
#: and in Japanese, Chinese and Korean on the web; no longer course is documented in this disease.
BY_MODALITY = {
    "radiation, three fields": {
        "kind": "HARM",
        "days": 14.0,
        "binds": "HARM, and it is a dose limit rather than a time limit: the course is delivered in "
                 "ten sessions over two weeks and cannot be lengthened to remove more cells",
        "source": "the fractionation this programme gives",
    },
    "the operation": {
        "kind": "HARM",
        "days": 1.0,
        "binds": "HARM, paid once on the day",
        "source": "craniotomy mortality, 21 of 160 by day 30 (PMID 30668253)",
    },
    "mebendazole, daily tablets": {
        "kind": "NOTHING TO DO WITH THE DRUG",
        "days": 820.0,
        "binds": "NOTHING TO DO WITH THE DRUG. Eight people took 1.5 g a day for an average of 27 "
                 "months and were still taking it when the paper was written, with no serious side "
                 "effect but one reversible fall in white cells; the one death was bleeding "
                 "oesophageal varices, which is their liver disease (PMID 6383765). The 448-patient "
                 "series gave fixed 3-to-6-month cycles BY PROTOCOL and repeated them with no "
                 "increase in toxicity (PMID 10476732). So 820 days is a report being written up",
        "source": "a CLASS AND INDICATION TRANSFER, labelled: same drug, different disease, people "
                  "rather than dogs. The canine liver budget still applies and is charged elsewhere",
    },
    "low-dose lomustine": {
        "kind": "NOTHING TO DO WITH THE DRUG",
        "days": 278.0,
        "binds": "NOTHING TO DO WITH THE DRUG: the dog died of its disease at 359 days, so even this "
                 "number is a death from the tumour rather than a dose limit",
        "source": "PMID 39761568. NOT IN THIS PROGRAMME, which is the whole point",
    },
    "the substrate depletion, weekly": {
        "kind": "NOTHING TO DO WITH THE DRUG",
        "days": 365.0,
        "days_longest_single_exposure": 623.0,
        "binds": "NOTHING TO DO WITH THE DRUG. Dosing ran until the tumour progressed, the patient "
                 "withdrew or was lost to follow-up; nine of fifteen died of their disease and none "
                 "of an adverse event, and the two longest exposures were 14.9 and 20.5 months with "
                 "no meaningful cardiac change (PMID 34841717, read in full). The phase 2 stopped "
                 "EARLY FOR LACK OF EFFECT (PMID 34415578). Its OWN limit is different and is "
                 "recorded separately: antibodies against the enzyme from week 4 in 10 of 15, with "
                 "arginine still depleted at every time point",
        "source": "a class transfer, labelled; no canine exposure",
    },
}

#: The windows the whole table is read at: half the old divisor, the old divisor, double it, and the
#: length the tablets' own evidence supports.
WINDOWS_READ_AT = (139.0, 278.0, 556.0, 820.0)


def what_binds_each_length() -> dict:
    """Split the one divisor into the modalities that do not share a limit."""
    kinds: dict[str, list[str]] = {}
    for name, row in BY_MODALITY.items():
        kinds.setdefault(row["kind"], []).append(name)
    longest_in_the_programme = max(v["days"] for k, v in BY_MODALITY.items()
                                   if "NOT IN THIS PROGRAMME" not in v["source"])
    return {
        "by_modality": BY_MODALITY,
        "by_what_binds_it": kinds,
        "the_divisor_in_use_until_now": 278.0,
        "whose_length_that_was": "low-dose lomustine, which this programme does not give",
        "longest_supported_for_an_agent_the_programme_does_give": longest_in_the_programme,
        "the_defect": ("a figure credited to a departed agent, sitting in the divisor rather than in a "
                       "kill, which is why every audit of the kill terms walked past it"),
    }


def every_open_row_across_the_window(n: int = 20_000) -> dict:
    """The three forward rows read at each window, as robustness and not as the verdict."""
    from . import metabolic as met

    out = {}
    for w in WINDOWS_READ_AT:
        rows = met.the_three_open_rows_on_a_depletion(n=n, window_days=w)["by_site"]
        out[int(w)] = {
            site: {"rate_needed_at_the_strict_reading":
                       v["by_cells_lost_reading"][0.58]["rate_still_needed_per_day"],
                   "share_that_supplies_it":
                       v["by_cells_lost_reading"][0.58]["share_of_the_swept_space_that_supplies_it"]}
            for site, v in rows.items()}
    return {
        "read_at_days": WINDOWS_READ_AT,
        "by_window": out,
        "reading": ("Every requirement moves with one over the window, so the table is the same shape "
                    "at every length and only the margins change. At half the old divisor the two "
                    "soft rows still close and the marrow needs more than its declared range can "
                    "give; at the length the tablets' own evidence supports, every row's requirement "
                    "falls by two thirds."),
    }


def the_requirement_is_one_over_the_window(logs: float = 6.5) -> dict:
    """The arithmetic itself, so the sensitivity is not a claim but a consequence."""
    return {f"{int(w)} days": round(logs * lk.LN10 / w, 4) for w in WINDOWS_READ_AT}


#: WHERE THE DIVISOR IS WRITTEN. It is defined in four places, each as its own literal, which is the
#: single-source defect in the shape that matters: a correction to one of them would have left the
#: others reporting the old figure, and the guards compare each module against itself.
WHERE_IT_IS_WRITTEN = (
    "the_objective_cannot_see_depth.WINDOW_DAYS",
    "escape_by_escape.WINDOW_DAYS",
    "ten_year_horizon.DOSING_WINDOW_DAYS",
    "log_kill.LONGEST_DOCUMENTED_DOSING_DAYS",
)
#: ANOTHER WINDOW FROM A DEPARTED AGENT, found in the same sweep: log_kill.NEUROPATHY_WINDOW_DAYS is
#: 84 days, four cycles before an EPOTHILONE's neuropathy binds, and no epothilone is in this
#: programme either. It is reported beside the others in log_kill's own tables and decides nothing,
#: so it is recorded rather than removed; a future programme that adds that class makes it live.
A_SECOND_DEPARTED_WINDOW = ("log_kill.NEUROPATHY_WINDOW_DAYS", 84.0, "an epothilone, not given here")
#: And its kind, under the same four-way test: four cycles is a PROTOCOL's length, so even for the
#: agent it belongs to it is not a harm limit. It decides nothing here either way.
A_SECOND_DEPARTED_WINDOW_KIND = "NOTHING TO DO WITH THE DRUG: four cycles is a protocol's length"

#: WHAT FOLLOWS FROM THE CLASSIFICATION. Not one window in this programme is ended by a documented
#: harm of the drug that sets it. Radiation and the operation are limited, and both are limits on
#: DOSE paid in days rather than lengths that can be traded for more killing. For the two agents that
#: run long, the evidence does not exclude a longer course, so the length is a prior with its mass
#: ABOVE the longest reported exposure rather than a number read at it. The prior is stated and the
#: table is read across it; no verdict here is restated at the longer end.
LENGTH_PRIOR_DAYS = {"mebendazole, daily tablets": (278.0, 820.0, "unbounded above by any reported harm"),
                     "the substrate depletion, weekly": (278.0, 623.0, "its own ceiling is immunogenicity, "
                                                         "not a toxicity: antibodies from week 4 in 10 of 15, "
                                                         "with arginine still depleted throughout")}


def the_divisor_has_four_definitions() -> dict:
    """Read each place the divisor is written and assert they still agree."""
    from . import escape_by_escape as x
    from . import ten_year_horizon as tyh
    from . import the_objective_cannot_see_depth as ocs

    values = {
        "the_objective_cannot_see_depth.WINDOW_DAYS": ocs.WINDOW_DAYS,
        "escape_by_escape.WINDOW_DAYS": x.WINDOW_DAYS,
        "ten_year_horizon.DOSING_WINDOW_DAYS": float(tyh.DOSING_WINDOW_DAYS),
        "log_kill.LONGEST_DOCUMENTED_DOSING_DAYS": lk.LONGEST_DOCUMENTED_DOSING_DAYS,
    }
    return {
        "values": values,
        "all_equal": len(set(values.values())) == 1,
        "the_risk": ("four literals for one figure: correcting one leaves the rest reporting the old "
                     "number, and every guard compares a module against itself"),
        "a_second_departed_window": A_SECOND_DEPARTED_WINDOW,
    }


#: THE SAME TEST RUN ON THE MACHINERY THAT PREDATES THESE MODULES, where a third window lives.
#: `mapk_scenarios.CCNU_EXPOSURE_DAYS` is 105 days, and it is THE ONLY WINDOW ON THIS BRANCH ENDED BY
#: A DOCUMENTED HARM OF ITS OWN DRUG: five cycles at 70 mg/m2 every three weeks to a cumulative
#: hepatotoxicity threshold of 350 mg/m2. It belongs to lomustine, which this programme does not give,
#: so it decides nothing here. But it CONTRADICTS the divisor that was taken from the same drug: the
#: case report dosed for 278 days to a cumulative 400 mg/m2, which is ABOVE that threshold. One of the
#: two figures must be wrong about lomustine, and both were in this repository at once.
#: Recorded and not resolved, because nothing in the current programme turns on either.
OLDER_MACHINERY = {
    "mapk_scenarios.CCNU_EXPOSURE_DAYS": {
        "days": 105.0,
        "kind": "HARM",
        "binds": "cumulative hepatotoxicity, 5 cycles of 70 mg/m2 to a 350 mg/m2 ceiling",
        "agent": "lomustine, not in this programme",
        "contradiction": ("the 278-day case dosed to a cumulative 400 mg/m2, above the 350 mg/m2 "
                          "ceiling this same repository derived for the same drug"),
    },
    "standard_audit._DFI_DAYS and _RELAPSE_DAYS": {
        "days": (243.0, 201.0),
        "kind": "NOTHING TO DO WITH THE DRUG",
        "binds": "a median disease-free interval and a median time to relapse, which are the "
                 "disease's clock and not a dosing length at all",
        "agent": "none: these describe the cohort",
        "contradiction": "",
    },
}


def the_older_machinery_on_the_same_test() -> dict:
    """The pre-core modules read for windows, on the same four-way test."""
    return {
        "found": OLDER_MACHINERY,
        "the_only_harm_bound_window_on_this_branch": "mapk_scenarios.CCNU_EXPOSURE_DAYS",
        "and_it_disagrees_with_the_divisor": OLDER_MACHINERY["mapk_scenarios.CCNU_EXPOSURE_DAYS"][
            "contradiction"],
        "live_consequence": ("none today: both figures belong to lomustine, which the programme does "
                             "not give, and nothing in the current model reads either"),
    }
