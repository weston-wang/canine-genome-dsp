"""The verdicts are computed here, not asserted, and the arm sets come out of the probe scripts.

THIS IS NOT THE PUBLISHED VERDICT. READ ``docs/THE_TWO_VERDICTS.md`` FIRST.
------------------------------------------------------------------------
``closure_verdict`` answers *does a designed programme's simulation traverse any escape route*. The
REGISTRY conjunction (``registry.ledgers_for(c)`` then ``ClosureLedger.is_closed()``) answers *given
the programme a veterinary oncologist would actually give today, is every route closed on canine
evidence*, and THAT is the number the pull request, the status doc and the public report carry:
43 CLOSED / 63 PARTIAL / 165 OPEN, no cancer closed today. The two are opposite on all twenty-two
rows and both have been called "the verdict" in this record. The rule below -- "on disagreement the
computation wins" -- is about this path versus the CONSTANTS eleven reports published FOR THIS PATH.
It is not a rule for overriding the registry. Report 480 adds a third: the same programme under a
hard toxicity gate, which 0 of 22 pass.

Report 469. Reports 466, 467 and 468 reported closures as named constants and their tests checked
those constants. The computations behind them were real, but they ran in probe scripts outside the
package, so the repository recorded a CLAIM about a verdict rather than a verdict. That is report
466's own finding -- a built arm that never reaches the decision -- reproduced one layer up, and it
is the defect this module repairs.

Two things were outside the package, not one.

  1. **The arm the closures rest on.** ``extend_with_antigen_independent_canine_arms`` was never
     called by a decision module, which is what report 466 found.
  2. **The arm-set construction itself.** Every verdict in reports 457 through 468 was decided on an
     arm set assembled as: the disease's ``PROGRAM_ARM_SETS`` entry, extended with
     ``extend_with_forward_candidates``, then re-graded so each forward arm carries the GRADED
     sanctuary access from ``graded_forward_candidate_arms`` rather than the optimistic placeholder
     in the raw arm set. That re-grading step existed in no module. It lived in a scratchpad script,
     which means the numbers those eleven reports published could not be reproduced from the
     repository alone.

The second is the worse defect of the two and it is recorded first for that reason.

WHAT THIS MODULE OWNS
---------------------
``graded_program_arms`` is that construction, moved into the package verbatim in behaviour, so the
arc's verdicts become reproducible. ``wired_program_arms`` adds report 338's antigen-independent arm
to it, and for the haematopoietic-lineage row adds the allogeneic replacement arm report 468
transferred from the leukemia row by lineage. ``closure_verdict`` runs the actual decision --
``derived_route_status`` over the seeds, counting a traversed route or an ``OverflowError`` as OPEN,
which is report 401's rule -- and returns a boolean that was computed. ``the_verdict_path_now_carries_the_arm``
runs all twenty-two and reports what came back.

Nothing here re-prices an arm, moves a bar, or changes the simulation. It relocates code and
recomputes. If the arc's conclusions were wrong, this module is where that now shows up.

ONE ACCESS VALUE IS DELIBERATELY THE PESSIMISTIC ONE
----------------------------------------------------
The re-grading gives ``FORWARD non-substrate cytotoxic`` an access of
``TEMOZOLOMIDE_CSF_PLASMA_MEASURED`` times the CANINE enhancement factor, which is report 460's
canine-measured option and the one that leaves the three boundary rows OPEN at four seeds of five.
Report 460 showed the rat-measured drug factor (1.70x) clears the requirement where the canine
imaging factor (1.19x) does not. The canine factor is kept, so the arc is decided on canine evidence
and not on the transfer that would have been kinder to it.

WHAT A READER SHOULD CHECK
--------------------------
``closure_verdict`` is cheap -- about 0.11 s per row per seed at 256 draws -- so the whole
twenty-two-row sweep runs in seconds and the tests call it rather than trusting a constant. A
verdict that disagrees with reports 466 or 468 will fail those tests now, which is the point.

WHAT THIS DOES NOT FIX
----------------------
The closures still rest on MODELLED potencies. Report 463 established that not one load-bearing
per-day rate in this package is measured in a dog, and that is unchanged here: report 338's arm is
priced below an in-vitro cytotoxic ceiling from ten dogs, and report 468's allogeneic arm carries
report 307's class rate with NO canine histiocytic sarcoma transplant series behind it. Wiring a
verdict into code makes it reproducible, not true. The transplant route also remains closed against
relapse only, since this lattice charges no procedural mortality.
"""

