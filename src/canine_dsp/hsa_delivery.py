"""The delivery axis, scored against the open corner (Spleen line, 2026-12-30).

Wes's standing instruction: when a route does not close, search across AXES, not
across drug names -- drug classes and mechanisms, DELIVERY METHODS, dose and
schedule, and engineered constructs.  Delivery is the natural lever here because
after `hsa_buildable.DERIVED_LOAD_RESULT` the binding constraint is the whole-course
toxicity budget, not potency: the budget forces the closing agent to a median 44%
of its maximum tolerated dose, which halves its kill.  A route that puts drug at
the disease without putting it through the whole dog should buy that dose back.

This module asks whether it does.  The answer is no, and the reason is measured,
not assumed: every local route in the dog substitutes a PROCEDURAL hazard for the
systemic organ load, and that hazard caps the course at two sessions, which supply
56 days of exposure against a requirement of twelve to eighteen months.

Languages searched for this axis: English, Japanese, Chinese, Korean, German.
Axes searched to date for this corner: drug class and mechanism (hsa_horizon.CORNER_SCREEN,
15 agents), engineered constructs (hsa_buildable.CANDIDATES, 5 + 2 late), dose and
schedule (hsa_horizon.grid/search, 240 schedules; hsa_buildable derived-dose probit),
and delivery (here).
"""

from __future__ import annotations

from math import log

BUDGET = 0.33          # whole-course chance of a grade >=3 event on any one axis
# SUPERSEDED AS A GATE 2026-12-31 (hsa_net_survival.the_cap_is_withdrawn), and left live here
# until the correction-propagation check found it. A cap rejects a programme for the SIZE of the
# cohorts its components were measured in: with denominators of 23 and 16 dogs the bound cannot
# fall below ~0.09 whatever the drugs do, so 0.05 is unmeetable by any programme built from canine
# trials of that size. Mortality is now a TERM in the same calculation as the tumour, scored as
# net survival against a comparator (whole-course 0.3463, decomposed into seven per-episode risks
# with their own denominators). This constant survives only as the chemoembolization screen's own
# threshold, which is where its single caller uses it; it is NOT the line's mortality gate.
MORTALITY_CAP = 0.05   # a treatment-caused DEATH is not a grade >=3 event, so it gets its
                       # own, far stricter cap.  THIS NUMBER IS STATED, NOT DERIVED: no
                       # source sets an acceptable treatment-mortality for an adjuvant
                       # canine programme.  It is reported separately for that reason, and
                       # the conclusion below does NOT rest on it -- the grade >=3 budget,
                       # which does have a derivation, is enough to reach the same answer.


# ---------------------------------------------------------------------------
# What the record already settled about this axis, so it is not re-raised.
# ---------------------------------------------------------------------------

ALREADY_IN_THE_RECORD = (
    ("intraperitoneal pegylated liposomal doxorubicin, 14 dogs with THIS tumour",
     "did not prevent intra-abdominal recurrence; all dogs died, hepatic metastases "
     "at necropsy (Sorenmo 2007, PMID 18196746, 10.1892/06-214.1). A measured "
     "NEGATIVE for cavity delivery in the right disease, not a missing number."),
    ("pegylated liposomal reformulation, randomised, 34 dogs with THIS tumour",
     "survival equal to plain doxorubicin (Teske 2011, PMID 22077409, "
     "10.1111/j.1476-5829.2011.00266.x). Changing where a drug goes by formulation "
     "alone has already been tested here and bought nothing."),
    ("targeted radioligand (an isotope carried to the target IS a delivery route)",
     "scored in hsa_buildable.ADDING_THE_RADIOLIGAND: marrow load 0.203, takes the "
     "corner to 0.780 and the whole space to 0.964. Counted there, not again here."),
)


# ---------------------------------------------------------------------------
# Routes found on this pass, each with its canine measurement.
# ---------------------------------------------------------------------------

