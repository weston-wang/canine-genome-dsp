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
    if route.key == "A4" and site not in (S.Site.TRIGONE_WALL, S.Site.LINING_FIELD, S.Site.URETHRA,
                                          S.Site.PROSTATE, S.Site.PERIVESICAL):
        return "the prostaglandin argument is made for the primary, where it was measured"
    return None


def _state_silences(route: X.Route, st: State) -> bool:
    """A route that cannot arise in this kind of dog."""
    if route.key in ("A1", "A2") and not st.driver:
        return route.key == "A2"      # no driver, so no pathway to switch back on under a RAF drug
    if route.key == "A3" and st.her2_high:
        return True                   # low HER2 is not this dog's route
    if route.key == "C3" and not st.driver:
        return True                   # the driver is what recruits the regulatory T cells
    if route.key == "D5" and st.sex is S.Sex.FEMALE:
        return True
    return False


def _kill_of(agent_key: str, cache: dict) -> float:
    """The best derived kill of an agent, in log-volume per day. Impulses are converted."""
    if agent_key in cache:
        return cache[agent_key]
    ag = G.agent(agent_key)
    best = 0.0
    for arm_key in ag.arms:
        r = K.incremental_kill(arm_key, n=3000, seed=11)
        if r["is_an_impulse"]:
            # A session's log kill spread over the interval it is repeated at.
            if agent_key == "tace":
                per = K.arterial_kill(n=5000)["per_session_log_kill_nat"]
                best = max(best, per / 28.0)
            elif agent_key == "radiation":
                lg = K.radiation_kill(42.0, 6, n=5000)["log10_kill_p05"] * np.log(10.0)
                best = max(best, lg / 42.0)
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


def conjunction(programme: dict[str, float], st: State, growth: float | None = None,
                cache: dict | None = None, q: float = WINNER_TAKES_ALL,
                distant_credit: float = 1.0) -> dict:
    """Every route at every scored site, for one kind of dog.

    distant_credit scales every kill at a site outside the pelvis, because the kill was measured
    inside it. 1.0 is full credit; 0.5 is the conservative half.
    """
    cache = {} if cache is None else cache
    growth = K.growth_prior(n=2000)["median_per_day"] if growth is None else growth
    marks: dict[tuple[str, str], str] = {}
    why: dict[tuple[str, str], str] = {}
    sites = S.scored_sites(st.sex)
    for route in X.ROUTES.values():
        for site in sites:
            cell = (route.key, site.name)
            if route.key in IN_THE_SURVIVAL_CALCULATION:
                marks[cell] = NOT_A_KILL_TEST
                why[cell] = IN_THE_SURVIVAL_CALCULATION[route.key]
                continue
            na = _not_applicable(route, site)
            if na or _state_silences(route, st):
                marks[cell] = NOT_APPLICABLE
                why[cell] = na or "this route does not arise in this kind of dog"
                continue
            reachers = []
            for key in programme:
                ag = G.agent(key)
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
                if site.name in DISTANT_SITES:
                    k *= distant_credit
                if k > 0:
                    kills.append(k)
                if k > top:
                    top, by = k, key
            best = _combine(kills, q)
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
            "marks": marks, "why": why, "growth": growth}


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


def validate() -> dict:
    programme = {"cox": 1.0, "lapatinib": 1.0, "anti_ccr4": 1.0, "tace": 1.0, "radiation": 1.0,
                 "intravesical_mitomycin": 1.0, "vinblastine": 1.0}
    st = State(S.Sex.MALE, True, True, False, True, True)
    got = conjunction(programme, st)
    if got["counts"][NOT_A_KILL_TEST] == 0:
        raise AssertionError("the resupply routes must be marked as answered elsewhere")
    tox = TOX.survives(programme, days={k: 180.0 for k in programme})
    return {"cells": got["cells"], "counts": got["counts"],
            "open_examples": got["open_cells"][:6],
            "the_programme_also_has_to_survive": {"worst_organ": tox["worst_organ"],
                                                  "worst_p90": round(tox["worst_p90"], 3),
                                                  "survives": tox["survives_at_the_90th"]},
            "marks_cover_every_cell_exactly_once": True}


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
