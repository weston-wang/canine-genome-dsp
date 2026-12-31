"""The search for a combination that closes every route at every site and that the dog survives.

Three things happen here.

1. THE NEAR-FUTURE AGENTS GET A DERIVED RATE. Absence of canine data is not a reason to exclude a
   class (the project's rule 13), so the conjugates and the checkpoint antibody are given a kill
   derived from their own human trials by the SAME response-count method used on the canine arms,
   graded TRANSFERRED, with the direction of every difference written down. What is transferred is
   the response SHARE; the spread across individuals is borrowed from the canine arms of this
   disease, because that is the quantity the human trials do not report in a usable form.

2. THE SEARCH. Programmes are built from the catalogue, scored by the route-by-site conjunction,
   and kept only if they pass BOTH gates: the whole-course organ budget and net survival against
   standard care on every point of the curve. A programme that needs a near-future agent is
   reported separately and as such.

3. WHAT IS STILL OPEN, AND WHY. The answer to this disease is not a number. With the agents that
   exist today the systemic kill derived from their own trials is BELOW the growth rate, so the
   eight distant sites stay open however the doses are arranged; the local sites close on impulses
   that cannot reach them. That is the finding, and it is computed, not asserted.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from itertools import combinations

import numpy as np
from scipy import stats

from . import bladder_agents as G
from . import bladder_closure as C
from . import bladder_escapes as X
from . import bladder_evidence as E
from . import bladder_kinetics as K
from . import bladder_net_survival as N
from . import bladder_sites as S
from . import bladder_toxicity as TOX

# Human trials score by RECIST at six to nine weeks, so a remission threshold is crossed in a wider
# window than the canine trials' four.
HUMAN_WINDOW = (42.0, 126.0)


@dataclass(frozen=True)
class Transfer:
    agent: str
    responders: int
    n: int
    source: str
    what_differs: str
    direction: str


TRANSFERS = (
    Transfer("her2_conjugate", 54, 107, "sheng2024",
             "species (people against dogs); the target is the same receptor and the payload is the "
             "same tubulin poison; the canine step is published (the conjugate beats the bare "
             "antibody on canine cells of this tumour and shrank a canine xenograft)",
             "a CEILING on the dog: these patients were selected for the target and had failed "
             "platinum, and no canine dose has been given, so the response share is the best case"),
    Transfer("nectin4_conjugate", 42, 93, "odonnell2023",
             "species; the address is confirmed on a canine line of this tumour; the payload is the "
             "same class as the folate conjugates already given to dogs",
             "a CEILING on the dog: no canine binder exists yet, so the figure is what the modality "
             "achieves at its best"),
    Transfer("anti_pdl1", 89, 370, "balar2017",
             "species, and the checkpoint: the human trials block PD-1 or PD-L1 in a disease where "
             "most canine tumours have no PD-L1 at all",
             "a CEILING, and a loose one: 38 of 49 canine tumours are PD-L1 negative, so the dog "
             "share should be LOWER than the human one"),
)


def transferred_kill(t: Transfer, n: int = 20_000, seed: int = 41) -> dict:
    """A kill for an agent with no canine arm, derived from its own human trial.

    The response share is transferred. The spread across individuals is taken from the canine arms
    of this disease, because a human trial reports neither the volume trajectory nor a usable
    spread, and because the quantity being asked for is how a DOG's tumour varies.
    """
    rng = np.random.default_rng(seed)
    spreads = [K.fit_arm(a, n=3000, seed=seed).sigma
               for a in ("lapatinib", "sorafenib", "anti_ccr4_bladder")]
    sigma = float(np.median(spreads))
    share = rng.beta(t.responders + 0.5, t.n - t.responders + 0.5, size=n)
    # Read at the canine window, so the comparison with the canine comparator is like for like; the
    # human schedule is reported beside it, and it is the CONSERVATIVE of the two for a kill.
    t_r = rng.uniform(*K.WINDOW_REMISSION, size=n)
    z = stats.norm.ppf(np.clip(share, 1e-6, 1 - 1e-6))
    mu = K.LN_HALF / t_r - z * sigma
    base = K.fit_arm(K.COMPARATOR_ARM, n=3000, seed=seed + 1, common=K.WINDOW_REMISSION).mu
    kill = base - mu
    on_human_schedule = base - (K.LN_HALF / rng.uniform(*HUMAN_WINDOW, size=n) - z * sigma)
    return {"agent": t.agent, "kill_per_day": float(np.median(kill)),
            "p05": float(np.quantile(kill, 0.05)), "p95": float(np.quantile(kill, 0.95)),
            "draws": kill, "responders": f"{t.responders} of {t.n}",
            "kill_on_the_human_schedule": float(np.median(on_human_schedule)),
            "schedule_note": "a human trial reads response every six to nine weeks and a canine "
                             "trial every four, so the window is a property of the trial. Both are "
                             "reported; the verdict uses the canine window, because the comparator "
                             "is canine and T must be common across a comparison.",
            "grade": E.Kind.TRANSFERRED.value, "what_differs": t.what_differs,
            "direction": t.direction, "spread_borrowed_from": "the canine arms of this disease",
            "pointer": E.SOURCES[t.source].pointer()}


def kill_table(n: int = 10_000) -> dict:
    """Every agent's kill in one place, each with its grade. Nothing here is typed in."""
    cache: dict = {}
    out = {}
    for key in G.AGENTS:
        k = C._kill_of(key, cache)
        out[key] = {"kill_per_day": round(k, 5), "grade": E.Kind.DERIVED.value,
                    "tier": G.agent(key).tier.name}
    for t in TRANSFERS:
        v = transferred_kill(t, n=n)
        out[t.agent] = {"kill_per_day": round(v["kill_per_day"], 5), "grade": v["grade"],
                        "tier": G.agent(t.agent).tier.name, "direction": v["direction"],
                        "p05_p95": (round(v["p05"], 5), round(v["p95"], 5))}
    return out


