"""The closing search: what it would take to close the sites the engine leaves open.

THE SEARCH HAS A COMPUTED TARGET RATHER THAN A WISH. Running the closure engine turned "find a better
combination" into one number. At the primary, with excision, radiation, the vaccine and heat, the
programme delivers about nine logs of kill against a burden of 10^8.2 -- and loses about 6.6 of them
to regrowth, because its CONTINUOUS kill is 0.0206/day against a stage II growth bar of 0.0417/day.
The continuous kill is almost exactly HALF the bar. Close that gap and the nine logs clear the burden
outright; leave it and no amount of extra one-off depth helps, because the tumour regrows between the
operation and the end of dosing.

So the requirement is stated, not searched for: ABOUT 0.021/day OF ADDITIONAL CONTINUOUS KILL,
SUSTAINED ACROSS THE DOSING WINDOW, WHOSE DOSE-LIMITING ORGAN IS NOT ONE THE PROGRAMME HAS ALREADY
SPENT. That last clause is this project's recurring lesson in its sharpest form: once a load is
derived rather than swept, the budget binds before potency does, so a second agent on a FREE organ
beats pushing the first one harder.

WHAT THIS MODULE DOES NOT DO. It does not propose measuring anything. Each candidate is screened
against the requirement with a derived or transferred rate, and a class is excluded only for a stated
scientific reason -- never for the absence of canine data (CLAUDE.md rule 13).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import oral_agents as ag
from . import oral_closure as cl
from . import oral_growth as gr
from . import oral_toxicity as tox
from .oral_evidence import Grade
from .oral_sites import Compartment


class SearchError(RuntimeError):
    """A malformed screen: a candidate with no verdict, or a class with no reason."""


# ---------------------------------------------------------------------------
# The requirement, computed from the engine rather than typed.
# ---------------------------------------------------------------------------

BASE_PROGRAMME = cl.VACCINE_PROGRAMME + ("hyperthermia_with_radiation",)
"""Everything that exists today, is priced, and has a sourced effect in this disease."""


def requirement(site_key: str, state: cl.State, rng, n: int = 4000) -> dict[str, float | str]:
    """The continuous-kill deficit at one site, under the base programme."""
    site = cl._site(site_key)
    continuous = np.zeros(n)
    for key in BASE_PROGRAMME:
        a = ag.AGENT_BY_KEY[key]
        if a.total_log10_kill is None:
            continuous = continuous + cl.kill_at(a, site, state, rng, n)
    bar = float(cl._bar_for(state.stage))
    have = float(np.median(continuous))
    return {
        "site": site_key,
        "growth_bar_per_day": bar,
        "continuous_kill_the_base_programme_has": have,
        "deficit_per_day": max(bar - have, 0.0),
        "what_would_close_it": (
            "an agent adding this much continuous kill at this site, given across the dosing window, "
            "on an organ the programme has not already spent"),
    }


def organs_already_spent(programme: "tuple[str, ...]" = BASE_PROGRAMME,
                         threshold: float = 0.20) -> dict[str, float]:
    """Organs whose load the base programme has already taken past `threshold` of the budget.

    An agent whose dose-limiting organ is on this list cannot be added at full dose however good its
    kill, so this list is half the search specification."""
    given = []
    for key in programme:
        a = ag.AGENT_BY_KEY[key]
        name = a.charged_as or a.name
        if any(c.agent == name for c in tox.CHARGES):
            given.append(tox.Given(name, 1))
    if not given:
        raise SearchError("the base programme charges nothing, so no organ can be called spent")
    p = tox.Programme("the base programme, for the free-organ screen", tuple(given), anaesthetics=33)
    r = tox.gate(p, n=4000)
    return {organ: v["median_load"] for organ, v in r["per_organ"].items()
            if v["median_load"] >= threshold}


# ---------------------------------------------------------------------------
# The candidate universe, by modality class (rule 9).
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Candidate:
    """One thing that could supply the deficit, and what the screen made of it."""
    key: str
    what: str
    axis: str              # class, delivery, dose_and_schedule, or construct
    tier: str              # EXISTS_TODAY, NEAR_FUTURE, THEORETICAL
    verdict: str           # SUPPLIES_IT, PARTLY, FAILS, or NOT_YET_SCREENED
    limiting_organ: str
    why: str
    sources: tuple[str, ...] = ()


AXES = ("class", "delivery", "dose_and_schedule", "construct")
"""The four axes the project's standing instruction requires a search to work."""