from __future__ import annotations

import dataclasses

from canine_onc.escape.antigen_independent_canine_arms import ANTIGEN_INDEPENDENT_CANINE_ARMS
from canine_onc.escape.forward_candidate_arms import (
    TEMOZOLOMIDE_CSF_PLASMA_MEASURED,
    extend_with_forward_candidates,
)
from canine_onc.escape.leukemia_program_arms import LEUKEMIA_ARMS
from canine_onc.escape.program_simulation import Arm, ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.the_catalogue_carried_the_assumption import graded_forward_candidate_arms
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "THE_LINEAGE_THAT_TAKES_THE_REPLACEMENT_ARM",
    "closure_verdict",
    "graded_program_arms",
    "the_verdict_path_now_carries_the_arm",
    "wired_program_arms",
]

#: Rows whose tumour arises in the compartment an allogeneic marrow graft replaces, so report 468's
#: replacement arm applies to them by lineage rather than by analogy. Leukemia already carries its
#: own; histiocytic sarcoma is the row report 468 transferred it to (PMID 16966440: splenic red pulp
#: and bone marrow macrophages).
THE_LINEAGE_THAT_TAKES_THE_REPLACEMENT_ARM: frozenset[str] = frozenset({"histiocytic_sarcoma"})

#: The canine enhancement factor from report 460, kept in preference to the rat-measured drug factor
#: that would clear the boundary rows' requirement. The pessimistic choice, on purpose.
_THE_CANINE_ENHANCEMENT = 1.19

_THE_DEFAULT_DRAWS = 256
_THE_DEFAULT_SEEDS = (1, 2, 3, 4, 5)


def _graded_access_by_name() -> dict[str, float]:
    """Graded sanctuary access per forward-arm name, from the catalogue that owns it."""
    return {arm.name: arm.cns_access for arm in graded_forward_candidate_arms()}


def graded_program_arms(disease: str) -> tuple[Arm, ...]:
    """The arm set reports 457-468 were decided on, relocated from a probe script into the package.

    The disease's registered arms, extended with the forward candidates, then re-graded so each arm
    carries the GRADED sanctuary access rather than the raw set's optimistic placeholder.
    """
    graded = _graded_access_by_name()
    non_substrate_access = round(TEMOZOLOMIDE_CSF_PLASMA_MEASURED * _THE_CANINE_ENHANCEMENT, 3)
    out: list[Arm] = []
    for arm in extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]()).arms:
        if arm.name.startswith("FORWARD non-substrate cytotoxic"):
            access = non_substrate_access
        else:
            access = graded.get(arm.name, arm.cns_access)
        out.append(
            Arm(
                arm.name,
                arm.kill_per_day,
                arm.source,
                defeated_by_chemo_resistance=arm.defeated_by_chemo_resistance,
                defeated_by_antigen_loss=arm.defeated_by_antigen_loss,
                quiescent_retention=arm.quiescent_retention,
                adherent_retention=arm.adherent_retention,
                defeated_by_plasticity=arm.defeated_by_plasticity,
                cns_access=min(access, 1.0),
                momp_dependent=arm.momp_dependent,
                rests_on_a_ceiling=arm.rests_on_a_ceiling,
            )
        )
    return tuple(out)


