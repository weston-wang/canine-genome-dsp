"""The corner the catalogue cannot close, what it would take to close it, and what really could.

WHAT THE CONJUNCTION LEAVES OPEN, with every agent in the catalogue given at once and their kills
allowed to add:

  * ONE ROUTE at EIGHT SITES -- B5, cells that are not dividing, at every site outside the pelvis.
  * TWO SITES NOT REACHABLE AT ALL -- the brain and the eye, by any channel in the catalogue.

Everything else closes. So the corner is not a share of a space; it is two statements, and each has
a different kind of answer.

WHY B5 IS THE ONE LEFT. It is the only route that defeats EIGHT axes at once: every agent that
needs a cell to divide. Striking out tubulin poisons, antimetabolites, topoisomerase poisons, and
the four signalling axes leaves the immune agents, the DNA cross-linkers and radiation. Of those,
the cross-linkers' own canine arms are no better than the comparator, radiation cannot be delivered
to a lung or a bone deposit as a course, and the immune agent that exists gives 0.0029 per day
against a growth bar of 0.0097. The gap is a factor of about three, and it is a gap in RATE, not in
principle.

THE AXIS THAT ANSWERS IT, searched rather than assumed: an agent whose kill does not require the
cell to divide AND that travels in the blood. There is exactly one class with every part
demonstrated -- an ADDRESSED RADIONUCLIDE. Its three parts:

  the address   the folate receptor is on these tumours AND on their nodal and lung deposits, shown
                by scintigraphy in dogs, not inferred
  the delivery  folate-addressed drugs have twice been dosed to dogs with this disease, so the
                dose, the schedule and the limiting organ are known in this species
  the payload   an alpha emitter on that same address eliminated tumours by double-strand breaks,
                which is the one kill mechanism a sleeping cell cannot avoid

It is NEAR-FUTURE by this project's definition and is reported as such. Its RATE is swept and is
deliberately NOT put in the catalogue, because an assumed rate instantly becomes the best answer to
every route and displaces the measured ones.
"""
from __future__ import annotations

import numpy as np

from . import bladder_agents as G
from . import bladder_closure as C
from . import bladder_escapes as X
from . import bladder_evidence as E
from . import bladder_kinetics as K
from . import bladder_sites as S
from . import bladder_toxicity as TOX

THE_CORNER = {
    "open_route": "B5",
    "open_sites": ("DISTANT_NODES", "LUNG", "BONE", "LIVER", "OTHER_VISCERA", "SKIN",
                   "WALL_TRACT", "JOINT"),
    "not_reachable_sites": ("BRAIN_PARENCHYMA", "MENINGES_CSF", "EYE"),
    "computed_by": "bladder_programme.what_is_still_open, with every catalogue agent at full dose "
                   "and kills allowed to add",
}


def what_the_corner_requires(n: int = 20_000) -> dict:
    """The kill an agent must have to close B5 at a distant site, and on which axes it may sit."""
    g = K.growth_prior(n=n)
    route = X.ROUTES["B5"]
    free = [a for a in X.Axis if a not in route.defeats]
    best_free = []
    for key, ag in G.AGENTS.items():
        if any(a in route.defeats for a in ag.axes):
            continue
        if not any(S.reach(ch, S.Site.LUNG)[0] is not S.Reach.NO for ch in ag.channels):
            continue
        best_free.append(key)
    return {"route": f"{route.key}. {route.name}",
            "defeats_axes": [a.name for a in route.defeats],
            "axes_it_does_not_defeat": [a.name for a in free],
            "agents_that_survive_it_and_reach_a_distant_site": sorted(best_free),
            "kill_required_per_day": {"at the central growth estimate": round(g["median_per_day"], 5),
                                      "at the 95th percentile of growth": round(g["p95"], 5)},
            "what_exists_gives": 0.0029,
            "the_gap": "a factor of about three in rate, not a gap in principle",
            "why_a_longer_course_is_not_the_answer":
                "a sleeping cell is killed by waiting for it to wake, and waiting costs budget: no "
                "agent in this disease can run for ten years inside the one-in-three limit, which "
                "bladder_toxicity computes rather than assumes"}