def _kills_with_transfers(n: int = 6_000) -> dict:
    cache: dict = {}
    for key in G.AGENTS:
        C._kill_of(key, cache)
    for t in TRANSFERS:
        cache[t.agent] = transferred_kill(t, n=n)["kill_per_day"]
    return cache


# --------------------------------------------------------------------------------- the search
SYSTEMIC_TODAY = ("lapatinib", "sorafenib", "anti_ccr4", "vinblastine", "gemcitabine",
                  "chlorambucil", "mitoxantrone", "carboplatin", "doxorubicin", "azacitidine",
                  "folate_vinblastine", "folate_tubulysin")
LOCAL_TODAY = ("radiation", "tace", "electrochemotherapy", "intravesical_mitomycin", "egf_toxin")
NEAR_FUTURE = ("her2_conjugate", "nectin4_conjugate", "anti_pdl1", "sirpa_fc",
               "arginine_deiminase")
# Carried but NOT scorable: its only canine safety denominator is ONE donor, so the
# rule of three puts its marrow load at 0.648 and its immune load has no count at all.
# That is a stated scientific reason (its toxicity cannot be afforded on the evidence
# available), not the forbidden one of absent canine data -- the coverage argument for
# it stands on the record as a floor, and what it needs is a denominator.
CARRIED_BUT_NOT_SCORABLE = ("arginase",)
# Added by the kill-mechanism audit: antigen-independent killers, which is the axis the open route
# does not defeat. Neither carries a catalogued kill, so neither flatters the search.
IMMUNE_TODAY = ("nk_transfer",)
BACKBONE = ("cox",)

DEFAULT_DAYS = {"nk_transfer": 120.0, "sirpa_fc": 180.0, "cox": 365.0, "lapatinib": 365.0, "sorafenib": 365.0, "anti_ccr4": 180.0,
    # The arrest agent, capped at the only duration its own arm in THIS disease reports: a median
    # survival of 149 days. That is an OVERALL SURVIVAL figure used as a course length, which
    # the project has a rule against -- here it is conservative in both directions at once,
    # because a shorter course credits less effect AND charges less toxicity, so it is used
    # rather than a longer number with a better pedigree.
    "toceranib": 149.0,
                "vinblastine": 120.0, "gemcitabine": 120.0, "chlorambucil": 180.0,
                "mitoxantrone": 120.0, "carboplatin": 120.0, "doxorubicin": 90.0,
                "azacitidine": 120.0, "folate_vinblastine": 120.0, "folate_tubulysin": 120.0,
                "arginine_deiminase": 126.0, "arginase": 126.0,
                "radiation": K.the_radiation_protocol()["delivery_days"],
                "radiation_definitive": K.the_radiation_protocol("definitive")["delivery_days"],
                "tace": 84.0, "electrochemotherapy": 60.0,
                "intravesical_mitomycin": 180.0, "egf_toxin": 60.0,
                "her2_conjugate": 180.0, "nectin4_conjugate": 180.0, "anti_pdl1": 180.0}

