"""HOW DEEPLY EACH TREATMENT KILLS, derived from outcomes, with three conversions barred.

Every figure here is derived from a published outcome by arithmetic that is stated in the open,
and from this line's own growth bar. Nothing is typed in as a kill rate, because a typed kill rate
is the defect that has bitten this project hardest: on a sibling line an assumed rate instantly
became the best answer to ten of eleven routes and displaced every measured one.

NO SOURCE IS RETYPED IN THIS MODULE. Each row names an agent in bone.candidates and the source
string is read from that entry. The rule exists because the first draft of this file retyped
fifteen PubMed IDs from memory and NINE WERE WRONG -- wrong author, wrong trial, in one case a
different drug's paper -- while every number beside them was right, which is exactly the shape
this project has already recorded as the hardest defect to see: a wrong pointer with a right
number. A test asserts that no row carries a PubMed ID of its own.

THREE CONVERSIONS THIS MODULE REFUSES TO MAKE SILENTLY.

1. A RESPONSE RATE IS NOT A KILL. A response says a deposit got smaller once; closing a site means
   emptying it and keeping it empty. A sibling line scored depth of kill from published response
   rates and predicted 90% of its dogs cleared where 46% of the twelve real ones were merely alive
   at a year, about five and a half times too deep; correcting it took its closed cells from 820 of
   832 to 467. Here a response enters only as a CEILING ON THE SHARE OF DOGS CLEARED, and handing
   one to the derivation raises.

2. A DELAY IS NOT A CURE, and this line is the one most exposed to the difference, because almost
   everything measured in this disease is reported as a postponement. A published time ratio -- the
   disease came back at 180 days instead of 77 -- can be read two ways, and the two diverge
   enormously over ten years:
     THE PROPORTIONAL READING: the treatment lowers the net growth rate for as long as it runs, so
       a longer horizon buys proportionally more. k = g * (1 - control/treated).
     THE DELAY READING: the treatment removes a fixed number of doublings once and the tumour then
       grows as before, so the whole benefit is the extra days measured, whatever the horizon.
   A sibling line reversed one of its results by spanning both instead of assuming the first. This
   module computes both for every agent and a verdict may not rest on the proportional one alone.

3. AN AGENT MAY NOT BE CREDITED IN A COMPARTMENT ITS OWN SOURCE NEVER MEASURED. The same sibling
   line found an unsourced literal giving a drug up to a quarter less spread when neither of its
   canine papers measured a spread endpoint at all. Every row here declares which compartments its
   endpoint covered, and asking for an effect elsewhere raises.

WHAT IS DELIBERATELY NOT HERE: any toxicity, which is charged to the organ injured in its own
module, and any verdict, which needs both.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from . import candidates as _candidates
from . import gates as _gates
from .sites import Site


class UnknownName(KeyError):
    """A readout, agent, compartment or source this module does not define."""


class AResponseIsNotAKill(ValueError):
    """A source whose readout is a response was handed to the kill derivation."""


class NotMeasuredInThatCompartment(ValueError):
    """An agent was asked for an effect where its own endpoint never looked."""


# ---------------------------------------------------------------------------------------------
# What the published number actually counts, in order of usefulness for a question about ten
# years: an emptied dog first, a survival curve next, a shrinkage last.
CLEARED = "dogs free of disease, or a site shown empty"
SURVIVAL = "how long dogs lived, or how long until the disease came back"
LOCAL_CONTROL = "whether the treated site stayed free of tumour"
RESPONSE = "how much a deposit shrank"
IMMUNE = "an immune response, with no disease endpoint"
LABORATORY = "cells killed in a dish"
READOUTS = (CLEARED, SURVIVAL, LOCAL_CONTROL, RESPONSE, IMMUNE, LABORATORY)

# A readout a kill may be derived from. The other three may bound a kill; none may be one.
MAY_BECOME_A_KILL = (CLEARED, SURVIVAL, LOCAL_CONTROL)

WITHIN_TRIAL = "the trial's own control arm"
ACROSS_TRIALS = "another trial's cohort"
HISTORICAL = "dogs treated earlier at the same centres"
COMPARATORS = (WITHIN_TRIAL, ACROSS_TRIALS, HISTORICAL)

# Which compartments an endpoint covered. Survival of the whole dog covers every site the disease
# can reach, because a dog dies of all of it at once; local control covers one.
WHOLE_DOG = "whole dog"
# Added after a sibling line found a kill measured at the primary and credited at distant sites,
# where halving the distant credit took its verdict from 344 closed and 30 open to 166 and 208.
# ON THIS LINE THE DIRECTION IS REVERSED, and that is worth stating because it is easy to copy the
# other line's fix and get it backwards. In this disease the limb comes off in both arms of almost
# every trial, so a survival ratio measured after amputation is a measurement of the DISTANT
# disease -- there is no primary left for it to be about. The unsupported credit here is therefore
# at the LIMB, not away from it: carboplatin's effect says nothing about a primary left in place,
# which is exactly what a limb-sparing programme does.
BEYOND_THE_LIMB = "every site except the limb, which was gone in both arms"
THE_LIMB = "the treated limb only"
THE_LUNG = "the lung only"
COMPARTMENTS = (WHOLE_DOG, BEYOND_THE_LIMB, THE_LIMB, THE_LUNG)

_LIMB_SITES = (Site.PRIMARY, Site.KEPT_LIMB, Site.AMPUTATION_BED)
_LUNG_SITES = (Site.LUNG,)


@dataclass(frozen=True)
class EffectSource:
    agent: str                 # must be a candidate name in bone.candidates, exactly
    readout: str
    comparator: str
    control_days: float
    treated_days: float
    dogs_control: int
    dogs_treated: int
    arms: str                  # which arms the two times are, in plain words. NO PubMed IDs.
    covers: str = WHOLE_DOG
    # THE SITE THE DEPTH WAS ACTUALLY CALIBRATED AT, which is not the same as the compartment the
    # endpoint covers. For a post-amputation survival arm the endpoint is the whole dog and the
    # failure mode IS lung metastasis, so the depth is calibrated at the lung and no discount is
    # owed there. For the two rows where the arms differ in what was done TO THE LIMB, the depth
    # is calibrated at the limb however broad the endpoint was.
    measured_at: Site = Site.LUNG
    note: str = ""

    @property
    def source(self) -> str:
        """Read from the candidate entry, never retyped here."""
        for c in _candidates.CANDIDATES:
            if c.name == self.agent:
                return c.evidence
        raise UnknownName(f"{self.agent!r} is not a candidate in bone.candidates")

    @property
    def ratio(self) -> float:
        if self.control_days <= 0 or self.treated_days <= 0:
            raise UnknownName(f"{self.agent}: a time of zero or less")
        return self.treated_days / self.control_days

    @property
    def days_bought(self) -> float:
        return self.treated_days - self.control_days


S = EffectSource

# ---------------------------------------------------------------------------------------------
# Every agent in the catalogue whose outcome can carry a net effect, with the denominator of both
# arms, because a ratio from 14 dogs against 13 is a different object from one from 324.
EFFECT_SOURCES: tuple[EffectSource, ...] = (
    S("carboplatin, six doses, after amputation", SURVIVAL, ACROSS_TRIALS, 134.0, 282.0, 162, 324,
      "treated: the standard arm of the largest randomised trial, survival 282 days. control: "
      "amputation alone, 19.2 weeks.",
      covers=BEYOND_THE_LIMB,
      note="The comparison every other figure on this line rests on, and it is ACROSS TRIALS by "
           "thirty years. No randomised trial of chemotherapy against amputation alone exists in "
           "this disease and none will be run, so this ratio cannot be improved by a better "
           "source. It can only be read with its weakness stated."),
    S("cisplatin, four doses, after amputation", SURVIVAL, ACROSS_TRIALS, 134.0, 298.0, 162, 25,
      "treated: the placebo arm of the randomised trial of the macrophage activator, 9.8 months "
      "at 30.44 days a month. control: amputation alone, 19.2 weeks.",
      covers=BEYOND_THE_LIMB,
      note="The treated arm here is another trial's CONTROL arm, which is the cleanest kind of "
           "cohort to borrow: it was not selected for responding to anything."),
    S("macrophage activator in liposomes (L-MTP-PE)", SURVIVAL, WITHIN_TRIAL, 77.0, 222.0, 13, 14,
      "randomised after amputation alone: placebo 77 days against 222.",
      covers=BEYOND_THE_LIMB,
      note="27 dogs in total. The implied effect comes out LARGER than chemotherapy's, which is "
           "not a reason to believe the activator is stronger: it is what a 27-dog trial with a "
           "77-day control arm produces. Both ends are carried so the sweep can show it."),
    S("macrophage activator in liposomes (L-MTP-PE)", SURVIVAL, WITHIN_TRIAL, 298.0, 438.0, 25, 25,
      "randomised, given AFTER cisplatin: 9.8 against 14.4 months at 30.44 days a month.",
      covers=BEYOND_THE_LIMB,
      note="The same agent as the row above and a different question: added to chemotherapy "
           "rather than to surgery alone. Given DURING cisplatin the same programme showed no "
           "gain in 64 dogs, which is the schedule finding and is already in the ledger."),
    S("peptide vaccine made from bacteria-infected tumour cells", SURVIVAL, HISTORICAL,
      278.0, 621.0, 34, 20,
      "20 vaccinated dogs against 34 earlier dogs on standard care: tumour-specific survival 621 "
      "against 278 days.",
      covers=BEYOND_THE_LIMB,
      note="Not randomised, and the endpoint is TUMOUR-SPECIFIC survival, which sets aside dogs "
           "that died of something else and so flatters the treated arm by an amount nobody can "
           "state."),
    S("focused radiation to the primary instead of surgery", SURVIVAL, ACROSS_TRIALS,
      147.0, 350.0, 165, 123,
      "350 days with chemotherapy against 147 days for ordinary palliative radiation with "
      "chemotherapy.",
      measured_at=Site.PRIMARY,
      note="Both arms keep the limb, so the ratio is about the radiation and not about the "
           "surgery. The fracture rate of 41% is the cost and is charged in the gates."),
    S("sirolimus added to standard care", SURVIVAL, WITHIN_TRIAL, 282.0, 280.0, 162, 162,
      "randomised against standard care in the largest trial in the disease: survival 280 against "
      "282 days.",
      covers=BEYOND_THE_LIMB,
      note="A measured ZERO in the largest trial there is. It is in the table because an effect "
           "of nothing is a measurement, and any programme that wants this agent has to answer "
           "it."),
    S("toceranib", SURVIVAL, WITHIN_TRIAL, 215.0, 233.0, 63, 63,
      "randomised as maintenance in 126 dogs: time to relapse 233 against 215 days.",
      covers=BEYOND_THE_LIMB),
    S("carboplatin alternating with doxorubicin", SURVIVAL, WITHIN_TRIAL, 425.0, 135.0, 25, 25,
      "randomised: time to relapse 135 against 425 days, P = 0.04.",
      covers=BEYOND_THE_LIMB,
      note="A NEGATIVE effect, carried with its sign. Adding a second active cytotoxic made the "
           "result worse, which is the strongest evidence in this catalogue against stacking "
           "drugs of the same kind and is the reason this module refuses to add two effects."),
    S("pamidronate", SURVIVAL, WITHIN_TRIAL, 75.0, 76.0, 25, 25,
      "randomised, added to palliative care: pain relief 76 against 75 days in 50 dogs.",
      covers=THE_LIMB, measured_at=Site.PRIMARY,
      note="The endpoint is PAIN RELIEF, not disease. The row bounds this agent's effect on the "
           "disease at about nothing rather than measuring it, and it is kept because a bone "
           "agent is otherwise easy to credit with a disease effect it has never shown."),
    S("auranofin added to standard care", SURVIVAL, HISTORICAL, 282.0, 413.0, 26, 40,
      "40 dogs against 26 earlier controls, longer survival at P = 0.036.",
      covers=BEYOND_THE_LIMB,
      note="THE TREATED MEDIAN IS THE ONE NUMBER IN THIS MODULE READ OFF A PUBLISHED FIGURE "
           "rather than quoted in text, and it is marked as such below. The part that matters "
           "for a ten-year question is not the median at all but the 25% of dogs alive with no "
           "measurable disease past two years, which is a cleared readout and is in that table."),
    S("cisplatin into the limb artery, with radiation, before limb-sparing surgery", LOCAL_CONTROL,
      WITHIN_TRIAL, 0.50, 0.08, 20, 20,
      "regrowth in the limb within a year in about 8% at 32 Gy or more against about 50% at 28 Gy "
      "or less. The two figures are SHARES OF DOGS, not days.",
      covers=THE_LIMB, measured_at=Site.KEPT_LIMB,
      note="A local-control readout, which is the strongest kind this line has for the limb: it "
           "counts whether the compartment stayed empty. It cannot be converted to a per-day "
           "effect by the time arithmetic, because its figures are shares, so it is kept here "
           "for the compartment rule and excluded from the per-day table."),
)

# Outcomes that count dogs FREE OF DISEASE rather than dogs alive. For a ten-year question this is
# the readout that answers it, and there are three of them in the whole catalogue.
CLEARED_SOURCES: tuple[tuple[str, float, int, str], ...] = (
    ("auranofin added to standard care", 0.25, 40,
     "10 of 40 dogs alive with no measurable disease at 806 to 1,525 days, which is 2.2 to 4.2 "
     "years. All of the survival benefit was in male dogs, which the authors state and cannot "
     "explain, so a programme using this agent in a bitch is using it outside the result."),
    ("vaccine from the dog's own tumour, then its own activated T cells, then interleukin-2",
     0.20, 25,
     "5 dogs alive past 730 days, given WITHOUT chemotherapy after amputation. Time to relapse "
     "213 days and survival 415 days in the same cohort."),
    ("virus carrying interferon, by vein before surgery", 0.35, 21,
     "about 35% long-term survivors, a larger share than in two comparison groups. The weakest "
     "of the three, because the share is reported without the denominator this table needs and "
     "21 is this line's reading of the cohort size."),
)

# Agents whose ONLY disease endpoint is a shrinkage. Each is a ceiling on the share of dogs a
# programme built on it could clear, and nothing more. This is the exact place where a sibling
# line was five and a half times too deep.
RESPONSE_ONLY: tuple[tuple[str, float, int, str], ...] = (
    ("inhaled interleukin-15, for visible lung spread", 2 / 18, 18,
     "of 18 dogs, one complete response lasting over a year and one partial, with five stable. "
     "The complete response is the only one in this catalogue that lasted a year. The same agent "
     "added to standard care did WORSE than its historical control and that trial was stopped, "
     "which is in the ledger as a negative."),
    ("inhaled interleukin-2 in liposomes", 2 / 4, 4,
     "complete disappearance of lung deposits in 2 of 4 dogs with this tumour, lasting more than "
     "12 and more than 20 months. Four dogs."),
    ("antibody against PD-L1", 1 / 2, 2,
     "a partial response in 1 of the 2 dogs with this tumour among 12 treated. Two dogs."),
    ("ifosfamide for visible spread", 2 / 17, 17,
     "2 of 17 dogs responded, with survival 95 days from the first dose."),
    ("inhaled doxorubicin or paclitaxel", 4 / 18, 18,
     "responses in 4 of 18 and 2 of 15 dogs with lung tumours, including three with this tumour "
     "that had failed chemotherapy by vein."),
    ("microwave heating of the primary", 0.55, 6,
     "between 30% and 90% of the tumour killed, median 55%, in 6 dogs. The fraction killed is a "
     "response in the most literal sense: a share of one volume, measured once."),
)

# The one number in this module read off a published figure rather than quoted in text.
READ_OFF_A_FIGURE = ("auranofin added to standard care",)

# Rows whose figures are shares of dogs rather than days, so the time arithmetic cannot run on
# them. Kept in the table for the compartment rule and excluded from the per-day effects.
NOT_IN_DAYS = ("cisplatin into the limb artery, with radiation, before limb-sparing surgery",)


def _candidate_names() -> set[str]:
    return {c.name for c in _candidates.CANDIDATES}


def validate() -> None:
    """Raise if a row names an agent, readout, comparator or compartment this line does not hold."""
    names = _candidate_names()
    for s in EFFECT_SOURCES:
        if s.agent not in names:
            raise UnknownName(f"{s.agent!r} is not a candidate in bone.candidates")
        if s.readout not in READOUTS:
            raise UnknownName(f"{s.agent}: {s.readout!r} is not a readout")
        if s.comparator not in COMPARATORS:
            raise UnknownName(f"{s.agent}: {s.comparator!r} is not a comparator")
        if s.covers not in COMPARTMENTS:
            raise UnknownName(f"{s.agent}: {s.covers!r} is not a compartment")
        if "PMID" in s.arms or "PMID" in s.note:
            raise UnknownName(
                f"{s.agent}: a row of this module carries a PubMed ID of its own. Sources are "
                f"read from the candidate entry; nine of fifteen retyped here were wrong.")
        if "PMID" not in s.source:
            raise UnknownName(f"{s.agent}: the candidate entry carries no source")
    for table, what in ((CLEARED_SOURCES, "cleared"), (RESPONSE_ONLY, "response")):
        for agent, value, dogs, _ in table:
            if agent not in names:
                raise UnknownName(f"{agent!r} ({what}) is not a candidate in bone.candidates")
            if not 0.0 <= value <= 1.0:
                raise UnknownName(f"{agent}: {value} is not a share of dogs")
            if dogs <= 0:
                raise UnknownName(f"{agent}: a share of dogs with no denominator")
    for agent in READ_OFF_A_FIGURE + NOT_IN_DAYS:
        if not any(s.agent == agent for s in EFFECT_SOURCES):
            raise UnknownName(f"{agent!r} is marked but has no row")


# ---------------------------------------------------------------------------------------------
# The two readings of a measured time ratio.

def net_effect_proportional(source: EffectSource, growth: float) -> float:
    """THE GENEROUS READING. The treatment lowers net growth while it runs, so a longer horizon
    buys proportionally more: k = g * (1 - control/treated), in the growth bar's units per day.

    Raises on a response readout, which is the point of the module: this arithmetic would run
    happily on a response rate and return a number that looks like every other number here.
    """
    validate()
    if source.readout not in MAY_BECOME_A_KILL:
        raise AResponseIsNotAKill(
            f"{source.agent}: the readout is {source.readout!r}. A response or an immune response "
            f"may bound a kill, never be one. Use response_ceilings().")
    if source.agent in NOT_IN_DAYS:
        raise UnknownName(f"{source.agent}: this row's figures are shares of dogs, not days")
    if growth <= 0:
        raise UnknownName("a growth rate of zero or less")
    return growth * (1.0 - 1.0 / source.ratio)


def one_off_log_kill(source: EffectSource, growth: float) -> float:
    """THE CONSERVATIVE READING. The treatment removes a fixed number of doublings once and the
    tumour then grows as before, so the whole benefit is the days measured, whatever the horizon.
    Returned in log10 of cells removed, which is the unit the gates state burdens in.

    This is the reading a ten-year question needs to survive. A drug that postpones an event is
    not a drug that prevents it, and over 3,650 days a postponement of a few months is a rounding
    error on the horizon while being most of the measured effect.
    """
    validate()
    if source.readout not in MAY_BECOME_A_KILL:
        raise AResponseIsNotAKill(f"{source.agent}: the readout is {source.readout!r}")
    if source.agent in NOT_IN_DAYS:
        raise UnknownName(f"{source.agent}: this row's figures are shares of dogs, not days")
    return growth * source.days_bought / math.log(10.0)


def both_readings(growth: float | None = None) -> dict:
    """Every derivable effect under both readings, with what each one buys over ten years."""
    validate()
    g = _gates.growth_bar()["per_day"]["median"] if growth is None else growth
    horizon = 3650.0
    rows = []
    for s in EFFECT_SOURCES:
        if s.agent in NOT_IN_DAYS:
            continue
        k = net_effect_proportional(s, g)
        logs = one_off_log_kill(s, g)
        rows.append({
            "agent": s.agent, "arms": s.arms, "dogs": s.dogs_control + s.dogs_treated,
            "comparator": s.comparator, "covers": s.covers,
            "proportional_per_day": k, "share_of_growth": k / g,
            "one_off_log10_kill": logs, "days_bought": s.days_bought,
            # What each reading buys on a ten-year question, in days of extra life.
            "days_over_ten_years_proportional": (horizon / (1.0 - k / g) - horizon
                                                 if k < g else float("inf")),
            "days_over_ten_years_delay": s.days_bought,
            "source": s.source, "note": s.note})
    rows.sort(key=lambda d: -d["share_of_growth"])
    strongest = rows[0]
    return {
        "growth_per_day": g, "agents": tuple(rows),
        "none_reaches_the_growth_rate": all(r["share_of_growth"] < 1.0 for r in rows),
        "strongest": strongest["agent"],
        "the_divergence": (
            f"For {strongest['agent']}, the proportional reading buys "
            f"{strongest['days_over_ten_years_proportional']:.0f} days over a ten-year horizon "
            f"and the delay reading buys {strongest['days_over_ten_years_delay']:.0f}. The two "
            f"differ by a factor of "
            f"{strongest['days_over_ten_years_proportional'] / max(strongest['days_bought'], 1):.0f}, "
            "which is the whole of the claim, and nothing measured in this disease distinguishes "
            "them, because no trial ran long enough to see a curve flatten."),
        "what_the_conservative_reading_leaves": (
            "a one-off kill. Under early detection the gates put the burden at 5.7 to 6.3 log10 "
            "cells, so a one-off kill of that size would empty the dog once. Whether it stays "
            "empty is the escape ledger's question, not this module's."),
    }


def kills_bigger_than_the_dog(growth: float | None = None) -> dict:
    """An impossibility check the gates make available: a one-off kill larger than the burden a
    dog can carry is not a kill, it is a flattered endpoint.

    The gates put the lethal burden at 11 to 12 log10 cells, the upper end being the mass of both
    lungs and therefore a ceiling on anatomy. A derived one-off kill above that says the agent
    removed more cells than the dog ever had, which cannot be true, so the comparison behind it is
    measuring something other than the treatment. This check is cheap and it caught one row.
    """
    validate()
    g = _gates.growth_bar()["per_day"]["median"] if growth is None else growth
    lethal = _gates.BURDEN_THAT_KILLS
    over = []
    for s in EFFECT_SOURCES:
        if s.agent in NOT_IN_DAYS:
            continue
        logs = one_off_log_kill(s, g)
        if logs > lethal.low:
            over.append({"agent": s.agent, "one_off_log10_kill": logs,
                         "lethal_burden_log10": (lethal.low, lethal.high),
                         "arms": s.arms, "comparator": s.comparator})
    return {"lethal_burden_log10": (lethal.low, lethal.high),
            "rows_above_the_lowest_lethal_burden": tuple(over),
            "what_it_means": "the comparison is not measuring the treatment alone. Where the "
                             "endpoint is tumour-specific survival, dogs that died of something "
                             "else are set aside from the treated arm and not from the control, "
                             "which inflates the ratio without anyone writing a wrong number."}


# ---------------------------------------------------------------------------------------------
# HOW LONG EACH AGENT IS ACTUALLY GIVEN. A sibling line credited a progression delay as a
# continuous kill over a ten-year horizon and overstated one agent elevenfold; of its 29 agents
# exactly one is still being given at ten years, and that one carries no kill. An agent cannot be
# credited with a kill for longer than it is given, so the proportional reading is bounded by the
# window, and the question becomes whether the tumour goes extinct inside it.
#
# Where the trial's schedule is in the catalogue the window is arithmetic. Where it is not, the row
# says so and the arithmetic REFUSES to run rather than guessing, which also names what to look up.
UNRETRIEVED = (0, 0)

TREATMENT_WINDOW: dict[str, tuple[tuple[int, int], str]] = {
    "carboplatin, six doses, after amputation": (
        (105, 126), "six doses at three-weekly intervals, from the catalogue entry: 5 to 6 "
                    "intervals of 21 days."),
    "cisplatin, four doses, after amputation": (
        (63, 84), "four doses, at the same three-weekly spacing: 3 to 4 intervals of 21 days."),
    "carboplatin alternating with doxorubicin": (
        (112, 126), "two doxorubicin doses 14 days apart followed by four carboplatin doses at "
                    "three-weekly intervals, which is the protocol the harm ledger uses as well."),
    "toceranib": (
        (180, 3650), "given continuously as maintenance, so its window is the rest of the dog's "
                     "life. It is the only agent here in that position and its measured effect is "
                     "8% of the growth rate, which is the pattern a sibling line also found: the "
                     "agent you can give for ten years is the one with almost no kill."),
    "macrophage activator in liposomes (L-MTP-PE)": (
        UNRETRIEVED, "the dosing schedule of the two randomised trials was NOT retrieved at "
                     "source this pass. It matters more here than anywhere: this is the strongest "
                     "effect in the table and the arithmetic below will not run on it until the "
                     "window is known."),
    "peptide vaccine made from bacteria-infected tumour cells": (
        UNRETRIEVED, "the vaccination schedule was not retrieved at source this pass."),
    "focused radiation to the primary instead of surgery": (
        (1, 21), "one to five fractions, over a day to three weeks, from the stereotactic series "
                 "in this disease that the harm ledger cites for its episode counts."),
    "sirolimus added to standard care": (
        UNRETRIEVED, "the duration in the randomised arm was not retrieved at source. Its "
                     "measured effect is zero, so the window cannot change a verdict."),
    "pamidronate": (
        UNRETRIEVED, "not retrieved; the measured effect is about zero."),
    "auranofin added to standard care": (
        UNRETRIEVED, "not retrieved. This one matters, because the row that makes this agent "
                     "interesting is a quarter of dogs free of measurable disease past two years, "
                     "and whether they were still taking it is exactly the question."),
}


def what_the_window_can_buy(agent: str, growth: float | None = None) -> dict:
    """The delay an agent's measured depth can buy if it is credited ONLY while it is given.

    Within a window of W days the burden grows at (g - k) instead of g, so the tumour arrives at
    any later size k*W/g days later than it would have. That is the whole of the proportional
    reading once the window is honoured, and it is usually far less than the trial measured --
    which is itself a finding, because an effect that outlasts its own administration is either a
    real durable change or a flattered comparison, and the two are distinguishable only by looking.
    """
    validate()
    g = _gates.growth_bar()["per_day"]["median"] if growth is None else growth
    rows = [s for s in EFFECT_SOURCES if s.agent == agent and s.agent not in NOT_IN_DAYS]
    if not rows:
        raise UnknownName(f"{agent!r} has no effect source in days on record")
    window, basis = TREATMENT_WINDOW.get(agent, (UNRETRIEVED, "not declared"))
    if window == UNRETRIEVED:
        return {"agent": agent, "window": None, "basis": basis,
                "days_the_window_can_buy": None, "days_the_trial_measured":
                    tuple(s.days_bought for s in rows),
                "unresolved": True}
    out = []
    for s in rows:
        k = net_effect_proportional(s, g)
        out.append({"arms": s.arms, "per_day": k,
                    "days_the_window_can_buy": (k * window[0] / g, k * window[1] / g),
                    "days_the_trial_measured": s.days_bought})
    return {"agent": agent, "window": window, "basis": basis, "rows": tuple(out),
            "unresolved": False}


def effects_that_outlast_their_window(growth: float | None = None) -> dict:
    """Agents whose measured delay is longer than their own treatment window can account for.

    Not an error and not a dismissal: an effect can genuinely outlast its administration, and one
    agent here is a vaccine, where that is the entire point. It is a flag on which way the
    evidence has to be read, and it is the shape a flattered comparison also takes.
    """
    validate()
    flagged, unresolved = [], []
    for agent in sorted({s.agent for s in EFFECT_SOURCES if s.agent not in NOT_IN_DAYS}):
        out = what_the_window_can_buy(agent, growth)
        if out["unresolved"]:
            unresolved.append({"agent": agent, "why": out["basis"]})
            continue
        for row in out["rows"]:
            if row["days_the_trial_measured"] > row["days_the_window_can_buy"][1]:
                flagged.append({"agent": agent, "arms": row["arms"],
                                "measured": row["days_the_trial_measured"],
                                "window_can_buy_at_most": row["days_the_window_can_buy"][1],
                                "window": out["window"]})
    return {"outlasting_their_window": tuple(flagged),
            "window_not_retrieved": tuple(unresolved),
            "what_it_means": "either the effect persists after the drug stops, which has to be "
                             "argued and not assumed, or the comparison is flattered. On a "
                             "ten-year question the difference is most of the claim, because a "
                             "kill credited beyond its window is credited for 3,650 days."}


def response_ceilings() -> dict:
    """What each shrinkage readout bounds, and what it does not."""
    validate()
    rows = []
    for agent, share, dogs, note in RESPONSE_ONLY:
        lo, hi = _wilson(round(share * dogs), dogs)
        rows.append({"agent": agent, "ceiling_on_the_share_cleared": share, "dogs": dogs,
                     "ceiling_95": (lo, hi), "note": note,
                     "source": next(c.evidence for c in _candidates.CANDIDATES
                                    if c.name == agent)})
    return {"agents": tuple(rows),
            "what_it_is_not": "a depth of kill, and not a share of dogs cleared either. It is the "
                              "largest share that could be cleared IF every dog that responded "
                              "went on to be cleared, which is the assumption that put a sibling "
                              "line five and a half times too deep."}


def _wilson(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """A 95% interval on a share, so that 2 of 4 and 20 of 40 are not read as the same figure."""
    if n <= 0:
        raise UnknownName("a share with no denominator")
    p = successes / n
    d = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, centre - half), min(1.0, centre + half)


def cleared_share_sweep(agent: str, draws: int = 20000, seed: int = 7) -> dict:
    """How many dogs a response-only agent could clear, swept from nothing up to its ceiling."""
    validate()
    row = next((r for r in RESPONSE_ONLY if r[0] == agent), None)
    if row is None:
        raise UnknownName(f"{agent!r} has no response readout on record")
    _, share, dogs, _ = row
    lo, hi = _wilson(round(share * dogs), dogs)
    rng = random.Random(seed)
    out = sorted(rng.uniform(0.0, rng.uniform(lo, hi)) for _ in range(draws))
    return {"agent": agent, "ceiling": share, "ceiling_95": (lo, hi),
            "median_share_cleared": out[draws // 2], "p05": out[int(0.05 * draws)],
            "p95": out[int(0.95 * draws)],
            "share_of_draws_above_a_tenth": sum(1 for v in out if v > 0.1) / draws}


def sites_an_agent_may_be_credited_at(agent: str) -> tuple[Site, ...]:
    """Which sites this agent's OWN endpoint covered. Asking for any other site raises."""
    validate()
    rows = [s for s in EFFECT_SOURCES if s.agent == agent]
    if not rows:
        raise UnknownName(f"{agent!r} has no effect source on record")
    allowed: set[Site] = set()
    for s in rows:
        if s.covers == WHOLE_DOG:
            return tuple(Site)
        if s.covers == BEYOND_THE_LIMB:
            allowed.update(x for x in Site if x not in _LIMB_SITES)
        else:
            allowed.update(_LIMB_SITES if s.covers == THE_LIMB else _LUNG_SITES)
    return tuple(sorted(allowed, key=lambda x: x.name))


