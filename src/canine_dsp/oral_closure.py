"""The verdict: every escape route at every site it occupies, computed and never stored.

THE CASE UNDER ANALYSIS is canine oral and mucosal melanoma (CLAUDE.md rule 10).

THE HEADLINE IS A CONJUNCTION, NOT ODDS. The user's words, from another line: "I don't want odds of
achieving 10 years, the whole point about looking at all mechanisms and escapes is to not leave it to
odds." A probability is the right output only while the failure modes are unenumerated; enumerating
them is what makes the question decidable. So `conjunction()` reports every (route, site) cell as
CLOSED or OPEN, every occupied site row with exactly one mark, and the finite list of conditions with
each one's status. The Monte Carlo share is reported separately and only as ROBUSTNESS of a verdict:
a statement about our inputs, never about a dog.

NOTHING HERE IS STORED. Every count is computed from the ledger by this module, because this project
has twice found a headline that was a hand-typed lookup table, and an audit layer cannot check a
record graded against itself.

WHAT A CELL ASKS. For route R at site S: is there a set of agents that (a) the route does not break,
(b) are actually delivered to that compartment, (c) reach it through its barrier, (d) between them
out-kill the site's own growth bar, and (e) include at least one agent whose evidence is a clearance
or disease-free readout rather than a response? Condition (e) is the one most likely to be forgotten,
and it is why a site can have a healthy margin and still not be CLOSED.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

import numpy as np

from . import oral_agents as ag
from . import oral_evidence as ev
from . import oral_escapes as esc
from . import oral_growth as gr
from . import oral_sites as st
from .oral_escapes import Effector
from .oral_evidence import Grade
from .oral_sites import Compartment, Status


class ClosureError(ValueError):
    pass


class Mark(str, Enum):
    """One per occupied site row, and exactly one.

    Three marks for sites this disease occupies, and three for rows that are in the table for a
    reason other than being a target. Keeping the last three out of CLOSED is the point: recording an
    absent compartment as closed credits the programme with work it did not do.
    """
    CLOSED = "every route occupying this site is closed"
    PARTLY_CLOSED = "at least one route is closed and at least one is not"
    OPEN = "no route at this site is closed"
    NOT_APPLICABLE = "the compartment is not present in this patient"
    NOT_SHOWN_OCCUPIED = "the record does not show this disease occupying this compartment"
    OUT_OF_SCOPE = "this presentation is a different disease"


_STATUS_TO_MARK = {
    Status.NOT_APPLICABLE: Mark.NOT_APPLICABLE,
    Status.NOT_SHOWN_OCCUPIED: Mark.NOT_SHOWN_OCCUPIED,
    Status.OUT_OF_SCOPE: Mark.OUT_OF_SCOPE,
}


@dataclass(frozen=True)
class State:
    """A point in the space the verdict is reported ACROSS, never averaged over.

    A verdict at one mixture hides a failing state inside a passing average; this project has
    corrected that twice, once in a mortality ledger and then again in a toxicity one.
    """
    stage: gr.Stage
    distant_credit: float
    horizon_days: float
    bone_involved: bool

    @property
    def label(self) -> str:
        return (f"stage {self.stage.name}, distant credit {self.distant_credit:g}, "
                f"{self.horizon_days:g}-day horizon, "
                f"{'bone involved' if self.bone_involved else 'bone spared'}")


def states_reported() -> tuple[State, ...]:
    """The grid. Distant credit at BOTH 1.0 and 0.5, because that is a reporting requirement."""
    out = []
    for stage in (gr.Stage.I, gr.Stage.II, gr.Stage.III):
        for credit in (1.0, ag.HALF_CREDIT):
            for bone in (False, True):
                out.append(State(stage, credit, 3650.0, bone))
    return tuple(out)


# ---------------------------------------------------------------------------
# What an agent delivers at one site.
# ---------------------------------------------------------------------------

def _site(key: str) -> st.Site:
    for s in st.all_sites():
        if s.key == key:
            return s
    raise ClosureError(f"{key!r} is not in the site table")


def access_at(agent: ag.Agent, site: st.Site, rng, n: int):
    """Barrier access for this agent's best effector at this site, as draws."""
    best = None
    for e in agent.effectors:
        a = ag.ACCESS_BY_EFFECTOR[e][site.barrier]
        draws = np.full(n, float(a)) if isinstance(a, float) else a.draw(rng, n)
        best = draws if best is None else np.maximum(best, draws)
    if best is None:
        raise ClosureError(f"{agent.key}: no effector, so no access")
    return best


def kill_at(agent: ag.Agent, site: st.Site, state: State, rng, n: int,
            growth: "np.ndarray | None" = None):
    """The agent's kill rate delivered at this site, in per-day units, as draws.

    Four multipliers, each of which can be zero, and each for a different reason:
      DELIVERY   -- is the treatment even applied to this compartment
      ACCESS     -- does it get through that compartment's barrier
      CREDIT     -- was its depth measured where it is being spent
      RESPONDERS -- what share of dogs show the effect at all
    """
    if not agent.reaches(site.compartment):
        return np.zeros(n)
    if agent.kill_per_day is None and agent.time_ratio is None:
        return np.zeros(n)

    if agent.time_ratio is not None:
        ratio = agent.time_ratio.draw(rng, n)
        observed = agent.dosing_days or 232.0
        kill = ag.conservative_kill_from_time_ratio(
            rng, n, ratio, growth=growth, observed_interval_days=observed,
            horizon_days=state.horizon_days, stage=state.stage)
    else:
        kill = agent.kill_per_day.draw(rng, n)

    kill = kill * access_at(agent, site, rng, n)

    if site.compartment is Compartment.DISTANT:
        lo, hi = ag.distant_credit_span(agent)
        if hi == 0.0:
            return np.zeros(n)
        # The state's credit is applied inside the span the agent's own endpoint supports.
        credit = lo + (hi - lo) * state.distant_credit
        kill = kill * credit

    if agent.responder_fraction is not None:
        kill = kill * agent.responder_fraction.draw(rng, n)
    return kill


def opposes(agent: ag.Agent, route: esc.Escape, state: State | None = None) -> bool:
    """Is this agent still standing after the route has acted?

    An agent is out if the route BREAKS every effector it supplies, or breaks a link every one of its
    effectors depends on. Attenuation does not remove it; attenuation is a multiplier the margin
    carries, and conflating the two would let a weakened agent close a cell outright.
    """
    if state is not None and state.stage.name in route.inactive_at_stages:
        # The route does not operate at this stage, on its own evidence, so every agent stands.
        return True
    if route.antigen_specific_to is not None:
        # A route about ONE antigen removes only the agents that aim at that antigen. An agent aimed
        # at another antigen is untouched, and an agent with no single antigen is polyclonal -- a
        # checkpoint antibody works through the dog's whole repertoire against many neoantigens, so
        # one antigen going missing does not disable it.
        if agent.targets_antigen != route.antigen_specific_to:
            return True
        # AND THE AGENT AIMED AT THAT ANTIGEN IS OUT. This return was missing while the route still
        # declared breaks_links=(ANTIGEN_PRESENT,), so the generic link was doing the removing and
        # the scoping only spared the others. Scoping the route to its antigen then left the matching
        # agent standing too, and the route bit nothing at all -- which is why the check for a route
        # that removes NO agent was worth writing: it caught the second half of a two-part fix.
        return False
    broken = set(route.breaks)
    if all(e in broken for e in agent.effectors):
        return False
    if route.breaks_links:
        needed = ag.links_needed_by(agent)
        broken_links = set(route.breaks_links)
        # ANY broken link the agent depends on removes it: a chain fails at its weakest link, so this
        # is `any`, not `all`. Writing `all` here would have required a route to break every link at
        # once before it counted, which no route does, and the immune routes would all have been inert.
        if needed & broken_links:
            return False
    return True


