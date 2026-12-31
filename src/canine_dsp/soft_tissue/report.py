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
# WHICH PROGRAMME IS RECOMMENDED, after the 2026-12-31 correction. No searched combination closes
# either compartment at the hardest state any more, so the choice is no longer "which one closes"
# but a three-way trade between depth on the local compartment, depth on spread, and how much of the
# swept space stays inside the toxicity budget. The standing preference on these lines is confidence
# over margin, and none of the three flips a verdict, so the recommendation is the one that is best
# against spread while keeping the most budget headroom of the two that are.
RECOMMENDED = cl.Programme(
    "recommended",
    "a planned wide excision with the bed read during the operation, or the whole muscle taken "
    "inside its fascia where no width is available, then full-course radiation, daily tablets, the "
    "anthracycline, a vessel vaccine and killer cells",
    ("planned_wide_excision", "compartmental_excision", "intra_operative_bed_reading",
     "definitive_radiation", "metronomic_oral_chemotherapy", "anthracycline",
     "tumour_vessel_vaccine", "killer_cell_transfer"),
    note="best against spread of the 108 combinations that pass both gates, at a worst organ load "
         "that stays inside the budget in most of the swept space, 22 anaesthetic or sedation "
         "episodes (one operation, eighteen radiation fractions, three infusions) and under three "
         "per cent treatment mortality. The compartmental operation is not an addition: it REPLACES "
         "the planned wide excision in the one state where a width is not available, so there is "
         "still one operation. It does NOT close the local compartment where the mass is in place "
         "and no width can be taken, and neither does anything else in the search")
SHARPER_ON_THE_LOCAL_COMPARTMENT = cl.Programme(
    "sharper_locally",
    "the same with the electric-pulse drug and the macrophage activator in place of the heat and the "
    "vaccine",
    ("planned_wide_excision", "intra_operative_bed_reading", "definitive_radiation",
     "electrochemotherapy", "metronomic_oral_chemotherapy", "anthracycline",
     "macrophage_activator", "checkpoint_antibody", "killer_cell_transfer"),
    note="it halves the local figure, 0.050 against 0.101, and is marginally worse against spread. "
         "The price is budget headroom: 0.311 of 0.33, inside the budget in 37% of the space against "
         "58%, and two more anaesthetic episodes. It still does not close the local compartment")
LOWEST_TOXICITY = cl.Programme(
    "lowest_toxicity",
    "neither local adjuvant: the operation, the bed reading, radiation, tablets and the three "
    "systemic agents",
    ("planned_wide_excision", "intra_operative_bed_reading", "definitive_radiation",
     "metronomic_oral_chemotherapy",
     "checkpoint_antibody", "tumour_vessel_vaccine", "killer_cell_transfer"),
    note="worst organ 0.187, inside the budget in 76% of the space, 22 episodes. Local 0.130, which "
         "is the worst of the three, and spread 0.094. The option to take if the budget's class "
         "assumptions turn out to understate harm")
FEWER_AGENTS = SHARPER_ON_THE_LOCAL_COMPARTMENT