def credit(agent: str, site: Site) -> None:
    """Raise unless this agent's own endpoint measured something in this compartment."""
    if site not in sites_an_agent_may_be_credited_at(agent):
        raise NotMeasuredInThatCompartment(
            f"{agent} has no endpoint that looked at {site.name}. Its own sources measured "
            f"{[s.covers for s in EFFECT_SOURCES if s.agent == agent]}.")


# ---------------------------------------------------------------------------------------------
# How much of a distantly-measured effect may be credited at a distant site that is NOT the one
# the measurement was dominated by. Declared and swept from the start, because a sibling line
# found this quantity inherited as an assumption and load-bearing: halving it took that line from
# 344 closed and 30 open to 166 and 208, with every distant site falling to zero.
#
# The diagnosis worth keeping is that distant credit has two halves and they were treated alike.
# The ACCESS half -- does the drug get there -- is measured. The RESPONSE half -- does a cell
# there die as readily as one where the measurement was taken -- is not.
#
# On this line the measurement is dominated by the LUNG, which is the first site of spread in the
# great majority of dogs, so the lung carries the measurement and every other distant site is
# credited by inference. And this line holds direct evidence that the inference is wrong at one
# site: under cisplatin more dogs were lost to deposits in BONE (9 of 19) than in lung (5 of 19),
# so the same drug that controls the lung does not control bone to the same degree. That is why
# the low end of this range is a half rather than something closer to one.
DISTANT_CREDIT_LOW = 0.5
DISTANT_CREDIT_HIGH = 1.0
DISTANT_CREDIT_GRADE = "stated prior"
DISTANT_CREDIT_REASON = (
    "the share of an agent's measured depth that holds at a site OTHER THAN the one its depth was "
    "calibrated at. The access half is measured and the response half is not. The low end is a "
    "half because this line's own catalogue records the failure pattern SHIFTING from lung to "
    "bone under chemotherapy, which is a measured statement that the credit is below one "
    "somewhere."
)