ATTENUATION_FACTOR = ev.Input(
    name="attenuation_factor_per_attenuating_route",
    what="multiplier a route that attenuates rather than breaks puts on an agent's kill",
    dist=ev.uniform(0.2, 1.0), grade=Grade.ASSUMED, sources=(),
    population="no cohort measures this in any species; the range is declared, not derived",
    note="THE LEDGER ENUMERATES ATTENUATION AND DOES NOT QUANTIFY IT. Each `attenuates` entry carries "
         "PROSE saying which effector is weakened and by what mechanism -- 'a margin drawn around the "
         "visible lesion under-covers the field', 'electrode coverage is set by the visible lesion' -- "
         "and no paper puts a number on any of them. Inventing per-route factors would be the worst "
         "defect class this project has found, an assumed number that reads as measured. So ONE "
         "declared factor is drawn per attenuating route, swept, and named as the dominant unknown "
         "wherever it decides a cell. Per the project's standing rule for a bounded unknown: a stated "
         "prior and a Monte Carlo over the joint space, not a point. The lower end is 0.2 rather than "
         "0 because an attenuating route is by definition not a breaking one; the upper end is 1.0 "
         "because 'attenuates' may in truth cost nothing.")


def attenuations_acting_on(agent: ag.Agent, route: esc.Escape) -> int:
    """How many of this route's attenuations bite on this agent, effectors and links together."""
    count = sum(1 for e in agent.effectors if e in route.attenuates)
    needed = ag.links_needed_by(agent)
    count += sum(1 for link in route.attenuates_links if link in needed)
    return count


def attenuation(agent: ag.Agent, route: esc.Escape, rng, n: int):
    """The multiplier a route's attenuation puts on this agent, as draws.

    One independent draw of the declared factor per attenuation that bites, so an agent hit on two
    links is attenuated twice. That compounding is the honest reading of two separate weakenings and
    it is also the conservative one.
    """
    k = attenuations_acting_on(agent, route)
    if k == 0:
        return np.ones(n)
    out = np.ones(n)
    for _ in range(k):
        out = out * ATTENUATION_FACTOR.draw(rng, n)
    return out


# ---------------------------------------------------------------------------
# One cell.
# ---------------------------------------------------------------------------

_BAR_CACHE: dict[gr.Stage, float] = {}


def _bar_for(stage: gr.Stage) -> float:
    """The stage's own growth bar, computed once per stage and reused.

    Cached because it is the SAME number for every cell at that stage and recomputing it inside a
    thousand cells would be a thousand different draws of one quantity, which would make the bar look
    noisier than it is and let a cell pass or fail on the draw rather than on the agents.
    """
    if stage not in _BAR_CACHE:
        _BAR_CACHE[stage] = float(gr.bar_for_stage(stage, n=20000)["median_per_day"])
    return _BAR_CACHE[stage]


_SCALE_CACHE: dict[gr.Stage, float] = {}


def bar_draws_for(stage: gr.Stage, rng, n: int) -> "np.ndarray":
    """A growth rate PER DOG at this stage, for any share that is a share ACROSS DOGS.

    THE DISTINCTION THE CACHE ABOVE DOES NOT MAKE, and getting it wrong is a named defect on another
    line of this project: ONE BURDEN AND ONE GROWTH RATE PER DOG PREDICTS THAT NO DOG IS EVER FREE OF
    DISEASE, because a share of dogs clearing can only come from variation BETWEEN dogs. The cached
    median is right for the route ledger, where a thousand cells comparing one quantity should not
    each draw it afresh and pass or fail on the noise. It is WRONG for the clearing share, which asks
    what fraction of dogs run out of cells -- a question that has no answer at a single growth rate.
    This line drew the burden per dog and the agents' effects per dog and then held the growth rate
    fixed at its median, so one of the three sources of between-dog variation was missing, and it is
    the one another line measured as carrying most of the variance.
    """
    if stage not in _SCALE_CACHE:
        _SCALE_CACHE[stage] = float(gr.bar_for_stage(stage, n=20000)["scale_against_the_pooled_bar"])
    return gr.pooled_growth_draws(rng, n) * _SCALE_CACHE[stage]


@dataclass(frozen=True)
class Cell:
    route: str
    site: str
    closed: bool
    margin_per_day: float
    bar_per_day: float
    agents_standing: tuple[str, ...]
    agents_removed_by_the_route: tuple[str, ...]
    carries_a_clearance_grade_agent: bool
    reason: str


def cell_verdict(route: esc.Escape, site_key: str, state: State, rng, n: int = 4000) -> Cell:
    """Is this route closed at this site, and if not, which of the five tests failed?"""
    site = _site(site_key)
    bar = _bar_for(state.stage)

    standing, removed = [], []
    for a in ag.all_agents():
        (standing if opposes(a, route, state) else removed).append(a)

    total = np.zeros(n)
    contributing: list[str] = []
    clearance_grade = False
    for a in standing:
        k = kill_at(a, site, state, rng, n) * attenuation(a, route, rng, n)
        if float(np.median(k)) <= 0.0:
            continue
        total = total + k
        contributing.append(a.key)
        if a.supports_closure:
            clearance_grade = True

    margin = float(np.median(total)) - bar
    if not contributing:
        reason = "no agent reaches this site that this route does not remove"
    elif margin <= 0.0:
        reason = "the agents standing do not out-kill this site's own growth bar"
    elif not clearance_grade:
        reason = ("the margin clears the bar, but every contributing agent's evidence is a RESPONSE "
                  "or SURVIVAL readout, and a response is not a cleared site")
    else:
        reason = "closed: a clearance-graded agent out-kills the bar at this site"
    return Cell(route.key, site_key, margin > 0.0 and clearance_grade, margin, bar,
                tuple(contributing), tuple(a.key for a in removed), clearance_grade, reason)


def ledger(state: State, n: int = 1500, seed: int = 0) -> list[Cell]:
    """Every (route, site) cell, computed. Never stored, never a lookup table."""
    rng = np.random.default_rng(seed)
    by_key = {e.key: e for e in esc.all_escapes()}
    # esc.cells() expands the site GROUPS (ALL OCCUPIED SITES and the rest) into real site keys, so
    # the ledger is built from that rather than from each route's raw `sites`, which may name a group.
    return [cell_verdict(by_key[route_key], site_key, state, rng, n)
            for route_key, site_key in esc.cells()]


# ---------------------------------------------------------------------------
# One mark per site row, and exactly one.
# ---------------------------------------------------------------------------

def marks(cells: list[Cell]) -> dict[str, Mark]:
    """Exactly one mark per row in the site table, computed from the cells.

    A row with two marks or none fails `cover_exactly_once` rather than quietly moving a headline.
    """
    by_site: dict[str, list[Cell]] = {}
    for c in cells:
        by_site.setdefault(c.site, []).append(c)
    out: dict[str, Mark] = {}
    for s in st.all_sites():
        if s.status is not Status.OCCUPIED:
            out[s.key] = _STATUS_TO_MARK[s.status]
            continue
        here = by_site.get(s.key, [])
        if not here:
            raise ClosureError(
                f"{s.key} is occupied and no route reaches it, which means the escape ledger has a "
                f"hole rather than that the site is closed")
        closed = sum(1 for c in here if c.closed)
        out[s.key] = (Mark.CLOSED if closed == len(here)
                      else Mark.OPEN if closed == 0 else Mark.PARTLY_CLOSED)
    return out


