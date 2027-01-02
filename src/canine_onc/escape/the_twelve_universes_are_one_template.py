"""Report 472: twelve escape universes are one template, and nothing in code said so.

Every cancer in :data:`~canine_onc.escape.registry.ESCAPE_REGISTRY` carries exactly ten
escape routes. That uniformity is honest for ten of them and an artefact for the other
twelve: those twelve share a single route-text signature -- the same ten ``tag``, ``name``
and ``mechanism`` strings, verbatim -- supplied by ``uncommon_escapes`` as one taxonomy
template. Its module docstring says as much in prose. Nothing measured it, so nothing
could fail when a reader, or a generated report, treated twelve templated enumerations
as twelve independent ones.

This module measures it. :func:`universes_sharing_route_text` groups cancers by the exact
text of their enumerated routes, and :func:`escape_universes_that_duplicate_another`
returns the cancers whose route text is not their own. A test pins that set, so copying
the template into another cancer fails the build instead of passing silently.

**The set shrinks as the backlog is worked off, and the pin is how.** Report 473 replaced
leukaemia and multiple myeloma with hand-built universes and report 474 replaced oral SCC,
nasal carcinoma, pulmonary carcinoma and gastric/intestinal carcinoma; report 475 replaced the last six -- agasaca, CNS
tumour, hepatocellular carcinoma, insulinoma, pheochromocytoma and thyroid carcinoma. Each
time the pin failed, as designed, and was updated deliberately in the same commit. Twelve at
report 472; **none now**. The set is empty and a name reappearing in it would mean a universe
had been built by copying another. The module
keeps its report-472 name because a report records what was found when it was written.
Report 473 also broke the uniform count on purpose: leukaemia carries **eleven** routes
(two on the target axis) and myeloma **twelve** on **eleven** axes (a ``paraneoplastic``
axis the tumour-escape taxonomy lacked), so ``the_uniform_ten_still_holds`` is now False
and should stay that way.

What this does and does not establish
-------------------------------------
* It establishes that route *enumeration* for the templated cancers is shared, not
  per-cancer: their count of ten is a property of the taxonomy skeleton and carries no
  canine biology.
* It does **not** establish that their verdicts are shared. They are not, and
  :func:`verdicts_within_the_template` computes that: the twelve resolve to several
  distinct closure patterns, so the closure decision was taken per cancer against a
  common route list. Enumeration is templated; adjudication is not.
* It says nothing about whether ten axes is the right taxonomy. Completeness is claimed
  only against the named external taxonomy, per AGENTS.md invariant 7, and a template is
  a legitimate way to apply one. The defect repaired here is the silence, not the reuse.

Limitations
-----------
Signatures compare exact strings. Two universes that paraphrased the same template would
read as distinct, so this detector finds copying, not similarity. It inspects the first
registered program per cancer; cancers with several programs (lymphoma, urothelial) are
represented by their first, which is the one the registry lists first.

Reproducible example::

    >>> from canine_onc.escape.the_twelve_universes_are_one_template import (
    ...     route_text_census)
    >>> census = route_text_census()
    >>> census["cancers"], census["signatures"]
    (22, 22)
    >>> census["routes_from_a_duplicated_universe"]
    0
"""

from __future__ import annotations

from collections import Counter

from canine_onc.escape.registry import ESCAPE_REGISTRY, ledgers_for

__all__ = [
    "THE_CANCERS_THAT_CARRY_ONE_TEMPLATE",
    "escape_universes_that_duplicate_another",
    "route_text_census",
    "route_text_signatures",
    "the_twelve_universes_are_one_template",
    "universes_sharing_route_text",
    "verdicts_within_the_template",
]

#: The cancers whose escape universe is the shared taxonomy template rather than a
#: hand-built enumeration. Pinned by test, so a thirteenth copy fails the build.
#: Empty since report 475. Twelve at report 472; 473 replaced two, 474 four, 475 the last
#: six. A name reappearing here would mean a universe had been built by copying another.
THE_CANCERS_THAT_CARRY_ONE_TEMPLATE: frozenset[str] = frozenset()