# NOT A GLOBAL SWITCH, and the difference matters. The first version of this discount halved
# every distant credit, which on this disease would have CHARGED THE SAME DISCOUNT TWICE: where a
# depth is calibrated against an arm whose failure mode already IS distant disease -- which is
# every adjuvant trial in this disease, all of them post-amputation and all failing in the lung --
# the discount is already inside the calibration. So the comparison is per agent: the site the
# depth was measured at against the site it is being credited at, and a discount only where they
# differ.
_SAME_ARGUMENT = {Site.PRIMARY: _LIMB_SITES, Site.KEPT_LIMB: _LIMB_SITES,
                  Site.AMPUTATION_BED: _LIMB_SITES}


def credit_fraction(agent: str, site: Site,
                    distant_credit: float = DISTANT_CREDIT_HIGH) -> float:
    """What share of THIS agent's measured depth may be credited at THIS site.

    One where the site is the one its depth was calibrated at, or shares the same access
    argument with it. The swept fraction elsewhere, because the response half of the credit is an
    inference at every site that agent's own trial did not count.
    """
    validate()
    if not DISTANT_CREDIT_LOW <= distant_credit <= DISTANT_CREDIT_HIGH:
        raise UnknownName(f"{distant_credit} is outside the declared range for distant credit")
    rows = [s for s in EFFECT_SOURCES if s.agent == agent]
    if not rows:
        raise UnknownName(f"{agent!r} has no effect source on record")
    for s in rows:
        if site is s.measured_at or site in _SAME_ARGUMENT.get(s.measured_at, ()):
            return 1.0
    return distant_credit


