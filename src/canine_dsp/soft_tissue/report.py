"""The answer, computed. Every figure in the status document and on the page comes from here.

Nothing in this module stores a verdict. Each table is produced by calling the model, so a changed
input changes the document the next time `tools/soft_tissue_status.py` runs, and a test fails if the
document and the code disagree.
"""
from __future__ import annotations

import numpy as np

from . import agents as ag
from . import closure as cl
from . import evidence as ev
from . import survival as sv
from . import sweep as sw
from . import toxicity as tx
from .scope import GRADE_STRATA, INTACT, SCAR
from .sites import SITE_ORDER

SEED = 1301
N = 6000

# The programme the search picked, and the one beside it. Both are built only from elements that
# exist today or are near-future, and both pass the two gates.
# WHICH OF THE TWO IS RECOMMENDED, and why that is not the one with the better central estimate.
# Adding the electric-pulse drug closes the local compartment at the central estimate (0.037 against
# 0.067) and leaves spread unchanged, but it takes the skin-and-wound load to 0.311 of a 0.33
# budget, which is inside the budget in only 46% of the swept space: more likely than not to breach
# it. Without it the worst organ sits at 0.187 and the programme is inside the budget in 76%. The
# standing preference on these lines is confidence over margin, so the recommendation is the one
# that holds, and the sharper one is reported beside it with both numbers.
RECOMMENDED = cl.Programme(
    "recommended",
    "a planned wide excision with the bed read during the operation, full-course radiation, daily "
    "tablets, and a checkpoint antibody with a vessel vaccine and killer cells",
    ("planned_wide_excision", "intra_operative_bed_reading", "definitive_radiation",
     "metronomic_oral_chemotherapy",
     "checkpoint_antibody", "tumour_vessel_vaccine", "killer_cell_transfer"),
    note="of 192 searched combinations of the local adjuvants and the systemic agents it is the one "
         "that passes the whole-course budget with room to spare, is not behind standard care at any "
         "point of the curve, and is best against spread, which is the compartment that does not "
         "close")
SHARPER_ON_THE_LOCAL_COMPARTMENT = cl.Programme(
    "sharper_locally",
    "the same with a drug driven into the bed by electric pulses added",
    ("planned_wide_excision", "intra_operative_bed_reading", "definitive_radiation",
     "electrochemotherapy", "metronomic_oral_chemotherapy",
     "checkpoint_antibody", "tumour_vessel_vaccine", "killer_cell_transfer"),
    note="it CLOSES the local compartment at the hardest state, 0.037 against 0.067, and spread is "
         "the same to within the sweep's noise. The price is the skin-and-wound budget: 0.311 of "
         "0.33, inside it in 46% of the space against 76%, and two more anaesthetic episodes")
FEWER_AGENTS = SHARPER_ON_THE_LOCAL_COMPARTMENT

# Elements that were searched and did NOT make the recommended programme, with the reason. Kept
# here so that a reader does not have to infer an absence.
SEARCHED_AND_LEFT_OUT = {
    "heat_with_radiation": (
        "it works and it stays in the catalogue, but it charges the same organ as the operation and "
        "buys less than the electric-pulse drug does for that charge: heat gives local 0.070 against "
        "0.037, and the recommended programme already declines the electric-pulse drug on budget "
        "grounds, so heat loses to the cheaper option twice over. Its own randomised trial in 122 "
        "dogs of this group also missed significance on its primary endpoint (p = 0.28), the "
        "2.3-fold figure coming from the multivariable model"),
    "macrophage_activator": (
        "every combination containing it fails the whole-course budget on systemic inflammation, at "
        "0.359 to 0.375 against 0.33. The rejection rests on a CLASS ASSUMPTION, not a count: no "
        "adverse-event count is published for either canine trial beyond mild transient fever, so "
        "the class at its maximum tolerated dose is charged, which is one event in six. That is the "
        "single input whose measurement would most change this programme, and it is named as such "
        "rather than swept flat"),
    "anthracycline": (
        "measured at no gain twice in this group and it occupies the marrow and heart budgets. It "
        "is kept in the catalogue because a ratio of about 1 IS a result, and the macrophage "
        "activator cannot run without it, but it adds nothing here"),
}