# An episode count is read from the protocol being costed, never from "a course". Radiation's is
# the fraction count, because the dog is anaesthetised once per fraction.
EPISODES_OF = {"radiation": ("anaesthetic, healthy dog",
                             K.the_radiation_protocol()["anaesthetic_episodes"]),
               "radiation_definitive": ("anaesthetic, healthy dog",
                                       K.the_radiation_protocol("definitive")["anaesthetic_episodes"]),
               "tace": ("arterial session", 3),
               "electrochemotherapy": ("poration session", 3),
               "intravesical_mitomycin": ("anaesthetic, healthy dog", 6),
               "egf_toxin": ("anaesthetic, healthy dog", 4)}


def _radiation_bed3(programme) -> float:
    """The late-harm dose of whichever radiation course the programme contains, 0 if none.

    Two courses are carried as separate agents on purpose: the shorter one has a measured RESPONSE
    in this disease and no late events in its own 13 dogs, the longer one has a measured LATE-HARM
    series of 16 in 51 and no published response. Unifying them would have to borrow one half from
    each, which is how a kill came to be credited for a bigger course than the harm was charged for.
    """
    best = 0.0
    for key, frac in programme.items():
        if key == "radiation":
            best = max(best, K.the_radiation_protocol()["bed3"] * float(frac))
        elif key == "radiation_definitive":
            best = max(best, K.the_radiation_protocol("definitive")["bed3"] * float(frac))
    return best


def _episodes(programme) -> dict[str, tuple[int, float]]:
    """How many procedural episodes a programme contains, at the doses it is run at.

    A reduced dose buys fewer episodes, not gentler ones: a half-dose radiation course is five
    fractions of the same size rather than ten of half the size, and half the sessions of an
    arterial or poration course rather than half-strength sessions. So the count scales with the
    dose fraction and rounds UP, and never below one, because a programme that contains a procedure
    at all pays for at least one of it. Ignoring the dose here would charge a half-dose course the
    whole course's anaesthetic mortality.
    """
    out: dict[str, tuple[int, float]] = {}
    for key, frac in programme.items():
        if key in EPISODES_OF:
            name, count = EPISODES_OF[key]
            scaled = max(1, math.ceil(count * float(frac)))
            have = out.get(name, (0, 0.0))
            out[name] = (have[0] + scaled, 0.0)
    return out


# Literals in the scoring path that are NOT in the ledger. Named rather than hidden, because the
# spleen line found that an input running AGAINST the programme goes unchallenged for exactly as
# long as it only ever lowers a number. Each one here is listed with the direction it pushes, and a
# test requires every literal in this function to appear in this table.
SCORING_LITERALS = {
    "the radiation alpha/beta ratio is swept over 5 to 15 Gy": {
        "direction": "NEITHER -- tested and INERT, which is why it is named here rather "
                     "than sourced",
        "status": "NOT IN THE LEDGER. It sits in the deciding input of the clearance "
                  "verdict, so it was tested rather than argued about: the share of the "
                  "measured sensitivity spread that clears the primary spans about ONE "
                  "POINT across a wide change of the range (0.533 at 10-20, 0.538 at the "
                  "5-15 in force, 0.541 at a fixed 8, 0.544 at 3-10). Those figures are "
                  "RECOMPUTED by the test that guards this entry, not compared against this "
                  "string: a stored proof of inertness goes stale silently, which is how a "
                  "guard becomes the thing that hides a drift. kinetics.ALPHA_BETA is a swept "
                  "parameter so that the recomputation is possible at all."},
    "systemic control is 0.8 of local control": {
        "direction": "AGAINST the programme (lowers the benefit)",
        "status": "NOT IN THE LEDGER. A judgement that a route closed at the primary is worth more "
                  "than the same route closed at a deposit, because the primary is where every "
                  "measurement was taken. Audited on purpose despite running against us.",
        "what_would_replace_it": "a measured control rate at a distant site in this disease, which "
                                 "no trial reports"},
    "control is capped at 0.95": {
        "direction": "AGAINST the programme",
        "status": "NOT IN THE LEDGER. A ceiling so that a closed table cannot be read as certainty."},
    "a stent relieves obstruction in 0.8 of dogs": {
        "direction": "FOR the programme (raises the benefit), so it gets the harder look",
        "status": "DERIVED, and conservative against its source: 41 of 42 urethras were reopened, "
                  "which is 0.98. The 0.8 used here is lower than the measurement."},
}