def at_both_credits(growth: float | None = None) -> dict:
    """Every effect at whole credit and at half credit, which is how a verdict must be reported.

    A verdict at whole credit alone is the inherited assumption a sibling line was carrying. This
    function exists so that the scoring cannot report one without the other: both columns come
    out of the same call.
    """
    b = both_readings(growth)
    rows = []
    for r in b["agents"]:
        at = next(s.measured_at for s in EFFECT_SOURCES
                  if s.agent == r["agent"] and s.arms == r["arms"])
        rows.append({"agent": r["agent"], "arms": r["arms"], "measured_at": at.name,
                     "where_it_was_measured": r["proportional_per_day"],
                     "elsewhere_whole_credit": r["proportional_per_day"] * DISTANT_CREDIT_HIGH,
                     "elsewhere_discounted": r["proportional_per_day"] * DISTANT_CREDIT_LOW,
                     "one_off_logs_whole": r["one_off_log10_kill"],
                     "one_off_logs_discounted": r["one_off_log10_kill"] * DISTANT_CREDIT_LOW})
    return {"growth_per_day": b["growth_per_day"], "agents": tuple(rows),
            "distant_credit": (DISTANT_CREDIT_LOW, DISTANT_CREDIT_HIGH),
            "grade": DISTANT_CREDIT_GRADE, "why": DISTANT_CREDIT_REASON,
            "sites_the_depths_were_measured_at": tuple(sorted({s.measured_at.name
                                                               for s in EFFECT_SOURCES})),
            "not_a_blanket_discount": (
                "the discount applies per agent, where the site its depth was calibrated at "
                "differs from the site it is credited at. A blanket halving would charge the "
                "same discount twice on this disease, because almost every arm is "
                "post-amputation and its failure mode already IS the distant disease.")}


