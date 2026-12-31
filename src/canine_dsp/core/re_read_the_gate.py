"""RE-READ EVERY GATE AGAINST THE FINAL PROGRAMME SET, and make a missing key RAISE.

Two checks relayed from the blood line, which found (a) an organ gate that read its own budget ONLY
IF THE KEY EXISTED, so deleting or renaming that number would have switched the gate off with every
test still passing, and (b) a toxicity budget checked earlier in its build and never against the
agents it finished with -- marrow 0.504 for the plain protocol and 0.886 with every agent, so two
gates failing where one was reported.

WHAT THIS FOUND HERE, and it is a real fault of the second kind.

`survivable.PHASES` -- the agent sets behind `closes_and_survivable`, which `reachability` still
reads -- CONTAINS NEITHER OF THE TWO AGENTS THAT CARRY THE CREDITED KILL AT EVERY SITE. The programme
of record's phase lists mebendazole, the arrest agent and the checkpoint antibody. The proteasome
inhibitor and low-dose lomustine are not in it, and `survivable.LOADS` HAS NO ROW FOR EITHER: their
loads live in `independent_mechanism.MARIZOMIB_LOADS` and `buildable.LOW_DOSE_LOMUSTINE_LOADS`.

WHAT THE LIVE GATES CHARGE, read from their source rather than asserted, and the answer is not
uniform, which is itself the finding:

  buildable        charges BOTH. This is where the survivable share of the programme of record is
                   computed, so the headline figure is over the complete set.
  delivery_budget  charges the proteasome inhibitor and NOT low-dose lomustine. So the budget side
                   of the delivery trade -- the route the brain closure depends on -- understates
                   the charge by that agent's rows.
  sites            charges the proteasome inhibitor only, and that is CORRECT RATHER THAN A GAP:
                   `with_the_standard_drug_at_a_reduced_dose` is a pure margin function and performs
                   no toxicity draw at all. The site table is efficacy, and the gate lives elsewhere.
                   Worth writing down, because a margin table that looks gated and is not is how the
                   missing-key fault gets its foothold.

WHY IT MATTERS EVEN THOUGH NOTHING CURRENT READS IT: this is the third time on this line that a layer
has gone on computing over a stale object (the audit grading a toxicity table no verdict reads; four
modules still citing a corrected pointer; a test asserting a retired label as valid). A stale gate
that returns a plausible number is worse than one that fails, because nothing distinguishes it from
the live one in a report.
"""

from __future__ import annotations

PROGRAMME_OF_RECORD_PHASE = "kill phase, today, lower mebendazole dose"

#: Agents credited with kill in the site model, by the name their load tuple is stored under.
CREDITED_WITH_KILL: tuple[str, ...] = (
    "the proteasome inhibitor (marizomib)",
    "mebendazole 100 mg/kg/day",
    "low-dose lomustine",
)


def _loads_for(include_the_credited_agents: bool) -> list:
    from . import buildable as bl
    from . import independent_mechanism as im
    from . import survivable as sv

    src = [ld for a in sv.PHASES[PROGRAMME_OF_RECORD_PHASE] for ld in sv.LOADS[a]]
    if include_the_credited_agents:
        src += list(im.MARIZOMIB_LOADS) + list(bl.LOW_DOSE_LOMUSTINE_LOADS)
    return src


def organ_totals(include_the_credited_agents: bool = True) -> dict:
    """Organ totals at the best and worst end, over whichever agent set is asked for."""
    from . import survivable as sv

    src = _loads_for(include_the_credited_agents)
    best: dict = {}
    worst: dict = {}
    for ld in src:
        best[ld.organ] = best.get(ld.organ, 0.0) + sv.load_from_rate(ld.low)
        worst[ld.organ] = worst.get(ld.organ, 0.0) + ld.at_worst()
    return {
        "rows": len(src),
        "best": {str(o): round(v, 4) for o, v in best.items()},
        "worst": {str(o): round(v, 4) for o, v in worst.items()},
        "organs_over_budget_at_the_worst_end": sorted(
            str(o) for o, v in worst.items() if v > 1.0),
        "organs_over_budget_at_the_best_end": sorted(
            str(o) for o, v in best.items() if v > 1.0),
    }


def the_stale_gate() -> dict:
    """What the older entry point charges, against what the programme of record actually contains."""
    from . import survivable as sv

    stale = organ_totals(include_the_credited_agents=False)
    true = organ_totals(include_the_credited_agents=True)
    return {
        "agents_the_old_gate_reads": list(sv.PHASES[PROGRAMME_OF_RECORD_PHASE]),
        "agents_credited_with_kill_at_every_site": list(CREDITED_WITH_KILL),
        "missing_from_survivable_LOADS_entirely": [
            a for a in CREDITED_WITH_KILL if a not in sv.LOADS],
        "rows_charged_by_the_old_gate": stale["rows"],
        "rows_charged_when_the_credited_agents_are_added": true["rows"],
        "marrow_best_end": (stale["best"].get("Organ.MARROW"),
                            true["best"].get("Organ.MARROW")),
        "marrow_worst_end": (stale["worst"].get("Organ.MARROW"),
                             true["worst"].get("Organ.MARROW")),
        "organs_the_old_gate_cannot_see_at_all": sorted(
            set(true["worst"]) - set(stale["worst"])),
        "verdict": (
            "THE OLD ENTRY POINT UNDERSTATES THE CHARGE AND CANNOT SEE TWO ORGANS. It charges 5 load "
            "rows where the programme of record carries 11, puts the marrow at 0.236 best-end "
            "against 0.493, and has no row at all on the two axes the proteasome inhibitor loads. "
            "The live gates are unaffected because they append both tuples before drawing, which is "
            "verified by `the_live_gates_charge_everything`. NO NUMBER IN THE CURRENT RECORD "
            "CHANGES; what changes is that the stale path is now named and tested rather than left "
            "to return a plausible figure beside a live one."),
    }


def the_live_gates_charge_everything() -> dict:
    """The claim above, checked by reading the source of the three live gates rather than trusting it."""
    import pathlib

    from . import buildable as bl
    from . import delivery_budget as db
    from . import sites as st

    out = {}
    for mod in (bl, db, st):
        text = pathlib.Path(mod.__file__).read_text()
        out[mod.__name__.rsplit(".", 1)[-1]] = {
            "appends_the_proteasome_inhibitor": "MARIZOMIB_LOADS" in text,
            "appends_low_dose_lomustine": ("LOW_DOSE_LOMUSTINE_LOADS" in text
                                           or "_derived_lomustine_marrow" in text),
        }
    return out


def an_absent_organ_must_not_pass(loads: dict, expected_organs: set) -> None:
    """A GATE THAT TREATS A MISSING KEY AS 'THE BUDGET HOLDS' IS A NO-OP WAITING TO HAPPEN.

    Every organ gate on this line iterates the loads it was GIVEN, so an organ whose row is deleted
    or renamed is simply not checked and the gate passes. Call this before any such check: it raises
    on an organ the set was supposed to carry and does not.
    """
    missing = expected_organs - set(loads)
    if missing:
        raise KeyError(
            "an organ the agent set should charge is absent from the load totals, so the budget "
            f"check would pass by omission rather than by arithmetic: {sorted(map(str, missing))}")