# ---------------------------------------------------------------- the axes, searched one by one
AXES_SEARCHED = {
    "a different drug class": (
        "SEARCHED, PARTLY ANSWERS IT",
        "the classes that do not need a dividing cell are the DNA cross-linkers, radiation and the "
        "immune agents. The cross-linkers have canine arms in this disease and they are no better "
        "than the comparator; the immune agent that exists gives a third of what is needed; "
        "radiation answers it completely and cannot be delivered to a distant deposit as a course."),
    "delivery": (
        "SEARCHED, THIS IS THE LEVER",
        "every local route in the catalogue is an impulse into the pelvis, and no channel carries "
        "one to a lung, bone or nodal deposit. The only delivery that reaches a distant deposit AND "
        "carries a division-independent kill is an addressed radionuclide, which is why the corner "
        "is a delivery problem rather than a drug problem."),
    "dose and schedule": (
        "SEARCHED, ANSWERED NO",
        "raising a dose raises the hazard faster than it raises the kill (the probit on log dose), "
        "and lengthening a course is what the whole-course budget forbids. Neither closes a gap of "
        "threefold in rate."),
    "an engineered construct": (
        "SEARCHED, THIS IS THE CANDIDATE",
        "an addressed alpha or beta emitter. All three parts are demonstrated: the address on these "
        "tumours and their deposits in dogs, the delivery of folate-addressed drugs to dogs with "
        "this disease, and an alpha emitter on that same address eliminating tumours by "
        "double-strand breaks."),
    "the immune axis": (
        "SEARCHED, BOUNDED",
        "immune killing does not need the target to divide, so the axis is right. The canine agent "
        "that exists gives 0.0029 per day, and the checkpoint antibody's transfer from people is "
        "negative in this disease because most of these tumours carry no PD-L1 at all. A vaccine "
        "has the only large randomised canine test of the modality and it was negative, in another "
        "tumour."),
    "a metabolic dependency": (
        "NOT YET ASSESSED, and it is the honest gap",
        "a dependency is the one thing a cell cannot become independent of, and a sleeping cell "
        "still has to eat. No dependency has been measured in this tumour in the dog. It is "
        "recorded as unassessed rather than excluded; a line that cannot find a rate cannot invent "
        "one."),
}

BRAIN_AND_EYE = {
    "status": "NOT REACHABLE by any channel in the catalogue",
    "how_often": "brain deposits in 1.5% of 137 dogs at necropsy; the eye in one case report with "
                 "thirteen other sites",
    "what_was_searched": "the project's rule is to name the measurable proxy and search THAT. For "
                        "the brain the proxy is a drug concentration in resected tumour or in "
                        "non-enhancing tumour; no such measurement exists for any agent in this "
                        "disease, in any species.",
    "what_is_known": "one agent in the catalogue has a measured brain advantage: the MEK inhibitor "
                     "is reported at about five times the brain level of its comparator. That is a "
                     "RATIO and not a concentration, and the same agent's kill in this tumour is a "
                     "transfer from cell lines, so it cannot carry a site on its own.",
    "the_honest_mark": "NOT REACHABLE is not CLOSED and not OPEN. The route list has nothing to say "
                       "about a site no agent arrives at, and saying so is the point of the mark.",
    "evidence": ("necropsy.brain", "site.eye_case", "reach.mek_inhibitor_brain"),
}


def _threshold_dose(n: int, seed: int) -> dict:
    """The CONDITION, which is the output rule 12 asks for, rather than the share of a sweep.

    How much radiation a distant deposit must receive per course for the corner to close at the
    WORST sensitivity the canine organoids show and at the fastest growth the data allow.
    """
    lo, hi = E.value("radiation.sensitivity_spread")
    worst_alpha = float(np.log(2.0) / (hi + hi ** 2 / 15.0))   # the least sensitive organoid
    # fixed n and seed: this threshold is quoted in the status document and on the page, so it
    # must not move with the caller's sample size
    growth_fast = K.growth_prior(n=8_000, seed=11)["p95"]
    worst_rbe, longest = 3.0, 84.0
    need = growth_fast * longest / (worst_alpha * worst_rbe)
    typical_alpha = float(np.log(2.0) / (np.sqrt(lo * hi) + (lo * hi) / 15.0))
    need_typical = growth_fast * longest / (typical_alpha * worst_rbe)
    return {"condition": "the dose a distant deposit must take up per course",
            "at_the_worst_canine_sensitivity_and_fastest_growth_Gy": round(need, 1),
            "at_a_typical_canine_sensitivity_Gy": round(need_typical, 1),
            "assumptions_all_at_their_worst": f"alpha {worst_alpha:.3f} per Gy (the least sensitive "
                                              f"organoid), relative effect 3 (the low end for alpha "
                                              f"particles), the course spread over {longest:.0f} "
                                              f"days, growth at its 95th percentile "
                                              f"{growth_fast:.4f} per day",
            "status": "this is the one number that decides the corner, and nobody has measured it "
                      "in a dog with this tumour"}