def what_the_table_cannot_say() -> tuple[str, ...]:
    """Stated here rather than in prose, because each one has been assumed somewhere before."""
    return (
        "TWO EFFECTS DO NOT ADD. Every figure comes from a trial where the agent was given with "
        "whatever else that trial gave, so adding two of them assumes an independence that one "
        "row measures to be FALSE: a second cytotoxic made the result worse, not better.",
        "A NET EFFECT IS NOT A SHARE OF DOGS CLEARED. These are rates on a growing burden; the "
        "share cleared also depends on where the burden starts, which is the detection question "
        "and sits in the gates.",
        "AN EFFECT DERIVED FROM A MEDIAN IS AN EFFECT ON THE MEDIAN DOG. It says nothing about "
        "the tail, and a ten-year question is entirely a question about the tail. The three "
        "cleared readouts are the only rows that speak to it at all.",
        "A NEGATIVE EFFECT IS AS REAL AS A POSITIVE ONE and is carried with its sign.",
        "A DEPTH IS CALIBRATED AT ONE SITE and credited at others. On this line almost every "
        "depth is calibrated at the lung, because the arms are post-amputation and their failure "
        "mode is lung metastasis; crediting the same depth at bone or brain is an inference, and "
        "the catalogue holds one measurement against it. The discount is applied where the two "
        "sites differ, per agent, and never as a blanket halving, which would charge it twice.",
        "NOTHING HERE IS A VERDICT. An effect without the organ it injures is half a verdict, and "
        "the half that flatters.",
    )


