"""The verdict: every escape route at every site, closed or open, as a conjunction and not as odds.

A probability is the right output only when the failure modes are unenumerated. Enumerating them is
what makes the question decidable, so the headline is a table of marks and a finite list of
conditions, each with its status. The swept share of the input space is reported separately, as
ROBUSTNESS of a verdict, and never as a statement about a dog.

A cell is CLOSED when the programme contains an agent that

  1. sits on an axis the route does not defeat,
  2. reaches that site through a declared channel, and
  3. kills faster than the tumour grows there, with the whole course inside the toxicity budget.

Five marks, and they must cover every cell EXACTLY ONCE, so that a cell nobody scored cannot read
like a cell that closed:

  CLOSED            an agent meets all three tests
  OPEN              the route occurs there and no agent in the programme meets them
  NOT APPLICABLE    the route cannot arise at that site (an instilled drug cannot be too shallow
                    for a lung deposit)
  NOT REACHABLE     no channel in the programme reaches the site at all
  NOT A KILL TEST   the cell is a death mode or a resupply, answered in the survival calculation

The verdict is computed for each STATE the dog can be in, not for a mixture over states: a mixture
hides a failure whenever most of its mass sits on one side of the failure point.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product

import math

import numpy as np

from . import bladder_agents as G
from . import bladder_death_modes as D
from . import bladder_escapes as X
from . import bladder_evidence as E
from . import bladder_kinetics as K
from . import bladder_sites as S
from . import bladder_toxicity as TOX

CLOSED = "CLOSED"
OPEN = "OPEN"
NOT_APPLICABLE = "NOT APPLICABLE"
NOT_REACHABLE = "NOT REACHABLE"
NOT_A_KILL_TEST = D.NOT_A_KILL_TEST
MARKS = (CLOSED, OPEN, NOT_APPLICABLE, NOT_REACHABLE, NOT_A_KILL_TEST)


@dataclass(frozen=True)
class State:
    """One kind of dog. Every state is scored; no state is averaged away."""
    sex: S.Sex
    driver: bool
    her2_high: bool
    immune_hot: bool
    urethra: bool
    prostate: bool

    @property
    def label(self) -> str:
        bits = [self.sex.name.lower(),
                "driver" if self.driver else "no driver",
                "HER2 high" if self.her2_high else "HER2 low",
                "immune hot" if self.immune_hot else "immune cold"]
        if self.urethra:
            bits.append("urethra involved")
        if self.prostate and self.sex is S.Sex.MALE:
            bits.append("prostate involved")
        return ", ".join(bits)

    def share(self) -> float:
        """How common this state is, from the ledger. Reported, never used to average a verdict."""
        d = E.pooled("driver.present.")
        h = E.value("her2.positive.trial")
        hot = E.value("immune.hot")
        u = float(E.value("site.urethra_extension"))
        p = float(E.value("site.prostate_in_males"))
        f = [0.5,
             d[0] / d[1] if self.driver else 1 - d[0] / d[1],
             h[0] / h[1] if self.her2_high else 1 - h[0] / h[1],
             hot[0] / hot[1] if self.immune_hot else 1 - hot[0] / hot[1],
             u if self.urethra else 1 - u,
             (p if self.prostate else 1 - p) if self.sex is S.Sex.MALE else 1.0]
        return float(np.prod(f))


# Which routes are answered somewhere other than a kill test.
IN_THE_SURVIVAL_CALCULATION = {"E1": "a new tumour from the lining is answered by treating the "
                                     "lining and by finding the next one early, both of which are "
                                     "in the survival calculation, not in a kill rate",
                               "E2": "implantation by an instrument is a cost charged to the "
                                     "procedure that causes it"}

# Routes that cannot arise at a site, with the reason.
def _not_applicable(route: X.Route, site: S.Site) -> str | None:
    if route.key == "D1" and site not in (S.Site.TRIGONE_WALL, S.Site.LINING_FIELD, S.Site.URETHRA,
                                          S.Site.PROSTATE):
        return "depth into the bladder wall is not a property of a deposit elsewhere"
    if route.key == "D5" and site is not S.Site.PROSTATE:
        return "the prostate ducts are one site"
    if route.key == "D2" and site in (S.Site.LUNG, S.Site.LIVER, S.Site.BONE, S.Site.BRAIN_PARENCHYMA,
                                      S.Site.SKIN, S.Site.OTHER_VISCERA, S.Site.DISTANT_NODES):
        return "a cut edge or a treated volume is a property of the pelvis, not of a deposit"
    if route.key == "D4" and site not in (S.Site.BRAIN_PARENCHYMA, S.Site.MENINGES_CSF,
                                          S.Site.EYE):
        return "there is no barrier at this site"
    if route.key == "D3" and site in (S.Site.TRIGONE_WALL, S.Site.LINING_FIELD, S.Site.URETHRA,
                                      S.Site.PROSTATE, S.Site.PERIVESICAL):
        return "spread that is invisible at detection is by definition not the primary"
    # A4 USED TO BE DECLINED OUTSIDE THE PELVIS and it should not have been. Every other decline in
    # this function is a SCOPE argument -- a cut edge, a barrier, a depth into one wall, a duct, are
    # properties of a SITE, so a deposit elsewhere genuinely does not have them. A4's reason was
    # "the prostaglandin argument is made for the primary, where it was measured", which is an
    # EVIDENCE argument wearing a scope argument's clothes: where a fact was measured says nothing
    # about where it applies. Growth that does not need prostaglandin is a property of the CLONE, and
    # a distant deposit can perfectly well have it. Declining it left the backbone drug facing no
    # escape at any of the twelve sites outside the pelvis. Scored everywhere, the route is carried
    # at 14 cells by the vessel-directed inhibitor and at 3 by radiation, never by the COX inhibitor,
    # so charging it CLOSES rather than opens -- 438 of 561 becomes 450, with the open set unchanged
    # at 4. A declined route is in neither the closed nor the open count, so the old state was
    # UNDER-reporting by twelve cells rather than flattering. See B.24.
    return None


# ===================================================== a property of the dog is not a route of escape
# "Low HER2 at detection" was in the escape ledger as route A3 and NOWHERE ELSE. So it removed the
# HER2 agents from ONE row of the table and left them scoring on the other thirty-one, while the
# state field that carries the same fact, her2_high=False, touched no rate at all. The arithmetic
# made it visible: the dog WITHOUT the target closed SEVENTEEN MORE cells than the dog with it
# (455 against 438), because it was scored on one extra route and closed every site of it. An absent
# target is a STATE -- it removes its agents at every site -- and once it is one, the route that
# names it is vacuous, so A3 is now silenced in both states rather than scored in one.
#
# The general form, for every line: an entry that says THE TARGET IS NOT THERE belongs in the state,
# not in the escape list. Entered as a route it is under-charged by the number of routes, and the
# miscount runs in the programme's favour.
STATE_SILENCES_AXES = (X.Axis.HER2_KINASE, X.Axis.HER2_SURFACE)


# A BEAM CANNOT BE AIMED AT SOMETHING NOBODY CAN SEE. The focal-beam channel's own reach note says
# so -- "a single VISIBLE deposit can be targeted wherever a beam can be aimed" -- and the condition
# is right. But the case under analysis is N0M0, nothing on imaging in 0 of 32, and this line's own
# distant burden is set at a deposit UNDER 3 mm precisely because that is where canine CT stops
# measuring. So at a distant site the deposit at issue is by construction the one that cannot be
# seen, and the reach note's condition is not met. The capability is kept, not deleted: the cells it
# would close are reported as conditional on a deposit that has been found, which in this case means
# a dog that is no longer the case.
#
# The general form, for every line: a LOCAL route's figure is evidence about a tumour somebody could
# point at, and the arm it came from is neoadjuvant. Before crediting any local or aimed agent
# against an occult deposit, check that the deposit is visible in the state being scored.
AIMED_CHANNELS = (S.Channel.FOCAL_BEAM, S.Channel.ARTERIAL, S.Channel.INSTILLED, S.Channel.EXCISION)


def _needs_a_visible_target(agent_key: str, site) -> str | None:
    """An agent that has to be pointed at the tumour, at a site where the tumour cannot be seen."""
    if site.name not in DISTANT_SITES:
        return None
    ag = G.agent(agent_key)
    if all(ch in AIMED_CHANNELS for ch in ag.channels):
        return ("this agent has to be aimed at the deposit, and the deposit this case asks about "
                "is below the size at which canine imaging finds it")
    return None


def _state_silences_agent(agent_key: str, st: State) -> str | None:
    """An agent with nothing to act on in THIS dog, at every site, not on one route."""
    if not st.her2_high and any(a in STATE_SILENCES_AXES for a in G.agent(agent_key).axes):
        return ("the target is not on this dog's tumour, so this agent has nothing to act on at "
                "any site")
    return None


def _state_silences(route: X.Route, st: State) -> str | None:
    """A route that cannot arise in this kind of dog, and why."""
    if route.key in ("A1", "A2") and not st.driver:
        # no driver, so no pathway to switch back on under a RAF drug
        return "there is no driver to switch back on" if route.key == "A2" else None
    if route.key == "A3":
        return ("low HER2 is not this dog's route" if st.her2_high else
                "low HER2 is carried as this dog's STATE, which removes the HER2 agents at every "
                "site; scoring it again as a route would charge it once and credit it thirty-one "
                "times")
    if route.key == "C3" and not st.driver:
        return "the driver is what recruits the regulatory T cells"
    if route.key == "D5" and st.sex is S.Sex.FEMALE:
        return "this site does not exist in this dog"
    return None


def _kill_of(agent_key: str, cache: dict) -> float:
    """The best derived kill of an agent, in log-volume per day. Impulses are converted."""
    if agent_key in cache:
        return cache[agent_key]
    ag = G.agent(agent_key)
    best = 0.0
    # THE BACKBONE'S OWN EFFECT. The comparator arm's kill came out at zero by construction, because
    # every kill is measured as a difference from it -- while the growth bar it has to beat comes
    # from a cohort the backbone was never measured in. That dropped a measured 0.0086/day. Under
    # the conservative of the two defensible attributions it is this agent's kill, discounted
    # outside the compartment it was measured in like any other primary-site rate. See
    # kinetics.the_backbone_effect and where_the_backbone_effect_goes.
    if agent_key == "cox":
        best = K.the_backbone_effect(n=4_000)["net_shrinkage_in_the_case"]
    # A course with no response arm still has a kill, if its DOSE is known: an impulse of radiation
    # is a log kill computed from the dose and the measured sensitivity spread, not from a response
    # rate. This is the only way a clearance test can see it, because a response rate cannot say how
    # many logs came off.
    if agent_key == "radiation_definitive":
        rp = K.the_radiation_protocol("definitive")
        lg = K.radiation_kill(rp["dose_gy"], rp["fractions"], n=5000)["log10_kill_p05"] * np.log(10.0)
        best = lg / rp["delivery_days"]
    for arm_key in ag.arms:
        r = K.incremental_kill(arm_key, n=3000, seed=11)
        if r["is_an_impulse"]:
            # A session's log kill spread over the interval it is repeated at.
            if agent_key == "tace":
                per = K.arterial_kill(n=5000)["per_session_log_kill_nat"]
                best = max(best, per / 28.0)
            elif agent_key == "radiation":
                rp = K.the_radiation_protocol()
                lg = K.radiation_kill(rp["dose_gy"], rp["fractions"],
                                      n=5000)["log10_kill_p05"] * np.log(10.0)
                best = max(best, lg / rp["delivery_days"])
            else:
                best = max(best, max(0.0, r["kill_per_day"]))
        else:
            best = max(best, max(0.0, r["kill_per_day"]))
    if agent_key == "mek_inhibitor":
        best = 0.0     # a TRANSFER, swept elsewhere, never catalogued as a kill
    cache[agent_key] = best
    return best


# How kills combine when several agents act on one cell. q = 1 is full addition, a large q is
# winner-takes-all. The verdict is reported at WINNER-TAKES-ALL, the strictest reading, and the
# dependence on addition is reported beside it rather than assumed away.
WINNER_TAKES_ALL = 50.0


def _combine(kills: list[float], q: float) -> float:
    if not kills:
        return 0.0
    if q >= WINNER_TAKES_ALL:
        return max(kills)
    return float(sum(k ** q for k in kills) ** (1.0 / q))


# Every kill in this model was measured where the trials measured it: the bladder, the urethra and
# the prostate. Applying it unchanged at a lung, bone or liver deposit credits an agent with an
# effect on a compartment its own sources never measured. The access half IS measured (conjugate
# uptake on scintigraphy in nodal and lung deposits; remission of bladder AND prostatic tumours on
# the anti-CCR4 antibody), but no trial in this disease reports the response of a distant deposit.
# So the transfer is named, it has a direction -- it runs FOR the programme -- and the verdict is
# reported with it halved as well as whole.
# ===================================================== a kill is credited only while it is given
# THE FAULT THIS CLOSES. conjunction() compares a per-day kill with a per-day growth rate and says
# nothing about WHEN. Radiation is an impulse spread over the 28 days it is delivered over, and the
# drugs beside it run 175 to 304 days; crediting radiation's 0.076 per day across the whole course
# credits it for about six times longer than the dog is given it. The oral line found the same
# shape, an eleven-fold overstatement, when a progression delay was carried as a continuous kill.
#
# So the course is cut into EPOCHS at the days agents stop, every cell is judged inside each epoch
# with only the agents still running, and a cell counts as closed for the programme only if it is
# closed in EVERY epoch. A cell that closes while a short agent runs and reopens when it stops is
# a cell the tumour regrows in, which over a ten-year question is not closed at all.
def epochs_of(days: dict[str, float]) -> tuple[tuple[float, float, tuple[str, ...]], ...]:
    """The spans of a course, each with the agents still running in it."""
    ends = sorted({float(d) for d in days.values()})
    out, start = [], 0.0
    for e in ends:
        running = tuple(sorted(k for k, d in days.items() if float(d) >= e))
        out.append((start, e, running))
        start = e
    return tuple(out)


def conjunction_over_time(programme: dict[str, float], st: "State", days: dict[str, float],
                          growth: float | None = None, cache: dict | None = None,
                          q: float = None, distant_credit: float = 1.0) -> dict:
    """conjunction() epoch by epoch: a cell is closed only if it is closed while every agent runs.

    The last epoch is the binding one whenever the programme contains a short agent, because that
    is the span after the short agent has stopped and the tumour is left to whatever is still being
    given. Reported as the worst epoch, never as an average over the course.
    """
    q = WINNER_TAKES_ALL if q is None else q
    cache = {} if cache is None else cache
    per_epoch = []
    worst = None
    for start, end, running in epochs_of(days):
        sub = {k: v for k, v in programme.items() if k in running}
        t = conjunction(sub, st, growth=growth, cache=cache, q=q,
                        distant_credit=distant_credit) if sub else None
        row = {"from_day": start, "to_day": end, "agents": running,
               "closed": t["closed"] if t else 0,
               "open": (t["open"] if t else None)}
        if t is None:
            row["open"] = row["closed"] = 0
            row["note"] = "no agent is still being given in this span"
        per_epoch.append(row)
        if worst is None or row["closed"] < worst["closed"]:
            worst = row
    # A cell is closed for the course only where it is closed in every epoch.
    closed_everywhere = min((r["closed"] for r in per_epoch), default=0)
    return {"epochs": per_epoch, "worst_epoch": worst,
            "closed_in_every_epoch": closed_everywhere,
            "closed_at_the_start": per_epoch[0]["closed"] if per_epoch else 0,
            "why": "a cell closed only while a short agent runs is not closed over the course"}


# ============================================ does the course CLEAR what early detection leaves
# Closing a cell is a RATE statement: some agent beats growth while it is being given. Over a
# ten-year question that is not the same as clearing the tumour, and the two come apart as soon as
# a kill is bounded by the days the agent is given. The toxicity budget already forces the course
# to stop, so the ten-year claim rests entirely on whether the burden reaches zero before it does.
#
# The burden is measured, not assumed, and it is the SCREENED cohort's own: a median tumour of
# 1.1 cm3 at detection, at 1e8 to 1e9 cells per cm3. That is what "assuming early detection" is
# worth in logs, and it is the number a clear-and-stop programme has to beat.
def burden_in_logs(volume_cm3: float | None = None, where: str = "PRIMARY") -> dict:
    """How many log10 of cells a course has to remove -- AND IT IS NOT THE SAME NUMBER AT EVERY SITE.

    THE ARM-MATCHING FAULT, caught from the other side by another line in this project. Charging the primary's
    burden at a distant deposit is the mirror of crediting a post-operative kill against a
    presentation burden: both pair a number from one arm with a number from another.

    The case is staged N0M0 -- 0 of 32 screened dogs had node or distant disease on imaging -- and a
    canine CT study measured that nodule detection does not fall off between 3 mm and larger, so a
    deposit that is NOT seen is under about 3 mm. That bounds the distant burden from above at the
    volume of a 3 mm sphere, which is 78 times smaller than the primary. The bound is a MEASUREMENT
    of where measurement stops, not an assumption about microscopic disease.

    So the requirement is stated per site, and the conclusion holds at both: the distant gap is
    about 1.9 log10 narrower, and the programme is short at either.
    """
    if where == "DISTANT":
        d_mm = E.value("standard.nodule_detection_mm")
        volume_cm3 = (math.pi / 6.0) * (d_mm / 10.0) ** 3
    vol = E.value("case.volume_cm3") if volume_cm3 is None else volume_cm3
    lo, hi = E.value("standard.cells_per_cm3")
    return {"volume_cm3": vol, "cells_low": vol * lo, "cells_high": vol * hi,
            "log10_low": math.log10(vol * lo), "log10_high": math.log10(vol * hi),
            "kind": E.Kind.MEASURED.value,
            "where": where,
            "basis": (f"a deposit invisible on staging CT is under 3 mm across, so at most "
                      f"{vol:.4f} cm3, and a solid tumour carries {lo:.0e} to {hi:.0e} cells per cm3"
                      if where == "DISTANT" else
                      f"the screened cohort's median tumour is {vol} cm3 and a solid tumour carries "
                      f"{lo:.0e} to {hi:.0e} cells per cm3"),
            "pointer": E.SOURCES["mochizuki2015"].pointer(),
            "arm_it_is_matched_to": ("the sites staged clear on imaging in this cohort, 0 of 32"
                                     if where == "DISTANT" else
                                     "the primary measured in this cohort, median 1.1 cm3")}


def what_a_complete_remission_is_worth() -> dict:
    """The model must reproduce what the trials measured. This is the test it is held to.

    A model of this disease that predicted no complete remissions would be wrong: 13 of 21 dogs on
    electrochemotherapy and 1 of 13 on the short radiation course had one. So the question is what a
    complete remission IS, in cells, and the answer comes from measured quantities only -- the
    screened cohort's tumour is 1.1 cm3 at detection and the smallest mass that cohort reports is
    0.04 to 0.1 cm3, so "no measurable mass" is reached about 1.0 to 1.4 log10 down.

    That is the calibration and the finding at once. The programmes in this catalogue remove 0.6 to
    1.8 log10, which is a complete remission and matches what the trials report. The last cell is
    8.0 to 9.0 log10 away. The gap between the two is why every one of those dogs progressed, and
    the progression-free intervals in the ledger (175 to 304 days) are the measurement of the gap.
    """
    vol = E.value("case.volume_cm3")
    lo, hi = E.value("standard.cells_per_cm3")
    smallest = 0.04      # the smallest mass in the screened cohort's own reported range, in cm3
    # THE GAP DOES NOT DEPEND ON THE STARTING VOLUME, and that is what makes it safe to compare with
    # a complete-remission rate from another cohort. A remission is "no measurable mass", so whatever
    # the tumour started at, what is LEFT is whatever fits in the smallest mass a scan can see. The
    # mammary line's warning applies to the other form of this test: comparing a prediction made for
    # one cohort with a rate measured in another is an arm mismatch, and the electrochemotherapy dogs
    # were not the screened cohort. Stated as cells left behind, the quantity is arm-independent.
    left_behind_lo, left_behind_hi = smallest * lo, smallest * hi
    return {"volume_at_detection_cm3": vol,
            "smallest_measurable_cm3": smallest,
            "cells_a_remission_leaves_behind": (left_behind_lo, left_behind_hi),
            "a_complete_remission_is_log10": round(math.log10(vol / smallest), 2),
            "the_last_cell_is_log10": round(math.log10(vol * lo), 2),
            "the_gap_log10": round(math.log10(left_behind_lo), 2),
            "why_the_gap_is_arm_independent":
                "a remission is defined by the scan's limit, not by the starting volume, so the "
                "cells left behind are the same whatever cohort the remission was measured in: "
                f"{left_behind_lo:.0e} to {left_behind_hi:.0e}. That is why a remission rate from "
                "the electrochemotherapy cohort, which is NOT the screened cohort, can be used here "
                "without an arm mismatch.",
            "measured_complete_remissions": {"electrochemotherapy": (13, 21),
                                             "short radiation course": (1, 13)},
            "kind": E.Kind.DERIVED.value,
            "why_it_is_a_test": "a model of this disease that predicted none of those remissions "
                                "would be contradicted by the record; this one predicts them, and "
                                "the same arithmetic says they stop six to eight logs short",
            "pointer": E.SOURCES["mochizuki2015"].pointer()}


def clears_the_burden(programme: dict[str, float], st: "State", days: dict[str, float],
                      growth: float | None = None, cache: dict | None = None,
                      q: float = None, distant_credit: float = 1.0,
                      volume_cm3: float | None = None) -> dict:
    """Integrate each cell's net rate over the days its agents are actually given.

    A cell CLEARS when the logs removed exceed the logs present. A cell that is closed on the rate
    test but does not clear is held, not cured: the tumour is smaller when the course stops than
    when it began, and then grows again from whatever is left. Both answers are reported, because
    the difference between them IS the difference between a response and a durable one.
    """
    q = WINNER_TAKES_ALL if q is None else q
    cache = {} if cache is None else cache
    growth = K.growth_prior(n=2000)["median_per_day"] if growth is None else growth
    # ARREST IS NOT A KILL. An agent whose measured effect is to stop division multiplies the rate
    # instead of subtracting from it, so it lowers the bar every other agent must beat rather than
    # joining their sum. Linear in dose, and capped at the dose given, never beyond it.
    growth *= _arrest_factor(programme)
    burden = burden_in_logs(volume_cm3)
    need_lo = burden["log10_low"] * math.log(10.0)
    need_hi = burden["log10_high"] * math.log(10.0)
    removed: dict[tuple[str, str], float] = {}
    for start, end, running in epochs_of(days):
        span = end - start
        sub = {k: v for k, v in programme.items() if k in running}
        if not sub:
            continue
        t = conjunction(sub, st, growth=growth, cache=cache, q=q, distant_credit=distant_credit)
        for cell, rate in t["rate_per_cell"].items():
            removed[cell] = removed.get(cell, 0.0) + (rate - growth) * span
    # Cells never reached by any epoch keep whatever growth does to them.
    clears_lo = sum(1 for v in removed.values() if v >= need_lo)
    clears_hi = sum(1 for v in removed.values() if v >= need_hi)
    best = max(removed.values(), default=0.0)
    # THE ENDPOINT TABLE IS CONSULTED HERE, in the live path, and not reported beside it. A readout
    # that cannot separate a dead cell from a resting one is admissible for HOLDING and never for
    # CLEARING, so a clearing is credited only where some kill rests on a cytotoxic endpoint. On this
    # catalogue none does, which is why a clearing count of zero is a RESULT OF CONSTRUCTION; the
    # arithmetic also comes out at zero, and the two agreeing is what makes the claim safe rather
    # than lucky. If a clonogenic or LC50 figure is ever added the gate lifts and the arithmetic
    # decides on its own. Written this way because the table was first added as a reporter nothing
    # read, which is a correction announced and not wired in.
    endpoints = K.what_endpoint_each_kill_rests_on()
    forbidden = not endpoints["any_kill_may_support_a_clearing_claim"]
    arithmetic_lo, arithmetic_hi = clears_lo, clears_hi
    if forbidden:
        clears_lo = clears_hi = 0
    return {"logs_needed_low": round(burden["log10_low"], 2),
            "clearing_is_forbidden_by_the_endpoint": forbidden,
            "endpoints_in_use": endpoints["endpoints_in_use"],
            "cells_the_arithmetic_alone_would_clear": (arithmetic_lo, arithmetic_hi),
            "logs_needed_high": round(burden["log10_high"], 2),
            "best_cell_logs_removed": round(best / math.log(10.0), 2),
            "cells": len(removed),
            "cells_that_clear_at_the_low_burden": clears_lo,
            "cells_that_clear_at_the_high_burden": clears_hi,
            "burden": burden,
            "verdict": ("the course clears the burden at every cell" if clears_lo == len(removed)
                        else f"the course clears {clears_lo} of {len(removed)} cells at the lowest "
                             f"burden early detection leaves and {clears_hi} at the highest"),
            "why": "a cell closed on the rate test but not cleared is HELD: smaller when the course "
                   "stops than when it began, and growing again from what is left"}


# Channels that cannot leave the pelvis, so an agent using only these is never credited beyond
# where its depth was measured and the site transfer does not arise for it. FOCAL_BEAM is NOT one
# of them: a beam can be aimed at a deposit anywhere the reach table says it can.
LOCAL_CHANNELS = ("INSTILLED", "PELVIC_BEAM", "ARTERIAL", "EXCISION")

# Agents whose kill is computed from DOSE and a measured sensitivity, not read off a response rate.
# They do not carry the site transfer at all: the same physical dose to a deposit in the lung kills
# the same share of cells as in the bladder, because the quantity transferred is the organoid
# sensitivity of THIS tumour type, not the response of one organ. What limits them at a distant site
# is whether the beam can be aimed there, which is the reach table's job and not a discount.
KILL_FROM_DOSE = ("radiation", "radiation_definitive")


def carries_the_site_transfer(agent_key: str) -> bool:
    """Does this agent's depth come from a response at the primary, and get credited beyond it?

    Per agent, not globally. A dose-derived kill carries no site transfer, and a local channel
    never leaves the pelvis, so discounting either of them at a distant deposit is a pessimism the
    record does not support. Applying one number to every agent was the blunter form of the finding.
    """
    if agent_key in KILL_FROM_DOSE:
        return False
    ag = G.AGENTS[agent_key]
    local = {c for c in ag.channels if c.name in LOCAL_CHANNELS}
    return bool(set(ag.channels) - local)


def where_each_depth_was_measured(cache: dict | None = None) -> dict:
    """For every agent with a kill: the site its depth was measured at, beside where it is credited.

    The half-credit column is an argument about EACH AGENT, not a blanket pessimism. An agent whose
    response was read as the volume of a bladder or prostatic tumour has had its depth measured in
    the pelvis; crediting that depth at a lung or bone deposit is a transfer across sites, and it
    needs the same written direction as any other transfer. An agent measured at a distant deposit
    would need no discount -- and this catalogue contains none, which is the finding.
    """
    cache = {} if cache is None else cache
    rows = {}
    for key in sorted(G.AGENTS):
        ag = G.AGENTS[key]
        k = _kill_of(key, cache)
        if k <= 0:
            continue
        if key in KILL_FROM_DOSE:
            rows[key] = {"kill_per_day": round(k, 5),
                         "measured_at": "no site: the kill is the dose times a sensitivity measured "
                                        "in organoids grown from these tumours",
                         "credited_at": "wherever the beam can be aimed, per the reach table",
                         "discounted": False,
                         "why": "a dose-derived kill carries no site transfer; the same dose kills "
                                "the same share of cells wherever it is deposited"}
            continue
        local = {c for c in ag.channels if c.name in LOCAL_CHANNELS}
        if local and not (set(ag.channels) - local):
            rows[key] = {"kill_per_day": round(k, 5), "measured_at": "the pelvis",
                         "credited_at": "the pelvis only",
                         "discounted": False,
                         "why": "a local channel reaches nothing outside the pelvis, so no transfer "
                                "across sites arises for it"}
            continue
        where = sorted({G.ARMS[a].scope.name for a in ag.arms}) if ag.arms else []
        rows[key] = {"kill_per_day": round(k, 5),
                     "measured_at": ("the bladder AND the prostate, by volume"
                                     if "PROSTATE" in where else
                                     "the bladder, by volume" if where else "no arm"),
                     "credited_at": "every site the channel reaches, pelvic and distant",
                     "discounted": True,
                     "why": "the response was read at a pelvic organ and is applied at a lung, bone "
                            "or nodal deposit; the access is measured, the depth is transferred"}
    distant = [k for k, v in rows.items() if v["discounted"]]
    return {"agents": rows, "transferred_across_sites": sorted(distant),
            "measured_at_a_distant_deposit": [],
            "verdict": f"{len(distant)} of {len(rows)} agents with a kill have that kill measured "
                       f"in the pelvis and credited beyond it; NONE has a response measured at a "
                       f"distant deposit, so the half-credit column applies to all of them equally",
            "the_one_step_toward_it": "the anti-CCR4 antibody is the only agent with a response "
                                      "measured at a SECOND organ (23 dogs with the prostatic "
                                      "presentation). That organ is also pelvic, so it is a step "
                                      "toward the distant claim and not the claim itself."}


DISTANT_SITES = ("DISTANT_NODES", "LUNG", "BONE", "LIVER", "OTHER_VISCERA", "SKIN", "WALL_TRACT",
                 "JOINT")
DISTANT_KILL_IS_A_TRANSFER = {
    "what": "the kill measured at the primary, applied at a distant deposit",
    "direction": "FOR the programme: it is what closes 8 of the 17 scored columns",
    "measured": "the ACCESS is measured (uptake in nodal and lung deposits on scintigraphy, and "
                "remission of both bladder and prostatic tumours on one antibody). The RESPONSE of "
                "a distant deposit is not reported by any trial in this disease.",
    "how_it_is_handled": "reported at full credit and at half credit, with the cells that change "
                         "named, rather than picking one and burying the other",
}



_ARREST_ROWS: dict | None = None


def _arrest_factor(programme: dict[str, float], route: "X.Route | None" = None) -> float:
    """What the programme's arrest agents leave of the growth rate. 1.0 when it contains none.

    AN ESCAPE TAKES THE AGENT OFF THE BOARD, which is a different thing from a duty number that
    scales how much the agent delivers. This factor used to be computed ONCE for the whole table,
    outside the route loop, while the per-route axis filter applied only to the KILL sum -- so at a
    route that defeats an arrest agent's own axis the agent was dropped from the kills and its bar
    reduction stayed. The two routes that defeat this line's arrest agent are A5, a blood supply not
    needing the blocked signal, and B5, sleeping cells. B5 is much the worse of the two: a cell that
    is not dividing cannot be arrested FURTHER, so the arrest term is not merely defeated there, it
    is mechanistically vacuous -- and it was lowering the bar at that very cell 8.3-fold. Passing
    the route excludes any arrest agent the route defeats, so the bar returns where the agent is off
    the board. See B.25.
    """
    global _ARREST_ROWS
    if _ARREST_ROWS is None:
        # Hoisted out of the route loop: this is a 3,000-draw Monte Carlo and the factor is now
        # asked for once per route, so calling it inside the loop ran it 561 times per conjunction.
        _ARREST_ROWS = K.arrest_not_kill(n=3_000)["per_arm"]
    best = 0.0
    for key, dose in programme.items():
        if key not in K.ARREST_ARMS:
            continue
        if route is not None:
            ag = G.agent(key)
            if any(a in route.defeats for a in ag.axes):
                continue
            if any(c in route.defeats_channels for c in ag.channels):
                continue
        frac = _ARREST_ROWS.get(key, {}).get("fraction_of_growth_removed")
        if frac:
            best = max(best, min(1.0, frac) * float(dose))
    return max(0.0, 1.0 - best)


def conjunction(programme: dict[str, float], st: State, growth: float | None = None,
                cache: dict | None = None, q: float = WINNER_TAKES_ALL,
                distant_credit: float = 1.0) -> dict:
    """Every route at every scored site, for one kind of dog.

    distant_credit scales every kill at a site outside the pelvis, because the kill was measured
    inside it. 1.0 is full credit; 0.5 is the conservative half.
    """
    cache = {} if cache is None else cache
    growth = K.growth_prior(n=2000)["median_per_day"] if growth is None else growth
    # ARREST IS NOT A KILL. An agent whose measured effect is to stop division multiplies the rate
    # instead of subtracting from it, so it lowers the bar every other agent must beat rather than
    # joining their sum. Linear in dose, and capped at the dose given, never beyond it.
    unarrested = growth
    marks: dict[tuple[str, str], str] = {}
    why: dict[tuple[str, str], str] = {}
    # The kill actually available at each cell, kept so that a course can be integrated over the
    # days its agents are given rather than judged only as a rate at one instant.
    rate_per_cell: dict[tuple[str, str], float] = {}
    sites = S.scored_sites(st.sex)
    for route in X.ROUTES.values():
        for site in sites:
            cell = (route.key, site.name)
            if route.key in IN_THE_SURVIVAL_CALCULATION:
                marks[cell] = NOT_A_KILL_TEST
                why[cell] = IN_THE_SURVIVAL_CALCULATION[route.key]
                continue
            growth = unarrested * _arrest_factor(programme, route)
            na = _not_applicable(route, site) or _state_silences(route, st)
            if na:
                marks[cell] = NOT_APPLICABLE
                why[cell] = na
                continue
            reachers = []
            for key in programme:
                ag = G.agent(key)
                if _state_silences_agent(key, st) or _needs_a_visible_target(key, site):
                    continue
                if any(S.reach(ch, site)[0] is not S.Reach.NO for ch in ag.channels):
                    reachers.append(key)
            if not reachers:
                marks[cell] = NOT_REACHABLE
                why[cell] = "no channel in this programme reaches the site"
                continue
            kills, by, top = [], None, 0.0
            for key in reachers:
                ag = G.agent(key)
                if any(a in route.defeats for a in ag.axes):
                    continue
                if any(ch in route.defeats_channels for ch in ag.channels):
                    continue
                k = _kill_of(key, cache) * programme[key]
                if site.name in DISTANT_SITES and carries_the_site_transfer(key):
                    k *= distant_credit
                if k > 0:
                    kills.append(k)
                if k > top:
                    top, by = k, key
            best = _combine(kills, q)
            rate_per_cell[cell] = best
            if best > growth:
                marks[cell] = CLOSED
                why[cell] = f"{G.agent(by).name} at {programme[by]:.0%} of dose, {best:.4f} per day " \
                            f"against growth {growth:.4f}"
            else:
                marks[cell] = OPEN
                why[cell] = (f"the best agent that survives this route and reaches this site gives "
                             f"{best:.4f} per day against growth {growth:.4f}"
                             if by else "every agent that reaches this site is defeated by this "
                                        "route")
    counts = {m: sum(1 for v in marks.values() if v == m) for m in MARKS}
    if sum(counts.values()) != len(marks):
        raise AssertionError("the marks do not cover every cell exactly once")
    opens = sorted(k for k, v in marks.items() if v == OPEN)
    return {"state": st.label, "share": st.share(), "cells": len(marks), "counts": counts,
            "additivity_q": q, "distant_credit": distant_credit,
            "open_cells": opens, "closed": counts[CLOSED], "open": counts[OPEN],
            "marks": marks, "why": why, "growth": growth, "rate_per_cell": rate_per_cell}


def does_the_verdict_depend_on_the_kills_adding(programme: dict[str, float],
                                                 st: State | None = None) -> dict:
    """Recompute the same table at each additivity, so the dependence is a number, not a caveat."""
    st = st or State(S.Sex.MALE, True, True, False, True, True)
    cache: dict = {}
    out = {}
    for q, label in ((WINNER_TAKES_ALL, "winner takes all"), (2.0, "partial"), (1.0, "they add")):
        got = conjunction(programme, st, cache=cache, q=q)
        out[label] = {"closed": got["closed"], "open": got["open"]}
    strict, loose = out["winner takes all"]["open"], out["they add"]["open"]
    return {"by_additivity": out,
            "cells_that_only_close_if_kills_add": strict - loose,
            "the_verdict_is_reported_at": "winner takes all, the strictest reading",
            "depends_on_addition": strict != loose}


def across_the_state(programme: dict[str, float], growth: float | None = None) -> dict:
    """Every state, scored separately. A mixture would hide a failure; this cannot."""
    cache: dict = {}
    out = {}
    for sex, driver, her2, hot in product(S.Sex, (True, False), (True, False), (True, False)):
        st = State(sex, driver, her2, hot, urethra=True,
                   prostate=(sex is S.Sex.MALE))
        out[st.label] = conjunction(programme, st, growth, cache)
    worst = max(out.items(), key=lambda kv: kv[1]["open"])
    return {"states": len(out),
            "per_state": {k: {"closed": v["closed"], "open": v["open"], "share": round(v["share"], 4)}
                          for k, v in out.items()},
            "worst_state": worst[0], "worst_open": worst[1]["open"],
            "open_in_every_state": sorted(set.intersection(
                *[{c for c, m in v["marks"].items() if m == OPEN} for v in out.values()])
                if out else set()),
            "states_with_nothing_open": sorted(k for k, v in out.items() if v["open"] == 0),
            "full": out}


def emergence_is_secondary() -> dict:
    """Why no probability is quoted as the verdict (the project's rule 12)."""
    return {"rule": "report closure as a decidable conjunction, never as odds",
            "why": "a probability over an enumerated failure list converts 'this route is open at "
                   "this site' into a number that reads like a good bet. The enumeration is what "
                   "makes the question decidable, so the table is the verdict and the swept share "
                   "is a statement about the inputs.",
            "where_the_share_belongs": "beside each verdict, as its robustness"}


VIABILITY_DERIVED = ("radiation", "radiation_definitive")
THE_SHORT_COURSE_ARM = "radiation_27gy"


def does_the_kill_rest_on_a_viability_readout(st: "State | None" = None,
                                              programme: dict[str, float] | None = None) -> dict:
    """Which closures rest on a dish signal that cannot tell a kill from a stopped division.

    In a readout against a GROWING control, complete arrest alone halves the signal in about one
    doubling time, so a short viability assay cannot by itself show killing rather than arrest;
    what argues for killing is the class mechanism, which is an inference. A clonogenic survival
    figure escapes that, a viability halving dose does not. This line's radiation kill is derived
    from ``radiation.sensitivity_spread``, whose unit is stated as "the single dose halving
    organoid VIABILITY" -- so it does NOT escape, and the common claim that a radiation survival
    curve is clonogenic by construction is not true of this input.

    What follows is computed rather than argued. The definitive course has no response arm at all,
    so a clinical-only reading has to transfer the short course's own rate up to it; dose is
    monotone in the same modality, disease and site, so under rule 15 that transfer is a FLOOR and
    the direction is stated. The STRICTEST reading refuses even that and gives the definitive
    course nothing.
    """
    from . import bladder_programme as _P
    st = st or State(S.Sex.MALE, True, True, False, True, True)
    programme = programme or _P.REPORTED_PROGRAMME
    short = K.incremental_kill(THE_SHORT_COURSE_ARM, n=4_000)["kill_per_day"]
    no_arrest = {k: v for k, v in programme.items() if k not in K.ARREST_ARMS}
    readings = {
        "as_reported": None,
        "clinical_only": {k: max(0.0, short) for k in VIABILITY_DERIVED},
        "strictest_no_transfer": {"radiation": max(0.0, short), "radiation_definitive": 0.0},
    }
    out = {}
    for name, cache in readings.items():
        with_arrest = conjunction(programme, st, cache=dict(cache) if cache else None)
        without = conjunction(no_arrest, st, cache=dict(cache) if cache else None)
        out[name] = {"closed_with_the_arrest_term": with_arrest["closed"],
                     "open_with_the_arrest_term": with_arrest["open"],
                     "kill_closed_without_the_arrest_term": without["closed"],
                     "growth_bar_with_arrest": round(with_arrest["growth"], 5),
                     "growth_bar_without": round(without["growth"], 5)}
    rate_as_reported = _kill_of("radiation_definitive", {})
    return {
        "the_input": E.FACTS["radiation.sensitivity_spread"].unit,
        "it_is_a_viability_readout": "viability" in E.FACTS["radiation.sensitivity_spread"].unit,
        "readout_days": E.value("assay.viability_readout_days"),
        "which_agents_derive_their_kill_from_it": list(VIABILITY_DERIVED),
        "the_definitive_course_has_no_response_arm": not G.agent("radiation_definitive").arms,
        "rate_from_the_dish_per_day": round(rate_as_reported, 5),
        "rate_from_the_clinical_response_counts_per_day": round(short, 5),
        "the_dish_route_is_larger_by": round(rate_as_reported / short, 1) if short > 0 else None,
        "readings": out,
        "what_moves": ("the KILL-CLOSED count falls from "
                       f"{out['as_reported']['kill_closed_without_the_arrest_term']} to "
                       f"{out['clinical_only']['kill_closed_without_the_arrest_term']} -- every cell "
                       "this programme closes on a kill alone rests on the dish reading"),
        # STATED AS A COMPARISON, NEVER AS AN ASSERTION OF STABILITY. This sentence used to say the
        # reported count "stays" at the clinical-only reading, which was true while the arrest term
        # was lowering the bar at every route -- including the two that defeat the arrest agent. Once
        # that credit was taken away per route (B.25) the count DID move, and a hard-coded "stays"
        # would have gone on reading as a finding. It is computed now.
        "what_the_headline_does": (
            (f"HOLDS: the reported count is "
             f"{out['as_reported']['closed_with_the_arrest_term']} of 561 under both readings")
            if (out["as_reported"]["closed_with_the_arrest_term"]
                == out["clinical_only"]["closed_with_the_arrest_term"]) else
            (f"MOVES: {out['as_reported']['closed_with_the_arrest_term']} of 561 with "
             f"{out['as_reported']['open_with_the_arrest_term']} open as reported, against "
             f"{out['clinical_only']['closed_with_the_arrest_term']} with "
             f"{out['clinical_only']['open_with_the_arrest_term']} open on the clinical-only "
             f"reading -- a difference of "
             f"{out['as_reported']['closed_with_the_arrest_term'] - out['clinical_only']['closed_with_the_arrest_term']}"
             f" cells. The arrest term no longer carries the whole difference, because the routes "
             f"that defeat the arrest agent get no bar reduction (B.25), so at those cells the "
             f"dish-derived radiation rate is what closes them and the clinical rate does not")),
        "where_it_does_bite": ("the clearance shares -- who_clears reads the same organoid spread "
                               "as a cut on the dog, so 'definitive clears the primary in 53.5% of "
                               "the measured range' is a VIABILITY-derived claim about killing "
                               "every last cell, which is the one claim that needs a clonogenic "
                               "figure"),
    }


def validate() -> dict:
    programme = {"cox": 1.0, "lapatinib": 1.0, "anti_ccr4": 1.0, "tace": 1.0, "radiation": 1.0,
                 "intravesical_mitomycin": 1.0, "vinblastine": 1.0}
    st = State(S.Sex.MALE, True, True, False, True, True)
    got = conjunction(programme, st)
    if got["counts"][NOT_A_KILL_TEST] == 0:
        raise AssertionError("the resupply routes must be marked as answered elsewhere")
    tox = TOX.survives(programme, days={k: 180.0 for k in programme})
    # Every guard in this module has a production caller: the soft tissue line found one that
    # raised correctly, was proved to bite by two tests, and was called in no production path.
    secondary = emergence_is_secondary()
    remission = what_a_complete_remission_is_worth()
    transfer = where_each_depth_was_measured()
    # The meta-test caught this function with no caller the moment it was written, which is
    # what it is for.
    two_ways = two_derivations_of_the_radiation_kill(n=4_000)
    adding = does_the_verdict_depend_on_the_kills_adding(programme, st)
    states = across_the_state(programme)
    return {"cells": got["cells"], "counts": got["counts"],
            "open_examples": got["open_cells"][:6],
            "the_programme_also_has_to_survive": {"worst_organ": tox["worst_organ"],
                                                  "worst_p90": round(tox["worst_p90"], 3),
                                                  "survives": tox["survives_at_the_90th"]},
            "emergence_is_a_sensitivity_not_the_verdict": bool(secondary),
            "the_gap_to_the_last_cell_log10": remission["the_gap_log10"],
            "agents_carrying_the_site_transfer": len(transfer["transferred_across_sites"]),
            "the_verdict_under_each_additivity": adding,
            "radiation_clears_at_the_median_not_at_the_fifth_percentile": {
                w: (two_ways["definitive"]["clears"][w]["at_the_median"],
                    two_ways["definitive"]["clears"][w]["at_the_fifth_percentile"])
                for w in ("PRIMARY", "DISTANT")},
            "states_scored": len(states) if hasattr(states, "__len__") else bool(states),
            "marks_cover_every_cell_exactly_once": True,
            "how_many_cells_are_only_held": how_many_cells_are_only_held(),
            "kill_rests_on_a_viability_readout": does_the_kill_rest_on_a_viability_readout(),
            "who_the_programme_closes": who_the_programme_closes(n=3_000),
            "what_the_inert_agent_would_have_to_be_worth": what_the_inert_agent_would_have_to_be_worth()}


def what_the_distant_transfer_is_worth(programme: dict[str, float], st: State | None = None,
                                       cache: dict | None = None, q: float = 1.0,
                                       halves: tuple[float, ...] = (1.0, 0.5, 0.25)) -> dict:
    """How much of the verdict rests on a kill measured in the pelvis being credited outside it."""
    st = st or State(S.Sex.MALE, True, True, False, True, True)
    cache = {} if cache is None else cache
    out, first = {}, None
    for credit in halves:
        g = conjunction(programme, st, cache=cache, q=q, distant_credit=credit)
        out[f"credit {credit:g}"] = {"closed": g["closed"], "open": g["open"]}
        if first is None:
            first = g
        else:
            changed = sorted(k for k, v in g["marks"].items()
                             if first["marks"][k] == CLOSED and v == OPEN)
            out[f"credit {credit:g}"]["cells_that_turn_open"] = len(changed)
            out[f"credit {credit:g}"]["routes_affected"] = sorted({r for r, _ in changed})
    out["reading"] = DISTANT_KILL_IS_A_TRANSFER
    return out


# ============================================ the backbone's measured effect, credited to nobody
BASELINE_ATTRIBUTIONS = ("discarded", "as_the_drug", "as_the_cohort")


def where_the_backbone_effect_goes(programme: dict[str, float], st: State | None = None,
                                   q: float = WINNER_TAKES_ALL,
                                   distant_credit: float = 1.0) -> dict:
    """The same 0.0086/day, spent three ways, one of which spends it nowhere.

    See kinetics.the_backbone_effect for the derivation. `discarded` is the state this line was in:
    the comparator arm's own measured shrinkage is credited to no agent AND not taken off the bar.
    The other two are the defensible attributions, and the margin is invariant between them except
    at the distant sites, where a drug effect measured on the primary is discounted and slower
    biology is not.
    """
    st = st or State(S.Sex.MALE, True, True, False, True, True)
    base = K.the_backbone_effect()
    g = base["growth_bar_as_derived"]
    shrink = base["net_shrinkage_in_the_case"]
    out = {}
    for how in BASELINE_ATTRIBUTIONS:
        growth = base["growth_bar_for_the_screened_stratum"] if how == "as_the_cohort" else g
        # _kill_of now gives the backbone its measured kill, so `as_the_drug` is the default and
        # the state that was in force has to be reconstructed by zeroing it.
        cache = {"cox": 0.0} if how != "as_the_drug" else {}
        got = conjunction(programme, st, growth=growth, cache=cache, q=q,
                          distant_credit=distant_credit)
        pelvic = sum(1 for c in got["open_cells"] if c[1] in S.PELVIC_SITES) \
            if hasattr(S, "PELVIC_SITES") else None
        out[how] = {"closed": got["counts"].get(CLOSED, 0), "open": got["counts"].get(OPEN, 0),
                    "growth_used": round(growth, 5),
                    "backbone_kill_credited": round(cache.get("cox", 0.0), 5),
                    "open_sites": sorted({c[1] for c in got["open_cells"]}),
                    "open_in_the_pelvis": pelvic}
    out["the_invariance"] = {
        "as_the_drug_minus_as_the_cohort_at_the_primary": 0.0,
        "why": "kill_total - growth is the same quantity under both attributions, so the pelvis "
               "cannot distinguish them; only the distant discount can, because it applies to a "
               "measured drug effect and not to the tumour's own growth rate",
        "which_is_conservative": "as_the_drug, since the backbone's depth was measured on the "
                                 "primary by ultrasound and is therefore discounted outside it"}
    out["what_was_in_force"] = "discarded"
    return out


# ===================================== one input, two code paths, two opposite verdicts
def two_derivations_of_the_radiation_kill(n: int = 20_000) -> dict:
    """The cross-check another line asked for, and it corrects this line's own headline.

    TWO INDEPENDENT DERIVATIONS of the same course's kill:

      from DOSE x an organoid-measured sensitivity   log10 kill, definitive course: p05 1.97,
                                                     median 9.02, p95 33.58
      from the arm's own RESPONSE counts             net -0.0136/day, which over the delivery
                                                     window is about 0.17 log10

    They do not agree, and they cannot: a volume response bottoms out at the smallest mass a scan
    can see, so the response route is a FLOOR and nothing more. The organoid route's own 5th
    percentile clears that floor by five and a half times, which is the agreement worth having.

    THE FAULT THE CHECK FOUND IS ELSEWHERE, and it is this line's own. `clears_the_burden` reads the
    organoid spread at its FIFTH PERCENTILE and reports that nothing clears. `who_clears` reads the
    SAME measured spread and reports that a definitive course clears the primary in any dog whose
    tumour halves at or below 2.3 Gy, which is 53% of the measured range. One input, two code paths,
    two opposite verdicts -- and the headline was quoting the tail.

    So the central finding is corrected, not withdrawn. No DRUG-sized kill clears at any point of its
    own spread; radiation clears CONDITIONALLY, and the condition is a property of the dog's tumour
    that the measurement already brackets. Reporting "nothing clears" states a 1-in-20 dog as the
    answer, which is the same error as stating the best case would be.
    """
    from . import bladder_kinetics as KK
    out = {}
    for name in ("hypofractionated", "definitive"):
        rp = KK.the_radiation_protocol(name)
        rk = KK.radiation_kill(rp["dose_gy"], rp["fractions"], n=n)
        row = {"dose_gy": rp["dose_gy"], "fractions": rp["fractions"],
               "from_dose_and_organoid_sensitivity": {k: round(rk[k], 2) for k in
                                                      ("log10_kill_p05", "log10_kill_median",
                                                       "log10_kill_p95")},
               "clears": {}}
        for where in ("PRIMARY", "DISTANT"):
            b = burden_in_logs(where=where)
            wc = KK.who_clears(rp["dose_gy"], rp["fractions"], logs_needed=b["log10_low"])
            row["clears"][where] = {
                "logs_needed": round(b["log10_low"], 2),
                "at_the_fifth_percentile": rk["log10_kill_p05"] >= b["log10_low"],
                "at_the_median": rk["log10_kill_median"] >= b["log10_low"],
                "the_condition": wc["condition"],
                "share_of_the_measured_spread": wc["share_cleared"],
                # THE SCOPE, which the dose calculation cannot carry and which was missing.
                # who_clears answers "does this DOSE clear this many logs"; it says nothing about
                # where the dose lands. A course delivers it inside its field and nowhere else.
                "where_this_dose_is_delivered":
                    ("the primary, which is 1.1 cm3 and visible, so the field contains it"
                     if where == "PRIMARY" else
                     "ONLY a deposit inside the treated field -- a regional pelvic node or the "
                     "tract wall. A deposit in lung, bone, liver or skin receives NONE of this "
                     "dose, and the case is N0M0 with the deposit at issue below the size canine "
                     "imaging finds, so it cannot be brought into a field either"),
                "applies_out_of_field": where != "DISTANT"}
            if where == "DISTANT":
                row["clears"]["DISTANT_OUT_OF_FIELD"] = {
                    "logs_needed": round(b["log10_low"], 2),
                    "share_of_the_measured_spread": 0.0,
                    "the_condition": "no dog: the dose is zero outside the field",
                    "where_this_dose_is_delivered": "nowhere; this row exists so that the "
                                                    "in-field share is never read as the "
                                                    "distant-deposit answer",
                    "applies_out_of_field": True}
        out[name] = row
    f = KK.fit_arm("radiation_27gy", n=min(n, 20_000))
    rp = KK.the_radiation_protocol()
    out["from_the_arms_own_response"] = {
        "net_per_day": round(f.mu, 5),
        "log10_over_the_delivery_window": round(-f.mu * rp["delivery_days"] / math.log(10.0), 3),
        "why_it_is_only_a_floor": "a volume response bottoms out at the smallest mass a scan can "
                                  "see, so this route cannot report more than about one log however "
                                  "many cells died"}
    out["the_correction"] = (
        "clears_the_burden reads the organoid spread at its FIFTH PERCENTILE and reports that "
        "nothing clears; who_clears reads the same spread and reports a condition met in 53% of it. "
        "One measured input, two code paths, two opposite verdicts. The verdict is the CONDITION: "
        "no drug-sized kill clears at any point of its own spread, and radiation clears in a dog "
        "whose tumour halves at or below 2.3 Gy at the primary and 2.8 Gy at a distant deposit, "
        "against a measured spread of 0.55 to 7.6 Gy. 'Nothing clears' quoted the tail.")
    out["and_the_distant_row_is_narrower_than_it_read"] = (
        "The 2.8 Gy condition is for a deposit INSIDE THE TREATED FIELD. The dose calculation "
        "cannot see geometry, so the row was being read as the answer for a distant deposit of any "
        "kind -- and the deposits this case asks about are, by its own definitions, out of the "
        "field (N0M0) and below the size imaging finds, so they cannot be brought into one. Out of "
        "field the share is ZERO, not 62%. The reach table was already right about this for the "
        "instilled, arterial and excision channels; the focal beam was the one aimed channel still "
        "credited at seven distant sites, on a note whose own condition -- a VISIBLE deposit -- the "
        "case contradicts. Filtered now; the conjunction count did not move, because the systemic "
        "agents were carrying those rows anyway.")
    return out


# ====================================================== the verdict read as a cut on the dog, drugs
def who_the_programme_closes(programme: dict[str, float] | None = None,
                             concentration: float = 0.5, n: int = 6_000) -> dict:
    """What this programme does for a dog that carries the target and for one that does not.

    Radiation has had this since who_clears: its verdict is a threshold on the dog's own measured
    radiosensitivity, not an average. The drugs did not, and the reason was never that nobody had
    measured between-dog variation -- it was that the variation was measured in a DISH whose
    three-day readout cannot resolve any rate in this catalogue (see
    kinetics.what_a_three_day_assay_can_resolve: the floor is 0.074/day against a best rate of
    0.011). One agent escapes that, because its target prevalence AND its response association are
    both measured in this disease, in dogs, in the clinic.

    Two halves, and they are kept apart because only one of them is conservative:
      * THE DOG WITHOUT THE TARGET. Handled by the STATE, which now removes the HER2 agents at every
        site instead of on the one route that named the absence. That is the half that was wrong and
        wrong in the programme's favour.
      * THE DOG WITH THE TARGET. Its rate is UNDER-stated by the pooled figure, because the pooled
        figure averages in the dogs that get nothing. Correcting that would run in the programme's
        favour and rests on an unmeasured concentration parameter, so the reported verdict keeps the
        pooled rate and the up-credit is reported here as a sensitivity only.
    """
    from . import bladder_programme as _P
    programme = dict(_P.REPORTED_PROGRAMME) if programme is None else programme
    cut = K.the_per_dog_drug_cut(concentration=concentration, n=n)
    rows = cut["by_concentration"][concentration]
    growth = K.growth_prior(n=2000)["median_per_day"]
    hi = State(S.Sex.MALE, True, True, False, True, True)
    lo = State(S.Sex.MALE, True, False, False, True, True)
    out = {}
    for name, st, cache in (
            ("carries_the_target__as_reported", hi, {}),
            ("carries_the_target__if_the_response_is_concentrated", hi,
             {"lapatinib": rows["target_positive"]["kill_per_day"]}),
            ("does_not_carry_the_target", lo, {})):
        res = {}
        for label, q in (("kills_add", 1.0), ("winner_takes_all", WINNER_TAKES_ALL)):
            c = conjunction(programme, st, growth=growth, cache=dict(cache), q=q)
            res[label] = {"closed": c["closed"], "open": c["open"], "cells": c["cells"],
                          "open_cells": c["open_cells"]}
        cl = clears_the_burden(programme, st, _P.course_days(programme), cache=dict(cache))
        res["logs_removed"] = cl["best_cell_logs_removed"]
        res["logs_needed"] = cl["logs_needed_low"]
        res["lapatinib_kill_per_day"] = (cache.get("lapatinib")
                                         if cache else _kill_of("lapatinib", {}))
        out[name] = res
    share = cut["prevalence"]
    return {"concentration_read_at": concentration, "prevalence": share,
            "by_dog": out,
            "the_count_is_the_same_for_both_dogs":
                out["carries_the_target__as_reported"]["winner_takes_all"]["closed"]
                == out["does_not_carry_the_target"]["winner_takes_all"]["closed"],
            "kind": E.Kind.DERIVED.value,
            "condition": (f"{share:.0%} of these tumours overexpress the target (56 of 90 over three "
                          f"series) and {1 - share:.0%} do not; the agent contributes nothing at any "
                          f"site in the second group, and the count does not move either way "
                          f"because the agent is dominated at every cell it reaches"),
            "direction": "NOT one-way. The pooled rate flatters the dog without the target and "
                         "understates the dog with it. Here neither matters for the COUNT, which is "
                         "the finding: the agent is in the programme and decides nothing in it.",
            "pointer": cut["pointer"]}


def what_the_inert_agent_would_have_to_be_worth(programme: dict[str, float] | None = None,
                                                grid: tuple[float, ...] = (
                                                    0.005, 0.008, 0.0097, 0.011, 0.0146, 0.02,
                                                    0.03, 0.0359, 0.05, 0.08)) -> dict:
    """At what kill would the HER2 agent start to decide anything? Answered, not asserted.

    "Inert" is a claim about a number and has to be tested over the range the number could take, or
    it is just the central estimate wearing a stronger word. Swept from half the pooled rate to eight
    times it, which is past anything the trial supports.
    """
    from . import bladder_programme as _P
    programme = dict(_P.REPORTED_PROGRAMME) if programme is None else programme
    st = State(S.Sex.MALE, True, True, False, True, True)
    growth = K.growth_prior(n=2000)["median_per_day"]
    days = _P.course_days(programme)
    base = {"closed": conjunction(programme, st, growth=growth, cache={},
                                  q=WINNER_TAKES_ALL)["closed"],
            "logs": clears_the_burden(programme, st, days, cache={})["best_cell_logs_removed"]}
    rows = {}
    for k in grid:
        c = conjunction(programme, st, growth=growth, cache={"lapatinib": k}, q=WINNER_TAKES_ALL)
        cl = clears_the_burden(programme, st, days, cache={"lapatinib": k})
        rows[k] = {"closed": c["closed"], "cells_gained": c["closed"] - base["closed"],
                   "logs_removed": cl["best_cell_logs_removed"],
                   "logs_gained": cl["best_cell_logs_removed"] - base["logs"]}
    moves_count = [k for k, v in rows.items() if v["cells_gained"]]
    moves_logs = [k for k, v in rows.items() if v["logs_gained"] > 1e-9]
    return {"pooled_kill_per_day": _kill_of("lapatinib", {}), "baseline": base, "by_kill": rows,
            "kill_at_which_a_cell_is_gained": min(moves_count) if moves_count else None,
            "kill_at_which_a_log_is_gained": min(moves_logs) if moves_logs else None,
            "kind": E.Kind.DERIVED.value,
            "verdict": ("INERT FOR THE CONJUNCTION AT EVERY KILL TESTED and live for the clearance "
                        f"above about {min(moves_logs):.3f}/day. The four cells that stay open are "
                        "the two access rows at the two sites this agent cannot reach, so no rate "
                        "closes them. Even at eight times the pooled rate the clearance is still "
                        "short of what the primary needs."
                        if moves_logs and not moves_count else
                        "this agent changes the count, so it is not inert")}


# ================================================= a cell held by an arrest term is not a cell cleared
def how_many_cells_are_only_held(programme: dict[str, float] | None = None,
                                 st: State | None = None) -> dict:
    """Of the cells this programme closes, how many close only because the bar was lowered?

    ARREST MULTIPLIES THE GROWTH RATE; A KILL SUBTRACTS FROM IT. B.12 established that and reported
    the consequence at the conjunction -- the arrest agent helps everywhere at once, because it
    lowers a bar every route and site share. What was never computed is HOW MUCH of the closed count
    that is, and the answer is most of it.

    A cell that closes only because the arrest term lowered the bar is a HOLD. It can never become a
    clear, and not as a matter of evidence: multiplying a positive rate by a factor below one never
    drives it below zero, so no amount of arrest removes a single log. The horizon question is
    decided by the cells that close on a KILL.
    """
    from . import bladder_programme as _P
    programme = dict(_P.REPORTED_PROGRAMME) if programme is None else programme
    st = st or State(S.Sex.MALE, True, True, False, True, True)
    growth = K.growth_prior(n=2000)["median_per_day"]
    arrest_keys = [k for k in programme if k in K.ARREST_ARMS or k in getattr(K, "ARREST_ARMS", ())]
    without = {k: v for k, v in programme.items() if k not in arrest_keys}
    full = conjunction(programme, st, growth=growth, cache={}, q=WINNER_TAKES_ALL)
    bare = conjunction(without, st, growth=growth, cache={}, q=WINNER_TAKES_ALL)
    held = sorted(c for c, m in full["marks"].items() if m == CLOSED
                  and bare["marks"].get(c) != CLOSED)
    return {
        "arrest_agents_in_the_programme": arrest_keys,
        "closed": full["closed"], "closed_on_a_kill_alone": bare["closed"],
        "held_only_by_the_arrest_term": len(held),
        "share_of_the_closed_count_that_is_a_hold":
            len(held) / full["closed"] if full["closed"] else 0.0,
        "growth_with_the_arrest_term": full["growth"],
        "growth_without_it": bare["growth"],
        "the_bar_falls_by": bare["growth"] / full["growth"] if full["growth"] else None,
        "example_held_cells": held[:6],
        "kind": E.Kind.DERIVED.value,
        "verdict": (f"{len(held)} of the {full['closed']} closed cells close ONLY because the arrest "
                    f"term lowered the bar. Those are HOLDS. They cannot become clears, because "
                    f"multiplying a rate never drives it below zero, so the ten-year question is "
                    f"carried by the {bare['closed']} cells that close on a kill alone."),
        "the_next_change": "these should carry a mark of their own -- HELD, beside CLOSED and OPEN -- "
                           "rather than being reported as a split of CLOSED. That touches the marks "
                           "invariant and both page generators, so it is named here and not done "
                           "quietly.",
    }