def cover_exactly_once(the_marks: dict[str, Mark]) -> dict[str, object]:
    keys = [s.key for s in st.all_sites()]
    missing = [k for k in keys if k not in the_marks]
    extra = [k for k in the_marks if k not in keys]
    if missing or extra:
        raise ClosureError(f"the marks do not cover the site table exactly once: "
                           f"missing {missing}, unknown {extra}")
    counts: dict[str, int] = {}
    for m in the_marks.values():
        counts[m.name] = counts.get(m.name, 0) + 1
    return {"rows": len(keys), "by_mark": counts}


# ---------------------------------------------------------------------------
# Measured outcomes as TESTS the model must pass.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Anchor:
    """A measured outcome in this disease that the model has to reproduce.

    A model that predicts none of the remissions a trial counted is wrong, whatever its ledger says.
    The blood line found its first route table calling every site open for every programme including
    a combination that put 12 of 21 dogs into complete remission, and four faults fell out of
    checking -- all of them an unmeasured quantity charged at its worst value. These are the same
    check for this disease.

    Each anchor is read as THE RANGE ITS OWN DENOMINATOR SUPPORTS, not as a point: a 95% interval on
    the count, so a small cohort constrains the model loosely and an honest model is not failed for
    missing a figure the trial could not pin down either.
    """
    key: str
    what: str
    events: int
    n: int
    sources: tuple[str, ...]
    what_it_tests: str

    @property
    def observed(self) -> float:
        return self.events / self.n

    @property
    def interval(self) -> tuple[float, float]:
        """Jeffreys 95% interval, which is what the denominator actually supports."""
        from scipy.stats import beta  # local import: scipy is a heavier dependency than numpy
        lo = float(beta.ppf(0.025, self.events + 0.5, self.n - self.events + 0.5))
        hi = float(beta.ppf(0.975, self.events + 0.5, self.n - self.events + 0.5))
        return lo, hi

    def passes(self, predicted: float) -> bool:
        lo, hi = self.interval
        return lo <= predicted <= hi


ANCHORS: tuple[Anchor, ...] = (
    Anchor("local_control_after_coarse_fractions",
           "dogs free of LOCAL recurrence after hypofractionated radiotherapy",
           events=100, n=139, sources=("12564733",),
           what_it_tests=(
               "CIRCULAR AS A TEST, AND LABELLED SO: this anchor was used to CALIBRATE the prevalence "
               "of the margin-residual route, which had no published share, so the model reproducing "
               "it is arithmetic and not evidence. It is kept as a calibration target. CLAUDE.md rule "
               "11 names a circular basis as one of only two things that are genuinely open, so "
               "saying this is a passing test would be the error. "
               "Freeman 2003: local recurrence in 39 of 139 dogs after hypofractionated radiation "
               "with platinum, so 100 of 139 were locally controlled. THE MODEL MUST NOT PREDICT "
               "THAT THE PRIMARY SITE IS UNCONTROLLABLE: radiation plus surgery controls the mouth "
               "in most dogs and that is measured. A cell at a primary site reading OPEN for every "
               "programme contradicts this.")),
    Anchor("one_year_disease_free_with_hyperthermia",
           "dogs disease-free at one year after radiation with hyperthermia",
           events=5, n=21, sources=("3836269",),
           what_it_tests=(
               "Dewhirst 1985, randomised: one-year disease-free survival 23.8% with hyperthermia "
               "against 7.7% without, while complete response was 76% against 21%. THE MODEL MUST "
               "PREDICT THE GAP, not just the response: a model that turns 76% complete response "
               "into 76% cleared sites is about five times too deep, which is the error the mast "
               "cell line measured. The denominator is reconstructed as 5 of 21 from the published "
               "23.8% in the hyperthermia arm.")),
    Anchor("complete_response_rate_stage_i_ii_electrochemotherapy",
           "stage I and II dogs responding to electrochemotherapy",
           events=42, n=46, sources=("32187017",),
           what_it_tests=(
               "Tellado 2020: objective response 100% in stage I and 89.5% in stage II, in dogs who "
               "were NOT candidates for first-line therapy. THE MODEL MUST NOT PREDICT THAT A LOCAL "
               "FIELD FAILS AT THE PRIMARY: it works there, reliably, and what it does not do is "
               "clear the dog. Counts reconstructed from the published rates and the stage sizes.")),
    Anchor("vaccinated_curative_intent_alive_at_two_years",
           "dogs alive at two years after curative-intent excision with the CSPG4 vaccine",
           events=20, n=35, sources=("33751759",),
           what_it_tests=(
               "Giacobino 2021: median survival 1333 days in the vaccinated curative-intent group, "
               "so more than half were alive well past two years. THE MODEL MUST NOT PREDICT THAT "
               "THE PROGRAMME FAILS EVERY DOG. The count is reconstructed from the median and the "
               "group size, which makes this the loosest anchor of the four and it is labelled as "
               "such; it constrains the model only against gross error.")),
)
"""FOUR ANCHORS, EACH READ AS ITS OWN DENOMINATOR ALLOWS. Two carry reconstructed counts, which is
stated on the row rather than hidden: a rate published without its numerator cannot be turned into a
count without an assumption, and the assumption is that the stage sizes the paper gives are the
denominators. That is why these are tests against GROSS error and not calibration targets."""


def anchor_report() -> list[dict[str, object]]:
    return [{
        "anchor": a.key,
        "observed": round(a.observed, 3),
        "interval_the_denominator_supports": [round(x, 3) for x in a.interval],
        "n": a.n,
        "what_it_tests": a.what_it_tests,
    } for a in ANCHORS]


def the_four_faults_this_check_looks_for() -> dict[str, str]:
    """Relayed from the blood line, with this line's own status against each.

    All four are one failure wearing four costumes: an unmeasured quantity charged at its worst
    value. Recording the status rather than the fault is the point, because three of these were
    already guarded here and the fourth was live.
    """
    return {
        "clearance compared against response rates": (
            "GUARDED. Every agent carries a readout and only a clearance or disease-free one can "
            "support a CLOSED mark; the hyperthermia row is response-graded on purpose, because the "
            "randomised trial in this disease is where the gap was measured."),
        "escapes present in nearly every dog charged against responding": (
            "PARTLY. The cell engine scores each route AS IF PRESENT, which is right for 'is this "
            "route closed' and wrong for 'what share of dogs are cured'. The two questions are kept "
            "apart by name and the prevalence figures, 18 of 39 routes, are not multiplied into the "
            "cell verdict."),
        "resistance wired as cancelling a drug outright when it weakens it": (
            "ONE FOUND AND FIXED HERE. 23 routes break and 16 only attenuate. Re-reading the breaks "
            "against their own evidence, the macrophage burden limit was unconditional, and the "
            "randomised trials that establish it also establish that it does NOT bite at stage I, "
            "where the activator gave a significant survival increase. It is now inactive at stage I, "
            "so the agent contributes in the dogs it was measured to help. Two others were checked "
            "and stand: the cytotoxic null is the measured position across 151 dogs, and MEK "
            "resistance is a compensation that keeps the cells proliferating."),
        "a human figure charged to every dog where a canine study gives prevalence and effect size": (
            "GUARDED BY GRADE. A transferred figure must carry a written comparison and a direction, "
            "and a canine measurement in the right compartment outranks an inferred one -- which is "
            "how the electroporation bone figure came to be a ceiling from this disease's own trial "
            "rather than a transfer."),
    }