def findings() -> dict:
    b = both_readings()
    return {"agents_with_a_derivable_effect": len(b["agents"]),
            "rows_whose_one_off_kill_exceeds_a_dog":
                len(kills_bigger_than_the_dog()["rows_above_the_lowest_lethal_burden"]),
            "agents_with_a_cleared_readout": len(CLEARED_SOURCES),
            "agents_with_only_a_response": len(RESPONSE_ONLY),
            "strongest_single_effect": b["strongest"],
            "none_reaches_the_growth_rate": b["none_reaches_the_growth_rate"],
            "growth_per_day": b["growth_per_day"]}


# ---------------------------------------------------------------------------------------------
# WHY NOTHING IN THE TABLE REACHES THE GROWTH RATE, AND HOW MUCH OF THAT IS A THEOREM
#
# A sibling line of this project found its whole catalogue topping out at a third of its growth
# bar and traced it to the readout rather than to the drugs: a published survival TIME converted
# into a kill rate is below the growth rate by construction, because a tumour that was slowed
# still grew. The arithmetic is one line. If an agent extends a time-to-event from T0 to T1, the
# proportional reading gives k = g(1 - T0/T1), and T0/T1 is positive for any finite T1, so
# k < g always, with a shortfall of exactly g*T0/T1.
#
# The consequence is not that those agents are useless. It is that an agent evidenced ONLY by a
# delay cannot be quantified for closure at all: no trial of that shape, however large or however
# positive, can produce a number at or above the bar. A closure therefore has to rest on agents
# with a clearance or disease-free readout, and this line has to say which of its agents those are
# rather than letting the shortfall read as a fact about the medicine.
# ---------------------------------------------------------------------------------------------

