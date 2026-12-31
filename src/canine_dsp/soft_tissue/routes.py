"""Every way the disease survives treatment, and where each way operates.

A route is an escape MECHANISM; a site is a PLACE. The grid below says, for every route and every
site, whether the mechanism operates there. Every cell is written out. There is no default: a grid
row that is too short, too long or uses an unknown letter raises, so adding a site forces every
route to be re-read against it. (A reach table built with a comprehension is how an absent site
came to read as closed on an older line.)

Each route also names what it DEFEATS: the property of a treatment that the mechanism removes.
The closure calculation uses that, so a route is never closed by an agent the route itself defeats.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import evidence as ev
from .sites import SITE_ORDER, Site

LOCAL = "left at or near the primary site"
SPREAD = "has left the primary site"
BIOLOGY = "why a drug or the host fails to kill it"
INFORMATION = "the plan was made on the wrong facts"
FAMILIES = (LOCAL, SPREAD, BIOLOGY, INFORMATION)

# Properties of a treatment element that a route can remove. agents.py tags every element with
# the ones that apply to it; an untagged dependency is an error there, not a silent pass.
BED_ONLY = "reaches only the immediate wound bed"
MARGIN_WIDTH = "works by taking a wide margin of normal tissue"
FASCIAL_BARRIER = "works by taking an intact fascia as the margin, not a width of normal tissue"
RADIATION = "kills by radiation or light, which needs oxygen and a cycling cell"
FIELD_LIMITED = "treats a finite volume that has to be aimed"
PROTRACTED = "delivered over weeks, starting weeks after the operation"
HOLDING = "holds the tumour without sterilising it"
ANTHRACYCLINE = "the anthracycline class"
# One tag used to read "needs a working anti-tumour immune response", and one route stood against
# it. That bundled three killing mechanisms whose escapes run in OPPOSITE directions: losing class I
# defeats the T-cell arm and is the very thing the natural killer cell kills for, while shedding the
# activating ligand defeats the killer cell and leaves the T cell untouched. One tag therefore
# deleted an element that the route in fact helps. The three are separate here.
T_CELL_DEPENDENT = "needs a tumour peptide shown on class I and a T cell free to act on it"
INNATE_KILLER_DEPENDENT = "needs the natural killer cell's activating ligand on the tumour surface"
MACROPHAGE_DEPENDENT = "needs a macrophage that can still be switched to killing"
HOST_PRIMING = "needs the dog to raise a response to an injected antigen"
SINGLE_TARGET = "aims at one growth signal"
VASCULAR_SUPPLY = "works by starving the tumour of vessels, or has to arrive by blood"
GRADE_GATED = "given only when the grade read before the operation is high"
DEPENDENCIES = (BED_ONLY, MARGIN_WIDTH, FASCIAL_BARRIER, RADIATION, FIELD_LIMITED, PROTRACTED,
                HOLDING, ANTHRACYCLINE,
                T_CELL_DEPENDENT, INNATE_KILLER_DEPENDENT, MACROPHAGE_DEPENDENT, HOST_PRIMING,
                SINGLE_TARGET, VASCULAR_SUPPLY, GRADE_GATED)

# What the base process of a route is, for the closure calculation.
BASE_LOCAL = "cells left in the local compartment"
BASE_NODE = "cells in the node or the lymphatics on the way to it"
BASE_DISTANT = "cells seeded through the blood"
BASE_FROM_LOCAL = "seeded later from a local recurrence"
BASES = (BASE_LOCAL, BASE_NODE, BASE_DISTANT, BASE_FROM_LOCAL)

MEASURED_ROUTE = "measured in this group"
THIN_ROUTE = "searched, thin"
CONFLICTING_ROUTE = "searched, evidence conflicts"
ROUTE_EVIDENCE = (MEASURED_ROUTE, THIN_ROUTE, CONFLICTING_ROUTE)


class Route(Enum):
    MARGIN_RESIDUAL = "cells left beyond the capsule at a cut-through or close margin"
    SURGICAL_FIELD_SEEDING = "cells spread through wound, scar, tract and drain site by an unplanned operation"
    SKIP_AND_IN_TRANSIT = "deposits beyond any planned margin"
    NO_ROOM_FOR_A_MARGIN = "a wide margin cannot be taken without removing a limb or an organ"
    RADIORESISTANT_SURVIVORS = "poorly oxygenated or slowly cycling cells that survive fractionated radiation"
    GEOGRAPHIC_MISS = "cells outside the volume a local treatment actually covers"
    REGROWTH_DURING_DELAY = "regrowth while local treatment is delayed or drawn out"
    LATE_REGROWTH = "slow regrowth after the usual follow-up has ended"
    NERVE_TRACKING = "growth along a nerve toward plexus, root and canal"
    BLOOD_BORNE_BEFORE_TREATMENT = "micrometastasis already seeded at diagnosis"
    LYMPHATIC_SPREAD = "spread to the regional node and the lymphatics on the way"
    SEEDED_FROM_RECURRENCE = "spread seeded later by a local recurrence"
    ANTHRACYCLINE_INSENSITIVITY = "no measured gain from the standard anthracycline after operation"
    ANGIOGENIC_DRIVE = "high vessel-growth signalling that feeds regrowth"
    T_CELL_SUPPRESSION = "regulatory cells and checkpoint signalling hold the T cell off"
    ANTIGEN_PRESENTATION_LOSS = "the tumour peptide is not shown on class I for a T cell to see"
    ACTIVATING_LIGAND_SHEDDING = "the natural killer cell's activating ligand is shed as a decoy"
    MACROPHAGE_POLARISATION = "the macrophages present are switched to the tumour's side"
    GROWTH_SIGNAL_HETEROGENEITY = "no one growth signal is shared across the tissue types"
    LOW_OXYGEN_METABOLISM = "cells living without oxidative metabolism, out of reach of the blood supply"
    GRADE_UNDERESTIMATED = "grade read too low before the operation, so the plan is too small"


@dataclass(frozen=True)
class RouteRecord:
    family: str
    base: str
    defeats: tuple[str, ...]
    evidence_status: str
    evidence: tuple[str, ...]
    figures: tuple[str, ...]
    what_is_known: str
    grid: str                        # one letter per site, in SITE_ORDER: Y operates, - does not, x out of scope


R = Route
_X = "xxxxxxx"                       # the seven out-of-scope presentation rows, written once
ROUTES: dict[Route, RouteRecord] = {
    R.MARGIN_RESIDUAL: RouteRecord(LOCAL, BASE_LOCAL, (), MEASURED_ROUTE,
        ("mcsporran2009", "bray2014", "milovancev2020", "ramos2026"),
        ("recurrence_marginal_grade1", "recurrence_marginal_grade2", "recurrence_marginal_grade3",
         "recurrence_after_complete_excision", "recurrence_planned_wide_excision"),
        "after a marginal first operation 7%, 34% and 75% recur by grade; after a complete one, 0 of 30",
        "YYYYYYY-YYYY-------" + _X),
    R.SURGICAL_FIELD_SEEDING: RouteRecord(LOCAL, BASE_LOCAL, (BED_ONLY,), MEASURED_ROUTE,
        ("bacon2007", "bray2014"),
        ("residual_tumour_found_in_scar", "recurrence_after_scar_reexcision"),
        "tumour was found in 22% of scars at re-excision; first operations are rarely planned on a diagnosis",
        "YYYYYYY---Y--------" + _X),
    R.SKIP_AND_IN_TRANSIT: RouteRecord(LOCAL, BASE_LOCAL, (BED_ONLY, MARGIN_WIDTH, FASCIAL_BARRIER), THIN_ROUTE,
        ("hicks2023", "delmagno2021", "milovancev2018"),
        ("overlying_skin_infiltrated", "margin_shrinkage_median_mm"),
        "in-transit spread is one report; skin over the tumour is infiltrated in half; the margin "
        "shrinks a median 5 mm between the dog and the slide, so a clean report can overstate it",
        "YYYYYYYYYY---------" + _X),
    R.NO_ROOM_FOR_A_MARGIN: RouteRecord(LOCAL, BASE_LOCAL, (MARGIN_WIDTH,), MEASURED_ROUTE,
        ("stefanello2008", "chiti2021", "paulos2022"),
        ("recurrence_distal_limb_low_grade_marginal", "days_to_recurrence_incomplete_ischiatic"),
        "low-grade tumours of the lower limb recur in 11% after marginal excision; higher grades have no such series",
        "-YYYYY--YYYY-------" + _X),
    R.RADIORESISTANT_SURVIVORS: RouteRecord(LOCAL, BASE_LOCAL, (RADIATION,), MEASURED_ROUTE,
        ("vujaskovic2000", "hildebrandt2025", "thrall2005", "gillette1992"),
        (),
        "low oxygen is measured in these tumours; after operation and full-course radiation a fifth to "
        "a quarter still progress locally, at every grade alike; heat added to radiation lengthens control",
        "YYYYYYYYYYYYY------" + _X),
    R.GEOGRAPHIC_MISS: RouteRecord(LOCAL, BASE_LOCAL, (FIELD_LIMITED,), MEASURED_ROUTE,
        ("hildebrandt2025", "milovancev2018"),
        (),
        "intensity-modulated planning was followed by less local progression than older planning",
        "YYYYYYYYYYYYY------" + _X),
    R.REGROWTH_DURING_DELAY: RouteRecord(LOCAL, BASE_LOCAL, (PROTRACTED,), CONFLICTING_ROUTE,
        ("crownshaw2020", "demetriou2012"),
        (),
        "a longer radiation course went with worse outcome in one series; starting radiation later "
        "than four weeks went with better outcome in another",
        "YYYYYYYYYYYYY------" + _X),
    R.LATE_REGROWTH: RouteRecord(LOCAL, BASE_LOCAL, (HOLDING,), MEASURED_ROUTE,
        ("stefanello2011", "davis2023", "mcknight2000"),
        ("days_to_recurrence_large_low_grade",),
        "recurrence keeps appearing for three years; after radiation the median time to it is about 700 days",
        "YYYYYYYYYYYYYY-----" + _X),
    R.NERVE_TRACKING: RouteRecord(LOCAL, BASE_LOCAL, (BED_ONLY,), THIN_ROUTE,
        ("vanstee2017", "narita2020", "stokes2023"),
        (),
        "with clean margins on the nerve survival was 2227 days against 487 with infiltrated ones; "
        "the tumour that starts in a plexus or root is a different disease and out of scope",
        "-YYYYY--YY---------" + _X),
    R.BLOOD_BORNE_BEFORE_TREATMENT: RouteRecord(SPREAD, BASE_DISTANT, (), MEASURED_ROUTE,
        ("villedieu2021", "lamb2019", "kuntz1997"),
        ("lung_nodules_at_presentation_grade1", "lung_nodules_at_presentation_grade2",
         "lung_nodules_at_presentation_grade3", "spread_ever_referral_surgery"),
        "lung nodules at presentation in 6%, 6% and 38% by grade",
        "-------------YYYYYY" + _X),
    R.LYMPHATIC_SPREAD: RouteRecord(SPREAD, BASE_NODE, (), THIN_ROUTE,
        ("jeong2025", "iwaki2019", "cabon2016", "hicks2023"),
        ("mucinous_node_or_lung_spread",),
        "more node involvement at grade III on imaging; one in four of the mucinous type spreads to node or lung",
        "-------Y----Y------" + _X),
    R.SEEDED_FROM_RECURRENCE: RouteRecord(SPREAD, BASE_FROM_LOCAL, (), MEASURED_ROUTE,
        ("hayburn2025",),
        (),
        "dogs whose tumour recurred went on to spread sooner",
        "------------YYYYYYY" + _X),
    R.ANTHRACYCLINE_INSENSITIVITY: RouteRecord(BIOLOGY, BASE_DISTANT, (ANTHRACYCLINE,), MEASURED_ROUTE,
        ("selting2005", "crownshaw2020"),
        (),
        "no survival gain from the anthracycline after operation in grade III, nor in high grade with radiation",
        "-------Y----YYYYYYY" + _X),
    R.ANGIOGENIC_DRIVE: RouteRecord(BIOLOGY, BASE_LOCAL, (), MEASURED_ROUTE,
        ("bray2023",),
        (),
        "high expression went with more recurrence and shorter survival in 100 tumours",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.T_CELL_SUPPRESSION: RouteRecord(BIOLOGY, BASE_LOCAL, (T_CELL_DEPENDENT, HOST_PRIMING),
        MEASURED_ROUTE,
        ("hayburn2025", "mizuta2026", "stevenson2023", "avallone2025", "stinson2023"),
        (),
        "regulatory cells went with a shorter disease-free time; an infiltrated but suppressed tumour "
        "recurred sooner; checkpoint transcripts rise with grade; the picture differs by tissue type",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.ANTIGEN_PRESENTATION_LOSS: RouteRecord(BIOLOGY, BASE_LOCAL, (T_CELL_DEPENDENT,), THIN_ROUTE,
        ("nemec2019", "nemec2018"),
        (),
        "read in the dog but not in this tumour: the class I ligandome of a canine tumour line was "
        "sequenced and the tumour-restricted candidates it presented were also expressed in kidney, "
        "brain and marrow, and the breed carrying much of this tumour's risk has a RESTRICTED class "
        "Ia repertoire, so fewer peptides can be shown at all. Carried as a susceptibility to the "
        "route, not as a measured loss in this tumour. It does NOT defeat the killer-cell arm: a "
        "cell that stops showing class I is what that arm is built to kill",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.ACTIVATING_LIGAND_SHEDDING: RouteRecord(BIOLOGY, BASE_LOCAL, (INNATE_KILLER_DEPENDENT,),
        THIN_ROUTE,
        ("lopezmontano2023",),
        (),
        "measured in the dog in ANOTHER tumour, one that another line here owns: the activating "
        "ligands MIC-A and MIC-B were on the tumour cells of 26 and 74 per cent of 27 dogs, and the "
        "SOLUBLE forms, which block the synapse between the killer cell and the tumour, were raised "
        "in the blood of those dogs. Indirect for this group, and labelled so; the enzymes that shed "
        "the ligand are not peculiar to that tumour, so there is no reason to carry it as lower here",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.MACROPHAGE_POLARISATION: RouteRecord(BIOLOGY, BASE_LOCAL, (MACROPHAGE_DEPENDENT,),
        MEASURED_ROUTE,
        ("avallone2026", "kerboeuf2024", "chamel2026"),
        (),
        "measured IN this group: across 85 tumours the scavenger-receptor-positive macrophage score "
        "differed by tissue type, lowest in the vessel-wall type and highest in the fibrous, "
        "mucinous and smooth-muscle types, and total macrophages rose with grade. The same skew is "
        "measured in two other tumours of this kind in dogs. Held as a MEASURED route with its sign "
        "stated: in the bone tumour a HIGH score went with LONGER survival, so the label does "
        "not carry a fixed direction and this route is read as the macrophage arm being blunted, "
        "not as the tumour being worse",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.GROWTH_SIGNAL_HETEROGENEITY: RouteRecord(BIOLOGY, BASE_LOCAL, (SINGLE_TARGET,), MEASURED_ROUTE,
        ("hayburn2025", "nururrozi2024", "beebe2023"),
        (),
        "different signals are reported in different series and types, and none in all, so an agent "
        "aimed at one of them cannot carry a closure that must hold across the group",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.LOW_OXYGEN_METABOLISM: RouteRecord(BIOLOGY, BASE_LOCAL, (VASCULAR_SUPPLY,), THIN_ROUTE,
        ("beebe2023", "vujaskovic2000"),
        (),
        "oxidative metabolism is strongly lowered in the fibrous type and low oxygen is measured in "
        "the group; no agent that exploits it has a measured effect in the dog",
        "YYYYYYYYYYYYYYYYYYY" + _X),
    R.GRADE_UNDERESTIMATED: RouteRecord(INFORMATION, BASE_LOCAL, (GRADE_GATED,), MEASURED_ROUTE,
        ("perry2014", "chae2026"),
        ("biopsy_grade_concordant", "biopsy_grade_underestimated"),
        "the biopsy matched the final grade in 59% and read it too low in 29%",
        "YYYYY-------YYYYYYY" + _X),
}

ROUTE_ORDER: tuple[Route, ...] = tuple(Route)
OPERATES, DOES_NOT, SITE_OUT_OF_SCOPE = "Y", "-", "x"


class CellNotDeclared(KeyError):
    """A route-site cell has no explicit entry in the grid."""


class UnknownRoute(KeyError):
    """A route name that is not in the ledger."""


def route(name: str | Route) -> Route:
    if isinstance(name, Route):
        return name
    try:
        return Route[name]
    except KeyError:
        raise UnknownRoute(name) from None


def operates(r: Route, s: Site) -> str:
    """The grid letter for one cell. Raises rather than defaulting when the cell is missing."""
    if not isinstance(r, Route):
        raise UnknownRoute(repr(r))
    if r not in ROUTES:
        raise CellNotDeclared(f"{r.name} has no record")
    grid = ROUTES[r].grid
    idx = SITE_ORDER.index(s)
    if idx >= len(grid):
        raise CellNotDeclared(f"{r.name} has no cell for {s.name}")
    return grid[idx]


def validate() -> dict[str, object]:
    """Every route has a record; every grid row has one known letter per site; citations resolve.

    Also checks the two things a grid can get quietly wrong: a route marked as operating at an
    out-of-scope site, and an in-scope site left without a single route operating at it.
    """
    from .sites import OUT_OF_SCOPE, SITE_OCCUPANCY

    missing = [r for r in Route if r not in ROUTES]
    if missing:
        raise CellNotDeclared(f"routes with no record: {[m.name for m in missing]}")
    cells = 0
    letters = {OPERATES: 0, DOES_NOT: 0, SITE_OUT_OF_SCOPE: 0}
    for r, rec in ROUTES.items():
        if len(rec.grid) != len(SITE_ORDER):
            raise CellNotDeclared(
                f"{r.name}: grid has {len(rec.grid)} cells for {len(SITE_ORDER)} sites")
        if rec.family not in FAMILIES or rec.base not in BASES or rec.evidence_status not in ROUTE_EVIDENCE:
            raise ValueError(f"{r.name}: family, base or evidence status outside the vocabulary")
        for d in rec.defeats:
            if d not in DEPENDENCIES:
                raise ValueError(f"{r.name} defeats an undeclared dependency: {d!r}")
        for key in rec.evidence:
            if key not in ev.SOURCES:
                raise ev.UnknownSource(f"{r.name} cites {key}")
        for name in rec.figures:
            ev.figure(name)
        for s, letter in zip(SITE_ORDER, rec.grid):
            if letter not in letters:
                raise CellNotDeclared(f"{r.name} x {s.name}: unknown letter {letter!r}")
            out = SITE_OCCUPANCY[s].status == OUT_OF_SCOPE
            if out != (letter == SITE_OUT_OF_SCOPE):
                raise ValueError(f"{r.name} x {s.name}: the grid and the site table disagree on scope")
            letters[letter] += 1
            cells += 1
    for i, s in enumerate(SITE_ORDER):
        if SITE_OCCUPANCY[s].status != OUT_OF_SCOPE and not any(
                rec.grid[i] == OPERATES for rec in ROUTES.values()):
            raise ValueError(f"no route operates at {s.name}; a site nothing can reach it by is not a site")
    if cells != len(Route) * len(SITE_ORDER):
        raise CellNotDeclared("the grid does not cover every cell exactly once")
    return {"routes": len(Route), "sites": len(SITE_ORDER), "cells": cells, "letters": letters,
            "by_family": {f: sum(1 for rec in ROUTES.values() if rec.family == f) for f in FAMILIES},
            "by_evidence": {e: sum(1 for rec in ROUTES.values() if rec.evidence_status == e)
                            for e in ROUTE_EVIDENCE}}


# Ways a dog dies that are not a surviving tumour cell. Each is charged in the survival
# calculation with its own denominator; none is an escape route and none is netted against one.
DEATH_MODES = {
    "anaesthetic death, per episode": ("brodbelt2008", "1 in 1849 in a healthy dog, 1 in 75 in a sick one; "
                                       "a fractionated course is that many episodes"),
    "operative complication": ("davis2023", "major complication in 5 of 39 large tumours; one in four in the ischiatic region"),
    "late radiation injury": ("mcknight2000", "includes a second tumour in the treated field and dead bone under it"),
    "drug toxicity over the whole course": ("elmslie2008", "charged per organ against one budget for the entire programme"),
    "dying of something else first": ("chase2009", "60% of deaths in first-opinion dogs were unrelated to the tumour; median age is about ten"),
    "removal of a limb or an organ": ("stokes2023", "the eye is never removed (standing rule); a limb is reported both ways"),
}