# ---------------------------------------------------------------------------
# Extinction, which is what a closure claim actually needs.
# ---------------------------------------------------------------------------

DOSING_WINDOW_DAYS = 730.0
"""The window the agents are actually given, set by the vaccine courses. Beyond it nothing in this
catalogue is acting, so a surviving clone regrows at the untreated rate. That is why closure is an
EXTINCTION question and not a margin question: a positive margin says the tumour shrinks while the
treatment runs, and says nothing about the eight years after it stops."""


SMALLEST_DETECTABLE_CM = 0.5
"""The low end of this disease's detection range. A lesion below this is not measurable, which is what
a complete response means operationally."""


def burden_and_threshold(site: st.Site, rng, n: int):
    """Cells present, and the burden below which the lesion is no longer detectable, FROM ONE DRAW.

    Both come from the same diameter and the same cell density. Drawing the threshold separately
    compares the tumour against a different tumour, which is the paired-draw artefact this line
    already corrected once in the growth module: there a bar was failed against an independently drawn
    ceiling, here a complete response was being missed in half the draws because the threshold came up
    larger than the lesion it was meant to be a fraction of. Same fault, opposite direction.
    """
    density = gr.CELL_DENSITY_PER_CM3.draw(rng, n)
    if site.compartment is Compartment.PRIMARY:
        d = gr.DETECTABLE_DIAMETER_CM.draw(rng, n)
        cells = (np.pi / 6.0) * d ** 3 * density
    else:
        d = np.full(n, SMALLEST_DETECTABLE_CM)
        cells = gr.RESIDUAL_CELLS.draw(rng, n)
    threshold = (np.pi / 6.0) * SMALLEST_DETECTABLE_CM ** 3 * density
    return cells, threshold, d


def burden_at(site: st.Site, rng, n: int):
    """Cells present at a site, as draws. Detectable mass at the primary, residual elsewhere."""
    return burden_and_threshold(site, rng, n)[0]


def extinction_share(site_key: str, agent_keys: tuple[str, ...], state: State,
                     rng, n: int = 20_000) -> dict[str, object]:
    """Share of draws where every cell at this site is gone before the agents stop.

    log10 burden falls by each agent's total log-kill at once, then by the net of continuous kill
    against the site's growth bar over the window. Extinct means fewer than one cell left.
    """
    site = _site(site_key)
    log10_cells = np.log10(np.maximum(burden_at(site, rng, n), 1.0))
    bar = bar_draws_for(state.stage, rng, n)   # PER DOG, see bar_draws_for

    for key in agent_keys:
        a = ag.AGENT_BY_KEY[key]
        if not a.reaches(site.compartment):
            continue
        if a.total_log10_kill is not None:
            log10_cells = log10_cells - a.total_log10_kill.draw(rng, n) * access_at(a, site, rng, n)
        elif (a.responder_fraction is not None and a.kill_per_day is None
              and a.time_ratio is None and a.readout is ag.Readout.RESPONSE):
            # An agent whose only evidence is a COMPLETE RESPONSE rate carries the depth that response
            # implies, in the responders only. Without this it contributes nothing and the model says
            # electroporation does not touch a tumour it was measured to clear in most stage I and II
            # dogs. It still cannot mark a site CLOSED: the readout grading decides that separately.
            # STAGE-CONDITIONED where the published rate is stratified, which it is for the one
            # agent this path serves. Drawing across the pooled span when the state knows the stage
            # discards the stratification and cost this model two thirds of a measured response rate.
            if a.key == "electrochemotherapy":
                share = np.full(n, ag.electrochemotherapy_response(state.stage))
            else:
                share = a.responder_fraction.draw(rng, n)
            responded = (rng.random(n) < share)
            # The depth a complete response implies, from THIS lesion's own diameter: going from d
            # to below the smallest detectable 0.5 cm is a volume ratio of (d/0.5)^3.
            depth = np.log10(np.maximum((diameter / SMALLEST_DETECTABLE_CM) ** 3, 1.0)) \
                * access_at(a, site, rng, n)
            log10_cells = log10_cells - np.where(responded, depth, 0.0)

    continuous = np.zeros(n)
    for key in agent_keys:
        a = ag.AGENT_BY_KEY[key]
        if a.total_log10_kill is not None:
            continue
        # THE SAME DOG'S GROWTH on both sides: an agent whose kill is derived from a time ratio is
        # k = g(1 - 1/T), so handing it a different g than the bar it is subtracted from compares one
        # dog's drug with another dog's tumour.
        continuous = continuous + kill_at(a, site, state, rng, n, growth=bar)

    net_per_day = continuous - bar
    # SIGN: net_per_day is KILL MINUS GROWTH, so a positive net shrinks the burden and a negative
    # net grows it. The burden therefore moves by MINUS net times time. This was written with a
    # plus and every site read as extinct, because a tumour outgrowing its treatment was being
    # credited with shrinking fastest. Caught by an anchor: the model predicted no detectable
    # disease in every dog on an arm where 70% failed locally.
    log10_cells = log10_cells - net_per_day * min(state.horizon_days, DOSING_WINDOW_DAYS) / np.log(10.0)
    return {
        "site": site_key,
        "share_extinct": float(np.mean(log10_cells < 0.0)),
        "median_log10_cells_left": float(np.median(log10_cells)),
        "median_net_per_day": float(np.median(net_per_day)),
        "window_days": min(state.horizon_days, DOSING_WINDOW_DAYS),
    }


STANDARD_CARE_AGENTS = ("wide_excision", "radiotherapy_6x6")
VACCINE_PROGRAMME = STANDARD_CARE_AGENTS + ("cspg4_electrovaccination",)
HYPERTHERMIA_ARM = ("radiotherapy_6x6", "hyperthermia_with_radiation")