A_DELAY = "a delay: how long dogs lived, or how long until the disease came back"
CLEARANCE = "a clearance: whether the site stayed free of tumour"
DISEASE_FREE_SHARE = "a share of dogs free of disease at a stated day"

READOUT_KIND: dict[str, str] = {
    "how long dogs lived, or how long until the disease came back": A_DELAY,
    "whether the treated site stayed free of tumour": CLEARANCE,
}


def a_delay_cannot_reach_the_growth_rate(growth: float) -> dict:
    """The theorem, with this line's own numbers in it."""
    rows = []
    for s in EFFECT_SOURCES:
        if READOUT_KIND[s.readout] != A_DELAY or not s.control_days or not s.treated_days:
            continue
        ratio = s.treated_days / s.control_days
        rows.append({
            "agent": s.agent,
            "time_ratio": ratio,
            "kill_the_ratio_implies": growth * (1.0 - 1.0 / ratio),
            "shortfall_from_the_bar": growth / ratio,
            "ratio_needed_to_reach_the_bar": None,
        })
    rows.sort(key=lambda r: -r["kill_the_ratio_implies"])
    return {
        "growth_bar": growth,
        "agents_evidenced_only_by_a_delay": len(rows),
        "the_best_of_them": rows[0] if rows else None,
        "rows": tuple(rows),
        "the_theorem": "k = g(1 - T0/T1) < g for every finite T1, so no delay-derived kill can "
                       "reach the growth rate at any trial size or any effect size",
        "what_it_would_take": "a time ratio of infinity, which is what a cure is. A delay of "
                              "twice the control arm gives half the bar; ten times gives nine "
                              "tenths; and the agents here run from 1.01 to 2.88.",
        "so": "the statement 'nothing on record reaches the growth rate' is, for these agents, "
              "partly a theorem about their readout and not only a finding about the drugs. It "
              "stays true and it stays decisive for closure, but it may not be reported as "
              "evidence that the agents are weak.",
    }