ROUTES = (
    {
        "route": "hepatic / selective arterial chemoembolization (DEB-TACE, TACE)",
        "systemic_sparing": "MEASURED IN DOGS: after DEB-TACE with cisplatin, drug was "
                            "NOT DETECTABLE in peripheral veins in any of 4 dogs, and only "
                            "in trace amounts after plain hepatic arterial infusion "
                            "(Nakasumi 2022, PMID 34866073, 10.1292/jvms.21-0396). So the "
                            "systemic organ load this route spends is near zero.",
        "effect_in_this_tumour": "MEASURED, n=1: carboplatin + gelfoam TACE for nasal "
                                 "hemangiosarcoma in a dog shrank the tumour, and the "
                                 "shrinkage held at 1, 3, 7 and 10 months with no "
                                 "reperfusion of the embolized vessels and no significant "
                                 "complication (Kim 2025, PMID 39906045, "
                                 "10.3389/fvets.2024.1505671). Same tumour type, different "
                                 "site, one dog.",
        "procedural_hazard": "MEASURED IN DOGS: 16 dogs, 27 DEB-TACE treatments for "
                             "non-resectable hepatic carcinoma: major complication after "
                             "3/27 (11%), treatment-induced death after 2/27 (7%); stable "
                             "disease or partial response in 85%, median survival 337 days "
                             "(Rogatko 2021, PMID 33955600, 10.1111/jvim.16109).",
        "covers": "whatever one catheterised arterial bed feeds, principally liver",
        "events": 3, "treatments": 27, "deaths": 2,
    },
    {
        "route": "intracavitary instillation (intraperitoneal / intrapleural, port)",
        "systemic_sparing": "assumed from the route, not measured in these series.",
        "effect_in_this_tumour": "MEASURED, and it is a CEILING, not a kill rate: in 12 dogs "
                                 "with carcinomatosis, sarcomatosis or mesothelioma, "
                                 "intracavitary carboplatin and/or mitoxantrone was well "
                                 "tolerated, median survival 332 days against 25 days "
                                 "untreated (Charney 2005, PMID 19754772, "
                                 "10.1111/j.1476-5810.2005.00075.x). In 34 dogs with "
                                 "mesothelioma given intracavitary chemotherapy through a "
                                 "port, response was 37% at 3 weeks falling to 24% at 15 "
                                 "weeks, with a 1-year survival of 22% (Moberg 2022, PMID "
                                 "34647420, 10.1111/vco.12777). The route controls disease "
                                 "on a surface; it does not clear it.",
        "procedural_hazard": "low: 'well tolerated' in both canine series.",
        "covers": "serosal surfaces of one body cavity",
        "events": None, "treatments": None, "deaths": None,
    },
    {
        "route": "depot or implant at the resection margin",
        "systemic_sparing": "high by construction.",
        "effect_in_this_tumour": "NOT APPLICABLE, and the reason is mechanistic, not an "
                                 "absence of data: the primary is removed whole at "
                                 "splenectomy and the spread is haematogenous. A German "
                                 "autopsy series of 321 canine angiosarcomas out of 13,869 "
                                 "autopsies reports exactly that -- blood-borne metastasis, "
                                 "very common, distributed according to which organ carried "
                                 "the primary (Geisel 1986, PMID 3764885, no DOI; German). "
                                 "There is no margin for a depot to hold.",
        "procedural_hazard": "n/a",
        "covers": "a surgical bed that is not where the disease is",
        "events": None, "treatments": None, "deaths": None,
    },
)

NON_ENGLISH_SEARCH_THIS_PASS = {
    "languages": ("English", "Japanese", "Chinese", "Korean", "German"),
    "japanese": "searched 犬 / 腹腔内投与 / 動注 / TACE / 局所徐放 against this tumour. The "
                "canine DEB-TACE pharmacokinetic work is Japanese (Yamaguchi University, "
                "Nakasumi 2022) and was found this way.",
    "korean": "searched 개 / 간동맥 화학색전술 / 복강내. THE SAME-TUMOUR TACE CASE IS KOREAN "
              "(Chungbuk National University, Kim 2025) and English-only searching on "
              "'hemangiosarcoma delivery' did not surface it.",
    "chinese": "searched 犬 血管肉瘤 / 肝动脉灌注 / 腹腔灌注化疗. Returned the same Korean and "
               "Japanese work plus the already-flagged MGMT temozolomide-resistance report; "
               "no new delivery route.",
    "german": "added because the autopsy literature on this tumour is old and German. Found "
              "Geisel 1986, which is the metastatic-pattern source quoted above.",
}