def _signature(cancer: str) -> tuple[tuple[str, str, str], ...]:
    """The exact enumerated route text of ``cancer``, order-independent."""
    ledger = ledgers_for(cancer)[0]
    return tuple(
        sorted(
            (closure.route.tag, closure.route.name, closure.route.mechanism)
            for closure in ledger.closures
        )
    )


def route_text_signatures() -> dict[str, tuple[tuple[str, str, str], ...]]:
    """Map every registered cancer to the exact text of its enumerated routes."""
    return {cancer: _signature(cancer) for cancer in sorted(ESCAPE_REGISTRY)}


def universes_sharing_route_text() -> tuple[frozenset[str], ...]:
    """Groups of two or more cancers whose enumerated route text is identical."""
    grouped: dict[tuple[tuple[str, str, str], ...], list[str]] = {}
    for cancer, signature in route_text_signatures().items():
        grouped.setdefault(signature, []).append(cancer)
    return tuple(
        frozenset(cancers) for cancers in grouped.values() if len(cancers) > 1
    )


def escape_universes_that_duplicate_another() -> frozenset[str]:
    """Every cancer whose enumerated route text is not its own."""
    duplicated: set[str] = set()
    for group in universes_sharing_route_text():
        duplicated |= set(group)
    return frozenset(duplicated)


def verdicts_within_the_template() -> dict[str, object]:
    """Whether cancers sharing one route text also share one closure outcome.

    They do not, and that is the point: the template fixes what is asked of each
    cancer, not what is concluded about it.
    """
    patterns: Counter[tuple[str, ...]] = Counter()
    closed: list[str] = []
    for cancer in sorted(THE_CANCERS_THAT_CARRY_ONE_TEMPLATE):
        ledger = ledgers_for(cancer)[0]
        patterns[
            tuple(closure.status.name for closure in ledger.closures)
        ] += 1
        if ledger.is_closed():
            closed.append(cancer)
    return {
        "cancers": len(THE_CANCERS_THAT_CARRY_ONE_TEMPLATE),
        "distinct_verdict_patterns": len(patterns),
        "adjudication_is_per_cancer": len(patterns) > 1,
        "cancers_closing": tuple(closed),
    }


def route_text_census() -> dict[str, int]:
    """Counts behind the finding: how much distinct text the 220 routes carry."""
    signatures = route_text_signatures()
    names: set[str] = set()
    mechanisms: set[str] = set()
    routes = 0
    for signature in signatures.values():
        for _tag, name, mechanism in signature:
            names.add(name)
            mechanisms.add(mechanism)
            routes += 1
    duplicated = escape_universes_that_duplicate_another()
    template_names = {
        name
        for cancer in duplicated
        for _tag, name, _mechanism in signatures[cancer]
    }
    return {
        "cancers": len(signatures),
        "routes": routes,
        "signatures": len({tuple(s) for s in signatures.values()}),
        "distinct_route_names": len(names),
        "distinct_mechanisms": len(mechanisms),
        "cancers_with_a_duplicated_universe": len(duplicated),
        "routes_from_a_duplicated_universe": sum(
            len(signatures[cancer]) for cancer in duplicated
        ),
        "distinct_route_names_behind_the_template": len(template_names),
    }


def the_twelve_universes_are_one_template() -> dict[str, object]:
    """The finding, computed rather than asserted."""
    census = route_text_census()
    duplicated = escape_universes_that_duplicate_another()
    verdicts = verdicts_within_the_template()
    return {
        "the_uniform_ten_still_holds": census["routes"] == census["cancers"] * 10,
        "the_uniformity_is_partly_an_artefact": bool(duplicated),
        "cancers_carrying_the_template": tuple(sorted(duplicated)),
        # True since report 475. Every cancer's route text is its own; the four keys below
        # are about the template and are therefore now VACUOUS, which is why they read
        # False. A False there is the finding's resolution, not a regression: there is no
        # template left to be a single group, to be templated, or to adjudicate within.
        "no_universe_duplicates_another": not duplicated,
        "the_template_is_a_single_group": len(universes_sharing_route_text()) == 1,
        "enumeration_is_templated": census[
            "distinct_route_names_behind_the_template"
        ]
        == 10,
        "adjudication_is_not_templated": bool(verdicts["adjudication_is_per_cancer"]),
        "census": census,
        "verdicts": verdicts,
    }