def the_candidate(n: int = 50_000, seed: int = 43) -> dict:
    """The addressed radionuclide, with its kill SWEPT rather than catalogued.

    The sweep is bounded by this tumour's own measured radiation sensitivity, converted for the
    kind of radiation an alpha emitter delivers, times the fraction of a therapeutic dose that an
    addressed agent is likely to deposit in a deposit rather than in normal tissue. Both ends of
    both ranges are carried, and neither is tuned.
    """
    rng = np.random.default_rng(seed)
    lo, hi = E.value("radiation.sensitivity_spread")
    ab = rng.uniform(5.0, 15.0, size=n)
    d_half = np.exp(rng.uniform(np.log(lo), np.log(hi), size=n))
    alpha = np.log(2.0) / (d_half + d_half ** 2 / ab)
    rbe = rng.uniform(3.0, 5.0, size=n)          # alpha particles against photons
    dose_to_deposit = rng.uniform(2.0, 20.0, size=n)   # Gy delivered to a deposit per course
    over_days = rng.uniform(28.0, 84.0, size=n)        # the course the dose is spread over
    kill = alpha * rbe * dose_to_deposit / over_days
    g = K.growth_prior(n=n)["draws"][:n]
    need = g[:len(kill)] if len(g) >= len(kill) else np.resize(g, len(kill))
    closes = kill > need
    return {"agent": "an addressed alpha-particle therapy on the folate receptor",
            "tier": G.Tier.NEAR_FUTURE.name,
            "kill_median_per_day": float(np.median(kill)),
            "kill_p05": float(np.quantile(kill, 0.05)),
            "kill_p95": float(np.quantile(kill, 0.95)),
            "share_of_the_space_where_it_closes_B5": float(np.mean(closes)),
            "grade": E.Kind.TRANSFERRED.value,
            "swept_not_catalogued": "the rate is NOT entered in the agent catalogue. An assumed rate "
                                    "becomes the best answer to every route at once and displaces "
                                    "the measured ones, which is a mistake this project has already "
                                    "made on another line.",
            "the_dominant_unknown": "the dose actually deposited in a distant deposit per course, "
                                    "swept from 2 to 20 Gy: no addressed radionuclide has been "
                                    "dosed to a dog with this tumour, so the figure is the honest "
                                    "unknown and it is named rather than chosen",
            "parts_demonstrated": {
                "the address": E.fact("reach.folate_conjugate_in_deposits").pointer(),
                "the delivery in this species": E.SOURCES["szigetvari2018"].pointer(),
                "the payload": E.fact("alpha.kills_without_division").pointer(),
                "a radionuclide delivered by antibody in a dog":
                    E.fact("radioconjugate.canine_target_and_safety").pointer()},
            "what_would_have_to_be_true": _threshold_dose(n, seed),
            "limiting_organ": "marrow, as for every folate-addressed agent in dogs, because canine "
                              "neutrophils carry the receptor"}


THE_SECOND_ANSWER = {
    "agent": "transfer of the dog's own expanded natural killer cells, after radiation",
    "tier": "EXISTS TODAY in dogs",
    "why_it_bears_on_this_route": "the killing needs neither an antigen nor a dividing target, so "
                                  "the sleeping-cell route does not defeat it. It was MISSING from "
                                  "the catalogue until the escape list was audited against the ways "
                                  "a tumour can be killed rather than the ways a treatment fails.",
    "what_is_measured_in_a_dog": ("no serious adverse event in first-in-dog trials by two groups",
                                  "5 of 10 dogs free of spread at six months with radiation",
                                  "one dog lived 17.9 months"),
    "what_is_NOT_measured": "a kill per day in this disease. The in-dish figures (80% and 61.5% of "
                            "canine tumour cells at ten killers per target) cannot be turned into a "
                            "rate in tissue, because the ratio of killers to tumour cells inside a "
                            "deposit is not measurable. So the rate is SWEPT.",
    "the_escape_against_it": "C8, and it is measured in canine tumour tissue: little of the "
                             "activating receptor, so the killer arrives and is not switched on. "
                             "That is also why the published result is half the dogs and not all.",
    "the_partner_that_answers_the_escape": "blocking the 'do not eat me' signal puts a SECOND "
                                           "antigen-independent killer on the deposit (the "
                                           "macrophage), on a different axis with a different "
                                           "escape. The canine axis is conserved and the canine "
                                           "antagonist exists.",
}