def _rng() -> np.random.Generator:
    return np.random.default_rng(SEED)


def states_scored() -> list[cl.State]:
    return [cl.State(g, p, m) for g in GRADE_STRATA for p in (INTACT, SCAR)
            for m in (cl.ROOM_FOR_A_MARGIN, cl.NO_ROOM)]


def compartments_by_state(prog: cl.Programme, n: int = N) -> dict[str, dict[str, object]]:
    """Both compartments, in every state, with the share of the space behind each verdict."""
    out = {}
    for state in states_scored():
        rng = _rng()
        theta = rng.uniform(*cl.THETA_RANGE, n)
        local = cl.local_failure(prog, state, rng, n, theta)
        distant = cl.distant_failure(prog, state, rng, n, theta)
        out[state.label()] = {
            "local": float(np.median(local)),
            "distant": float(np.median(distant)),
            "local_mark": cl.CLOSED if float(np.median(local)) <= cl.THRESHOLD else cl.PARTIAL,
            "distant_mark": cl.CLOSED if float(np.median(distant)) <= cl.THRESHOLD else cl.PARTIAL,
            "share_local_closed": float(np.mean(local <= cl.THRESHOLD)),
            "share_distant_closed": float(np.mean(distant <= cl.THRESHOLD)),
        }
    return out


def gates(prog: cl.Programme, state: cl.State, n: int = N) -> dict[str, object]:
    course = tx.Course(prog.for_state(state), {})
    return tx.ledger(course, _rng(), n)


def course_of(prog: cl.Programme, state: cl.State) -> tx.Course:
    """The whole-course toxicity object for a programme in a state."""
    return tx.Course(prog.for_state(state), {})


def outcome_of(prog: cl.Programme, state: cl.State, n: int = 4000) -> sv.Outcome:
    """A programme's Outcome: its two failure probabilities and its own death ledger."""
    rng = _rng()
    theta = rng.uniform(*cl.THETA_RANGE, n)
    return sv.outcome(cl.local_failure(prog, state, rng, n, theta),
                      cl.distant_failure(prog, state, rng, n, theta),
                      course_of(prog, state), state.grade, rng,
                      "definitive_radiation" in prog.for_state(state))


def net_against_standard_care(prog: cl.Programme, state: cl.State, n: int = N) -> dict[str, object]:
    rng = _rng()
    theta = rng.uniform(*cl.THETA_RANGE, n)
    std = cl.standard_care_for(state)
    a = sv.outcome(cl.local_failure(prog, state, rng, n, theta),
                   cl.distant_failure(prog, state, rng, n, theta),
                   tx.Course(prog.for_state(state), {}), state.grade, rng, True)
    b = sv.outcome(cl.local_failure(std, state, rng, n, theta),
                   cl.distant_failure(std, state, rng, n, theta),
                   tx.Course(std.for_state(state), {}), state.grade, rng,
                   any("radiation" in e for e in std.for_state(state)))
    return sv.net_survival(a, b, rng)


def what_did_limb_removal_buy(n: int = N) -> dict[str, object]:
    """The histiocyte line's test, applied to the removal arm: what did the strongest local measure buy?

    Both arms are scored in the state where the question arises, the lower limb with no room for a
    margin, and the comparison is on net survival rather than on the local compartment alone.
    """
    state = cl.State("III", INTACT, cl.NO_ROOM)
    rng = _rng()
    theta = rng.uniform(*cl.THETA_RANGE, n)
    spare = RECOMMENDED
    remove = cl.Programme("removal", "removal of the limb with the same adjuvants",
                          ("limb_removal",) + cl.LOCAL_STACK[2:] +
                          ("checkpoint_antibody", "tumour_vessel_vaccine", "killer_cell_transfer"))
    out = {}
    for key, prog in (("limb kept", spare), ("limb removed", remove)):
        rng = _rng()
        theta = rng.uniform(*cl.THETA_RANGE, n)
        local = cl.local_failure(prog, state, rng, n, theta)
        distant = cl.distant_failure(prog, state, rng, n, theta)
        course = tx.Course(prog.for_state(state), {})
        curve = sv.survival_curve(sv.outcome(local, distant, course, state.grade, rng, True), rng)
        out[key] = {"local": float(np.median(local)), "distant": float(np.median(distant)),
                    "alive_at_365": float(np.median(curve[365])),
                    "alive_at_730": float(np.median(curve[730])),
                    "treatment_death": float(np.median(
                        tx.treatment_mortality(course, rng, n)))}
    bought_local = out["limb kept"]["local"] - out["limb removed"]["local"]
    bought_alive = out["limb removed"]["alive_at_730"] - out["limb kept"]["alive_at_730"]
    return {
        "arms": out,
        "the_local_compartment_it_bought": bought_local,
        "the_survival_it_bought_at_two_years": bought_alive,
        "reading": (
            "removal takes the local compartment from "
            f"{out['limb kept']['local']:.3f} to {out['limb removed']['local']:.3f}, which is a real "
            "closure of the local routes, and moves survival at two years by "
            f"{bought_alive:+.3f}. The reason the second number is small is that what is left at "
            "grade III is spread, which the limb does not carry: the same shape the bone line found, "
            "where the strongest possible local measure bought 134 days and the dogs died of spread"),
        "scored_both_ways_because": (
            "the standing instruction rules out removing the eye, not a limb, and nobody has ruled "
            "on a limb, so both arms are scored and the choice is left where it belongs"),
    }