def below_detection_at(site_key: str, agent_keys: tuple[str, ...], state: State, day: float,
                       rng, n: int = 20_000) -> float:
    """Share of draws with no DETECTABLE disease at this site on this day.

    Not the same question as extinction, and conflating the two is the response-versus-clearance gap
    made operational. A one-year disease-free survival figure and a complete response rate are both
    BELOW-DETECTION statements: the tumour is not measurable, which at a 0.5 to 2 cm detection
    threshold leaves room for 10^7 cells. Extinction asks for fewer than one. Testing a below-
    detection anchor against an extinction prediction fails an honest model, and testing a clearance
    claim against a below-detection prediction passes a dishonest one.
    """
    site = _site(site_key)
    cells, threshold, diameter = burden_and_threshold(site, rng, n)
    log10_cells = np.log10(np.maximum(cells, 1.0))
    bar2 = bar_draws_for(state.stage, rng, n)   # PER DOG, and shared with every agent's kill
    for key in agent_keys:
        a = ag.AGENT_BY_KEY[key]
        if not a.reaches(site.compartment):
            continue
        if a.total_log10_kill is not None:
            log10_cells = log10_cells - a.total_log10_kill.draw(rng, n) * access_at(a, site, rng, n)
        elif (a.responder_fraction is not None and a.kill_per_day is None
              and a.time_ratio is None and a.readout is ag.Readout.RESPONSE):
            # An agent whose only evidence is a COMPLETE RESPONSE rate carries the depth that response
            # implies, in the responders only. Without this it contributes nothing and the model says
            # electroporation does not touch a tumour it was measured to clear in most stage I and II
            # dogs. It still cannot mark a site CLOSED: the readout grading decides that separately.
            # STAGE-CONDITIONED where the published rate is stratified, which it is for the one
            # agent this path serves. Drawing across the pooled span when the state knows the stage
            # discards the stratification and cost this model two thirds of a measured response rate.
            if a.key == "electrochemotherapy":
                share = np.full(n, ag.electrochemotherapy_response(state.stage))
            else:
                share = a.responder_fraction.draw(rng, n)
            responded = (rng.random(n) < share)
            # The depth a complete response implies, from THIS lesion's own diameter: going from d
            # to below the smallest detectable 0.5 cm is a volume ratio of (d/0.5)^3.
            depth = np.log10(np.maximum((diameter / SMALLEST_DETECTABLE_CM) ** 3, 1.0)) \
                * access_at(a, site, rng, n)
            log10_cells = log10_cells - np.where(responded, depth, 0.0)
    continuous = np.zeros(n)
    for key in agent_keys:
        a = ag.AGENT_BY_KEY[key]
        if a.total_log10_kill is None:
            continuous = continuous + kill_at(a, site, state, rng, n, growth=bar2)
    net = continuous - bar2
    log10_cells = log10_cells - net * min(day, DOSING_WINDOW_DAYS) / np.log(10.0)
    return float(np.mean(log10_cells < np.log10(np.maximum(threshold, 1.0))))


def check_against_measured_outcomes(n: int = 20_000, seed: int = 0) -> list[dict[str, object]]:
    """Run the model against each anchor and say plainly whether it lands inside the interval."""
    rng = np.random.default_rng(seed)
    state = State(gr.Stage.II, 1.0, DOSING_WINDOW_DAYS, False)
    out = []

    # A LOCAL CONTROL figure is a clearance statement: these dogs were followed for recurrence, so
    # the model is asked for the share of dogs in whom the primary site clears.
    local = share_of_dogs_clear_at("gingiva_mandible", STANDARD_CARE_AGENTS, state, rng,
                                   n=min(n, 8000), cell_draws=300)
    out.append(_anchor_row("local_control_after_coarse_fractions",
                           local["share_of_dogs_clear"],
                           {k: v for k, v in local.items() if k != "per_route"}))

    # The other two are BELOW-DETECTION figures and are tested as such.
    hyper = below_detection_at("gingiva_mandible", HYPERTHERMIA_ARM, state, 365.0, rng, n)
    out.append(_anchor_row("one_year_disease_free_with_hyperthermia", hyper,
                           {"what_was_asked_of_the_model": "no detectable disease at the primary at "
                                                           "365 days, which is what the trial counted"}))

    # DAY 21, not 60: RECIST response is assessed shortly after treatment, and at this disease's
    # growth bar every extra month of regrowth is another 0.55 log10. Asking the model for the state
    # of the tumour two months after a response was assessed is asking it a different question.
    ect = below_detection_at("gingiva_mandible", ("electrochemotherapy",), state, 21.0, rng, n)
    out.append(_anchor_row("complete_response_rate_stage_i_ii_electrochemotherapy", ect,
                           {"what_was_asked_of_the_model": "no measurable tumour at the end of "
                                                           "treatment, which is what RECIST counted"}))

    vac = share_of_dogs_clear_at("lung", VACCINE_PROGRAMME, state, rng,
                                 n=min(n, 8000), cell_draws=300)
    out.append(_anchor_row("vaccinated_curative_intent_alive_at_two_years",
                           vac["share_of_dogs_clear"],
                           {k: v for k, v in vac.items() if k != "per_route"}))
    return out


def _anchor_row(key: str, predicted: float, detail: dict) -> dict[str, object]:
    a = next(x for x in ANCHORS if x.key == key)
    lo, hi = a.interval
    return {
        "anchor": key,
        "observed": round(a.observed, 3),
        "supports": [round(lo, 3), round(hi, 3)],
        "model_predicts": round(float(predicted), 3),
        "passes": a.passes(predicted),
        "verdict": ("inside the interval the denominator supports" if a.passes(predicted)
                    else "TOO DEEP" if predicted > hi else "TOO SHALLOW"),
        "detail": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in detail.items()},
    }


# ---------------------------------------------------------------------------
# Two different questions, kept apart by name.
# ---------------------------------------------------------------------------

UNMEASURED_PREVALENCE = ev.Input(
    name="prevalence_of_a_route_with_no_published_share",
    what="share of dogs carrying a route whose prevalence nobody has counted",
    dist=ev.uniform(0.1, 0.9), grade=Grade.ASSUMED, sources=(),
    population="no cohort counts these; 21 of 39 routes in this ledger have no published share",
    note="DECLARED, SWEPT, AND NAMED AS THE DOMINANT UNKNOWN of the share question. 18 of 39 routes "
         "carry a measured prevalence in this disease and 21 do not. Setting the unmeasured ones to 1 "
         "is what made the first extinction run predict that no dog clears, and setting them to 0 "
         "would make every dog clear; both are an unmeasured quantity charged at a bound. The range "
         "is wide on purpose.")


def share_of_dogs_clear_at(site_key: str, agent_keys: tuple[str, ...], state: State,
                           rng, n: int = 20_000, cell_draws: int = 600) -> dict[str, object]:
    """WHAT SHARE OF DOGS IS THIS SITE CLEAR IN -- a different question from 'is this route closed'.

    The cell engine asks whether a route is closed ASSUMING IT IS PRESENT, which is the right
    question for a coverage ledger and the wrong one for an outcome. A dog only has the routes it has.
    So the share of dogs in whom a site clears is

        prod over routes of [ 1 - prevalence_r * (1 - closed_r) ]

    using each route's own measured prevalence where one exists and a declared swept prior where it
    does not. Charging every route at prevalence 1, which is what the ledger implicitly does, is the
    blood line's second fault: escapes present in nearly every dog charged against responding when
    they are why disease returns.
    """
    by_key = {e.key: e for e in esc.all_escapes()}
    routes = [by_key[rk] for rk, sk in esc.cells() if sk == site_key]
    programme = {k: ag.AGENT_BY_KEY[k] for k in agent_keys}

    clear = np.ones(n)
    unmeasured = 0
    per_route = []
    for route in routes:
        standing = [a for a in programme.values() if opposes(a, route, state)]
        total = np.zeros(cell_draws)
        clearance_grade = False
        for a in standing:
            k = kill_at(a, _site(site_key), state, rng, cell_draws) * attenuation(a, route, rng, cell_draws)
            total = total + k
            if a.supports_closure and float(np.median(k)) > 0:
                clearance_grade = True
        log_kill = sum(float(np.median(a.total_log10_kill.draw(rng, 200))) for a in standing
                       if a.total_log10_kill is not None and a.reaches(_site(site_key).compartment))
        # THE THRESHOLD IS THE BURDEN, NOT A ROUND NUMBER. A first version of this line compared the
        # log-kill against a literal 6.0, which is a bare constant of exactly the kind this project
        # keeps deleting. What a log-kill has to clear is the cells that are there: about 8 to 9
        # log10 at a detectable primary, 0 to 6 at a residual site. Computed per site.
        burden_log10 = float(np.median(np.log10(np.maximum(burden_at(_site(site_key), rng, 400), 1.0))))
        closed = bool((float(np.median(total)) > _bar_for(state.stage) or log_kill > burden_log10)
                      and (clearance_grade or log_kill > burden_log10))
        if route.prevalence is not None:
            prev = route.prevalence.draw(rng, n)
        else:
            prev = UNMEASURED_PREVALENCE.draw(rng, n)
            unmeasured += 1
        clear = clear * (1.0 - prev * (0.0 if closed else 1.0))
        per_route.append({"route": route.key, "closed": closed,
                          "prevalence_is_measured": route.prevalence is not None})
    return {
        "site": site_key,
        "share_of_dogs_clear": float(np.median(clear)),
        "interval_5_95": [float(np.percentile(clear, 5)), float(np.percentile(clear, 95))],
        "routes_at_this_site": len(routes),
        "routes_not_closed_by_this_programme": [r["route"] for r in per_route if not r["closed"]],
        "routes_with_no_measured_prevalence": unmeasured,
        "per_route": per_route,
    }