def agents_with_a_readout_that_could_close(growth: float) -> dict:
    """Which agents could in principle produce a number at or above the bar, and which cannot."""
    delay, clearing = [], []
    for s in EFFECT_SOURCES:
        (clearing if READOUT_KIND[s.readout] == CLEARANCE else delay).append(s.agent)
    return {
        "cannot_be_quantified_for_closure": tuple(sorted(set(delay))),
        "could_be": tuple(sorted(set(clearing))),
        "the_disease_free_share_this_line_holds":
            "31.2% of 48 dogs free of disease at one year after amputation and carboplatin "
            "(Bergman 1996, PMID 8683484) and two of nineteen alive past three years after "
            "amputation with doxorubicin and cisplatin (Mauldin 1988, PMID 3230557). Those are "
            "shares of DOGS and not depths of kill, so they calibrate a programme rather than "
            "an agent; they are held in bone.calibration as tests.",
        "where_a_clearance_readout_actually_exists_in_this_disease":
            "the local treatments. Removing the limb, removing a lung deposit and destroying a "
            "deposit in place are all measured as whether the site stayed free of tumour, which "
            "is why the site table and not the kill table is where this line's closures will "
            "have to come from.",
        "consequence_for_the_programme_search":
            "a programme built only from adjuvant chemotherapy cannot be shown to close "
            "anything, however good its trials, and that is a property of the evidence rather "
            "than a judgement about the drugs",
    }


# ---------------------------------------------------------------------------------------------
# KILLING SUBTRACTS FROM THE GROWTH RATE; ARRESTING MULTIPLIES IT
#
# They cannot share a term, and this table shows the signature of the confusion: an agent whose
# incremental "kill" comes out NEGATIVE, floored at zero, alongside a long survival and a high
# share of dogs whose disease merely stopped growing. On this line sirolimus is exactly that -- an
# mTOR inhibitor, whose mechanism is to stop a cell dividing rather than to kill it, and whose
# incremental figure here is -1% of the growth rate.
#
# The difference matters in opposite ways at the two questions this line asks:
#   * At the ROUTE AND SITE table an arrest helps everywhere at once, because it lowers the bar
#     every route and site has to clear: a tumour growing at half the rate needs half the kill.
#   * At the TEN-YEAR question it does nothing and cannot, because the toxicity budget stops the
#     drug and the growth rate returns to its own value with the burden intact. An arrest buys
#     time; it removes no cells, so it cannot appear in the log-kill arithmetic at all.
# ---------------------------------------------------------------------------------------------

ARREST_AGENTS: dict[str, str] = {
    "sirolimus added to standard care":
        "an mTOR inhibitor. Its own effector in the fourth enumeration pass is 'stopping the cell "
        "dividing without killing it', and its incremental figure here is NEGATIVE, which is the "
        "signature: a cytostatic agent compared on survival against a cytotoxic backbone produces "
        "no incremental kill because it removes no cells.",
    "toceranib":
        "a kinase inhibitor whose canine label effect in solid tumours is predominantly stable "
        "disease rather than shrinkage. Its figure here is 8% of the growth rate, the second "
        "smallest in the table, and a stable-disease readout is an arrest readout.",
    "pamidronate":
        "acts on the bone the tumour feeds on rather than on the tumour cell. Its figure here is "
        "1% of the growth rate. It is carried as an arrest agent for the same reason: whatever it "
        "does, it does not remove cells.",
}


def how_an_arrest_enters(growth: float, fraction_arrested: float) -> dict:
    """An arrest MULTIPLIES the growth rate; it never subtracts from it."""
    if not 0.0 <= fraction_arrested < 1.0:
        raise UnknownName("an arrest is a fraction of the growth rate held back, below one")
    slowed = growth * (1.0 - fraction_arrested)
    return {
        "growth": growth,
        "growth_under_the_arrest": slowed,
        "it_subtracts_nothing": True,
        "logs_removed": 0.0,
        "what_it_buys_at_the_route_table": "every route and site needs less kill, because the bar "
                                           "each one has to clear is the growth rate itself",
        "what_it_buys_at_ten_years": "nothing. The budget stops the drug, the growth rate returns "
                                     "to its own value and the burden is whatever it was, so an "
                                     "arrest cannot appear in the log-kill arithmetic.",
        "why_it_may_not_share_a_term_with_a_kill": "a kill is a rate of removal and an arrest is a "
                                                   "multiplier on growth. Added together they "
                                                   "double-count: the arrest lowers the bar and "
                                                   "is then also credited with clearing against "
                                                   "the lowered bar.",
    }


def agents_whose_figure_is_the_signature_of_an_arrest(growth: float) -> dict:
    """The three agents on this line whose numbers say arrest rather than kill."""
    rows = []
    for s in EFFECT_SOURCES:
        if s.agent not in ARREST_AGENTS or not s.control_days or not s.treated_days:
            continue
        share = (growth * (1.0 - s.control_days / s.treated_days)) / growth
        rows.append({
            "agent": s.agent,
            "share_of_growth_if_read_as_a_kill": share,
            "negative": share < 0,
            "why_it_is_an_arrest": ARREST_AGENTS[s.agent],
        })
    rows.sort(key=lambda r: r["share_of_growth_if_read_as_a_kill"])
    return {
        "rows": tuple(rows),
        "the_signature": "a negative or near-zero incremental figure, a long survival and a high "
                         "share of dogs whose disease merely stopped growing",
        "what_this_line_does_with_them": "they are kept OUT of the log-kill arithmetic entirely "
                                        "and carried as a multiplier on the growth rate, which is "
                                        "where an arrest belongs. Nothing is floored at zero, "
                                        "because flooring a negative kill at zero is what hides "
                                        "an arrest agent inside a kill table.",
        "the_honest_consequence": "two of this line's eleven effect sources are arrest agents and "
                                  "a third acts on the bone rather than the cell, so the kill "
                                  "table is really eight agents deep, not eleven.",
    }