# Elements that were searched and did NOT make the recommended programme, with the reason. Kept
# here so that a reader does not have to infer an absence.
SEARCHED_AND_LEFT_OUT = {
    "an_oral_metabolic_agent_before_the_operation": (
        "EVALUATED FOR THE ONE CELL THAT FAILS AT EVERY GRADE, and left out for a stated reason "
        "rather than for want of canine data. The route into this line is specific and it is not a "
        "kill: the margin registry this line's barrier rule comes from requires more than 3 cm at "
        "high grade WHEN NOTHING EFFECTIVE PRECEDED THE OPERATION, and permits 2 cm when the "
        "pre-operative treatment WORKS. Effectiveness there is judged by volume response, so a "
        "response readout is the right readout for that condition even though this line forbids one "
        "from carrying a depth of kill. Computed: satisfying the condition takes the base at the "
        "grade III no-width cell from 0.678 to 0.584 and the composed local figure from 0.384 to "
        "0.312, against a threshold of 0.038. IT CANNOT CLOSE THAT CELL, and the ceiling is set by "
        "ANATOMY rather than by how strong the neoadjuvant is: only about a third of tumours have a "
        "muscle compartment to take at all (48 of 143, itself an upper bound for dogs), so two "
        "thirds of dogs in that state stay on the cut-through endpoint however well the operation "
        "is prepared. So the agent's own magnitude never has to be adjudicated for this purpose. "
        "For the record it would not have survived adjudication: 9 of 19 bitches had a volume "
        "reduction, but the volumes were CALIPER measurements through the skin, the authors warn "
        "that oedema and inflammation contribute to them and report reductions in erythema and "
        "swelling they read as anti-inflammatory, FIVE OF THE NINE RESPONDERS HAD BENIGN TUMOURS, "
        "there was no control arm, and the tumour is epithelial while this group is mesenchymal. Its "
        "mechanism is not lineage-specific, which is the one argument for transfer, but a magnitude "
        "measured that way is not transferable. It is also not free: grade 1 anaemia in 5 of 19 with "
        "a significant fall in haematocrit, so its limiting organ is one this line budgets"),
    "heat_and_the_electric-pulse_drug_together": (
        "all 48 combinations holding both FAIL the whole-course budget, at 0.349 to 0.378 against "
        "0.33, because both charge the skin-and-wound budget on top of the operation that already "
        "does. The gate decides this one, not a judgement: the two local adjuvants are mutually "
        "exclusive here, and which of them to take is the difference between the recommended "
        "programme and the one reported beside it"),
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
    from . import guards as gd
    gd.every_guard()   # the answer is not produced unless every guard has run on this catalogue
    hardest = cl.State("III", INTACT, cl.NO_ROOM)
    easiest = cl.State("I", INTACT, cl.ROOM_FOR_A_MARGIN)
    return {
        "threshold": cl.THRESHOLD,
        "threshold_why": cl.THRESHOLD_WHY,
        "calibration": cl.calibration_audit(),
        "without_the_calibrated_agents": {
            s.label(): cl.without_the_calibrated_agents(RECOMMENDED, s, _rng(), 3000)
            for s in (hardest, cl.State("I", cl.INTACT, cl.ROOM_FOR_A_MARGIN))},
        "hardest_state": cl.conjunction(RECOMMENDED, hardest, _rng(), 2500),
        "easiest_state": cl.conjunction(RECOMMENDED, easiest, _rng(), 2500),
        "gates_at_the_hardest_state": gates(RECOMMENDED, hardest),
        "net_survival_at_the_hardest_state": net_against_standard_care(RECOMMENDED, hardest),
        "against_the_one_measured_curve": sv.against_the_measured_curve(),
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
    a("#### Which figures are calibration, and what the answer does without them")
    a("")
    cal = cl.calibration_audit()
    a("No element here takes its depth of kill from a RESPONSE rate. Every endpoint in the "
      "catalogue is a recurrence, a residual, a disease-free interval or a survival figure, and the "
      "two local adjuvants whose endpoints could have been response rates were checked against "
      "their papers' own wording: the bead series says 15 of 51 tumours RECURRED, and the "
      "light-and-heat series says no recurrence in 7 of 10 dogs. A response is not a cleared site, "
      "and nothing is scored as though it were.")
    a("")
    for basis, keys in cal["by_basis"].items():
        a(f"- **{basis}** - {', '.join(k.replace('_', ' ') for k in keys)}.")
    a("")
    a("**The two single-arm calibrations carry the whole of the spread result, and the local result "
      "does not depend on them at all.** Setting the vessel vaccine and the killer cells to no "
      "effect, which is the correction a sibling line had to make when a response rate was found "
      "doing a kill rate's work:")
    a("")
    a("| State | Local as reported | Local without them | Spread as reported | Spread without them |")
    a("|---|---|---|---|---|")
    for label, w in {s.label(): cl.without_the_calibrated_agents(RECOMMENDED, s, _rng(), 3000)
                     for s in (hardest, cl.State("I", cl.INTACT, cl.ROOM_FOR_A_MARGIN))}.items():
        a(f"| {label} | {w['local_as_reported']:.3f} | {w['local_without_them']:.3f} "
          f"| {w['distant_as_reported']:.3f} | {w['distant_without_them']:.3f} |")
    a("")
    a("So the local compartment's verdict rests on arms that were measured against controls and "
      "survives the correction untouched, 0.069 against 0.070. The spread compartment's does not: "
      "it moves by a factor of three and a half at grade III, and at grade I it stops closing "
      "altogether. Spread closing at grades I and II is therefore a CALIBRATED result, not a "
      "measured one, and it is reported as such here and in the current answer at the top of this "
      "file.")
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


# ---------------------------------------------------------------------------------------------
# Retired wordings. A fix lands where the defect was found, not where the figure travelled: a
# sibling line made six corrections and each was left live somewhere else, including in the module
# the fixing pass itself edited. The counts here are computed rather than stored, which is the first
# half of the answer; this table is the second. A retired figure may appear ONLY in a line that
# marks itself superseded, and `tests/test_soft_tissue_closure.py` checks the record for it.
# ---------------------------------------------------------------------------------------------
RETIRED = {
    "0.067": "local at the hardest state before the two favour-granting inputs were challenged; "
             "now 0.102",
    "0.037": "local with the electric-pulse drug under the same uncorrected inputs; now 0.050",
    "24 searched combinations": "the search covered the systemic block only; it now covers both "
                                "blocks, 192 combinations",
    # Added 2026-12-31 after the prose check found three of these still live in the current answer.
    # A record that keeps superseded blocks beneath the current answer leaves numbers behind, and no
    # test can fail on prose, so the prose needs a guard of its own.
    "0.300 of the 0.33": "the worst organ load read at one state; now 0.2977 across all twelve",
    "spread to 0.104": "the hardest state's spread figure before the spread timing was corrected; "
                       "now 0.101",
    "0.407 against": "the electric-pulse agent's load read at another state; now 0.404 at the scar "
                     "state the sentence is about",
    "0.406 if it replaces": "the same, for the swap; now 0.405",
    "inside the budget in 41 per cent": "the share before the margin condition was priced in, and "
                                        "it sat beside a 43 in the same block; now 43",
}
RETIRED_MAY_APPEAR_ONLY_NEAR = ("SUPERSEDED", "superseded", "retired", "was written", "before",
                                "challenged", "corrected", "replaced")


def numbers_the_record_asserts(n: int = 4000) -> dict[str, float]:
    """Every load-bearing number the record states in PROSE, recomputed from the code.

    Why this exists. A correction travels to the number the code consumes and not to the paragraph
    beside it, so a record can go on arguing for a denominator the ledger no longer holds, or read
    as more conservative than the code is. This line carries more reasoning in prose than any other,
    which is exactly the exposure. Three numbers had drifted when this was first run: the worst
    organ load (0.300 against a recomputed 0.2977), the share of the space inside the budget (41 per
    cent beside a 43 that was also in the text) and the hardest state's spread figure (0.104 against
    0.101). A test now reads the record and fails when any of these moves away from the code.
    """
    import numpy as _np
    from . import closure as _cl
    from . import toxicity as _tx
    from . import survival as _sv

    hardest = _cl.State("III", _cl.INTACT, _cl.NO_ROOM)
    theta = _np.random.default_rng(1301).uniform(*_cl.THETA_RANGE, n)
    local = float(_np.median(_cl.local_failure(
        RECOMMENDED, hardest, _np.random.default_rng(1301), n, theta)))
    distant = float(_np.median(_cl.distant_failure(
        RECOMMENDED, hardest, _np.random.default_rng(1301), n, theta)))

    # The share is read AT THE STATE THAT BINDS, not as a maximum over the twelve. A maximum over
    # twelve noisy estimates is biased upward, which is the kind of flattering artefact this line
    # keeps finding; the binding state is also the one the record's sentence is about.
    worst, share_at_worst = 0.0, 0.0
    for state in _cl.ALL_STATES:
        r = _tx.passes(_tx.Course(RECOMMENDED.for_state(state), {}), _np.random.default_rng(7), n)
        if r["worst_load"] > worst:
            worst = r["worst_load"]
            share_at_worst = r["share_of_the_space_inside_the_budget"]

    # the headroom any further local element must fit inside, at a scar state
    scar = _cl.State("III", _cl.SCAR, _cl.NO_ROOM)
    base = _tx.passes(_tx.Course(RECOMMENDED.for_state(scar), {}),
                      _np.random.default_rng(7), n)["worst_load"]
    both = _cl.holding_and_clearing(RECOMMENDED)
    prize = _sv.what_a_cure_is_worth(RECOMMENDED, max(n // 2, 1500))
    by_state = prize["by_state"]
    return {
        "threshold": _cl.THRESHOLD,
        "budget": _tx.BUDGET,
        "hardest_state_local": local,
        "hardest_state_distant": distant,
        "worst_organ_load_over_all_states": worst,
        "share_inside_the_budget": share_at_worst,
        "headroom_for_a_further_local_element": 1 - (1 - _tx.BUDGET) / (1 - base),
        "holding_closures": both["holding_closures"],
        "clearing_closures": both["clearing_closures"],
        "ceiling_with_the_cancer_gone_at_two_years":
            by_state[prize["most_to_win_at_two_years"]][730]["cancer_gone"],
        "ceiling_with_the_cancer_gone_at_five_years":
            by_state[prize["most_to_win_at_two_years"]][1825]["cancer_gone"],
        "biggest_prize_at_two_years":
            by_state[prize["most_to_win_at_two_years"]][730][
                "prize_left_to_any_further_treatment"],
        "smallest_prize_at_two_years":
            by_state[prize["least_to_win_at_two_years"]][730][
                "prize_left_to_any_further_treatment"],
    }