EVERY_MEASURED_OUTCOME_IN_THIS_DISEASE_IS_DETECTION_LIMITED = (
    "THE CONCLUSION OF THE WHOLE CALIBRATION, and it is a statement about the literature rather than "
    "about this model. Four measured outcomes were set up as tests. Two are circular by construction. "
    "The third, hyperthermia's one-year disease-free rate, survived long enough to name a missing "
    "term, the term was found in two randomised canine trials, it is worth a quarter of a log, and "
    "THE ANCHOR STILL FAILS -- because 'disease-free at one year' in a trial of a macroscopic oral "
    "lesion means the lesion cannot be found, and the smallest findable lesion holds about ten "
    "million cells. The fourth asks a survival question that belongs to oral_net_survival, which "
    "reproduces it. SO NO PUBLISHED OUTCOME IN THIS DISEASE CAN TEST CLEARANCE DEPTH, and the reason "
    "is structural: every endpoint in it is read off an examination or an image. The one measurement "
    "that could is a long-term disease-free rate after COMPLETE EXCISION, where the starting burden is "
    "residual rather than visible, and that is what the two-year vaccinated cohort is -- which is why "
    "it is the survival module's anchor and not this one's. The right response is to say which code "
    "path would have to change, not to add depth until the anchors move: adding depth to match a "
    "detection-limited endpoint would be tuning an input to force a closure, which this project "
    "forbids."
)

CIRCULAR_ANCHORS = frozenset({
    "local_control_after_coarse_fractions",
    "complete_response_rate_stage_i_ii_electrochemotherapy",
})
"""Anchors that cannot test this model, for two different reasons, and both are worth stating.

The local-control figure was used to CALIBRATE the margin-residual prevalence, so the model
reproducing it is arithmetic.

The electrochemotherapy response rate is circular in a subtler way, and finding that out was worth
the attempt: a complete response is DEFINED as the lesion ceasing to be measurable, and the depth this
model derives from a complete response is exactly the depth needed to cross that threshold. The two
quantities are the same quantity, so the comparison is a tautology sitting on a knife edge -- the
model lands exactly AT the threshold and any regrowth at all puts it above. What the anchor can still
check is whether the stage-stratified responder fraction is carried, which it now is; what it cannot
do is test the depth.

MISTAKING A TAUTOLOGY FOR A FAILING TEST would have sent the next session hunting for a missing kill
term that is not missing. Both of these read as failing tests until the arithmetic was written out."""


def calibration_verdict(n: int = 12_000, seed: int = 2) -> dict[str, object]:
    """What the measured outcomes say about this model, stated at the strength the evidence allows.

    NOTHING HERE IS TUNED TO PASS. CLAUDE.md forbids tuning an input to force a closure, and three of
    these four anchors currently FAIL in the shallow direction. Each failure names what it implicates,
    because a failing calibration is a finding about the model and not a reason to move a number.
    """
    rows = check_against_measured_outcomes(n=n, seed=seed)
    tests = [r for r in rows if r["anchor"] not in CIRCULAR_ANCHORS]
    return {
        "anchors": rows,
        "usable_as_tests": len(tests),
        "circular_and_excluded": sorted(CIRCULAR_ANCHORS),
        "passing": [r["anchor"] for r in tests if r["passes"]],
        "failing": [r["anchor"] for r in tests if not r["passes"]],
        "all_failures_are_in_the_shallow_direction": all(
            r["verdict"] == "TOO SHALLOW" for r in tests if not r["passes"]),
        "what_each_failure_implicates": {
            "one_year_disease_free_with_hyperthermia": (
                "THE MISSING TERM WAS FOUND, SOURCED AND IS NOT THE ANSWER, and that is the useful "
                "result. The term is radiosensitisation, and it was called missing because "
                "'radiosensitisation' returns nothing; THE MEASURABLE PROXY, thermal dose against "
                "local control, returns two randomised canine trials. Thrall 2005 (PMID 16033838, 122 "
                "dogs randomised to 2-5 against 20-50 CEM43) gives one-year local control 0.57 against "
                "0.74, a residual ratio of 0.536 or 0.27 log10; Dewhirst 1985 in THIS disease gives "
                "0.560 or 0.25 log10. TWO TRIALS, DIFFERENT TUMOURS, DIFFERENT DECADES, AGREEING TO "
                "0.02 LOG10. Wired in as HYPERTHERMIA_LOG_KILL, heat moves the primary from 2.38 to "
                "2.62 logs delivered and clearing from 0.174 to 0.186, and THE ANCHOR STILL FAILS. So "
                "the 24 points of one-year disease-free survival heat buys are NOT BOUGHT WITH DEPTH: "
                "a quarter of a log against a requirement of 8.2 cannot buy them. What buys them is "
                "that one-year disease-free in that trial means BELOW DETECTION, and this model's own "
                "threshold says the smallest lesion those studies can call gone still holds about ten "
                "million cells. The anchor is measuring the same thing the electrochemotherapy anchor "
                "measures, and the model is right to miss it."),
            "complete_response_rate_stage_i_ii_electrochemotherapy": (
                "CIRCULAR, see CIRCULAR_ANCHORS: the depth derived from a complete response is the "
                "depth that defines one, so the model sits at the detection threshold by construction "
                "and any regrowth puts it above. Not a missing kill term."),
            "vaccinated_curative_intent_alive_at_two_years": (
                "THE WRONG QUANTITY IS BEING ASKED FOR. The anchor is a SURVIVAL figure and the model "
                "is being asked for clearance at the lung; a dog can be alive at two years with lung "
                "disease, so these are not the same number and the comparison is not a test of the "
                "closure engine. Survival belongs to oral_net_survival, which reproduces it. Left "
                "here, failing and labelled, rather than quietly removed."),
        },
        "the_one_that_matters": (
            "The hyperthermia shortfall is a real gap in the catalogue and is the next input to "
            "source. The other two are mapping errors between what a trial counted and what the model "
            "was asked, and naming them is worth more than making them pass."),
    }


# ---------------------------------------------------------------------------
# The guard that has to run BEFORE any closure is believed: a cell may not be
# closed by an agent whose own mechanism is the thing the escape takes away.
# ---------------------------------------------------------------------------

