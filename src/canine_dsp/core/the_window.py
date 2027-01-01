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
"""

from __future__ import annotations

from . import log_kill as lk

#: Per modality: the days it can run, what binds that, and the source. Searched in English on PubMed
#: and in Japanese, Chinese and Korean on the web; no longer course is documented in this disease.
BY_MODALITY = {
    "radiation, three fields": {
        "days": 14.0,
        "binds": "HARM, and it is a dose limit rather than a time limit: the course is delivered in "
                 "ten sessions over two weeks and cannot be lengthened to remove more cells",
        "source": "the fractionation this programme gives",
    },
    "the operation": {
        "days": 1.0,
        "binds": "HARM, paid once on the day",
        "source": "craniotomy mortality, 21 of 160 by day 30 (PMID 30668253)",
    },
    "mebendazole, daily tablets": {
        "days": 820.0,
        "binds": "FOLLOW-UP. Eight people with inoperable echinococcosis took 1.5 g a day for an "
                 "average of 27 months with no serious side effect but one reversible fall in white "
                 "cells (PMID 6383765); 448 patients took repeated 3-to-6-month cycles and the later "
                 "cycles were no more toxic than the first (PMID 10476732). Neither study stopped "
                 "for harm, so 820 days is where the reports end",
        "source": "a CLASS AND INDICATION TRANSFER, labelled: same drug, different disease, people "
                  "rather than dogs. The canine liver budget still applies and is charged elsewhere",
    },
    "low-dose lomustine": {
        "days": 278.0,
        "binds": "NOBODY TRIED LONGER, in one dog, in one case report, and the dog died at 359 days",
        "source": "PMID 39761568. NOT IN THIS PROGRAMME, which is the whole point",
    },
    "the substrate depletion, weekly": {
        "days": 365.0,
        "binds": "FOLLOW-UP. Given weekly in people alongside chemotherapy with depletion maintained "
                 "throughout and no treatment-related death in 15, and in 140 more in a second trial "
                 "that stopped for lack of effect, not for harm (PMIDs 34841717, 34415578)",
        "source": "a class transfer, labelled; no canine exposure",
    },
}

#: The windows the whole table is read at: half the old divisor, the old divisor, double it, and the
#: length the tablets' own evidence supports.
WINDOWS_READ_AT = (139.0, 278.0, 556.0, 820.0)


def what_binds_each_length() -> dict:
    """Split the one divisor into the modalities that do not share a limit."""
    kinds = {}
    for name, row in BY_MODALITY.items():
        kinds.setdefault(row["binds"].split(".")[0].split(",")[0], []).append(name)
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