# ---------------------------------------------------------------------------
# The gate this axis actually hits: a procedural hazard, counted whole-course.
# ---------------------------------------------------------------------------

def session_cap(events: int = 3, treatments: int = 27, deaths: int = 2,
                budget: float | None = None, mortality_cap: float | None = None) -> dict:
    """How many embolization sessions fit inside the whole-course limits.

    Posterior mean of a Beta(events+1, treatments-events+1) on the per-session rate,
    then 1 - (1-rate)^n against the budget.  Same arithmetic as hsa_horizon, applied
    to a procedure instead of a drug.
    """
    # READ INSIDE THE BODY. Second instance on this line of the frozen-gate-input
    # class, found 2027-01-01 after the lymph node line reported the same defect on
    # its death cap within the hour of this line's. Rigging either limit LOOSER (the
    # informative direction, since it could only admit sessions) left the answer
    # unchanged, so a rig-and-re-run on this route's cap would have passed vacuously.
    # Nothing turns on it here -- the exposure argument fails the route anyway, as
    # this function's own text says -- but the defect is the same one.
    if budget is None:
        budget = BUDGET
    if mortality_cap is None:
        mortality_cap = MORTALITY_CAP
    major = (events + 1) / (treatments + 2)
    fatal = (deaths + 1) / (treatments + 2)
    n_major = log(1 - budget) / log(1 - major)
    n_fatal = log(1 - mortality_cap) / log(1 - fatal)
    return {
        "per_session_major_rate": round(major, 4),
        "per_session_fatal_rate": round(fatal, 4),
        "sessions_inside_the_0.33_grade3_budget": int(n_major),
        "sessions_inside_the_0.05_mortality_cap": int(n_fatal),
        "binding": "mortality" if n_fatal < n_major else "grade 3",
        "sessions_allowed": int(min(n_major, n_fatal)),
        "transfer_direction": "RULE 15. The 2 deaths (hepatic abscess with septicaemia; "
                             "cholecystitis) occurred when a large non-resectable liver "
                             "tumour was embolized. Embolizing a micrometastatic bed "
                             "devascularises less tissue, so 0.103 is a CEILING on the "
                             "adjuvant rate, not the rate itself. The direction is stated "
                             "because the number is being carried across settings.",
        "sensitivity_to_the_stated_cap": "a mortality cap of 0.104 or looser admits 1 "
                                         "session, 0.22 or looser admits 2. The exposure "
                                         "argument below fails the route at 2 sessions "
                                         "anyway, so nothing turns on where the cap is set.",
    }


ELUTION_WEEKS_PER_SESSION = 4.0   # drug-eluting beads release over weeks, not months.
                                  # Stated as a formulation property, not measured here.


def exposure_the_route_can_supply(days_required: float = 540.0) -> dict:
    """Does the allowed number of sessions supply the exposure the corner requires?

    Reported against the GRADE >=3 budget, which has a derivation, so the verdict does
    not depend on the stated mortality cap.  The mortality figures ride along.
    """
    cap = session_cap()
    sessions = cap["sessions_inside_the_0.33_grade3_budget"]
    weeks = sessions * ELUTION_WEEKS_PER_SESSION
    supplied = weeks * 7.0
    return {
        **cap,
        "sessions_scored": sessions,
        "scored_against": "the 0.33 grade >=3 budget, NOT the stated mortality cap",
        "exposure_days_supplied": supplied,
        "exposure_days_required": days_required,
        "fraction_of_requirement_met": round(supplied / days_required, 3),
        "verdict": "FAILS" if supplied < days_required else "MEETS",
    }


# ---------------------------------------------------------------------------
# Why the axis cannot close a rate-defined corner, even where it is allowed.
# ---------------------------------------------------------------------------