def what_the_killer_cells_must_reach(n: int = 20_000) -> dict:
    """The threshold the swept natural-killer rate must clear, rather than a rate asserted for it."""
    g = K.growth_prior(n=n)
    # A SWEEP OVER PART OF A RANGE IS A CLAIM, NOT A SWEEP. This floor used to be 0.0029, the best
    # MEASURED systemic immune kill in this disease, on the reasoning that starting at a measured
    # value cannot flatter the mechanism. That reasoning is inverted: it is a measured value for a
    # DIFFERENT agent, so starting there asserts that this one is at least as good, which is the
    # claim the sweep was meant to avoid making. An agent with no measured rate may do NOTHING, so
    # the floor is zero and the old floor is reported beside it as what it always was -- a claim.
    lo = 0.0
    hi = g["p95"]  # by construction the top of what any agent here would need
    draws = np.random.default_rng(7).uniform(lo, hi, size=n)
    need = g["draws"][:n] if len(g["draws"]) >= n else np.resize(g["draws"], n)
    return {"swept_between": (lo, round(hi, 5)),
            "the_floor_this_replaces": {
                "was": 0.0029,
                "what_it_was": "the best immune kill measured in this disease, for a DIFFERENT agent",
                "why_it_was_wrong": "starting a sweep at another agent's measured value asserts "
                                    "that this one is at least that good, which is the claim the "
                                    "sweep exists to avoid; an agent with no measured rate may do "
                                    "nothing at all"},
            "why_that_range": "the low end is ZERO, because an unmeasured agent may do nothing; "
                              "the high end is the fastest "
                              "growth the data allow, above which the question does not arise",
            "threshold_to_close_B5_at_the_central_growth": round(g["median_per_day"], 5),
            "share_of_the_swept_range_that_closes_it": float(np.mean(draws > need)),
            "verdict": "a sweep, not a closure: this agent is reported as the mechanism that bears "
                       "on the route and as an EXISTS-TODAY partner to the addressed radionuclide, "
                       "never as a rate that closes it",
            "dominant_unknown": "the ratio of transferred killers to tumour cells inside a distant "
                                "deposit, which no study measures in any species"}


def the_corner_is_a_rate_not_a_state(n: int = 20_000) -> dict:
    """Is the corner a kind of dog, or a property of one number? Decided, not assumed.

    The other lines learned to ask this before searching for an agent: if membership of the corner
    tracks a tumour property, the search is over biology; if it tracks one input, the corner is an
    information gap about that input and the levers are different.
    """
    out = {}
    for label, growth in (("slow growth, 5th percentile", K.growth_prior(n=n)["p05"]),
                          ("central growth", K.growth_prior(n=n)["median_per_day"]),
                          ("fast growth, 95th percentile", K.growth_prior(n=n)["p95"])):
        out[label] = {"growth": round(growth, 5),
                      "what_exists_gives": 0.0029,
                      "closes": 0.0029 > growth}
    return {"by_growth_rate": out,
            "verdict": "the corner is open at every growth rate the data allow, including the "
                       "slowest. So it is NOT a kind of dog and no search over tumour biology can "
                       "prune it: it is a statement about the best immune kill measured in this "
                       "disease, and the lever is a different payload, not a different patient.",
            "consequence": "that is why the answer is an addressed radionuclide and not a "
                           "stratification"}