CANDIDATES: tuple[Candidate, ...] = (
    # ---- axis: class ----
    Candidate(
        "second_checkpoint_axis", "adding the CTLA-4 antibody to the PD-1 antibody", "class",
        "EXISTS_TODAY", "PARTLY", "IMMUNE",
        "Both are in the catalogue and both carry a continuous kill, and the CTLA-4 antibody does NOT "
        "depend on interferon signalling in the tumour, so it survives the one escape that removes "
        "the PD-1 antibody outright. Partly rather than supplies: the two share the IMMUNE organ, so "
        "they compete for one budget, and the combination's own canine evidence is a response rate "
        "rather than a clearance.",
        sources=("27433843", "27903500")),
    Candidate(
        "antibody_class_is_absent", "a naked antibody against a surface antigen on this tumour",
        "class", "NEAR_FUTURE", "NOT_YET_SCREENED", "unknown",
        "THE ANTIBODY CLASS IS NOT IN THIS MODEL AT ALL, and that is a hole rather than a judgement: "
        "the catalogue holds an antibody-drug conjugate and a bispecific engager but no naked "
        "antibody, although CSPG4 and podoplanin are both measured on this tumour and both are "
        "antibody targets. Recorded as NOT YET SCREENED so it cannot be mistaken for an exclusion."),
    Candidate(
        "transplant_class_is_absent", "marrow or stem-cell transplant", "class", "NEAR_FUTURE",
        "FAILS", "MARROW",
        "EXCLUDED ON A STATED SCIENTIFIC GROUND, not on absent canine data. A transplant's purpose is "
        "to permit marrow-lethal doses of something else, and this programme's binding organs are the "
        "JAW, the MUCOSA and the CIRCULATION -- none of which a transplant frees. It would buy budget "
        "on an organ that is not spent, at a mortality the net-survival gate charges in full. The "
        "lymph-node line needs it because its disease lives in marrow; this one does not."),
    Candidate(
        "metabolic_dependency", "depletion of a circulating amino acid this tumour cannot make",
        "class", "NEAR_FUTURE", "PARTLY", "unknown",
        "THE STRUCTURALLY RIGHT SHAPE for this deficit, because a dependency does not need the drug to "
        "arrive: the building block is absent from the blood everywhere at once, so it acts at the "
        "lung and the brain as readily as at the primary, and it is continuous for as long as the "
        "enzyme is given. In the catalogue as a near-future agent and PRICED AT NOTHING, which is why "
        "it cannot yet supply the deficit: its rate and its organ are both unscored here."),

    # ---- axis: delivery ----
    Candidate(
        "sanctuary_delivery_class_is_absent", "delivery into a compartment behind a barrier",
        "delivery", "NEAR_FUTURE", "NOT_YET_SCREENED", "unknown",
        "The third class absent from the model. It is the right axis for the brain and eye rows, which "
        "are occupied in this disease, and the wrong one for the deficit this search is about: a route "
        "that concentrates drug at ONE compartment cannot raise a continuous kill that has to act at "
        "every site at once. Kept as NOT YET SCREENED for the sanctuary rows, not for the deficit."),
    Candidate(
        "inhaled_cytokine_at_the_lung", "inhaled interleukin-15, for pulmonary deposits", "delivery",
        "EXISTS_TODAY", "PARTLY", "unknown",
        "Already in the catalogue and aimed at exactly the site where these dogs are lost: 15 of 19 "
        "treated by surgery alone develop lung metastasis. It reaches the lung without a systemic "
        "dose, so it does not compete for the organs the programme has spent. Partly, for two reasons "
        "stated rather than hidden: it is charged by PROXY off a checkpoint antibody's entry, and it "
        "closes one site rather than the deficit."),
    Candidate(
        "non_anaesthetised_route_for_the_same_antigen",
        "the same vaccine antigen by a route that needs no anaesthetic", "delivery", "NEAR_FUTURE",
        "NOT_YET_SCREENED", "unknown",
        "THE CONSTRAINT THAT MADE THIS NECESSARY is this line's own: 25 electroporation anaesthetics "
        "are 1.4% treatment mortality in a physical-status 1-2 dog and 28.5% in a compromised one, "
        "the SAME SCHEDULE 20-fold apart. So the vaccine that supplies most of the programme's "
        "continuous kill is inadmissible in exactly the late-stage dogs who need it most. A "
        "needle-free or intradermal route for the same plasmid is the obvious candidate and is not "
        "yet screened here."),

    # ---- axis: dose and schedule ----
    Candidate(
        "metronomic_continuous_dosing", "continuous low-dose oral chemotherapy across the window",
        "dose_and_schedule", "EXISTS_TODAY", "PARTLY", "MARROW",
        "THE AXIS THAT MATCHES THE DEFICIT'S SHAPE. The deficit is continuous kill over two years, and "
        "metronomic dosing is the only schedule that supplies a continuous rate rather than a pulse. "
        "Its organ is MARROW, which this programme has NOT spent once carboplatin is dropped -- the "
        "free-organ half of the requirement. Partly: this line has no canine metronomic rate in this "
        "disease, and the spleen line's own metronomic figure was measured negative after an "
        "anthracycline, so the rate must be derived rather than assumed."),
    Candidate(
        "drop_carboplatin_to_free_the_marrow", "giving up the concurrent platinum to free its organ",
        "dose_and_schedule", "EXISTS_TODAY", "SUPPLIES_IT", "MARROW",
        "NOT A NEW AGENT AT ALL, and that is why it is the first thing to try. Carboplatin at full "
        "dose already FAILS this line's marrow budget (load 2.047) and passes only at the trial's own "
        "0.67. It is the only marrow-spending agent in the programme, and its own contribution is a "
        "pulse rather than a rate. Dropping it costs a one-off depth the operation already supplies "
        "and buys the whole marrow budget for something continuous."),

    # ---- axis: construct ----
    Candidate(
        "bispecific_engager", "a CD3-engaging bispecific antibody against CSPG4", "construct",
        "NEAR_FUTURE", "PARTLY", "unknown",
        "In the catalogue, carries a continuous kill, reaches distant sites, and SURVIVES BOTH IMMUNE "
        "ESCAPES THAT REMOVE THE VACCINE: it needs no presentation, because it signals through CD3, "
        "and the engine now scores it that way after the presentation route was corrected to cut the "
        "MHC class I link rather than the T-cell effector. Partly only because it is priced at "
        "nothing, and because the antigen-loss route removes it exactly as it removes the vaccine."),
    Candidate(
        "car_t", "autologous CSPG4-directed chimeric antigen receptor T cells", "construct",
        "NEAR_FUTURE", "PARTLY", "unknown",
        "The same reasoning as the engager and the same two limits, plus one of its own that is worth "
        "stating: a cell product's kill is not a rate that stops when dosing stops, so it is the one "
        "construct whose effect could outlast the window this whole analysis turns on. Unpriced, and "
        "sharing the engager's antigen, so it cannot close the antigen-loss route beside it."),
)