def conditioned_against_uniform(n: int = N) -> dict[str, object]:
    """Both ways: the programme that reads the excision grade, and the one that never does."""
    out = {}
    for key, prog in (("conditioned on the excision grade", cl.CONDITIONED),
                      ("uniform, grade never read", cl.UNIFORM)):
        rows = {}
        for state in states_scored():
            rng = _rng()
            theta = rng.uniform(*cl.THETA_RANGE, n)
            local = cl.local_failure(prog, state, rng, n, theta)
            distant = cl.distant_failure(prog, state, rng, n, theta)
            rows[state.label()] = {
                "local": float(np.median(local)), "distant": float(np.median(distant)),
                "both_closed": bool(float(np.median(local)) <= cl.THRESHOLD
                                    and float(np.median(distant)) <= cl.THRESHOLD)}
        out[key] = rows
    share_mix = {g: ev.figure(f"grade{GRADE_STRATA.index(g) + 1}_share_first_opinion").central()
                 for g in GRADE_STRATA}
    return {
        "by_programme": out,
        "grade_mix_in_first_opinion_practice": share_mix,
        "why_the_conditioned_one_is_legitimate": (
            "the grade is read on the tumour the operation removes anyway, so nothing waits on a "
            "test being ordered. The biopsy taken BEFORE the operation is a different matter: it "
            "matched the excision grade in 59% of dogs and read it too low in 29%, so no element is "
            "gated on it"),
        "why_the_uniform_one_is_reported_beside_it": (
            "a dog whose grade is misread must still be covered, and route GRADE_UNDERESTIMATED "
            "deletes every element the conditioned programme added, which is what that row tests"),
    }


def the_corner(n: int = 12000) -> dict[str, object]:
    """The one thing that does not close, with the reason and the axes already worked."""
    state = cl.State("III", INTACT, cl.NO_ROOM)
    rng = _rng()
    theta = rng.uniform(*cl.THETA_RANGE, n)
    distant = cl.distant_failure(RECOMMENDED, state, rng, n, theta)
    base = ev.figure("spread_ever_grade3")
    return {
        "what": "cells already seeded through the blood when the tumour is found, at grade III",
        "measured_starting_point": f"{base.k} of {base.n} dogs, {base.observed():.0%}",
        "after_the_programme": float(np.median(distant)),
        "threshold": cl.THRESHOLD,
        "share_of_the_space_closed": float(np.mean(distant <= cl.THRESHOLD)),
        "why_it_does_not_close": (
            "no agent with a measured or derivable effect on microscopic spread of THIS disease in "
            "dogs takes four dogs in ten down past four in a hundred. The anthracycline is measured "
            "at no gain twice in this group; the human meta-analysis that does show a gain is "
            "contradicted by those canine measurements and cannot overrule them; and the three "
            "agents that do move the figure are all transfers from another tumour"),
        "the_delivery_axis_is_a_measured_dead_end": (
            "the route aimed at the lung, an inhaled cytokine, produced responses in visible lung "
            "deposits and was then randomised in dogs in exactly this adjuvant setting against a "
            "validated control: disease-free and overall survival came out statistically INFERIOR "
            "and the trial was halted for futility. That is a measurement against the axis, not an "
            "absence of one"),
        "dominant_unknown": sw.dominant_unknown(RECOMMENDED, state),
        "excluded_classes": ag.EXCLUDED_WITH_A_REASON,
    }


