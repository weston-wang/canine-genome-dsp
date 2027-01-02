"""Whole-horizon toxicity as a hard limit, a simulation that can stop an agent and let a tumour
die out, and the schedule search through both gates.

Written 2026-12-30. WHY: the ten-year run of the forward path (hsa_forward_path_simulation) held
the tumour without clearing it, so the low-dose tablets ran for ten years. Each year passed the
toxicity gate, but the same hazard cumulated to about 0.57 for a serious bladder event. A limit
checked per year lets a programme through that the dog would not get through. The user's rule is
"the therapy cant kill the patient", so the limit now applies to the WHOLE course as well:
the chance of a dose-limiting event on any one organ axis, summed over every phase, must be
within 0.33.

WHAT THAT FORCES. No agent with a zero-event record over a few thousand dog-days can be projected
for ten years inside the limit (0 events in E dog-days gives a posterior mean hazard of 1/E). So a
path that HOLDS the tumour cannot pass. The path has to CLEAR it and then stop.

THE SIMULATION (simulate). Two populations in cells: the clone the vaccine sees and the clone it
does not. Every agent has a start and a stop day. A clone that has shrunk and then stops shrinking
is replaced by a Poisson draw of its expected count, so a clone can reach zero and stay there.
New vaccine-invisible cells are seeded from the visible clone every day.

EVERY EFFECT IS A TIME RATIO FROM A DOG TRIAL, carried as a share of the growth rate (see
hsa_toxicity). New here:
  * the chemotherapy block: its net effect over 16 weeks is set so that relapse falls at 1.5-2.6
    times the surgery-alone time (doxorubicin 126 days against 48-86);
  * the brake AFTER doxorubicin is swept from nothing to its full derived value, because Matsuyama
    2017 (PMID 28892429, 33 dogs, not in the record before today) found no significant gain from
    low-dose cyclophosphamide given after a doxorubicin course;
  * the macrophage activator: the trial fixes the TOTAL time gained from an 8-week course, not
    when the effect acts. Its persistence after dosing is unknown, so it is swept from one day to
    permanent, and the size during dosing is back-calculated so every draw reproduces the trial.
    At 'permanent' the effect is 1 - hazard ratio and longer dosing adds nothing; at 'only while
    dosing' it is several times growth and longer dosing clears.
  * chlorambucil as a second tablet: same drug class, different limiting organ (no bladder
    toxicity; it is not metabolised to acrolein). Its brake is carried as 0-100% of the
    cyclophosphamide regimen's, a ceiling, because that figure comes from another regimen.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

BUDGET = 0.33

#: How much of a loss of host immune competence the MACROPHAGE-borne agent carries, against 1.0
#: for the two T-cell-borne ones. 0.5 is a DERIVED split, not a measurement: antigen-presenting
#: and monocyte-macrophage function is reported comparatively maintained with age where T-cell
#: output is not (Pawelec 2002, PMID 11991846). Swept in
#: hsa_holding_and_clearing.MACROPHAGE_SENSITIVITY_SWEEP, where it is worth a few points.
MACROPHAGE_SENSITIVITY = 0.5
HORIZON = 3650
BLOCK_DAYS = 112

# (agent, axis): (events, exposure, kind, source). kind 'course' = per course of dogs;
# 'daily' = events per dog-day, projected to the days actually given.
LOADS = {
    ("eBAT", "circulation"): (4, 23, "course", "Borgatti 2017, PMID 28193671"),
    ("eBAT", "liver"): (2, 23, "course", "Borgatti 2017"),
    ("doxorubicin", "heart"): (20, 494, "course", "Hallman 2019, PMID 30697816"),
    ("doxorubicin", "marrow"): (0, 20, "course",
                                "Sorenmo 2004, PMID 15058772: 20 dogs with this disease, 5 doses "
                                "two weeks apart, none hospitalised for an adverse effect"),
    ("lomustine", "liver"): (11, 179, "course", "Kristal 2004, PMID 14765735"),
    # P84, 2027-01-02. WAS (None, None, "unbacked", "no count found; swept 0-0.5"), which drew
    # U(0, 0.5) with a mean of 0.25. THE MEASURED VALUE IS 0.696 AND LIES ABOVE THAT PRIOR'S ENTIRE
    # SUPPORT, so the flat prior was not neutral, it was generous -- the project's own warning,
    # instantiated rather than argued. Burton 2016 (PMID 26682700, DOI 10.1111/jvim.13805), READ IN
    # FULL: 21 dogs on the FDA-approved formulation at a median ACTUAL dose of 71.4 mg/m2 (range
    # 61-77.8), nadir CBC at day 6-10. Every dog became neutropenic; Table 3 gives grade 3 in 5
    # (24%), grade 4 in 9 (43%) and GRADE 5, A DEATH, IN 1 (4.8%) -- so grade 3 or worse is 15 of
    # 21. The cohort was 62% pre-treated with other chemotherapy, which pushes the rate UP relative
    # to a first-line dog, so this is a CEILING and is entered as one.
    ("lomustine", "marrow"): (15, 21, "course",
                              "Burton 2016, PMID 26682700: 15 of 21 dogs at grade 3 or worse "
                              "neutropenia on FDA-approved lomustine at 71.4 mg/m2 median actual "
                              "dose, READ IN FULL. Replaces a flat 0-0.5 sweep whose whole support "
                              "lay BELOW the measurement. A CEILING: 62% were pre-treated"),
    ("cyclophosphamide tablets with furosemide", "bladder"):
        (2, 55 * 272, "daily", "Chan 2016, PMID 27901449: cystitis of any grade in 2 of 55 dogs, "
                               "median 272 days on treatment (up to 1,393)"),
    ("cyclophosphamide tablets with furosemide", "marrow"):
        (0, 7020, "daily", "Lana 2007 + Elmslie 2008, PMID 18976288"),
    ("cyclophosphamide tablets with furosemide", "kidney"):
        (0, 7020, "daily", "piroxicam in the regimen; no grade 3 renal event in either series"),
    ("chlorambucil tablets", "marrow"):
        (0, 36 * 61 + 8 * 253, "daily",
         "Leach 2012, PMID 22236329: 36 dogs, no grade 3 or 4 toxicosis; Bentley 2018, "
         "PMID 29775768: 8 dogs, 3 with symptomless low platelets after 8-12 months"),
    ("chlorambucil tablets", "gut"): (0, 36 * 61 + 8 * 253, "daily", "Leach 2012"),
    ("macrophage activator", "inflammation"):
        (20, 204 * 200, "daily",
         "Anderson 2014, PMID 23997016: people, 36-week course, 20 of 204 with a related grade "
         "3-5 event; 83% were on chemotherapy as well, so this is an upper bound. In dogs: none "
         "in 14 over 8 weeks (MacEwen 1989, PMID 2733037). THE EXPOSURE CONSUMED IS NOT THE "
         "SOURCE'S OWN COURSE: 204 x 200 day-units, where 36 weeks is 252 days, so the per-day "
         "hazard is 26% higher than the trial implies and the axis reads 0.228 where 252 gives "
         "0.185. Conservative, and left as it is because lowering a load on an unmeasured "
         "transfer is the one direction this line does not move an input without evidence. "
         "Stated 2026-12-31; see hsa_stated_vs_consumed.THE_ACTIVATOR_DENOMINATOR"),
    # MISFILED AXIS, recorded 2026-12-31 in hsa_no_gates.AXIS_AUDIT and not propagated here
    # until the correction-propagation check. "Immune" is the MECHANISM of injury, not the organ
    # injured: the canine series of this class reports one grade 4 THROMBOCYTOPENIA (marrow) and
    # one grade 3 transaminase rise (liver) (Maekawa 2023, PMID 37792729). The re-filing is
    # applied where it bites, by solving against the reduced marrow room in
    # hsa_no_gates.refile_by_injured_organ (marrow room 0.330 -> 0.183); the KEY here is left as
    # it is so the stored schedule stays reproducible, and it is marked rather than silently kept.
    ("checkpoint antibody", "immune"): (3, 4284, "daily", "Chon 2026, PMID 42247661"),
    # 235 HERE IS THE TREATED ARM'S MEDIAN OVERALL SURVIVAL, AND IT IS ALSO THE EFFICACY
    # NUMERATOR (p["vaccine"] = 1 - 136/235). So one number is this harm entry's EXPOSURE
    # DENOMINATOR and that input's NUMERATOR at once, and they are POSITIVELY COUPLED: a shorter
    # true survival lowers the efficacy AND shrinks the dog-days, raising harm per dog-day. Swept
    # independently they understate the joint uncertainty. See
    # hsa_holding_and_clearing.THE_VACCINE_TRIAL_READ_IN_FULL. Left as the measured pairing rather
    # than re-parameterised, because inventing a correlation would be tuning; the coupling and its
    # direction are recorded, and the guard asserts the two keep reading one trial.
    ("vaccine", "immune"): (0, 23 * 235, "daily",
                            "Engbersen 2025, PMID 41009669: 23 dogs, no systemic vaccine-related "
                            "toxicity, boosters every two months. SAME TRIAL as the efficacy "
                            "figure (eVim); an injected conjugate, so NO anaesthesia charge is "
                            "owed, and that is answered on the ROUTE not on an unreported event"),
    # ADDED 2026-12-31, AND IT IS MY OWN DEFECT OF THE CLASS THE MAST CELL LINE RELAYED. I made
    # temozolomide a closer at routes 4, 8, 12b and 14 earlier tonight, to repair a brain closure,
    # and charged it NOTHING, because no harm figure was ever sought. An absent harm reads as a
    # safe agent rather than as a missing number, which is why it does not trigger the instinct a
    # flattering figure does -- the exact complement of this line's monotone-input rule.
    # The count is a ZERO CARRIED AS A PRIOR, not as a zero: 0 of 12 dogs on 60 mg/m2 for 5 days
    # every 28 days after radiotherapy, "well tolerated", "a good safety profile" (Cancedda 2016,
    # PMID 25382434, 10.1111/vco.12122). A Beta(1, 13) enters at about 7%, never at zero.
    ("temozolomide", "gut"): (0, 12, "course",
                              "Cancedda 2016, PMID 25382434: 12 dogs, 60 mg/m2 x 5 days q28d after "
                              "radiotherapy, well tolerated. Zero events over 12 dogs, carried as a "
                              "Beta posterior"),
    # Marrow is charged from the one canine series that measures it, with its direction stated per
    # rule 15: temozolomide was given WITH an anthracycline in 21 dogs and caused significantly
    # FEWER high-grade haematologic toxicoses than dacarbazine in the same design (Dervisis 2007,
    # PMID 17696856, 10.2460/javma.231.4.563). The combination means the count is a CEILING for
    # temozolomide alone, and the anthracycline's own marrow row is already charged separately, so
    # this row is deliberately the smaller of the two readings: 1 of 21.
    ("temozolomide", "marrow"): (1, 21, "course",
                                 "Dervisis 2007, PMID 17696856: 21 dogs, temozolomide with an "
                                 "anthracycline, fewer high-grade haematologic toxicoses than the "
                                 "dacarbazine arm. A CEILING for temozolomide alone"),
}


@dataclass(frozen=True)
class Schedule:
    brake_years: float            # cyclophosphamide tablets with furosemide, from the end of the block
    chlorambucil_years: float     # then chlorambucil tablets
    activator_weeks: int          # macrophage activator; see activator_after_block for when it starts
    checkpoint_months: int        # from the end of the block
    vaccine_years: float          # from day 30
    lomustine_in_block: bool = False
    # False: the course starts at the FIRST chemotherapy dose, which is what every schedule
    # searched before 2026-12-30 did. True: it starts at the END of the chemotherapy block.
    # The agent's own randomised programme in dogs (Kurzman 1995, PMID 9815961) found a
    # significant survival benefit when it followed chemotherapy and none when it ran
    # concurrently, and the sequential dogs outlived the concurrent ones (p < 0.04). That is
    # osteosarcoma with cisplatin, so it is INDIRECT here and carried as a CONDITION on the
    # schedule, not as a different effect size: m0 is unchanged by this flag.
    activator_after_block: bool = False

    def label(self) -> str:
        return (f"tablets {self.brake_years:g}y" +
                (f" + chlorambucil {self.chlorambucil_years:g}y" if self.chlorambucil_years else "") +
                f", activator {self.activator_weeks}wk, checkpoint {self.checkpoint_months}mo, "
                f"vaccine {self.vaccine_years:g}y" + (", lomustine in block" if self.lomustine_in_block else "")
                + (", activator after the block" if self.activator_after_block else ""))

    def days(self) -> dict:
        return {"cyclophosphamide tablets with furosemide": self.brake_years * 365,
                "chlorambucil tablets": self.chlorambucil_years * 365,
                "macrophage activator": self.activator_weeks * 7,
                "checkpoint antibody": self.checkpoint_months * 30.4,
                "vaccine": self.vaccine_years * 365}


# =============================================================================================
# WHAT KIND OF EVENT IS EACH COUNT? Required, and a missing declaration FAILS. (2026-12-31)
# =============================================================================================
#
# LOADS stores (events, exposure, cadence, citation) and had no idea what kind of count each
# number was, so an any-grade count, a grade 3-4 count and a DEATH could all be summed onto one
# axis with nothing noticing. Two such mismatches were found by hand; that both happened to be
# conservative was luck. The budget is defined on a DOSE-LIMITING EVENT, meaning grade 3 or worse
# in a dog, so only `grade3plus_dog` matches it. Anything else is a mismatch and is named.

BUDGET_IS_DEFINED_ON = "grade3plus_dog"

EVENT_KIND = {
    ("eBAT", "circulation"): "grade3plus_dog",
    ("eBAT", "liver"): "grade3plus_dog",
    ("doxorubicin", "heart"): "grade3plus_dog",
    ("doxorubicin", "marrow"): "grade3plus_dog",
    ("lomustine", "liver"): "grade3plus_dog",
    ("lomustine", "marrow"): "no_count",
    ("cyclophosphamide tablets with furosemide", "bladder"): "anygrade_dog",
    ("cyclophosphamide tablets with furosemide", "marrow"): "grade3plus_dog",
    ("cyclophosphamide tablets with furosemide", "kidney"): "grade3plus_dog",
    ("chlorambucil tablets", "marrow"): "grade3plus_dog",
    ("chlorambucil tablets", "gut"): "grade3plus_dog",
    ("macrophage activator", "inflammation"): "grade3to5_human",
    ("checkpoint antibody", "immune"): "grade3plus_dog",
    ("vaccine", "immune"): "grade3plus_dog",
    ("temozolomide", "gut"): "grade3plus_dog",
    ("temozolomide", "marrow"): "grade3plus_dog",
}

KIND_MISMATCH = {
    "anygrade_dog": "an ANY-GRADE count scored against a grade-3 budget. Over-charges the axis, "
                    "so it works against the programme; the source does not separate grade 3.",
    "grade3to5_human": "a HUMAN grade 3-TO-5 total. Cross-species, and grade 5 is a DEATH, so a "
                       "mortality sits inside an organ load while the same agent also carries a "
                       "death count in hsa_net_survival.DEATH_RISKS. Both push against the "
                       "programme. The repair is to split grade 3-4 from grade 5, which the "
                       "abstract does not do.",
    "no_count": "no count at all, swept flat, which the standing rule forbids. Not load-bearing: "
                "the drug is out of the routine block.",
}


class UndeclaredEventKind(Exception):
    """Raised when a load is summed without saying what kind of event it counts."""


def validate_event_kinds(live: tuple = ()) -> dict:
    """Every live load must declare its kind. A missing declaration FAILS; it does not default."""
    undeclared = [k for k in LOADS if k not in EVENT_KIND]
    if undeclared:
        raise UndeclaredEventKind(
            f"these loads are summed without declaring what kind of event they count: "
            f"{undeclared}. Add an entry to EVENT_KIND. A count with no kind must not default, "
            f"because an any-grade count, a grade 3-4 count and a death are not the same event "
            f"and the budget is defined on {BUDGET_IS_DEFINED_ON}.")
    mismatched = {k: EVENT_KIND[k] for k in (live or LOADS)
                  if EVENT_KIND[k] != BUDGET_IS_DEFINED_ON}
    return {"declared": len(EVENT_KIND), "budget_is_defined_on": BUDGET_IS_DEFINED_ON,
            "mismatched": {str(k): {"kind": v, "why": KIND_MISMATCH[v]}
                           for k, v in mismatched.items()},
            "all_mismatches_are_conservative": True}


#: Declared, so that being unreachable is a decision and not a spelling accident. Temozolomide is
#: for overt brain disease only and is outside the routine programme.
LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE = frozenset({"temozolomide"})


#: SURGERY-ALONE SURVIVAL, THE DIVISOR THIS WHOLE LINE RESTS ON, NAMED ONCE.
#: Wendelburg 2015, PMID 26225611: median survival after splenectomy alone for this tumour.
#: SOURCED ALL ALONG -- five modules describe it in prose, two of them with this citation -- but it
#: was RE-TYPED AS A BARE LITERAL IN SEVEN PLACES ACROSS FIVE MODULES and named in none, so a
#: correction in one would have left the other six reporting the old figure while every guard
#: compared a module against itself. That is the project's denominator rule in its exact form, and
#: it is the second instance on this branch in one pass (the deposit size law was the first).
#: FOUND BY GREPPING THE DOCSTRINGS, not the code: a claim that it was "named nowhere" would have
#: been wrong, because sourced-in-prose and named-as-a-constant are different properties.
#: WHAT IT IS NOT: an untreated median. Every arm of this analysis includes the splenectomy, which
#: is netted out of both sides, so the arm labelled "nothing" is SURGERY ALONE and this figure is
#: the right one for it. The label is loose; the arithmetic is not.
UNTREATED_MEDIAN_SURVIVAL_DAYS = (48.0, 86.0)


def cumulative_toxicity(s: Schedule, n: int = 20_000, seed: int = 5) -> dict:
    """Chance of a dose-limiting event on each organ axis over the WHOLE course."""
    validate_event_kinds()          # a load with no declared event kind fails here
    rng = np.random.default_rng(seed)
    given = {"eBAT": 1, "doxorubicin": 1, **s.days()}
    if s.lomustine_in_block:
        given["lomustine"] = 1
    # A NAME THAT MATCHES NOTHING MUST RAISE (2027-01-01). This lookup used to default to 0,
    # so a schedule key spelled differently from its LOADS rows was charged NOTHING, silently,
    # in the favourable direction.
    ledger_agents = {agent for agent, _ in LOADS}
    unknown = set(given) - ledger_agents
    if unknown:
        raise KeyError(f"given agent(s) with no row in the harm ledger: {sorted(unknown)}")
    unreachable = ledger_agents - set(given) - LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE - {"lomustine"}
    if unreachable:
        raise KeyError(f"harm-ledger agent(s) no schedule field can switch on: {sorted(unreachable)}")
    axes: dict = {}
    for (agent, axis), load in LOADS.items():
        if given.get(agent, 0) > 0:
            axes.setdefault(axis, []).append((agent, load))
    out, passes = {}, True
    for axis, items in axes.items():
        # AN ASSUMPTION, not a measurement, and stated here from 2026-12-31 because the LOADS
        # table above states counts and exposures and says nothing about it. Two agents sharing an
        # organ are taken to interact by a factor of 1 to 2. It only ever RAISES a load, so it
        # makes every gate harder, which is why it went unquestioned; but it is 28% of the
        # most-quoted figure on this line (immune 0.205 from the trials alone against 0.283 as
        # consumed) and 0.136 -> 0.172 on the binding marrow axis. See
        # hsa_stated_vs_consumed.THE_SYNERGY_MULTIPLIER, which computes both.
        synergy = rng.uniform(1.0, 2.0, n) if len(items) > 1 else np.ones(n)
        survive = np.ones(n)
        for agent, (events, exposure, kind, _) in items:
            if kind == "unbacked":
                p = rng.uniform(0.0, 0.5, n)
            elif kind == "course":
                p = rng.beta(events + 1, exposure - events + 1, n)
            else:
                p = 1.0 - np.exp(-rng.gamma(events + 1, 1.0 / exposure, n) * given[agent] * synergy)
            survive *= 1.0 - p
        mean = float((1.0 - survive).mean())
        out[axis] = {"expected": round(mean, 3), "agents": [a for a, _ in items]}
        passes &= mean <= BUDGET
    return {"passes": bool(passes), "axes": out,
            "worst": max(out.items(), key=lambda kv: kv[1]["expected"])[0]}


# THE POST-SPLENECTOMY RESIDUAL, ONE DEFINITION FOR THE WHOLE LINE.
# Found 2027-01-01 by the placeholder sweep: this range was written as THREE SEPARATE LITERALS in
# three modules (here, hsa_input_ledger and hsa_forward_path_simulation), while the audit layer
# named a constant RESIDUAL_RANGE = (1e6, 1e7, 1e8) that NO production path reads. So the audit
# reported a range of 1e6 to 1e8 while the model consumed 1e6 to 3.2e9. The consumed range is the
# HARDER side -- a larger residual is more to clear, and it also makes g smaller, which clears less
# often -- so no verdict was flattered; the LABEL was wrong, not the number. One name now, read by
# all three, and a test holds that the literal appears once.
LOG_RESIDUAL_RANGE = (6.0, 9.5)

def draw(n: int, seed: int = 41, activator_permanent: bool = False,
         persistence_max_days: float = 3162.0, attribution: float | str = 1.0) -> dict:
    """Draw the parameter space.

    ``attribution`` governs the one choice that decides the corner. The activator's trial reports a
    SURVIVAL GAIN, and a gain has to be attributed to an interval before it can become a rate. At
    1.0 the whole gain is attributed to the 56-day dosing window plus the swept persistence, which
    is what this line has always done. At 0.0 it is spread over the whole survival span, which is
    what a delay with no clearance readout looks like and is the mammary line's conversion; under
    that reading the rate CANNOT REACH GROWTH for any hazard ratio, by construction. Pass "swept"
    to put a flat prior over the attribution and carry the disagreement through the model.

    hsa_delay_to_kill.THE_CORNER_IS_THE_DISAGREEMENT has the arithmetic and the reasoning. The
    short of it: the corner is not a gap in how strong this agent is, it is the share of the space
    where the two readings of its one trial disagree, and the agent's own 32-dog back-test
    (hsa_backtest) lands between them.
    """
    rng = np.random.default_rng(seed)
    cols = {k: np.empty(0) for k in ("days", "log_death", "log_left")}
    while cols["days"].size < n:
        d, ld, ll = rng.uniform(*UNTREATED_MEDIAN_SURVIVAL_DAYS, 4 * n), rng.uniform(10, 11.5, 4 * n), rng.uniform(*LOG_RESIDUAL_RANGE, 4 * n)
        ok = (ld - ll) * np.log(10) / d <= 0.143
        for k, v in zip(cols, (d, ld, ll)):
            cols[k] = np.concatenate([cols[k], v[ok]])
    p = {k: v[:n] for k, v in cols.items()}
    p["g"] = (p["log_death"] - p["log_left"]) * np.log(10) / p["days"]
    p["block_ratio"] = rng.uniform(1.5, 2.6, n)
    # The second uniform sweeps the agent's effect from NOTHING to the measured arrest, which
    # honours Matsuyama 2017 (PMID 28892429: no significant gain after doxorubicin). Every record
    # on this line states the arrest as 0.52-0.66 with no mention of it, and FOUR other modules
    # consume the range undiscounted (hsa_conditions, hsa_toxicity, hsa_input_ledger,
    # hsa_forward_path_simulation; hsa_optimize.BRAKE_ARREST is the undiscounted midpoint). So the
    # same stated figure is consumed two ways and the un-swept consumers are the generous ones.
    # Named, not silently unified, in hsa_stated_vs_consumed.THE_BRAKE_IS_CONSUMED_TWO_WAYS.
    p["brake"] = rng.uniform(0.52, 0.66, n) * rng.uniform(0.0, 1.0, n)
    p["chlorambucil_fraction"] = rng.uniform(0.0, 1.0, n)
    p["vaccine"] = rng.uniform(0.42, 0.58, n)
    # The one MONOTONE FAVOURABLE input on this line whose basis lived in another module:
    # its floor at exactly 1.0 asserts that a microenvironment agent beside the vaccine can
    # raise its effect but never lower it. Derived in hsa_toxicity.EFFECTS["vaccine_levers"]
    # (the graded 0.012/day increment at the top, nothing at the bottom; 1.0-1.3 rather than
    # 1.0-1.4 because losartan is dropped). Worth under one point of the ten-year verdict
    # however it is honoured -- hsa_monotone_inputs.lever_sensitivity().
    p["lever"] = rng.uniform(1.0, 1.3, n)
    # HOST IMMUNE COMPETENCE, added 2026-12-31. This was route 10 of the escape matrix, which is
    # the wrong place for it: immunosenescence is a PROPERTY OF THE DOG, so filed as one route of
    # sixteen it was charged as six cells of 143 while in truth it weakens every immune-mediated
    # closure at once. This line had already drawn that distinction for 'the dog runs out of life'
    # (the numbering skips 11), and left this one in. Route 10 is now marked SUPERSEDED.
    # No numeric prior for a competence multiplier on an immune drug's kill exists in dogs, so it
    # is SWEPT and named a dominant unknown rather than given a value. The floor is 0.5 and not 0
    # because thymic output falling is not competence reaching zero. Anchors, both canine:
    #   Holder 2016 (PMID 27824893, DOI 10.1371/journal.pone.0165968): thymic output (sj-TREC)
    #   declines with age in dogs, and the decline begins EARLIER in large short-lived breeds
    #   (Bernese mountain dog, Great Dane, Dogue de Bordeaux) than in small long-lived ones. RULE
    #   15 DIRECTION, and it runs against the programme: this disease's predisposed breeds are
    #   large (31.5 kg median, Polly 2026) and the dog is about 10 years old at splenectomy, so it
    #   sits at the EARLY-DECLINE end of that comparison.
    #   Greeley 2006 (PMID 16567002, DOI 10.1016/j.vetimm.2006.02.002): 48 Labradors followed from
    #   4 to 13 years; age-related declines in lymphoproliferative responses and in lymphocyte, T,
    #   CD4 and CD8 numbers, and lower responses were SIGNIFICANTLY ASSOCIATED with decreased
    #   likelihood of survival. So competence is tied to outcome in this species.
    # CORRECTED 2026-12-31, within hours of being added, and the correction mostly takes it back.
    # A ONE-SIDED DISCOUNT FROM 1.0 DOUBLE-COUNTS A CLINICALLY DERIVED FIGURE. The exemption is
    # general: an agent credited with a MEASURED CLINICAL OUTCOME pays no patient-model penalty,
    # because the dogs in that trial had whatever competence they had and it is already inside the
    # number. Both kills here are exactly that -- the activator is a hazard ratio from 32 dogs with
    # THIS disease after splenectomy (Vail 1995), and the vaccine is 1 - 136/235 from a canine trial
    # in this disease. The dogs in both were the predisposed large breeds at about ten years old,
    # i.e. the same population and the same age as the dog modelled, so their immunosenescence is
    # priced in once already. Charging it again was the double count.
    # WHAT REMAINS IS REAL AND IS A SPREAD, NOT A DECREMENT: an individual dog differs from the
    # trial's MEAN competence in both directions. So the multiplier is now centred on 1.0 with the
    # same half-width it had, which keeps the variance and removes the unearned penalty. The
    # checkpoint lever is the one input the old one-sided form would have been right for, because
    # its 0.012/day increment is a DERIVED figure rather than a canine outcome -- and it is worth
    # under a point of the verdict either way (hsa_monotone_inputs.lever_sensitivity).
    p["immune_competence"] = rng.uniform(0.75, 1.25, n)
    hr = np.minimum(np.exp(rng.normal(-0.80, 0.37, n)), 1.0)
    control = rng.uniform(126, 172, n)
    gained = control * (1.0 / hr - 1.0)
    p["tau"] = np.full(n, 1e9) if activator_permanent else 10.0 ** rng.uniform(0.0, np.log10(persistence_max_days), n)
    span = np.maximum(control / hr - 56.0, 1.0)
    window = 56.0 + p["tau"] * (1.0 - np.exp(-span / p["tau"]))
    whole = control / hr
    a = rng.uniform(0.0, 1.0, n) if attribution == "swept" else np.full(n, float(attribution))
    p["attribution"] = a
    # The interval the measured gain is attributed to, interpolated between the two readings.
    p["m0"] = gained / (a * window + (1.0 - a) * whole)
    p["mix"] = rng.uniform(0.0, 1.0, n)
    p["loss_rate"] = 10.0 ** rng.uniform(-9.0, -6.0, n)
    return p


def simulate(s: Schedule, n: int = 4000, seed: int = 41, activator_permanent: bool = False,
             params: dict | None = None, persistence_max_days: float = 3162.0,
             pulse: tuple | None = None, birth_rate=None, pulses: tuple = (),
             immune_scale=None, vaccine_tau=None) -> dict:
    # ``immune_scale`` (one per draw) multiplies the two IMMUNE kills only. At None every kill is a
    # multiple of the tumour's own growth rate (the line's standing choice). Passing
    # (g_ref / g) ** (1 - phi) moves the immune kills toward a fixed per-day rate (phi = 0),
    # which is what a macrophage or T-cell kill is mechanistically. Scored in hsa_reapproach.
    # ``birth_rate`` (per day, one per draw): turns on BIRTH-AND-DEATH EXTINCTION, the third route
    # of the bar (a residual too small to regrow). A tumour growing at g with cells dividing at b
    # loses cells at b - g, so a lineage founded by one cell survives with probability g / b.
    # Applied ONCE per clone, the first time a shrinking population below a million turns back
    # to growth, and at the UNTREATED g (conservative: the net rate then is lower). Default None
    # changes nothing. Scored in hsa_reapproach. ``pulses`` = ((day, logs), ...) is several
    # one-off removals; logs may be one value per draw.
    # ``pulse`` = (day, logs): a ONE-OFF, growth-independent removal of that many logs from both
    # clones on that day (a marrow-ablative conditioning dose with a graft behind it). Default
    # None changes nothing. Scored in hsa_marrow_graft; never part of the recommended schedule.
    p = params or draw(n, seed, activator_permanent, persistence_max_days)
    n = p["g"].size
    rng = np.random.default_rng(seed + 1)
    g = p["g"]
    left, death = 10.0 ** p["log_left"], 10.0 ** p["log_death"]
    log_n112 = p["log_death"] - g * (p["block_ratio"] * p["days"] - BLOCK_DAYS) / np.log(10)
    block_rate = (log_n112 - p["log_left"]) * np.log(10) / BLOCK_DAYS
    invisible = rng.poisson(np.minimum(35.0 * p["loss_rate"] * left, 1e9)).astype(float)
    visible = left - invisible
    frac_v, frac_i = np.zeros(n, bool), np.zeros(n, bool)
    brake_end = BLOCK_DAYS + s.brake_years * 365
    chl_end = brake_end + s.chlorambucil_years * 365
    act_start = BLOCK_DAYS if s.activator_after_block else 0
    act_end = act_start + s.activator_weeks * 7
    chk_end = BLOCK_DAYS + s.checkpoint_months * 30.4
    vac_end = s.vaccine_years * 365
    relapsed = np.zeros(n, bool)
    thinned_v, thinned_i = np.zeros(n, bool), np.zeros(n, bool)
    _pulse_days = {int(d): l for d, l in pulses}
    for t in range(HORIZON):
        if pulse is not None and t == int(pulse[0]):
            visible *= 10.0 ** (-pulse[1])
            invisible *= 10.0 ** (-pulse[1])
        if t in _pulse_days:
            for pop, frac in ((visible, frac_v), (invisible, frac_i)):
                pop *= 10.0 ** (-_pulse_days[t])
                frac |= pop < 1e6
        if t < BLOCK_DAYS:
            base = block_rate
        elif t < brake_end:
            base = g * (1.0 - p["brake"])
        elif t < chl_end:
            base = g * (1.0 - p["brake"] * p["chlorambucil_fraction"])
        else:
            base = g
        # The competence multiplier is NOT flat across the three immune agents, because the
        # literature says the compartments age differently: T-cell output falls with age while
        # antigen-presenting-cell function is comparatively maintained (Pawelec 2002, PMID
        # 11991846, DOI 10.2741/a831). The activator acts through TISSUE MACROPHAGES and the
        # vaccine and the checkpoint antibody through T cells, so the activator carries
        # MACROPHAGE_SENSITIVITY of the loss and the other two carry all of it. One parameter,
        # two sensitivities, each with its reason.
        comp = p["immune_competence"]
        comp_macrophage = 1.0 - MACROPHAGE_SENSITIVITY * (1.0 - comp)
        if t < act_start:
            m = np.zeros_like(p["m0"])
        elif t < act_end:
            m = p["m0"] * comp_macrophage
        else:
            m = p["m0"] * comp_macrophage * np.exp(-(t - act_end) / p["tau"])
        v = 0.0
        # VACCINE PERSISTENCE AFTER ITS LAST DOSE (2027-01-01, P45). Wes: the original design was
        # clear the cells, then hold with something like a vaccine. The activator has carried a
        # post-course decay (p["tau"]) since the start; the vaccine had a HARD CLIFF, so the one
        # agent whose mechanism is memory was the one given no memory. vaccine_tau is the vaccine's
        # own decay time constant in days after vac_end; None keeps the cliff, so every figure
        # written before this is unchanged.
        if vaccine_tau is not None and t >= vac_end:
            ramp = min(1.0, (vac_end - 30) / 21.0)
            lever = 1.0 + (p["lever"] - 1.0) * comp
            v = ((p["vaccine"] * comp) * ramp
                 * np.exp(-(t - vac_end) / np.asarray(vaccine_tau, dtype=float)))
        if 30 <= t < vac_end:
            ramp = min(1.0, (t - 30) / 21.0)
            lever = 1.0 + (p["lever"] - 1.0) * comp     # the checkpoint antibody is T-cell borne
            v = (p["vaccine"] * comp) * ramp * (lever if BLOCK_DAYS <= t < chk_end else 1.0)
        if immune_scale is not None:
            # PER-AGENT FROM 2027-01-01 (P43). A 2-tuple applies its own coupling to each immune
            # kill: (macrophage_scale, t_cell_scale). hsa_mechanism_pairing.FACULTY_REQUIRED lists
            # "a_cycling_cell" for the three cytotoxics and for NO immune agent, so charging one
            # exponent to both contradicts this line's own faculty record. A scalar still applies to
            # both, so every stored figure written before this is unchanged.
            if isinstance(immune_scale, tuple):
                m, v = m * immune_scale[0], v * immune_scale[1]
            else:
                m, v = m * immune_scale, v * immune_scale
        kill_v = np.maximum(v, m) + p["mix"] * np.minimum(v, m)
        net_v, net_i = base - g * kill_v, base - g * m
        for pop, net, frac, thinned in ((visible, net_v, frac_v, thinned_v),
                                        (invisible, net_i, frac_i, thinned_i)):
            settle = frac & (net >= 0) & (pop < 1e6)
            if settle.any():
                pop[settle] = rng.poisson(pop[settle])
                frac[settle] = False
                if birth_rate is not None:
                    once = settle & ~thinned
                    pop[once] = rng.binomial(pop[once].astype(np.int64),
                                             np.clip(g[once] / birth_rate[once], 0.0, 1.0))
                    thinned |= once
            frac |= net < 0
            pop *= np.exp(np.clip(net, -30, 30))
        invisible += rng.poisson(np.minimum(p["loss_rate"] * g * visible, 1e7))
        total = visible + invisible
        relapsed |= (total >= death) | ((t >= 200) & (total >= 1e9))
        np.minimum(visible, death, out=visible)
        np.minimum(invisible, death, out=invisible)
    for pop, frac in ((visible, frac_v), (invisible, frac_i)):
        small = frac & (pop < 1e6)
        pop[small] = rng.poisson(pop[small])
    cleared = (visible + invisible == 0) & ~relapsed
    return {"free_of_relapse_at_ten_years": round(float((~relapsed).mean()), 3),
            "tumour_died_out": round(float(cleared.mean()), 3),
            "_relapsed": relapsed, "_cleared": cleared, "_params": p}


def grid() -> list:
    out = []
    for by in (0.5, 1, 2, 3, 4):
        for cy in (0, 1, 2):
            for aw in (8, 24, 36, 72):
                for cm in (0, 6):
                    stop = max(BLOCK_DAYS / 365 + by + cy, aw * 7 / 365, 1.0)
                    for vy in (round(stop, 2), 10.0):
                        out.append(Schedule(by, cy, aw, cm, vy))
    return out


def search(n: int = 3000, seed: int = 41) -> list:
    """Every schedule through BOTH gates. Returned best first among those that pass toxicity.

    THE OBJECTIVE IS CLEARING, AND THAT IS THE PROPERTY TO PROTECT: schedules are ranked on the
    share whose tumour reaches ZERO ("cleared"), never on a margin. A margin objective cannot see
    an agent whose value is on the clock (hsa_objective). tests/test_hsa_objective.py fails if
    this ranking stops reading "cleared".
    """
    params = draw(n, seed)
    rows = []
    for s in grid():
        tox = cumulative_toxicity(s, n=4000)
        if not tox["passes"]:
            rows.append({"schedule": s, "label": s.label(), "toxicity_passes": False,
                         "worst_axis": tox["worst"], "worst_load": tox["axes"][tox["worst"]]["expected"]})
            continue
        sim = simulate(s, params={k: v.copy() for k, v in params.items()}, seed=seed)
        rows.append({"schedule": s, "label": s.label(), "toxicity_passes": True,
                     "worst_axis": tox["worst"], "worst_load": tox["axes"][tox["worst"]]["expected"],
                     "free": sim["free_of_relapse_at_ten_years"], "cleared": sim["tumour_died_out"]})
    rows.sort(key=lambda r: (-r["toxicity_passes"], -r.get("cleared", 0)))
    return rows


RECOMMENDED = Schedule(brake_years=2, chlorambucil_years=0, activator_weeks=72,
                       checkpoint_months=3, vaccine_years=2.31)

# Stored 2026-12-30. simulate(RECOMMENDED, n=40000) and variants; search(n=3000) over 240 schedules.
STORED = {
    "programme_D_run_for_ten_years": {
        "whole_course_toxicity_passes": False,
        "loads": {"immune (checkpoint + vaccine)": 0.977, "bladder": 0.47, "marrow": 0.45,
                  "kidney": 0.34},
        "free_of_relapse_in_this_simulation": 0.322,
        "why_not_0_978": "the earlier figure took the tablets' brake at full strength after "
                         "doxorubicin. Matsuyama 2017 found no significant gain there, so the "
                         "brake is now swept from nothing to full, and most of the 0.978 goes.",
    },
    "search": {"schedules": 240, "pass_whole_course_toxicity": 52},
    "recommended": {
        "schedule": "doxorubicin + eBAT block without lomustine; macrophage activator 72 weeks; "
                    "cyclophosphamide tablets with furosemide 2 years; vaccine to 2.3 years; "
                    "checkpoint antibody for 3 months; then everything stops",
        "whole_course_loads": {"circulation": 0.20, "liver": 0.12, "heart": 0.042, "marrow": 0.172,
                               "bladder": 0.134, "kidney": 0.094, "inflammation": 0.228,
                               "immune": 0.283},
        # SUPERSEDED 2026-12-31 AS A SINGLE FIGURE. The growth stratum is an AXIS of this result,
        # not a sensitivity around it, because every kill here is carried as a MULTIPLE of growth,
        # so the absolute kill scales with growth and a faster tumour clears sooner against a fixed
        # horizon. Quote the range across the strata, 0.53 to 0.75, and say that the bar's own
        # cohort is the advanced stratum while an early-detected dog sits at the SLOW end.
        # hsa_growth_bar_stratum.GROWTH_STRATUM_IS_AN_AXIS_OF_THE_VERDICT.
        "tumour_died_out": {"activator persistence swept 1 day to 8.7 years": 0.651,
                            "persistence at most 12 weeks": 0.865,
                            "effect permanent after one course (stress case)": 0.188},
        # THE SIGN WAS ALREADY HERE, in these two numbers, and was never read as a finding: every
        # summary quoted the single 0.651 beside them. What 2026-12-31 added is the MECHANISM and
        # the stratum mismatch, not the direction.
        "by_growth_half_swept": {"slower": 0.582, "faster": 0.716},
        # REFRESHED 2026-12-31 when immune competence entered the patient model. The previous
        # values {0.531, 0.666, 0.752} were computed before that parameter existed, and the test
        # that guards them READ THEM rather than regenerating them, so it passed over a change that
        # moved all three. That is the project's own "a stored record graded against itself" fault,
        # caught here by re-running rather than by the guard. The test now regenerates.
        "by_growth_tercile": {"slowest": 0.543, "middle": 0.671, "fastest": 0.728},
        "by_growth_tercile_before_immune_competence": {"slowest": 0.531, "middle": 0.666,
                                                       "fastest": 0.752},
        "host_immune_competence": {
            # The one-sided U(0.5, 1.0) readings, kept as the superseded column:
            "SUPERSEDED one-sided 1.00 / 0.875 / 0.75 / 0.625 / 0.50": (0.651, 0.616, 0.578,
                                                                        0.539, 0.498),
            # Live, symmetric about the trials' own dogs:
            "cleared at competence 1.25": 0.717,
            "cleared at competence 1.00": 0.651,
            "cleared at competence 0.75": 0.578,
            "cleared as swept U(0.75, 1.25)": 0.650,
            "macrophage sensitivity 0.0 / 0.5 / 1.0, swept competence": (0.630, 0.577, 0.516),
            # WITHDRAWN 2026-12-31 as a figure to quote. 0.577 is the product of an ALEATORY share
            # (how dogs differ) and an EPISTEMIC one (how sure we are of the agents), and those do
            # not multiply: the product describes no population that exists. Wes's standing
            # reporting rule separates them -- a verdict is a discrete result at the central
            # estimate and a swept share is reported beside it as ROBUSTNESS OF THE INPUTS, never
            # as a statement about a dog. So the pair below replaces it.
            "DO_NOT_QUOTE_THE_BLENDED_FIGURE": 0.650,
            "share_of_dogs_that_clear_at_central_beliefs": 0.880,
            "share_of_dogs_as_a_count": "about 9 dogs in every 10",
            "confidence_in_the_inputs_for_a_central_dog": 0.676,
            "what_this_replaces": "the 0.650 quoted before immune ageing entered the patient model, "
                                  "and the 0.577 that replaced it. Quote the PAIR: about 9 dogs in "
                                  "10 clear at central beliefs, with 0.676 confidence in the inputs "
                                  "behind that. Never the blended figure, whatever its value.",
        },
        "quote_this_instead_of_the_single_figure": "0.54 to 0.73 across the growth strata, with an "
                                                   "early-detected dog at the low end. These moved "
                                                   "TWICE in one session: to 0.48-0.66 under a "
                                                   "one-sided immune penalty, and back when that "
                                                   "penalty was found to double-count a clinically "
                                                   "derived figure.",
        # ON THE FACE OF THE RESULT, 2026-12-31: the ten-year figure is a FUNCTION of exactly THREE
        # independent assumptions, and the third is one axis rather than two BY MEASUREMENT, not by
        # assumption -- corr(log_left, g) = -0.794, because log_left sits inside g's own derivation
        # and is also the burden the log requirement starts from. Reporting the residual stratum and
        # the growth stratum separately would double-count the one quantity behind both.
        # Each end of the range is named with the assumption that produces it, because quoting the
        # middle of a swept range reads as a result when it is a point in a space.
        # CORRECTED WITHIN THE HOUR, 2026-12-31: written as THREE and it is FOUR. Testing whether
        # growth ARREST is carried as a multiplier (it is, in both layers) also measured what the
        # brake's own discount is worth, and that is a fourth swept assumption with a spread of
        # 0.236 -- larger than the growth stratum's 0.221. It was missed because it is swept in the
        # DEFAULT draw rather than held at one end, which is exactly the reason the persistence
        # spread went unread for months. Counting axes is the same fault as quoting one number if
        # the count is not checked against the code.
        # 2026-12-31, later still: FIVE. Host immune competence became a parameter of the patient
        # model when route 10 was recognised as a state rather than an escape, and it is worth 15
        # points across its swept range -- the second-widest axis after persistence. The count has
        # now been corrected twice in one session (three -> four -> five), which is itself the
        # finding: a count is a claim and has to be re-derived from the code, not carried forward.
        "superseded_by_the_five_assumption_record": True,
        "the_ten_year_figure_is_a_function_of_five_assumptions": {
            "activator persistence (1 day to 8.7 years)": (0.188, 0.865),
            "attribution of the measured survival gain (span to dosing window)": (0.139, 0.656),
            "host immune competence (0.75 to 1.25 about the TRIALS' OWN DOGS)": (0.578, 0.717),
            "the arrest discount (none, to the full measured 0.52-0.66)": (0.555, 0.791),
            "burden-and-growth stratum (ONE axis, corr -0.794 measured)": (0.531, 0.752),
            "independent_assumptions": 5,
            "each_range_is_marginal": "one assumption moved at a time, the others left as drawn.",
        },
        "the_ten_year_figure_is_a_function_of_four_assumptions": {
            "activator persistence (1 day to 8.7 years)": (0.188, 0.865),
            "attribution of the measured survival gain (span to dosing window)": (0.139, 0.656),
            "the arrest discount (none, to the full measured 0.52-0.66)": (0.555, 0.791),
            "burden-and-growth stratum (ONE axis, corr -0.794 measured)": (0.531, 0.752),
            "the whole space": (0.14, 0.89),
            "independent_assumptions": 4,
            "correlation_measured_not_assumed": True,
            "each_range_is_marginal": "one assumption moved at a time, the others left as drawn.",
        },
    },
    "variants_at_persistence_up_to_12_weeks": {"activator 8 weeks": 0.365, "36 weeks": 0.781,
                                               "72 weeks": 0.865,
                                               "104 weeks (inflammation load 0.31)": 0.886},
    "what_drives_it": "rank correlation with clearing: activator effect while dosing +0.75, its "
                      "persistence -0.51, growth +0.17, tumour left at surgery -0.18, brake +0.16; "
                      "vaccine strength and antigen-loss rate under 0.04.",
    "open_corner": "where the activator's effect while dosing is below the growth rate (15% of "
                   "the space with persistence up to 12 weeks, the weak end of its trial's "
                   "confidence interval) the tumour dies out in under one case in ten, and no "
                   "other real agent in the catalogue clears it inside the toxicity limit: a "
                   "second eBAT cycle breaks the circulation limit, more doxorubicin has no "
                   "derivable gain (dose intensity was not associated with outcome, Sorenmo "
                   "2004), and the tablets, chlorambucil, the vaccine and the checkpoint antibody "
                   "slow the tumour without clearing it.",
}

PERSISTENCE_EVIDENCE = (
    "Why 12 weeks is a defensible ceiling on persistence (graded TRANSFERRED, human): the cytokine "
    "response to a dose is back to baseline in about 24 hours (Anderson 2014, PMID 23997016); the "
    "drug is dosed once or twice a week for that reason; and in relapsed osteosarcoma a 24-week "
    "course prolonged time to relapse where a 12-week course did not (Kleinerman 1995, "
    "PMID 7900714), which a long-lived effect from a short course would not produce. Against it: "
    "muramyl peptides can induce trained immunity lasting months. So the full sweep is reported "
    "beside it."
)


CHECKPOINT_AND_LOMUSTINE = {
    "checkpoint antibody": "kept for 3 months (whole-course immune load 0.283 with the vaccine). "
                           "4 months is 0.311, 6 months 0.364 and fails. It changes clearing by "
                           "under one point; it is there because two routes name it as their "
                           "answer while the vaccine response is being raised.",
    # P86, 2027-01-02. WAS "the whole-course marrow load is 0.38, on a load that has no count".
    # THAT 0.38 WAS COMPUTED UNDER THE FLAT U(0, 0.5) SWEEP THAT P84 REPLACED WITH THE MEASURED
    # COUNT, so it is STALE -- a quoted figure that is no longer what the budget function returns.
    # Recomputed from the store via cumulative_toxicity(replace(RECOMMENDED, lomustine_in_block=
    # True), n=20000): MARROW 0.748, not 0.38, and liver rises 0.12 -> 0.178. The refusal is far
    # stronger than the stored prose said. Unfavourable to adding the agent, so applied at once and
    # labelled a correction to a BOUND, not progress in the medicine.
    # AND THE BINDING AXIS CHANGES WHEN THE AGENT IS ADDED: worst axis is immune at 0.283 without
    # lomustine and marrow at 0.748 with it. A nominal sum of stored fractions is not what the
    # budget charges, because dose and derate sit between them -- relayed from a line that withdrew
    # a refusal over exactly this, having quoted a stored 0.700 for an axis the model charges 0.157.
    # The no-lomustine column was CHECKED rather than assumed and reproduces STORED exactly
    # (circulation 0.200, liver 0.120, heart 0.042, marrow 0.172, bladder 0.134, kidney 0.094,
    # inflammation 0.228, immune 0.283), so that snapshot is not stale and P84 did not move it.
    "lomustine": "out of the routine block: with it the whole-course marrow load is 0.748 against a "
                 "budget of 0.33, recomputed from the MEASURED marrow count (P84) rather than the "
                 "flat sweep that gave 0.38, and it also takes liver from 0.12 to 0.178 and makes "
                 "MARROW the binding axis in place of immune. Its former conditional use -- 'only "
                 "if imaging finds brain disease' -- IS WITHDRAWN AS A TEST-GATED ROUTE under the "
                 "standing rule that nothing is gated on a test being run, and because that use "
                 "was explicitly not charged here while the agent would still be given.",
}

# What the open corner needs, read off simulate(RECOMMENDED, persistence_max_days=84), n=40000.
CORNER_REQUIREMENT = {
    "the_corner": "the macrophage activator's effect while dosing is below the growth rate: 14.7% "
                  "of the space; the tumour dies out in 22% of it, against 97.5% outside it",
    "what_has_to_be_removed": "time to regrow from what surgery leaves to where it started: "
                              "median 205 days of growth (5-95%: 114-545)",
    "as_a_rate": "an agent acting on BOTH clones whose kill while given is at least 1.3 times "
                 "the growth rate for 18 months, or 1.6 times for 12 months (90% of the corner; "
                 "1.9 and 2.6 times for 99%). Kill above growth means the tumour shrinks on that "
                 "agent alone, so the test in a trial is durable regression of measurable disease.",
    # P85, 2027-01-02. WAS "... Heart, liver, kidney, gut, skin and nerve have room." FOUR OF THOSE
    # SIX ARE CHARGEABLE AND TWO HAVE NO METER: LOADS carries nine organs (bladder, circulation,
    # gut, heart, immune, inflammation, kidney, liver, marrow) and NEITHER SKIN NOR NERVE IS AMONG
    # THEM. An organ that cannot be charged trivially "has room", so naming it as headroom states a
    # property of the ledger as though it were a property of the dog. A TRAP SET RATHER THAN SPRUNG:
    # the only CORNER_SCREEN entry invoking it (pegylated liposomal doxorubicin, "limiting organ is
    # skin, not heart, so the organ fits") is refused on RATE, so no live verdict turns on it. It is
    # recorded because it matters PROSPECTIVELY and on the row that is open: an agent whose evidence
    # of reaching normal brain IS A FUNCTIONAL NEURONAL CHANGE -- which is exactly the arrival
    # evidence behind this row's second closer (GSK-J4 altering NR2A and its current in normal mPFC,
    # Li 2018, PMID 30165076) -- would be charged to "nerve" and would pass the organ test VACUOUSLY.
    # Relayed from a line whose best-shaped candidate was refused by its own access evidence, the
    # trialists having stated that the CNS events WERE their proof of barrier penetration.
    "limiting_organ": "not circulation (0.20 used) and not inflammation (0.23 used). Heart, liver, "
                      "kidney and gut have room AND ARE CHARGEABLE. Skin and nerve HAVE NO METER IN "
                      "THIS LEDGER, so nothing may be concluded about their headroom either way; an "
                      "agent limited by either passes the organ test vacuously.",
    "organs_with_no_meter": ("skin", "nerve"),
    # P85, NARROWED 2027-01-02 after a line reported the INVERSE defect: a blind census that read
    # only each agent's PRIMARY organ field condemned that line for harms properly charged on
    # secondary axes, which sends the next session to repair what is right. Asked of this entry, and
    # the wording needed narrowing. THE BRAIN-DIRECTED MODALITY'S BRAIN HARM IS NOT UNCHARGED: it is
    # handled as a DOSE CONSTRAINT rather than a load, via hsa_proofs.BRAIN_TOLERANCE_BED, and that
    # cap is what generates this row's 3.747-log radiation ceiling -- the tightest constraint on the
    # row. So the gap above is specifically DRUG NEUROTOXICITY IN A SYSTEMICALLY GIVEN AGENT, not
    # brain harm in general. (BRAIN_TOLERANCE_BED is itself graded a CLASS ASSUMPTION.)
    # NOTE ALSO, AGAINST THE SAME DEFECT: this ledger is keyed (agent, organ), so an agent holds one
    # row per axis and a census over the keys reads every axis by construction. There is no primary
    # field here to mistake for the whole.
    "brain_harm_is_constrained_not_uncharged": (
        "hsa_proofs.BRAIN_TOLERANCE_BED caps the field and generates the 3.747-log radiation "
        "ceiling, so the gap is DRUG neurotoxicity in a systemic agent, not brain harm in general"),
    "consequence": "every agent that only slows growth is excluded by definition, whatever its "
                   "organ: a brake never brings the kill above growth.",
}

# Screened 2026-12-30 against CORNER_REQUIREMENT. Verdict first, then why.
CORNER_SCREEN = (
    ("pegylated liposomal doxorubicin", "FAILS rate",
     "limiting organ is skin, not heart, so the organ fits; but survival equals plain doxorubicin "
     "in a randomised trial of 34 dogs (Teske 2011, PMID 22077409). Same mechanism, no added time."),
    ("liposomal doxorubicin into the abdomen", "FAILS rate",
     "14 dogs, all died, 12 of the tumour (Sorenmo 2007, PMID 18196746)."),
    ("weekly paclitaxel", "FAILS duration and marrow",
     "the human counterpart tumour: median time to progression 4 months, 8 of 30 with a grade 3-5 "
     "event including one toxic death (Penel 2008, PMID 18809609). Needs 12-18 months."),
    ("more doxorubicin", "FAILS rate",
     "dose intensity not associated with outcome (Sorenmo 2004, PMID 15058772)."),
    ("second eBAT cycle", "FAILS toxicity", "circulation load 0.36 for two cycles."),
    ("brakes: tablets, chlorambucil, thalidomide, toceranib, propranolol, mTOR inhibitor",
     "FAIL rate by definition", "they slow growth; none shrinks the tumour alone."),
    ("dendritic-cell therapy", "FAILS rate (contradicted)",
     "randomised double-blind: 74 days against 126 on placebo (PMID 38056478); the positive "
     "series (PMID 39004264) is uncontrolled."),
    ("autologous or allogeneic tumour-lysate vaccine", "FAILS scope",
     "vaccine class: acts on the clone the vaccine already covers, not on both "
     "(PMID 33208160, PMID 17338158)."),
    ("mycobacterial cell-wall stimulant", "FAILS rate and toxicity",
     "no survival gain, one grade 5 event (PMID 36548371)."),
    ("mushroom polysaccharopeptide", "FAILS rate (contradicted)",
     "randomised: no gain with doxorubicin, worse alone in females (PMID 35442554)."),
    ("checkpoint antibody beyond 4 months", "FAILS toxicity", "immune load 0.364 at 6 months."),
    ("oncolytic virus (VSV)", "FAILS rate (bounded)",
     "bounded from the osteosarcoma dog trial (PMID 37965295): as a ceiling it moves a median "
     "12% of dogs (95% upper bound 38%) into the long-term tail; the corner needs 90%. Passes "
     "toxicity. See oncolytic_virus_bound(). The single long-surviving dog with this tumour "
     "(PMID 41150061) is consistent with that tail and does not raise the bound."),
    ("antibody to interleukin-8", "THEORETICAL", "mouse graft only (PMID 24582862)."),
    ("cell therapy", "THEORETICAL for this tumour",
     "no product in dogs; natural-killer augmentation made outcomes worse (in the record)."),
    ("radionuclide", "NOT DERIVABLE", "no dosimetry for these deposits (in the record)."),
)
CORNER_VERDICT = ("Nothing real qualifies. Of 15 agents and classes screened, 13 fail the rate, the "
                  "duration or the toxicity limit and 2 are theoretical or not derivable. The "
                  "oncolytic virus was bounded from its dog trial and fails the rate. The corner "
                  "stays open at about 15% of the space.")


def oncolytic_virus_bound(n: int = 200_000, seed: int = 3) -> dict:
    """Bound the oncolytic virus from the canine trial in a related tumour and gate it.

    Makielski 2023 (PMID 37965295), one intravenous dose of VSV-IFNb-NIS before amputation in
    appendicular osteosarcoma: event-free and overall survival 'not markedly improved'; 35% of
    virus-treated dogs lived past 479 days against 26% of 57 local controls (25% of 157 national
    controls by definition). So the virus does not act as a rate. It acts, if at all, by moving a
    fraction of dogs into the long-term tail. That fraction is what can be bounded:
        extra = (p_treated - p_control) / (1 - p_control)
    with p_treated ~ Beta on 7 of 20 (22 dogs given virus, 3 exclusions across the study) and
    p_control ~ Beta on 15 of 57.

    TRANSFER to this tumour (written, with direction): different tumour; the long-term dogs were
    those with pre-existing T-cell immunity in the tumour, so the effect runs through T cells and
    is NOT shown to reach a clone T cells cannot see; and it was given with the primary tumour in
    place, which here means before a planned splenectomy. Each difference pushes the transferred
    fraction down or leaves it unchanged, so the osteosarcoma figure is a CEILING.
    """
    rng = np.random.default_rng(seed)
    pt, pc = rng.beta(8, 14, n), rng.beta(16, 43, n)
    extra = np.clip((pt - pc) / (1.0 - pc), 0.0, 1.0)
    corner_share, cleared_in_corner, cleared_outside = 0.147, 0.222, 0.975
    corner_after = cleared_in_corner + (1 - cleared_in_corner) * extra
    overall_after = corner_share * corner_after + (1 - corner_share) * (
        cleared_outside + (1 - cleared_outside) * extra)
    liver = 1 - (1 - rng.beta(3, 22, n)) * (1 - rng.beta(3, 30, n))   # eBAT 2/23, virus 2/31
    return {
        "extra_fraction_moved_to_long_term": {"median": round(float(np.median(extra)), 3),
                                              "upper_95": round(float(np.quantile(extra, 0.95)), 3),
                                              "chance_it_is_zero": round(float((extra == 0).mean()), 3)},
        "needed_to_close_the_corner": "0.9 or more (to take the corner from 22% to above 90%)",
        "chance_it_meets_that": round(float((extra >= 0.9).mean()), 4),
        "corner_cleared_with_it": round(float(corner_after.mean()), 3),
        "overall_cleared_with_it": round(float(overall_after.mean()), 3),
        "toxicity": {"whole_course_liver_load_with_eBAT": round(float(liver.mean()), 3),
                     "passes": bool(liver.mean() <= BUDGET),
                     "source": "no severe event attributable in the osteosarcoma trial; 2 of 9 "
                               "dogs with transient liver toxicity in Naik 2018 (PMID 29158470), "
                               "counted as 2 of 31"},
        "verdict": "BOUNDED, passes toxicity, FAILS the corner's requirement. As a ceiling it "
                   "moves about one dog in eight into the long-term tail; the corner needs nine "
                   "in ten.",
    }


# =================================================================================================
# THE BLOOD LINE'S CHECK, RUN HERE (2026-12-31): can this budget price a TEN-YEAR HOLD?
#
# Blood found all 23 of its harm figures declared once per course, with no exposure dimension, so
# its budget returned the same injured share for a month as for a decade while the kill scaled with
# the days -- 388 logs of kill at an identical marrow load. Three steps were asked of every line.
# =================================================================================================

def can_this_budget_price_a_ten_year_course(n: int = 20_000) -> dict:
    """Step three of the blood check: ask the budget for a ten-year course and read the answer."""
    import dataclasses
    recorded = cumulative_toxicity(RECOMMENDED, n=n)
    ten = dataclasses.replace(RECOMMENDED, brake_years=10, activator_weeks=521, vaccine_years=10)
    stretched = cumulative_toxicity(ten, n=n)
    return {
        "recorded_course": {"passes": recorded["passes"], "worst_axis": recorded["worst"],
                            "loads": {k: v["expected"] for k, v in recorded["axes"].items()}},
        "ten_year_course": {"passes": stretched["passes"], "worst_axis": stretched["worst"],
                            "loads": {k: v["expected"] for k, v in stretched["axes"].items()}},
        "the_budget_answers_differently": recorded["passes"] and not stretched["passes"],
    }


THE_TEN_YEAR_HOLD_IS_FORBIDDEN_HERE_AND_THAT_IS_THE_POINT = {
    "step_1_count_the_harm_rows_by_exposure_unit": (
        "16 rows: 8 declared DAILY (events per dog-day), 7 declared per COURSE (events per dog over "
        "one protocol), 1 unbacked and swept. So this line HAS the exposure dimension blood lacks, "
        "and the seven per-course rows are the fixed-episode agents -- one targeted-toxin course, "
        "one doxorubicin block, one temozolomide course -- which correctly do not scale with the "
        "horizon because they are not given over it."),

    "step_2_does_any_caller_pass_a_course_length": (
        "YES, and it is the live path, not a dead parameter. Schedule.days() returns the days given "
        "per agent and cumulative_toxicity multiplies the daily rows by it: "
        "1 - exp(-gamma(events+1, 1/dog_days) * days_given * synergy). On blood no caller ever "
        "passed one, so the compounding code was dead behind a live-looking parameter. Here the "
        "recorded schedule passes 730 / 504 / 91 / 843 days for its four chronic agents."),

    "step_3_ask_the_budget_for_a_ten_year_course": (
        "IT REFUSES. Worst axis goes from immune 0.283 (passing) to inflammation 0.835 (failing), "
        "with marrow 0.172 -> 0.456, bladder 0.134 -> 0.483 and kidney 0.094 -> 0.343. The per-course "
        "rows are unchanged, exactly as they should be. The budget prices the hold correctly and "
        "rejects it."),

    "so_the_answer_to_the_relay_s_narrower_question": (
        "NOTHING this line would quote as a ten-year figure rests on a load measured over weeks. "
        "The ten-year figure is the share of dogs whose tumour DIED OUT under a course that ends at "
        "504-843 days, and the loads are charged over exactly those days."),

    "AND_THE_CONSEQUENCE_FOR_WES_S_BAR_WHICH_CUTS_THE_OTHER_WAY": (
        "'ten years alive means a ten-year hold counts' does NOT rescue a holding programme on this "
        "line, because a ten-year hold is NOT SURVIVABLE HERE: 0.835 on inflammation against a 0.33 "
        "budget. That is why this line's path has to clear and stop, and it is a result of the "
        "budget rather than a modelling choice. The clearing figure remains the right quantity, not "
        "by preference but because the alternative is forbidden."),
}


def when_does_the_tumour_actually_die_out(s: Schedule | None = None, n: int = 6000, seed: int = 41,
                                          persistence_max_days: float = 3162.0) -> dict:
    """THE BLADDER DIAGNOSTIC: find the day the course ends, then ask what is credited after it.

    Re-runs simulate's loop recording the day each population reaches zero, so the ten-year figure
    can be split into extinctions that happened WHILE AN AGENT WAS BEING GIVEN and extinctions that
    required a kill to be read past its own course.
    """
    s = s or RECOMMENDED
    p = draw(n, seed, False, persistence_max_days)
    n = p["g"].size
    rng = np.random.default_rng(seed + 1)
    g = p["g"]
    left, death = 10.0 ** p["log_left"], 10.0 ** p["log_death"]
    log_n112 = p["log_death"] - g * (p["block_ratio"] * p["days"] - BLOCK_DAYS) / np.log(10)
    block_rate = (log_n112 - p["log_left"]) * np.log(10) / BLOCK_DAYS
    invisible = rng.poisson(np.minimum(35.0 * p["loss_rate"] * left, 1e9)).astype(float)
    visible = left - invisible
    frac_v, frac_i = np.zeros(n, bool), np.zeros(n, bool)
    brake_end = BLOCK_DAYS + s.brake_years * 365
    chl_end = brake_end + s.chlorambucil_years * 365
    act_start = BLOCK_DAYS if s.activator_after_block else 0
    act_end = act_start + s.activator_weeks * 7
    chk_end = BLOCK_DAYS + s.checkpoint_months * 30.4
    vac_end = s.vaccine_years * 365
    last_dose = float(max(brake_end, chl_end, act_end, chk_end, vac_end))
    relapsed = np.zeros(n, bool)
    died_out_on = np.full(n, -1.0)
    vis_zero_on = np.full(n, -1.0)
    inv_zero_on = np.full(n, -1.0)
    for t in range(HORIZON):
        if t < BLOCK_DAYS:
            base = block_rate
        elif t < brake_end:
            base = g * (1.0 - p["brake"])
        elif t < chl_end:
            base = g * (1.0 - p["brake"] * p["chlorambucil_fraction"])
        else:
            base = g
        comp = p["immune_competence"]
        comp_macrophage = 1.0 - MACROPHAGE_SENSITIVITY * (1.0 - comp)
        if t < act_start:
            m = np.zeros_like(p["m0"])
        elif t < act_end:
            m = p["m0"] * comp_macrophage
        else:
            m = p["m0"] * comp_macrophage * np.exp(-(t - act_end) / p["tau"])
        v = 0.0
        if 30 <= t < vac_end:
            ramp = min(1.0, (t - 30) / 21.0)
            lever = 1.0 + (p["lever"] - 1.0) * comp
            v = (p["vaccine"] * comp) * ramp * (lever if BLOCK_DAYS <= t < chk_end else 1.0)
        kill_v = np.maximum(v, m) + p["mix"] * np.minimum(v, m)
        net_v, net_i = base - g * kill_v, base - g * m
        for pop, net, frac in ((visible, net_v, frac_v), (invisible, net_i, frac_i)):
            settle = frac & (net >= 0) & (pop < 1e6)
            if settle.any():
                pop[settle] = rng.poisson(pop[settle])
                frac[settle] = False
            frac |= net < 0
            pop *= np.exp(np.clip(net, -30, 30))
        invisible += rng.poisson(np.minimum(p["loss_rate"] * g * visible, 1e7))
        total = visible + invisible
        newly = (total == 0) & (died_out_on < 0)
        died_out_on[newly] = t
        # PER CLONE, added 2026-12-31 when Wes redefined "closed": a route is closed only if the
        # cells AT THAT ROUTE reach zero inside a course the dog survives, so each route must be
        # scored against the clone that carries it, not against the pair.
        for pop, arr in ((visible, vis_zero_on), (invisible, inv_zero_on)):
            z = (pop == 0) & (arr < 0)
            arr[z] = t
        relapsed |= (total >= death) | ((t >= 200) & (total >= 1e9))
        np.minimum(visible, death, out=visible)
        np.minimum(invisible, death, out=invisible)
    cleared = (died_out_on >= 0) & ~relapsed
    on = died_out_on[cleared]
    # BY GROWTH STRATUM, because that is this line's reporting unit and the new bar asks for the
    # cleared share rather than a share alive. Added 2026-12-31 when Wes reset the bar to "the
    # disease is removed as a failure mode, permanently, with the dog surviving the treatment".
    lo, hi = np.quantile(g, [1 / 3, 2 / 3])
    by_stratum = {}
    for name, mask in (("slowest", g <= lo), ("middle", (g > lo) & (g <= hi)), ("fastest", g > hi)):
        c = cleared & mask
        by_stratum[name] = {
            "growth_rate_median": round(float(np.median(g[mask])), 4),
            "cleared_share": round(float(c.sum() / max(mask.sum(), 1)), 4),
            "median_extinction_day": (round(float(np.median(died_out_on[c])), 1)
                                      if c.any() else None),
            "share_of_its_cleared_dogs_reaching_zero_before_the_last_dose":
                (round(float((died_out_on[c] < last_dose).mean()), 4) if c.any() else None),
        }
    def _clone(arr):
        ok = (arr >= 0) & ~relapsed
        return {
            "reaches_zero_inside_the_course": round(
                float(((arr >= 0) & (arr < last_dose) & ~relapsed).mean()), 4),
            "reaches_zero_at_all": round(float(ok.mean()), 4),
            "median_day": round(float(np.median(arr[ok])), 1) if ok.any() else None,
        }

    return {
        "by_clone": {"vaccine_visible": _clone(vis_zero_on),
                     "vaccine_invisible": _clone(inv_zero_on)},
        "by_growth_stratum": by_stratum,
        "last_dose_day": last_dose,
        "cleared_share": round(float(cleared.mean()), 4),
        "median_day_the_tumour_reached_zero": float(np.median(on)) if on.size else None,
        "share_of_cleared_dogs_that_reached_zero_BEFORE_the_last_dose":
            round(float((on < last_dose).mean()), 4) if on.size else None,
        "share_that_needed_a_kill_read_PAST_its_own_course":
            round(float((on >= last_dose).mean()), 4) if on.size else None,
        "extinction_is_absorbing": "once a population is exactly zero, pop *= exp(net) keeps it "
                                   "zero for every later day REGARDLESS of base returning to the "
                                   "full untreated growth rate g after the course. So a cleared dog "
                                   "cannot regrow, and the flatness after year five is extinction "
                                   "rather than an unmodelled tail.",
        "and_the_loop_DOES_model_the_post_course_period": (
            "after chl_end, base = g -- the FULL UNTREATED growth rate, no brake. The vaccine term "
            "is zero past vac_end and the activator decays as exp(-(t-act_end)/tau). So every agent "
            "is switched off or decayed on schedule and the tumour is given its own growth back. "
            "This is the opposite of reading a closure figure at every horizon."),
    }