def screen() -> dict[str, object]:
    """Every candidate with its verdict, and the checks that make the screen honest."""
    by_axis = {axis: [c for c in CANDIDATES if c.axis == axis] for axis in AXES}
    missing = [axis for axis, cs in by_axis.items() if not cs]
    if missing:
        raise SearchError(f"these axes were not worked: {missing}")
    for c in CANDIDATES:
        if c.verdict not in ("SUPPLIES_IT", "PARTLY", "FAILS", "NOT_YET_SCREENED"):
            raise SearchError(f"{c.key}: no verdict")
        if len(c.why) < 120:
            raise SearchError(f"{c.key}: a verdict needs its reason")
        if c.verdict == "FAILS" and "data" in c.why and "not on absent" not in c.why:
            raise SearchError(
                f"{c.key}: a class may not be excluded for absent canine data (rule 13)")
    classes_absent = [c.key for c in CANDIDATES if "absent" in c.key]
    return {
        "axes_worked": tuple(AXES),
        "candidates_by_axis": {a: tuple(c.key for c in cs) for a, cs in by_axis.items()},
        "by_verdict": {v: tuple(c.key for c in CANDIDATES if c.verdict == v)
                       for v in ("SUPPLIES_IT", "PARTLY", "FAILS", "NOT_YET_SCREENED")},
        "modality_classes_absent_from_the_model": tuple(classes_absent),
        "the_one_that_needs_no_new_agent": "drop_carboplatin_to_free_the_marrow",
        "why_that_one_is_first": (
            "It is the only candidate that costs nothing and needs nothing built. Carboplatin already "
            "fails this line's marrow budget at full dose, contributes a pulse rather than a rate, and "
            "is the sole marrow-spending agent in the programme -- so dropping it converts the whole "
            "marrow budget into room for something continuous, which is what the deficit is made of."),
        "what_is_still_unscreened": (
            "Three modality classes are absent from the model -- naked antibody, transplant and "
            "sanctuary delivery -- and transplant is the only one of the three excluded on a reason. "
            "The other two are recorded as NOT YET SCREENED so neither reads as a closure."),
    }