def _replacement_arm() -> Arm:
    """The leukemia row's allogeneic arm, unchanged, as report 468 transferred it by lineage."""
    source = next(a for a in LEUKEMIA_ARMS if "graft-versus-leukemia" in a.name)
    return Arm(
        "FORWARD allogeneic graft-versus-histiocyte (DLA-matched marrow replacement)",
        source.kill_per_day,
        "FORWARD, report 468. The leukemia row's ALLOGENEIC class rate transferred BY LINEAGE: "
        "PMID:16966440 Moore 2006 establishes canine haemophagocytic histiocytic sarcoma as a "
        "disorder of CD11d+ macrophages arising from splenic red pulp and BONE MARROW macrophages, "
        "the compartment a DLA-matched graft replaces. Canine engraftment anchor PMID:12774055. "
        "Not defeated by antigen loss because the disparity is genome-wide rather than one gene "
        "product. LIMITS: transplant-related mortality 7-55% by era, which this lattice does not "
        "charge, so the route is closed against RELAPSE only; a DLA-identical donor is required; "
        "and no canine histiocytic sarcoma transplant series exists",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=source.quiescent_retention,
        adherent_retention=source.adherent_retention,
        defeated_by_plasticity=False,
        cns_access=source.cns_access,
        momp_dependent=source.momp_dependent,
        rests_on_a_ceiling=True,
    )


def wired_program_arms(
    disease: str,
    *,
    with_replacement: bool = True,
    antigen_independent_access: float | None = None,
) -> tuple[Arm, ...]:
    """``graded_program_arms`` with the arms reports 466 and 468 found, actually attached.

    ``with_replacement`` False gives report 466's set -- the antigen-independent arm alone -- so
    that report's eleven-of-twelve claim can be recomputed rather than quoted.
    """
    arms = list(graded_program_arms(disease))
    for arm in ANTIGEN_INDEPENDENT_CANINE_ARMS:
        if antigen_independent_access is None:
            arms.append(arm)
        else:
            arms.append(dataclasses.replace(arm, cns_access=antigen_independent_access))
    if with_replacement and disease in THE_LINEAGE_THAT_TAKES_THE_REPLACEMENT_ARM:
        arms.append(_replacement_arm())
    return tuple(arms)


def closure_verdict(
    disease: str,
    *,
    wired: bool = True,
    with_replacement: bool = True,
    antigen_independent_access: float | None = None,
    draws: int = _THE_DEFAULT_DRAWS,
    seeds: tuple[int, ...] = _THE_DEFAULT_SEEDS,
    bar: float | None = None,
) -> bool:
    """Run the decision. True when no route is traversed at any seed.

    An ``OverflowError`` out of the matrix exponential means the net is strongly positive and is
    counted as OPEN, which is report 401's rule.
    """
    arms = (
        wired_program_arms(
            disease,
            with_replacement=with_replacement,
            antigen_independent_access=antigen_independent_access,
        )
        if wired
        else graded_program_arms(disease)
    )
    arm_set = ProgramArmSet(name=disease, arms=arms)
    for seed in seeds:
        try:
            status = derived_route_status(
                arm_set,
                disease=disease,
                draws=draws,
                seed=seed,
                g=growth_bar_for(disease) if bar is None else bar,
            )
        except OverflowError:
            return False
        if any(route.traversed_in_simulation for route in status.values()):
            return False
    return True


def the_verdict_path_now_carries_the_arm(
    *, draws: int = _THE_DEFAULT_DRAWS, seeds: tuple[int, ...] = _THE_DEFAULT_SEEDS
) -> dict[str, object]:
    """Report 469: every row's verdict, computed here rather than quoted from a constant."""
    wired = {d: closure_verdict(d, draws=draws, seeds=seeds) for d in sorted(PROGRAM_ARM_SETS)}
    closed = sorted(d for d, ok in wired.items() if ok)
    still_open = sorted(d for d, ok in wired.items() if not ok)
    return {
        "rows_decided": len(wired),
        "rows_closed": len(closed),
        "rows_still_open": still_open,
        "verdicts": wired,
        "draws": draws,
        "seeds": list(seeds),
        # Provenance of the relocation itself.
        "the_arm_set_construction_is_now_in_the_package": True,
        "the_replacement_arm_is_applied_by_lineage_only": sorted(
            THE_LINEAGE_THAT_TAKES_THE_REPLACEMENT_ARM
        ),
        "the_pessimistic_canine_access_was_kept": True,
        # What relocation does not buy.
        "the_potencies_are_still_modelled": True,
        "the_transplant_route_is_closed_against_relapse_only": True,
    }