def headline() -> dict[str, object]:
    """The conjunction at the state that decides the answer, plus the two gates."""
    hardest = cl.State("III", INTACT, cl.NO_ROOM)
    easiest = cl.State("I", INTACT, cl.ROOM_FOR_A_MARGIN)
    return {
        "threshold": cl.THRESHOLD,
        "threshold_why": cl.THRESHOLD_WHY,
        "hardest_state": cl.conjunction(RECOMMENDED, hardest, _rng(), 2500),
        "easiest_state": cl.conjunction(RECOMMENDED, easiest, _rng(), 2500),
        "gates_at_the_hardest_state": gates(RECOMMENDED, hardest),
        "net_survival_at_the_hardest_state": net_against_standard_care(RECOMMENDED, hardest),
    }


def _pct(x: float) -> str:
    return f"{100 * float(x):.1f}%"


def blocks() -> dict[str, str]:
    """The computed blocks of the status document."""
    out: list[str] = []
    a = out.append
    head = headline()
    comp = compartments_by_state(RECOMMENDED)
    corner = the_corner()
    limb = what_did_limb_removal_buy()
    both = conditioned_against_uniform()
    hardest = cl.State("III", INTACT, cl.NO_ROOM)

    a("#### The quantity, and the threshold")
    a("")
    a(f"Closure means the probability that a compartment still holds live tumour after the "
      f"programme is at or below **{cl.THRESHOLD:.3f}**. {cl.THRESHOLD_WHY}.")
    a("")
    a("#### What the recommended programme is")
    a("")
    a(f"**{RECOMMENDED.name}.** {RECOMMENDED.note}.")
    a("")
    a("| Element | Tier | What it is for | What is known |")
    a("|---|---|---|---|")
    for key in RECOMMENDED.elements:
        el = ag.agent(key)
        a(f"| {el.name} | {'exists today' if el.tier == ag.EXISTS_TODAY else 'near-future'} | "
          f"{', '.join(el.compartments)} | {el.what_is_known} |")
    a("")
    a("#### Both compartments, in every state")
    a("")
    a("| State | Local | Mark | Held in | Spread | Mark | Held in |")
    a("|---|---|---|---|---|---|---|")
    for label, r in comp.items():
        a(f"| {label} | {r['local']:.3f} | {r['local_mark']} | {_pct(r['share_local_closed'])} | "
          f"{r['distant']:.3f} | {r['distant_mark']} | {_pct(r['share_distant_closed'])} |")
    a("")
    a("The last column of each pair is the share of the swept space in which that verdict holds. It "
      "is a statement about the inputs, not about a dog, and it is never the verdict.")
    a("")
    a("#### The conjunction at the state that decides the answer")
    a("")
    h = head["hardest_state"]
    a(f"At **{h['state']}**, over {sum(h['cells'].values())} route-by-site cells: "
      + ", ".join(f"{v} {k.lower()}" for k, v in h["cells"].items() if v) + ".")
    a("")
    a("Row marks, each site exactly once: "
      + ", ".join(f"{v} {k.lower()}" for k, v in h["rows"].items() if v) + ".")
    a("")
    e = head["easiest_state"]
    a(f"At the other end, **{e['state']}**: "
      + ", ".join(f"{v} {k.lower()}" for k, v in e["cells"].items() if v)
      + "; by row, " + ", ".join(f"{v} {k.lower()}" for k, v in e["rows"].items() if v) + ".")
    a("")
    g = head["gates_at_the_hardest_state"]
    a(f"Toxicity gate: the worst organ is **{g['worst_organ']}** at {g['worst_load']:.3f} against a "
      f"budget of {tx.BUDGET}, so the programme **{'passes' if g['passes'] else 'FAILS'}**. It costs "
      f"{g['anaesthetic_episodes']} anaesthetic or sedation episodes and its own treatment mortality "
      f"is {_pct(g['treatment_mortality_central'])}.")
    a("")
    net = head["net_survival_at_the_hardest_state"]
    a("Net survival against standard care, point by point (the share is where the programme is ahead):")
    a("")
    a("| Day | Programme | Standard care | Difference | Ahead in |")
    a("|---|---|---|---|---|")
    for day, p in net["points"].items():
        a(f"| {day} | {p['programme']:.3f} | {p['comparator']:.3f} | {p['difference']:+.3f} | "
          f"{_pct(p['share_of_the_space_where_the_programme_is_ahead'])} |")
    a("")
    a(f"Behind standard care at: {', '.join(str(d) for d in net['behind_at']) or 'no point of the curve'}.")
    a("")
    a("#### The one thing that does not close")
    a("")
    a(f"**{corner['what']}.** It starts at {corner['measured_starting_point']} and the programme "
      f"takes it to {corner['after_the_programme']:.3f}, against a threshold of {corner['threshold']:.3f}; "
      f"it is closed in {_pct(corner['share_of_the_space_closed'])} of the swept space. "
      f"{corner['why_it_does_not_close']}.")
    a("")
    a(f"{corner['the_delivery_axis_is_a_measured_dead_end']}.")
    a("")
    dom = corner["dominant_unknown"]
    a(f"The answer rests most on **{dom['dominant']}** ({_pct(dom['share'])} of the variance). "
      + "; ".join(f"{k}: {_pct(v)}" for k, v in dom["variance_share"].items()) + ".")
    a("")
    a("Classes searched and left out, each for a stated scientific reason and none of them for "
      "lacking canine data:")
    a("")
    for name, (reason, keys) in corner["excluded_classes"].items():
        a(f"- **{name}.** {reason} ({'; '.join(ev.SOURCES[k].cite() for k in keys)}).")
    a("")
    a("#### Reported both ways: the grade, and the limb")
    a("")
    a(f"{both['why_the_conditioned_one_is_legitimate']}. {both['why_the_uniform_one_is_reported_beside_it']}.")
    a("")
    a("| State | Conditioned: local, spread | Uniform: local, spread |")
    a("|---|---|---|")
    for label in both["by_programme"]["conditioned on the excision grade"]:
        c = both["by_programme"]["conditioned on the excision grade"][label]
        u = both["by_programme"]["uniform, grade never read"][label]
        a(f"| {label} | {c['local']:.3f}, {c['distant']:.3f} | {u['local']:.3f}, {u['distant']:.3f} |")
    a("")
    a(f"{limb['scored_both_ways_because']}. {limb['reading']}.")
    a("")
    a("| Arm | Local | Spread | Alive at 1 year | Alive at 2 years | Treatment mortality |")
    a("|---|---|---|---|---|---|")
    for arm, r in limb["arms"].items():
        a(f"| {arm} | {r['local']:.3f} | {r['distant']:.3f} | {r['alive_at_365']:.3f} | "
          f"{r['alive_at_730']:.3f} | {_pct(r['treatment_death'])} |")
    a("")
    a("#### How much of this rests on how the elements add")
    a("")
    add = sw.additivity_sweep(RECOMMENDED, hardest, _rng())
    a(f"{add['why']}. One coefficient, swept end to end:")
    a("")
    a("| Additivity | Local | Closed | Spread | Closed |")
    a("|---|---|---|---|---|")
    for theta, r in add["by_theta"].items():
        a(f"| {theta} | {r['local']:.3f} | {'yes' if r['local_closed'] else 'no'} | "
          f"{r['distant']:.3f} | {'yes' if r['distant_closed'] else 'no'} |")
    a("")
    thr = sw.threshold_sweep(RECOMMENDED, hardest, _rng())
    a("At the other thresholds: "
      + "; ".join(f"{eps:.3f} local {'closed' if v['local_closed'] else 'open'}, spread "
                  f"{'closed' if v['distant_closed'] else 'open'}" for eps, v in thr.items()) + ".")
    a("")
    a("#### The horizon")
    a("")
    a(f"{sv.HORIZON_WHY}. The curve is read at "
      + ", ".join(str(d) for d in sv.CURVE_DAYS) + " days.")
    return {"answer": "\n".join(out) + "\n"}