def what_the_deficit_buys(site_key: str = "gingiva_mandible",
                          state: "cl.State | None" = None,
                          steps: "tuple[float, ...]" = (0.0, 0.005, 0.010, 0.015, 0.021, 0.030),
                          n: int = 8000, seed: int = 7) -> dict[str, object]:
    """Clearing share against additional continuous kill. A SENSITIVITY, never a verdict.

    THE ANSWER IS NOT A CLIFF, which is why it is worth computing rather than asserting. Closing the
    deficit exactly, 0.021/day at stage II, moves clearing at the primary from 0.028 to 0.575 -- NOT
    to one. Meeting the bar at the median dog still loses the dogs whose growth is fast and whose
    burden is large, because both vary between dogs and the requirement was computed at the median of
    each. And the curve is steep and smooth: every 0.005/day is worth about fifteen points. So a
    partial answer is worth having here, which is not true of a threshold problem, and that is the
    practical difference the shape makes.
    """
    state = state or cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)
    site = cl._site(site_key)
    out = []
    for extra in steps:
        rng = np.random.default_rng(seed)
        cells = np.log10(np.maximum(cl.burden_at(site, rng, n), 1.0))
        bar = cl.bar_draws_for(state.stage, rng, n)
        for key in BASE_PROGRAMME:
            a = ag.AGENT_BY_KEY[key]
            if a.total_log10_kill is not None:
                cells = cells - a.total_log10_kill.draw(rng, n) * cl.access_at(a, site, rng, n)
        continuous = np.zeros(n)
        for key in BASE_PROGRAMME:
            a = ag.AGENT_BY_KEY[key]
            if a.total_log10_kill is None:
                continuous = continuous + cl.kill_at(a, site, state, rng, n, growth=bar)
        left = cells - (continuous + extra - bar) * cl.DOSING_WINDOW_DAYS / np.log(10.0)
        out.append({"extra_continuous_kill_per_day": extra,
                    "share_clearing": float(np.mean(left < 0.0)),
                    "median_log10_cells_left": float(np.median(left))})
    return {
        "site": site_key,
        "stage": state.stage.name,
        "rows": tuple(out),
        "this_is_a_sensitivity_not_a_verdict": (
            "A share over a prior is a statement about the inputs. The verdict is "
            "oral_closure.conjunction, which names each condition and its status."),
        "the_shape_matters": (
            "Smooth and steep rather than a cliff, so partial answers are worth having: there is no "
            "threshold below which an added agent is wasted. Closing the deficit exactly does NOT "
            "clear every dog, because the requirement was computed at the median of two quantities "
            "that both vary between dogs."),
    }