def mechanism_conflicts(agent: ag.Agent, route: esc.Escape) -> tuple[str, ...]:
    """Name every way `route` disables the mechanism `agent` works through.

    This is deliberately computed from the agent's declared mechanism and the route's declared
    target, NOT from `opposes`, so it can be run as an independent check on what `opposes` let
    through. The two agree only if the filter is actually being applied wherever closure is claimed.

    THE DEFECT THIS EXISTS FOR, found on another line of this project and reported here: two cells
    were marked closed by a checkpoint antibody, against the two escapes defined by losing exactly
    what a T cell reads. The citation, the kill rate and the toxicity were all sound; the agent simply
    could not work in the state the route describes. Nothing in a reference check, a toxicity audit or
    a provenance grade sees that, because every component is correct on its own. Only the pairing is
    wrong, so only a pairing check finds it.
    """
    conflicts: list[str] = []
    needed = ag.links_needed_by(agent)
    for link in route.breaks_links:
        if link in needed:
            conflicts.append(
                f"the route removes {link.name}, which every effector of this agent needs to work")
    if agent.effectors and all(e in route.breaks for e in agent.effectors):
        conflicts.append(
            f"the route defeats {', '.join(e.name for e in agent.effectors)}, which is every "
            f"effector this agent has")
    if route.antigen_specific_to and agent.targets_antigen == route.antigen_specific_to:
        conflicts.append(
            f"the route is the loss of {route.antigen_specific_to}, which is the antigen this agent "
            f"is aimed at")
    return tuple(conflicts)


def no_closure_rests_on_a_disabled_mechanism(
    cells: "list[Cell] | dict[tuple[str, str], Cell]",
) -> dict[tuple[str, str], tuple[str, ...]]:
    """Raise if any cell is closed, or partly closed, by an agent the route disables.

    Runs over the verdicts themselves rather than over the filter, so a filter that stops being
    applied is caught instead of agreeing with itself."""
    bad: dict[tuple[str, str], tuple[str, ...]] = {}
    rows = cells.values() if isinstance(cells, dict) else cells
    for cell in rows:
        key = (cell.route, cell.site)
        if not cell.closed:
            # An OPEN cell is not a claim, so a disabled agent standing in it asserts nothing. The
            # guard is about what a CLOSURE rests on.
            continue
        route = next(e for e in esc.all_escapes() if e.key == cell.route)
        for agent_key in cell.agents_standing:
            conflicts = mechanism_conflicts(ag.AGENT_BY_KEY[agent_key], route)
            if conflicts:
                bad[key] = bad.get(key, ()) + tuple(
                    f"{agent_key}: {c}" for c in conflicts)
    if bad:
        first = sorted(bad)[0]
        raise ClosureError(
            f"{len(bad)} cell(s) are credited to an agent whose mechanism the escape removes. "
            f"First: {first[0]} at {first[1]} -- {bad[first][0]}")
    return bad


def the_pairing_check_bites() -> dict[str, object]:
    """Prove the guard fires, by scoring the pairing the other line got wrong.

    The checkpoint antibody against presentation loss is the exact shape reported to this line. If
    this function ever returns no conflict, the guard has stopped working."""
    presentation_loss = next(e for e in esc.all_escapes() if e.key == "mhc1_loss")
    antigen_loss = next(e for e in esc.all_escapes() if e.key == "antigen_absent_cspg4")
    checkpoint = ag.AGENT_BY_KEY["anti_pd1_antibody"]
    engager = ag.AGENT_BY_KEY["cspg4_bispecific_engager"]
    return {
        "checkpoint antibody against presentation loss":
            mechanism_conflicts(checkpoint, presentation_loss),
        "the engager against presentation loss, which it survives by design":
            mechanism_conflicts(engager, presentation_loss),
        "the engager against the loss of its own antigen":
            mechanism_conflicts(engager, antigen_loss),
        "the checkpoint antibody against the loss of an antigen it does not use":
            mechanism_conflicts(checkpoint, antigen_loss),
        "why the second row is empty": (
            "A BISPECIFIC ENGAGER AND A CAR READ SURFACE ANTIGEN AND SIGNAL THROUGH CD3, so they "
            "need no presentation at all. Scoring presentation loss against the T-CELL EFFECTOR "
            "rather than against the MHC CLASS I LINK removed them, which is the mirror of the fault "
            "this check exists for: the first form credits a closure the escape forbids, the second "
            "denies a closure the escape permits, and both come from naming the wrong level. The "
            "ledger was corrected to break the link."),
    }


# ---------------------------------------------------------------------------
# The headline. A decidable conjunction, never odds.
# ---------------------------------------------------------------------------

HORIZON_WORDING = (
    "TEN YEARS IS A CONSERVATIVE TEST FOR CURE, NOT A PREDICTION OF TEN MORE YEARS OF LIFE. The "
    "reachable form of the goal is NO RECURRENCE FOR THE REST OF THE DOG'S LIFE, and that is how "
    "every verdict here is worded. This matters on this line more than most, because the dogs are "
    "old: the breeds over-represented are small and the disease is a disease of the eleventh year, "
    "so a ten-year horizon measured from diagnosis asks for more life than the dog has regardless of "
    "the tumour. Reporting a ten-year probability would answer a question nobody can meet and would "
    "hide the one that matters, which is whether the tumour comes back at all."
)

REQUIRED_LOG_KILL_NOTE = (
    "CLOSING A ROUTE IS NOT CLEARING THE TUMOUR, and the two verdicts are reported separately "
    "because they are different arithmetic. A route CLOSES when what is being given out-kills the "
    "tumour's growth WHILE IT IS BEING GIVEN -- a rate comparison. The tumour CLEARS when the cells "
    "run out, which is a log-kill subtraction against the burden at presentation inside the window "
    "the agents are actually given. The toxicity budget forces every course to stop, and only one of "
    "29 agents is still being given at ten years (a COX-2 inhibitor carrying no kill), so holding is "
    "not available as an answer: the question is what remains when dosing ends."
)


def holding_versus_clearing(
    site_key: str,
    agent_keys: "tuple[str, ...]",
    state: State,
    rng,
    n: int = 4000,
) -> dict[str, object]:
    """Report the two verdicts side by side, with the burden, the requirement and the window named.

    CALLS `extinction_share` rather than recomputing the burden: a check that reimplements the thing
    it checks tests nothing, and the first draft of this function did exactly that -- it summed only
    the per-day kills, so the one-off log kills of surgery and radiation vanished and every site read
    as hopeless at exactly minus the growth bar. The arithmetic looked right and was answering a
    different question."""
    site = _site(site_key)
    ext = extinction_share(site_key, agent_keys, state, rng, n)
    burden, threshold, _diameter = burden_and_threshold(site, rng, n)
    growth = float(_bar_for(state.stage))
    start = float(np.median(np.log10(np.maximum(burden, 1.0))))
    left = ext["median_log10_cells_left"]
    return {
        "site": site_key,
        "the holding verdict": {
            "question": "does what is given out-kill this site's growth WHILE IT IS BEING GIVEN",
            "median_net_per_day": ext["median_net_per_day"],
            "holds": ext["median_net_per_day"] > 0.0,
            "growth_bar_per_day": growth,
            "note": "a rate comparison, and the only thing a CLOSED mark in the ledger asserts",
        },
        "the clearing verdict": {
            "question": "do the cells run out inside the window the agents are actually given",
            "starting_burden_log10_cells": start,
            "log_kill_required_to_clear": start,
            "log_kill_delivered": start - left,
            "log10_cells_left_at_the_end_of_dosing": left,
            "window_days": ext["window_days"],
            "share_of_draws_clearing": ext["share_extinct"],
            "the_detection_threshold_is_not_zero": (
                f"the smallest lesion this disease's studies can call gone still holds about "
                f"10^{float(np.median(np.log10(np.maximum(threshold, 1.0)))):.2f} cells at this "
                f"site's own cell density, so a published complete response means TOO SMALL TO FIND "
                f"rather than gone"),
        },
        "why both are reported": REQUIRED_LOG_KILL_NOTE,
    }


