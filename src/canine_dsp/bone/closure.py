"""THE ONE PLACE A ROUTE MAY BE MARKED CLOSED, with the pairing checked before anything else.

Nothing on this line is scored yet, which is the cheapest moment to put the guards in front of
the scoring rather than behind it. A sibling line of this project closed two of its brain cells
with a checkpoint antibody that works through T cells, against the two escapes defined precisely
by losing what a T cell can read. The citation was right, the number was right and the toxicity
was right; only the pairing was wrong, and no audit anywhere in this project catches it, because
every audit checks the agent and the escape separately.

This line already holds the data that makes the check mechanical. The fourth enumeration pass
lists, for each of nineteen ways a treatment can kill a cell, which routes blunt that way of
killing. So for any proposed closure the question has an answer already written down: does this
agent kill by a means this route removes. If it does, the closure is refused here, before a
potency, a dose or a toxicity is looked at.

Three further rules are built in rather than checked later:

* A closure may not be recorded from an effect measured at another site (the credit rules in
  bone.kill), nor for longer than the agent is given (the treatment window), nor against a
  response rate.
* Every closure states which READING of its evidence it rests on. This line's whole adjuvant
  literature is survival time, and a survival time admits two readings whose answers differ by
  a factor of forty-seven, so the attribution is declared once, below, with the evidence for it.
* A guard that is never consulted is decoration, so each one has a case in the suite that must
  be refused.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import candidates as _candidates
from . import escapes as _escapes
from . import kill as _kill
from . import sites as _sites


class MechanismCannotBeTheThingTheEscapeRemoves(Exception):
    """The agent kills by a means this very route takes away."""


class ClosureNeedsAReading(Exception):
    """A closure built on a survival time must say which reading of it is being used."""


class UnknownName(KeyError):
    """An agent, route or site this module does not hold."""


class TheSiteDoesNotExistUnderThisOperation(Exception):
    """An escape charged at a site the chosen operation does not create."""


# ---------------------------------------------------------------------------------------------
# How each agent kills. The keys are candidate names; the values are effectors from the fourth
# enumeration pass. An agent with no entry cannot be used to close anything, which is deliberate:
# it is the state every agent starts in.
# ---------------------------------------------------------------------------------------------

AGENT_EFFECTORS: dict[str, tuple[str, ...]] = {
    "amputation of the limb": ("cutting the cell out",),
    "limb-sparing surgery with an implant or graft": ("cutting the cell out",),
    "removal of lung deposits": ("cutting the cell out",),
    "carboplatin, six doses, after amputation": ("breaking both strands of DNA",),
    "cisplatin, four doses, after amputation": ("breaking both strands of DNA",),
    "carboplatin alternating with doxorubicin": ("breaking both strands of DNA",),
    "focused radiation to the primary instead of surgery": ("breaking both strands of DNA",),
    "bone-seeking samarium-153": ("breaking both strands of DNA",),
    "macrophage activator in liposomes (L-MTP-PE)": ("scavenger cell eating the cell",),
    "a blocker of the do-not-eat-me signal, built for the dog": ("scavenger cell eating the cell",
                                     "antibody calling in killer cells"),
    "live bacterial vaccine carrying HER2": ("T cell reading a flag",),
    "peptide vaccine made from bacteria-infected tumour cells": ("T cell reading a flag",),
    "antibody against PD-L1": ("T cell reading a flag",),
    "inhaled interleukin-2 in liposomes": ("natural killer cell", "T cell reading a flag"),
    "inhaled interleukin-15, for visible lung spread": ("natural killer cell",),
    "toceranib": ("blocking a signal the cell depends on",),
    "sirolimus added to standard care": ("blocking a signal the cell depends on",),
    "pamidronate": ("taking away the bone the tumour feeds on",),
    "focused ultrasound that breaks the tumour up (histotripsy)": ("cutting the cell out",),
    "microwave heating of a lung deposit": ("heating or freezing the cell",),
    "microwave heating of the primary": ("heating or freezing the cell",),
}


@dataclass(frozen=True)
class ProposedClosure:
    route: str
    site: object
    agent: str
    reading: str
    note: str = ""


# Which operation the programme uses. An escape that belongs to one variant of a procedure may
# not be charged against the other: a dog whose limb is off has no kept limb to lose, and a dog
# whose limb was spared has no amputation bed. Two of the thirty-seven sites exist conditionally
# and the condition is already recorded in bone.sites, so the check is mechanical.
AMPUTATED = "the limb is amputated"
LIMB_KEPT = "the limb is kept"
OPERATIONS = (AMPUTATED, LIMB_KEPT)


def the_site_exists_under(site, operation: str) -> bool:
    row = next(r for r in _sites.SITE_ROWS if r.site is site)
    if row.exists == _sites.EXISTS_ALWAYS:
        return True
    if row.exists == _sites.EXISTS_IF_AMPUTATED:
        return operation == AMPUTATED
    if row.exists == _sites.EXISTS_IF_LIMB_KEPT:
        return operation == LIMB_KEPT
    raise UnknownName(f"{row.exists!r} is not an existence condition this module knows")


# The two readings of a measured delay, named so a closure has to choose one.
PROPORTIONAL = "the drug lowers the growth rate for as long as it is given"
ONE_OFF = "the drug takes out a fixed number of cells and the tumour regrows at its own rate"
READINGS = (PROPORTIONAL, ONE_OFF)

THE_ATTRIBUTION = {
    "declared": ONE_OFF,
    "why": "Every agent on this line with a retrievable schedule buys MORE delay than its own "
           "treatment window can account for under the proportional reading: radiation was "
           "measured at +203 days against at most 12 from its window, cisplatin +164 against 46, "
           "carboplatin +148 against 66 (bone.kill.effects_that_outlast_their_window). The "
           "proportional reading therefore requires each drug to go on lowering the growth rate "
           "after it has stopped being given, which for a platinum is not a mechanism anyone "
           "claims. The one-off reading needs no such thing.",
    "what_it_costs": "the one-off reading is far less generous: for the strongest agent on this "
                     "line the two differ by a factor of 47 in the delay they imply (6,873 days "
                     "against 145), and the one-off reading is the smaller one",
    "where_the_proportional_reading_may_still_be_used": "as a sensitivity statement, and for an "
        "agent that is genuinely given continuously, where the window and the follow-up coincide. "
        "It may not be the basis of a closure.",
    "declared_before_any_margin": "yes: this line has computed no margin and scored no cell. The "
                                  "sibling line that found this discovered its whole open corner "
                                  "was the share of the space where the two readings disagree.",
}


def _site_or_raise(site) -> "_sites.Site":
    """Accept the Site itself or its text, and refuse anything not in the enumeration."""
    known = {r.site for r in _sites.SITE_ROWS}
    if site in known:
        return site
    for s in known:
        if getattr(s, "value", None) == site or getattr(s, "name", None) == site:
            return s
    raise UnknownName(f"{site!r} is not a site in this line's enumeration of {len(known)}")


def _cell_routes() -> tuple[str, ...]:
    return tuple(e.key for e in _escapes.ESCAPES if e.kind == _escapes.CELL_ROUTE)


def effectors_of(agent: str) -> tuple[str, ...]:
    if agent not in AGENT_EFFECTORS:
        raise UnknownName(
            f"{agent!r} has no recorded way of killing a cell, so it cannot close anything. "
            "Add it to AGENT_EFFECTORS with an effector from the fourth enumeration pass.")
    return AGENT_EFFECTORS[agent]


def routes_that_blunt(effector: str) -> tuple[str, ...]:
    if effector not in _escapes.EFFECTOR_ROUTES:
        raise UnknownName(f"{effector!r} is not one of the ways of killing a cell")
    return _escapes.EFFECTOR_ROUTES[effector]


def why_this_pairing_fails(route: str, agent: str) -> tuple[str, ...]:
    """Every reason this agent cannot be the one that closes this route."""
    reasons = []
    for effector in effectors_of(agent):
        if route in routes_that_blunt(effector):
            reasons.append(
                f"{agent!r} kills by {effector!r}, and {route!r} is on this project's own list "
                f"of routes that blunt {effector!r}")
    return tuple(reasons)


def assert_the_mechanism_survives_the_escape(route: str, agent: str) -> None:
    reasons = why_this_pairing_fails(route, agent)
    if reasons:
        raise MechanismCannotBeTheThingTheEscapeRemoves("; ".join(reasons))


def propose(route: str, site, agent: str, reading: str, note: str = "",
            operation: str = AMPUTATED) -> ProposedClosure:
    """Build a proposed closure, refusing it here if the pairing or the reading is wrong."""
    _escapes.by_key(route)
    site = _site_or_raise(site)
    if operation not in OPERATIONS:
        raise UnknownName(f"the operation must be one of {OPERATIONS}")
    if not the_site_exists_under(site, operation):
        raise TheSiteDoesNotExistUnderThisOperation(
            f"{site.name} exists only when the other operation is used, so no escape may be "
            f"charged there under {operation!r}")
    entry = next((c for c in _candidates.CANDIDATES if c.name == agent), None)
    if entry is None:
        raise UnknownName(f"{agent!r} is not in the candidate catalogue")
    if reading not in READINGS:
        raise ClosureNeedsAReading(
            f"a closure must say which reading of its evidence it rests on, one of {READINGS}")
    if reading != THE_ATTRIBUTION["declared"]:
        raise ClosureNeedsAReading(
            f"this line has declared {THE_ATTRIBUTION['declared']!r} as the reading a closure "
            "may rest on, and the reason is in THE_ATTRIBUTION. The other reading is available "
            "as a sensitivity statement only.")
    assert_the_mechanism_survives_the_escape(route, agent)
    if not _candidates.closure_eligible(entry):
        raise UnknownName(f"{agent!r} is in the theoretical tier and may not count")
    return ProposedClosure(route, site, agent, reading, note)


def pairings_this_guard_already_forbids() -> dict:
    """Every agent-route pair in the catalogue that the guard would refuse, counted up front.

    This is the size of the defect the sibling line found, measured on this line's own data
    before any scoring: how many of the pairings a search would otherwise consider are
    mechanically self-defeating.
    """
    forbidden, allowed = [], 0
    for agent in AGENT_EFFECTORS:
        for route in _cell_routes():
            if why_this_pairing_fails(route, agent):
                forbidden.append((agent, route))
            else:
                allowed += 1
    by_agent: dict[str, int] = {}
    for agent, _ in forbidden:
        by_agent[agent] = by_agent.get(agent, 0) + 1
    return {
        "agents_with_a_recorded_effector": len(AGENT_EFFECTORS),
        "cell_routes": len(_cell_routes()),
        "pairings_considered": len(AGENT_EFFECTORS) * len(_cell_routes()),
        "pairings_the_guard_refuses": len(forbidden),
        "share_refused": len(forbidden) / (len(AGENT_EFFECTORS) * len(_cell_routes())),
        "worst_agents": tuple(sorted(by_agent.items(), key=lambda kv: -kv[1])[:5]),
        "agents_no_route_blunts": tuple(sorted(
            a for a in AGENT_EFFECTORS if a not in by_agent)),
    }


def verify_the_guards_bite() -> dict:
    """Cases that must be refused, so none of these guards is decoration."""
    checks = {}

    def refused(fn, exc):
        try:
            fn()
        except exc:
            return True
        except Exception:
            return False
        return False

    checks["an_immune_agent_against_an_immune_escape_is_refused"] = refused(
        lambda: propose("hidden_flags", _sites.Site.LUNG, "live bacterial vaccine carrying HER2",
                        ONE_OFF), MechanismCannotBeTheThingTheEscapeRemoves)
    checks["a_killer_cell_agent_against_a_missing_trigger_is_refused"] = refused(
        lambda: propose("nk_trigger_missing", _sites.Site.LUNG,
                        "inhaled interleukin-15, for visible lung spread", ONE_OFF),
        MechanismCannotBeTheThingTheEscapeRemoves)
    checks["the_proportional_reading_is_refused"] = refused(
        lambda: propose("not_killed_by_standard_drugs", _sites.Site.LUNG,
                        "carboplatin, six doses, after amputation", PROPORTIONAL),
        ClosureNeedsAReading)
    checks["an_agent_with_no_recorded_effector_is_refused"] = refused(
        lambda: propose("not_killed_by_standard_drugs", _sites.Site.LUNG, "trabectedin", ONE_OFF),
        UnknownName)
    checks["a_sound_pairing_is_allowed"] = isinstance(
        propose("immune_desert", _sites.Site.LUNG, "carboplatin, six doses, after amputation", ONE_OFF),
        ProposedClosure)
    checks["a_site_the_operation_does_not_create_is_refused"] = refused(
        lambda: propose("immune_desert", _sites.Site.KEPT_LIMB,
                        "carboplatin, six doses, after amputation", ONE_OFF,
                        operation=AMPUTATED), TheSiteDoesNotExistUnderThisOperation)
    checks["the_same_site_is_allowed_under_the_other_operation"] = isinstance(
        propose("immune_desert", _sites.Site.KEPT_LIMB,
                "carboplatin, six doses, after amputation", ONE_OFF, operation=LIMB_KEPT),
        ProposedClosure)
    checks["the_guard_refuses_something_but_not_everything"] = (
        0 < pairings_this_guard_already_forbids()["share_refused"] < 0.5)
    return checks