def corner_with_local_delivery(hepatic_only_share: float) -> dict:
    """Corner closure if a local route carries the closing agent at full dose.

    `hepatic_only_share` is the probability that the residual disease a dog carries
    after splenectomy sits entirely in one catheterisable arterial bed.  NO CANINE
    PER-SITE DISTRIBUTION WITH PERCENTAGES WAS FOUND (Geisel 1986 reports only that
    spread is haematogenous and follows the primary's organ), so this is swept, and
    it gates ONLY the size of this benefit -- no closure claim rests on it.

    Full-dose corner closure 0.962 is the stored k ~ U(1.0, 2.5) run in
    hsa_buildable.corner_with_kdm2b(540).  Only its TOXICITY half was withdrawn by
    the derived-load correction; its kill half is what a locally delivered full dose
    would give, which is why it is reused here.  BUT THAT PRIOR WAS RE-CENTRED on
    2026-12-31 to U(0.0, 2.5) and this stored run was not re-done, so 0.962 is at the
    old, optimistic prior.  It is used here only to BOUND a benefit that is rejected on
    other grounds (procedural hazard and geometry), so the conclusion does not move;
    an optimistic input making a rejected route look better is the safe direction.
    """
    full_dose = 0.962
    budget_limited = 0.780          # hsa_buildable.ADDING_THE_RADIOLIGAND
    h = hepatic_only_share
    return {
        "hepatic_only_share": h,
        "corner_cleared": round(h * full_dose + (1 - h) * budget_limited, 4),
        "gain_over_systemic_only": round(h * (full_dose - budget_limited), 4),
        "ceiling_at_h_equals_1": full_dose,
    }


WHY_THE_AXIS_CANNOT_CLOSE_THIS_CORNER = (
    "Three reasons, in order of how hard they are to argue with.",
    "1. EXPOSURE. The corner is defined by a RATE held for twelve to eighteen months. "
    "The measured canine procedural hazard caps the course at a small number of sessions, "
    "and drug-eluting beads release over weeks, so the route supplies a fraction of the "
    "exposure the requirement names. See exposure_the_route_can_supply().",
    "2. GEOMETRY. A catheter reaches one arterial bed and a cavity reaches one set of "
    "surfaces, but this tumour spreads haematogenously (Geisel 1986). Covering a "
    "compartment does not change whether the agent out-paces growth in the rest, and the "
    "corner is a statement about rate, not about burden. Cutting burden shortens the time "
    "to extinction only where the margin is already positive; inside the corner it is not.",
    "3. IT HAS BEEN TRIED HERE. Cavity delivery was tested in this disease, in 14 dogs, "
    "and did not prevent intra-abdominal recurrence (Sorenmo 2007); reformulating the drug "
    "to change where it goes was tested randomised in 34 dogs and changed nothing "
    "(Teske 2011).",
)

WHAT_THE_AXIS_DOES_BUY = (
    "It is not nothing, and it should stay in the record as a real, measured option.",
    "Near-zero systemic cost is MEASURED in dogs, not inferred: cisplatin was undetectable "
    "in peripheral blood after DEB-TACE (Nakasumi 2022). That is the only lever found so far "
    "that adds kill without spending an organ axis.",
    "Its effect on THIS tumour type is measured in a dog, once: sustained shrinkage out to "
    "ten months with no vessel reperfusion (Kim 2025). That is a stronger input than most "
    "of what is in the catalogue.",
    "So the honest placement is: a short, high-exposure hit on bulk disease in one bed, "
    "useful if a dog relapses with liver-dominant disease, scored here as a salvage option "
    "and NOT as part of the closure programme.",
)

VERDICT = (
    "The delivery axis was the unworked one and it is now worked, in five languages. It "
    "does not close the corner, and the reason is measured rather than assumed: local "
    "routes trade the systemic organ load for a procedural hazard of 3 major events and 2 "
    "deaths in 27 canine treatments, which allows two sessions inside the grade 3 budget, "
    "supplying 56 days of exposure, a tenth of the 540 days the corner requires. Even granting full dose in the bed it reaches, the corner is a rate held "
    "over a haematogenously disseminated clone, and covering one bed does not change the "
    "rate elsewhere. The corner therefore stands where the derived-load correction left "
    "it: 0.780 of the corner cleared, 0.964 of the whole space, with about one fifth of "
    "the corner open. What the axis adds to the record is a salvage option with real "
    "canine numbers behind it, and one genuinely new fact -- that there is a measured "
    "way to add kill at near-zero systemic cost, which is exactly the shape of lever the "
    "budget-bound problem needs, just not in a form that can be given for a year."
)