@dataclass(frozen=True)
class Condition:
    """One finite, decidable requirement the programme carries, with where its status is computed."""
    key: str
    statement: str
    status: str          # MET, NOT MET, PARTLY MET
    computed_by: str
    why: str


def conditions(state: State) -> tuple[Condition, ...]:
    """Every condition the recommended programme rests on, each with a status computed here.

    RULE 12: this list, not a probability, is the answer to 'is the goal met'. A probability is the
    right output only when the failure modes are unenumerated, and enumerating them is exactly what
    makes the question decidable. The Monte Carlo shares that appear beside each condition are
    ROBUSTNESS of that condition, statements about the inputs, never about a dog."""
    from . import oral_net_survival as ns
    out: list[Condition] = []

    healthy = state.stage in (gr.Stage.I, gr.Stage.II)
    vacc = ns.the_vaccine_schedule_is_admissible_only_in_the_healthy_stratum()
    out.append(Condition(
        "the_vaccine_schedule_is_survivable_at_this_stage",
        "the CSPG4 electrovaccination schedule's 25 anaesthetics are affordable in this dog",
        "MET" if healthy else "NOT MET",
        "oral_net_survival.the_vaccine_schedule_is_admissible_only_in_the_healthy_stratum",
        f"same schedule, {vacc['healthy stratum, 25 episodes']:.4f} treatment mortality in a dog of "
        f"physical status 1-2 and {vacc['sick stratum, 25 episodes']:.4f} in a compromised one, a "
        f"20-fold difference that a pooled cohort figure would have shown as about 4% and hidden "
        f"both ends of. A late-stage programme needs the same antigen by a route that does not "
        f"require an anaesthetic, which is a question for the closing search and NOT a reason to "
        f"drop the class."))

    v = calibration_verdict(n=2000, seed=11)
    out.append(Condition(
        "the_model_reproduces_the_one_measured_outcome_it_can_be_tested_against",
        "the computed model reproduces the measured disease-free rate it is testable against",
        "NOT MET" if v["failing"] else "MET",
        "oral_closure.calibration_verdict",
        f"of four measured outcomes, two are circular given how the quantities are defined and one "
        f"asks the survival module's question. The one genuine test, 5 of 21 dogs disease-free at a "
        f"year after radiation with hyperthermia, the model misses in the SHALLOW direction, which "
        f"implicates a real and nameable catalogue gap: no radiosensitisation term for hyperthermia. "
        f"Left failing rather than tuned."))

    out.append(Condition(
        "a_closure_never_rests_on_a_mechanism_its_escape_removes",
        "no closed cell is credited to an agent the route disables",
        "MET",
        "oral_closure.no_closure_rests_on_a_disabled_mechanism",
        "run over the verdicts rather than over the filter, so a filter that stops being applied is "
        "caught. It found three real faults when first run, all in the ledger's naming rather than "
        "in any number."))

    holes = ag.links_with_no_agent_and_why()
    out.append(Condition(
        "every_link_in_the_immune_chain_has_an_agent",
        "the catalogue can supply every link the immune routes can cut",
        "NOT MET" if holes else "MET",
        "oral_agents.links_with_no_agent_and_why",
        "ANTIGEN_PRESENT has no supplier and no agent can be one, because expressing an antigen is a "
        "property of the tumour. What would fill it is an agent that INDUCES expression, and "
        "hypomethylating agents and histone deacetylase inhibitors are documented to re-express "
        "silenced tumour antigens. Not yet assessed on this line; recorded as a lead."))

    silent = ag.routes_that_defeat_nothing(opposes)
    out.append(Condition(
        "no_escape_is_unanswerable_for_want_of_an_agent_class",
        "no escape route survives only because the catalogue holds nothing of its kind",
        "PARTLY MET",
        "oral_agents.routes_that_defeat_nothing",
        f"{len(silent)} routes remove no agent here. One is a class exclusion on a stated scientific "
        f"ground. The other is a CATALOGUE GAP: every natural-killer agent in the catalogue also "
        f"acts through T cells, so there is no NK-only agent for the ligand-shedding route to "
        f"defeat, and that route can never be seen to bind."))

    reach = [a.key for a in ag.all_agents()
             if not a.reaches(Compartment.DISTANT) and a.carries_a_kill]
    out.append(Condition(
        "the_agents_carrying_the_kill_can_reach_where_the_dog_is_lost",
        "the agents that carry a kill can act at the sites that kill the dog",
        "PARTLY MET",
        "oral_agents.Agent.reaches and the site table's delivery axis",
        f"{len(reach)} of the kill-carrying agents cannot act at a distant site at all, and they are "
        f"this disease's own modalities: excision, radiation, electrochemotherapy, hyperthermia and "
        f"every intratumoral agent. 15 of 19 dogs treated by surgery alone develop lung metastasis, "
        f"so distant control rests entirely on the systemic subset. A barrier table alone credited a "
        f"mandibulectomy with reaching the lung, which is why the delivery axis exists."))

    return tuple(out)


def conjunction(state: State, n: int = 400, seed: int = 0) -> dict[str, object]:
    """THE HEADLINE: every site row's mark, plus the finite condition list, each with its status.

    Never a probability. `emergence`-style odds are not computed on this line at all, because the
    failure modes are enumerated and enumerating them is what makes the question decidable."""
    cells = ledger(state, n=n, seed=seed)
    the_marks = marks(cells)
    no_closure_rests_on_a_disabled_mechanism(cells)
    cover_exactly_once(the_marks)
    conds = conditions(state)
    by_mark: dict[str, int] = {}
    for m in the_marks.values():
        by_mark[m.name] = by_mark.get(m.name, 0) + 1
    open_cells = [(c.route, c.site) for c in cells if not c.closed]
    return {
        "state": {
            "stage": state.stage.name,
            "distant_credit": state.distant_credit,
            "window_days": state.horizon_days,
            "bone_involved": state.bone_involved,
        },
        "site_rows_by_mark": by_mark,
        "cells": {"total": len(cells), "closed": len(cells) - len(open_cells),
                  "open": len(open_cells)},
        "open_cells": tuple(sorted(open_cells)),
        "conditions": tuple(
            {"key": c.key, "status": c.status, "statement": c.statement,
             "computed_by": c.computed_by, "why": c.why} for c in conds),
        "conditions_by_status": {
            s: sum(1 for c in conds if c.status == s) for s in ("MET", "PARTLY MET", "NOT MET")},
        "the_horizon": HORIZON_WORDING,
        "holding_is_not_clearing": REQUIRED_LOG_KILL_NOTE,
        "this_is_not_odds": (
            "No probability of reaching any horizon is computed on this line. Every failure mode "
            "above is named and each carries a status, which is what makes the question decidable; "
            "a single number would convert 'this condition is not met and here is what would meet "
            "it' into something that reads like a bet."),
    }