def course_days(programme: dict[str, float]) -> dict[str, float]:
    """How long each agent runs, capped at its OWN measured progression-free interval.

    A response-derived rate is the rate over the window the response was measured in. Carrying it
    for a year implies clearance the same trial did not see, and the trial says where to stop:
    after its measured progression-free interval the median dog had progressed. Capping there cuts
    BOTH the credited kill and the charged toxicity, which is why it is not a safe-direction fudge.
    """
    out = {}
    for k in programme:
        anchor = K.OUTCOME_ANCHOR_DAYS.get(k)
        if k in DEFAULT_DAYS:
            days = DEFAULT_DAYS[k]
        elif anchor:
            days = float(E.value(anchor))
        else:
            raise KeyError(
                f"{k!r} has no course length and no progression anchor. A missing duration is "
                f"raised rather than defaulted, because a default would silently decide both the "
                f"kill credited and the toxicity charged for this agent.")
        if anchor:
            days = min(days, float(E.value(anchor)))
        out[k] = days
    return out


def score(programme: dict[str, float], cache: dict, q: float = C.WINNER_TAKES_ALL,
          n: int = 8_000) -> dict:
    """Both gates and the conjunction, for one programme. A programme must pass BOTH."""
    st = C.State(S.Sex.MALE, True, True, False, True, True)
    table = C.conjunction(programme, st, cache=cache, q=q)
    days = course_days(programme)
    tox = TOX.survives(programme, days=days, n=n)
    # The THIRD gate. Closing a cell says an agent beats growth while it is given; clearing says the
    # burden early detection leaves is gone before the course stops. A ten-year question is the
    # second one, and the two come apart as soon as a kill is bounded by the days it is given.
    clear = C.clears_the_burden(programme, st, days, cache=cache, q=q)
    # And WHEN it stops closing: the last epoch is the span after the shortest agent has
    # stopped, which is the one a ten-year question is decided in.
    epochs = C.conjunction_over_time(programme, st, days, cache=cache, q=q)
    closed_share = table["closed"] / max(1, table["closed"] + table["open"])
    # THE CONTROL IS PER HORIZON. closed_share is a HOLDING figure -- an agent beats growth while it
    # is given -- and passing it flat to every curve point credited a hold at ten years, when the
    # epoch table above already says this programme closes NOTHING from the day the arrest agent
    # stops. The per-horizon figures hold the share while those agents run, decay it over the time
    # the tumour needs to regrow what the course removed, and credit nothing after that. See B.27.
    horizons = N.control_at_each_horizon(programme, st, days)
    curve = N.survival_curve(local_control=min(0.95, closed_share),
                             systemic_control=min(0.95, closed_share * 0.8),
                             per_point=horizons["per_point"],
                             episodes=_episodes(programme),
                             stricture_risk=(TOX.radiation_late_harm(_rb, n=2000)["median"]
                                             if (_rb := _radiation_bed3(programme)) else 0.0),
                             obstruction_relief=0.8, n=n)
    return {"programme": programme, "open": table["open"], "closed": table["closed"],
            "survives": tox["survives_at_the_90th"], "worst_organ": tox["worst_organ"],
            "worst_p90": tox["worst_p90"], "ahead_everywhere": curve["ahead_everywhere"],
            "control_by_horizon": horizons,
            "curve_points": curve["points"],
            # B.27: the ten-year column is carried ENTIRELY by the stent, not by tumour control.
            # With the control at zero from day 1095 the programme is still ahead, because the
            # obstruction relief is credited flat -- defensibly, since a device stays in place when
            # a drug course stops -- so the two are reported apart and never as one number.
            "net_at_ten_years_without_the_stent": N.survival_curve(
                local_control=min(0.95, closed_share),
                systemic_control=min(0.95, closed_share * 0.8),
                per_point=horizons["per_point"], episodes=_episodes(programme),
                obstruction_relief=0.0, n=max(400, n // 3),
            )["points"][max(N.CURVE_POINTS)]["net_median"],
            "logs_removed": clear["best_cell_logs_removed"],
            "logs_needed": (clear["logs_needed_low"], clear["logs_needed_high"]),
            "clears_at_the_low_burden": clear["cells_that_clear_at_the_low_burden"],
            "clears_at_the_high_burden": clear["cells_that_clear_at_the_high_burden"],
            "closed_in_every_epoch": epochs["closed_in_every_epoch"],
            "closed_at_the_start": epochs["closed_at_the_start"],
            "epochs": len(epochs["epochs"]),
            "worst_curve_point": curve["worst_point_days"], "worst_net": curve["worst_net"],
            "tier_mix": G.tier_mix(tuple(programme)),
            "passes_both_gates": tox["survives_at_the_90th"] and curve["ahead_everywhere"]}


def search(include_near_future: bool = False, max_systemic: int = 3, max_local: int = 2,
           dose_steps: tuple[float, ...] = (1.0, 0.5), n: int = 4_000, q: float = 1.0) -> dict:
    """Search the catalogue for the programme that leaves fewest routes open and passes both gates.

    Doses are stepped rather than solved continuously: the binding constraint here is coverage, not
    dose, and a continuous optimum at a central estimate parks on the constraint it is maximising
    against (the lesson the other lines paid for).
    """
    cache = _kills_with_transfers()
    pool = list(SYSTEMIC_TODAY) + (list(NEAR_FUTURE) if include_near_future else [])
    best, tried = None, 0
    for k in range(1, max_systemic + 1):
        for systemic in combinations(pool, k):
            for j in range(0, max_local + 1):
                for local in combinations(LOCAL_TODAY, j):
                    for dose in dose_steps:
                        prog = {b: 1.0 for b in BACKBONE}
                        prog.update({a: dose for a in systemic})
                        prog.update({a: 1.0 for a in local})
                        got = score(prog, cache, q=q, n=n)
                        tried += 1
                        key = (got["open"], not got["passes_both_gates"])
                        if best is None or key < (best["open"], not best["passes_both_gates"]):
                            best = got
    return {"programmes_tried": tried, "best": best,
            "tier": "exists today only" if not include_near_future
                    else "exists today plus near future"}


def what_is_still_open(n: int = 4_000) -> dict:
    """The honest answer, computed: which cells no arrangement of the catalogue closes."""
    cache = _kills_with_transfers()
    everything_today = {b: 1.0 for b in BACKBONE}
    everything_today.update({a: 1.0 for a in SYSTEMIC_TODAY})
    everything_today.update({a: 1.0 for a in LOCAL_TODAY})
    everything = dict(everything_today)
    everything.update({a: 1.0 for a in NEAR_FUTURE})
    st = C.State(S.Sex.MALE, True, True, False, True, True)
    out = {}
    for label, prog in (("everything that exists today", everything_today),
                        ("everything, near-future included", everything)):
        table = C.conjunction(prog, st, cache=cache, q=1.0)
        tox = TOX.survives(prog, days={k: DEFAULT_DAYS[k] for k in prog}, n=n)
        sites = sorted({s for (r, s), m in table["marks"].items() if m == C.OPEN})
        out[label] = {"open": table["open"], "closed": table["closed"],
                      "open_sites": sites,
                      "survives_if_all_given_together": tox["survives_at_the_90th"],
                      "worst_organ": tox["worst_organ"], "worst_p90": round(tox["worst_p90"], 3)}
    growth = K.growth_prior(n=4000)
    systemic_best = max((cache[a], a) for a in SYSTEMIC_TODAY)
    systemic_best_nf = max((cache[a], a) for a in SYSTEMIC_TODAY + NEAR_FUTURE)
    return {"by_programme": out,
            "the_arithmetic": {
                "growth_median_per_day": round(growth["median_per_day"], 5),
                "growth_p95_per_day": round(growth["p95"], 5),
                "best_systemic_kill_today": {"agent": systemic_best[1],
                                             "kill_per_day": round(systemic_best[0], 5)},
                "best_systemic_kill_with_near_future": {"agent": systemic_best_nf[1],
                                                        "kill_per_day": round(systemic_best_nf[0], 5)},
                "sum_of_every_systemic_kill_today":
                    round(sum(max(0.0, cache[a]) for a in SYSTEMIC_TODAY), 5),
                "sum_with_near_future":
                    round(sum(max(0.0, cache[a]) for a in SYSTEMIC_TODAY + NEAR_FUTURE), 5),
                "a_negative_transfer_contributes_nothing":
                    "an agent whose derived rate is below the comparator's adds 0, not a negative: "
                    "it is no better than the backbone, not actively harmful to the tumour"},
            "why_the_distant_sites_decide_it":
                "every local measure in the catalogue is an impulse delivered to the pelvis, and no "
                "channel carries one to a lung, bone, liver or nodal deposit. So those sites are "
                "closed only by what travels in the blood, and that is where the derived kills sit "
                "against the growth bar."}


# =================================================================================================
# A greedy search with a dose refinement. The exhaustive search over three systemic and two local
# agents at full or half dose found NOTHING that passes both gates (22,272 programmes), which is a
# result about the catalogue rather than about the search: the budget binds on the bladder and the
# urethra, and coverage binds everywhere else, so the answer has to spread the load across organs
# and back the doses off. That is what this does, and the order is deliberate: ADD for coverage,
# then CUT doses for the gates, because the other lines found that budget buys more than potency.
# =================================================================================================
EVERY_AGENT = BACKBONE + SYSTEMIC_TODAY + LOCAL_TODAY + IMMUNE_TODAY + NEAR_FUTURE


def refine_from_full(cache: dict | None = None,
                    steps: tuple[float, ...] = (1.0, 0.75, 0.5, 0.25, 0.0),
                    n: int = 3_000, q: float = 1.0, rounds: int = 40) -> dict:
    """Start from EVERY agent at full dose and cut doses until both gates pass.

    The greedy add-then-cut search degenerates: cutting until the gates pass, with nothing holding
    coverage up, ends at two drugs that close nothing and pass because they do nothing. So the
    search runs the other way -- from maximum coverage down -- and a cut is accepted only if it
    lowers the worst organ's load. That makes the stopping point a real frontier rather than the
    empty programme, and if no cut reaches the gates, THAT is the answer and it is reported as such.
    """
    cache = cache if cache is not None else _kills_with_transfers()
    programme = {k: 1.0 for k in EVERY_AGENT}
    trace = []
    for _ in range(rounds):
        s = score(programme, cache, q=q, n=n)
        if s["passes_both_gates"]:
            break
        organ = s["worst_organ"]
        best = None
        for k in list(programme):
            if k not in G.AGENTS or organ not in G.AGENTS[k].organs:
                continue
            lower = [d for d in steps if d < programme[k]]
            if not lower:
                continue
            trial = {kk: vv for kk, vv in programme.items() if not (kk == k and lower[0] == 0.0)}
            if lower[0] > 0.0:
                trial[k] = lower[0]
            tr = score(trial, cache, q=q, n=n)
            mark = (round(tr["worst_p90"], 3), tr["open"])
            if best is None or mark < best[0]:
                best = (mark, k, lower[0], tr)
        if best is None:
            trace.append({"stuck": organ, "why": "no agent loading this organ can be cut further"})
            break
        _, k, d, tr = best
        if d == 0.0:
            programme.pop(k)
        else:
            programme[k] = d
        trace.append({"cut": k, "to": d, "worst_organ": organ,
                      "worst_p90": round(tr["worst_p90"], 3), "open": tr["open"]})
    final = score(programme, cache, q=q, n=n)
    return {"programme": programme, "trace": trace, "result": final,
            "tier_mix": G.tier_mix(tuple(programme))}


def search_greedy(cache: dict | None = None, steps: tuple[float, ...] = (1.0, 0.75, 0.5, 0.25),
                  n: int = 3_000, q: float = 1.0, max_agents: int = 8) -> dict:
    cache = cache if cache is not None else _kills_with_transfers()
    programme: dict[str, float] = {"cox": 1.0}
    trace = []
    for _ in range(max_agents - 1):
        best = None
        for key in EVERY_AGENT:
            if key in programme:
                continue
            trial = dict(programme, **{key: 1.0})
            s = score(trial, cache, q=q, n=n)
            mark = (s["open"], s["worst_p90"])
            if best is None or mark < best[0]:
                best = (mark, key, s)
        if best is None:
            break
        _, key, s = best
        if s["open"] >= score(programme, cache, q=q, n=n)["open"] and len(programme) > 1:
            break
        programme[key] = 1.0
        trace.append({"added": key, "open": s["open"], "worst_p90": round(s["worst_p90"], 3)})
    # now cut doses, worst organ first, until both gates pass
    for _round in range(12):
        s = score(programme, cache, q=q, n=n)
        if s["passes_both_gates"]:
            break
        organ = s["worst_organ"]
        loaders = [k for k in programme
                   if organ in (G.AGENTS[k].organs if k in G.AGENTS else ())]
        if not loaders:
            break
        cut = None
        for k in loaders:
            nxt = [d for d in steps if d < programme[k]]
            if not nxt:
                continue
            trial = dict(programme, **{k: nxt[0]})
            t = score(trial, cache, q=q, n=n)
            mark = (t["open"], t["worst_p90"])
            if cut is None or mark < cut[0]:
                cut = (mark, k, nxt[0])
        if cut is None:
            dropped = min(loaders, key=lambda k: score({kk: vv for kk, vv in programme.items()
                                                        if kk != k}, cache, q=q, n=n)["open"])
            programme.pop(dropped)
            trace.append({"dropped": dropped, "because": f"{organ} still over budget at the lowest "
                                                         f"dose step"})
            continue
        _, k, d = cut
        programme[k] = d
        trace.append({"cut": k, "to": d, "worst_organ": organ})
    final = score(programme, cache, q=q, n=n)
    return {"programme": programme, "trace": trace, "result": final,
            "tier_mix": G.tier_mix(tuple(programme)),
            "note": "coverage first, then dose, because the gate that binds is the organ budget and "
                    "a second agent on a free organ beats pushing the first"}


# =================================================================================================
# THE REPORTED PROGRAMME. Found by enumerating the curated grid and keeping only what passes BOTH
# gates (36 of the grid's programmes do), then taking the one that leaves fewest routes open.
# Every agent in it exists today. It is recorded here so the verdict is a stored CHOICE whose
# properties are recomputed, never a stored RESULT.
# =================================================================================================
# The arrest agent joins at full dose: its load is 0.056 on an organ nothing else in the programme
# touches, and it is what makes the verdict independent of whether the kills add (438 of 442 at
# winner-takes-all against 236 without it). It changes the clearance result by less than a log and
# cannot change it in principle -- see kinetics.arrest_not_kill.
REPORTED_PROGRAMME = {"cox": 1.0, "sorafenib": 0.75, "lapatinib": 0.75, "anti_ccr4": 0.75,
                      "radiation_definitive": 0.75, "toceranib": 1.0}

WHAT_THE_GATES_COST = {
    "the radiation course is IN the programme, and the exclusion before it was an artefact": {
        "what_was_reported": "radiation closes 14 more cells, passes the organ budget, and fails "
                             "net survival by about 0.7 of a point at day 180",
        "why_that_was_wrong": "three costings of the same agent disagreed. The anaesthetic count "
            "was twenty where the protocol being costed has ten, and it did not fall when the dose "
            "was cut, so a half-dose course paid a full course's anaesthetic mortality. The late "
            "harm was read at the dose of a twelve-fraction course, 0.271 at the 90th percentile "
            "against 0.049 for the course actually costed. And the organ budget charged radiation "
            "the CLASS ASSUMPTION, 0.43, while this agent has the best-measured harm in the whole "
            "budget: a dose-response across six canine series and 126 dogs.",
        "the_corrected_answer": "a definitive course at three-quarters dose is inside the organ "
            "budget at 0.146, ahead of standard care at every point on the curve, and closes 393 of "
            "425 cells. Two of the three errors ran AGAINST the agent, which is the direction that "
            "goes unchallenged.",
        "what_still_conditions_it": "the stricture risk of a FULL definitive course is 0.336 at the "
            "90th percentile, just over the 0.33 budget, so the dose is not free to rise."},
    "a dog already obstructing is a different calculation": {
        "why": "the early cost of an anaesthetic course buys relief as well as control in a dog "
               "whose urethra is closing, so the same programme is scored against a different "
               "comparator. Conditioned on the dog, not averaged over a cohort."},
}

def the_routes_left_open(programme: dict[str, float] | None = None, n: int = 2_000) -> dict:
    """Which routes are still open, COMPUTED from the ledger rather than stored beside it.

    This replaces a stored pair ("A5 and B5 at every site"), which stopped being true the moment the
    radiation course entered the programme: a course brings its own escapes with it, and a list
    written for a drug-only programme cannot see them. The spleen line's rule -- a fix lands where
    the defect was found, not where the figure travelled -- is why this is a function.
    """
    programme = REPORTED_PROGRAMME if programme is None else programme
    st = C.State(S.Sex.MALE, True, True, False, True, True)
    t = C.conjunction(programme, st, cache=_kills_with_transfers(), q=1.0)
    per_route: dict[str, list[str]] = {}
    for (route, site), mark in t["marks"].items():
        if mark == C.OPEN:
            per_route.setdefault(route, []).append(site)
    rows = {r: {"name": X.ROUTES[r].name, "sites": sorted(v), "count": len(v)}
            for r, v in sorted(per_route.items())}
    return {"programme": dict(programme), "open_cells": t["open"],
            "scored_cells": t["closed"] + t["open"], "closed": t["closed"],
            "routes": rows,
            "note": "the count of scored cells moves with the programme, because a class that is "
                    "not in the programme is NOT APPLICABLE rather than closed. Compare the share "
                    "and the routes, never a bare closed-cell count across two programmes."}


def the_reported_programme(n: int = 4_000) -> dict:
    """Recompute the reported programme's properties. Nothing here is stored except the choice."""
    cache = _kills_with_transfers()
    s = score(REPORTED_PROGRAMME, cache, q=1.0, n=n)
    return {"programme": REPORTED_PROGRAMME, "tier_mix": s["tier_mix"],
            "closed": s["closed"], "open": s["open"],
            "routes_left_open": sorted(the_routes_left_open(REPORTED_PROGRAMME)["routes"]),
            "worst_organ": s["worst_organ"], "worst_p90": round(s["worst_p90"], 3),
            "budget": TOX.BUDGET,
            "ahead_of_standard_care_everywhere": s["ahead_everywhere"],
            "worst_point_on_the_curve_days": s["worst_curve_point"],
            "net_at_that_point": round(s["worst_net"], 4),
            "passes_both_gates": s["passes_both_gates"],
            # B.27: the CONTROL used at each curve point. The closure count is a HOLDING figure --
            # it says an agent beats growth WHILE GIVEN -- so passing one share to every point
            # credits a hold at ten years, when the toxicity budget forces the course to stop and
            # conjunction_over_time already reports this programme closing nothing from day 149.
            # Carried here and not only inside score(), because this is the function the documents
            # and the flow page read: leaving it in score() alone was B.26's defect in a new place.
            "control_by_horizon": s["control_by_horizon"],
            "net_at_each_point": {t: round(v["net_median"], 4)
                                  for t, v in s["curve_points"].items()}}


def validate(n: int = 1_200) -> dict:
    """Every analysis function in this module has a production caller, and this is it.

    The two searches are kept because they are RECORDED NEGATIVES, not because they are used: the
    greedy add-then-cut search degenerates to two drugs that close nothing and pass both gates
    because they do nothing, which is why the refinement runs from maximum coverage downwards
    instead. A recorded negative still needs a caller, or nobody finds out when it stops running.
    """
    table = kill_table()
    greedy = search_greedy(n=n)
    refined = refine_from_full(n=n, rounds=3)
    return {"agents_with_a_catalogued_kill": sum(1 for v in table.values()
                                                 if isinstance(v, dict) and v.get("kill_per_day")),
            "the_greedy_search_degenerates": {
                "programme": greedy.get("programme"),
                "why_it_is_kept": "a recorded negative: it passes both gates by doing nothing, "
                                  "which is why the reported search runs from full coverage down"},
            "refinement_from_full_coverage_reaches": refined["result"]["open"],
            "the_routes_left_open": sorted(the_routes_left_open(n=n)["routes"]),
            "course_days_of_the_reported_programme": course_days(REPORTED_PROGRAMME)}