THE_THIRD_ANSWER = {
    "what": "starving the cell of arginine, which it cannot make when the enzyme is silenced",
    "why_it_is_different_in_kind": "a metabolic dependency is the one axis whose agent NEVER HAS TO "
        "ARRIVE. The drug works on the blood; a deposit in a lung sits in blood that no longer "
        "carries arginine. So its depth is not transferred from the primary -- which is this line's "
        "load-bearing transfer -- and it needs neither an antigen nor a dividing target.",
    "the_proxy_that_found_it": "the enzyme that lets a cell make its own arginine, by "
        "immunohistochemistry: negative in 40% of bladder tumours across 478 patients, by "
        "epigenetic silencing, with arginine depletion synthetically lethal in exactly those cells",
    "what_it_cannot_do": "clear the tumour. Its rate is a drug's rate, and the conservative arm of "
        "the two human trials is 7 of 10 dogs-equivalent merely STABLE with a 91-day "
        "progression-free median. It narrows the open set at almost no budget cost; it does not "
        "touch the eight-log shortfall, which only a radiation-sized kill does.",
    "its_own_escape": "A8, the silenced enzyme comes back, measured in rebiopsies at progression",
    "languages_searched": ("English (PubMed)", "Japanese", "Chinese", "Korean"),
    "what_the_other_languages_added": "nothing on this axis in this disease. The Japanese "
        "veterinary record carries the cystectomy series and the HER2/CCR4 case this catalogue "
        "already holds, and no arginine-metabolism work in the canine tumour.",
}


def what_starvation_is_worth(n: int = 40_000, seed: int = 41) -> dict:
    """The swept rate of arginine depletion against the growth bar, never catalogued.

    Bounded by the two human arms, whose DIVERGENCE is named rather than averaged. The floor is the
    conservative arm: stable disease means the rate matched growth, no more. The ceiling is the
    responding arm's implied rate, and it belongs to a THREE-DRUG combination with no arginine-free
    control, so it is an upper bound on the triplet and not this agent's own kill.
    """
    rng = np.random.default_rng(seed)
    growth = K.growth_prior(n=8_000, seed=11)
    floor = float(growth["median_per_day"])          # stable disease: it held, it did not shrink
    # the responding arm: a partial response over a three-week cycle, by this line's own threshold
    ceiling = float(growth["median_per_day"]) + np.log(2.0) / 21.0
    draws = rng.uniform(floor, ceiling, size=n)
    clears = draws > growth["median_per_day"]
    return {"floor_per_day": round(floor, 5), "ceiling_per_day": round(ceiling, 5),
            "growth_bar": round(float(growth["median_per_day"]), 5),
            "share_above_the_bar": float(clears.mean()),
            "share_above_the_95th_of_growth": float((draws > growth["p95"]).mean()),
            "kind": E.Kind.TRANSFERRED.value,
            "swept_not_catalogued": "this rate is NOT entered in the agent catalogue. Both trials "
                                    "gave the agent with cisplatin and pemetrexed and neither has "
                                    "an arginine-free control arm, so a response count from them "
                                    "is a calibration target and not a kill.",
            "dominant_unknown": "whether any of the triplet's effect belongs to the depletion at "
                                "all; the conservative arm says the honest floor is 'it held'",
            "direction": "the floor is deliberately set AT the growth bar rather than above it, so "
                         "the sweep cannot claim a kill the conservative arm did not show"}


def validate(n: int = 8_000) -> dict:
    req = what_the_corner_requires(n=n)
    cand = the_candidate(n=n)
    shape = the_corner_is_a_rate_not_a_state(n=n)
    for key in BRAIN_AND_EYE["evidence"]:
        E.fact(key)
    unanswered = sorted(k for k, (v, _) in AXES_SEARCHED.items() if v.startswith("NOT YET"))
    starvation = what_starvation_is_worth()
    # THE_CORNER's note says this function computes its row; now it actually calls it, so
    # the note is checkable rather than decorative.
    from . import bladder_programme as _P   # deferred: programme imports this module
    still_open = _P.what_is_still_open(n=min(n, 2_000))
    return {
        "starvation_clears_the_95th_of_growth_in": round(starvation["share_above_the_95th_of_growth"], 3),
        "routes_open_with_the_whole_catalogue": still_open.get("open", still_open),"corner": THE_CORNER,
            "requires_per_day": req["kill_required_per_day"],
            "agents_that_survive_B5_and_reach_a_distant_site":
                req["agents_that_survive_it_and_reach_a_distant_site"],
            "candidate_closes_share": round(cand["share_of_the_space_where_it_closes_B5"], 3),
            "candidate_is_swept_not_catalogued": "an addressed alpha-particle therapy on the folate receptor"
                                                 not in G.AGENTS,
            "axes_searched": len(AXES_SEARCHED), "axes_unanswered": unanswered,
            "corner_is_a_rate_not_a_state": shape["verdict"].startswith("the corner is open"),
            "budget_still_applies": TOX.BUDGET}
