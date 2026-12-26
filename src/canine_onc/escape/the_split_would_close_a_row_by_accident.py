"""Report 375 recommended a registry split. Performing it naively closes the last open row on a fallback.

Report 375 found two independent derivational defects in the histiocytic sarcoma growth bar, both in the
source abstract, and concluded that THE FIX IS A SPLIT, NOT A NUMBER: one registry key is carrying two
diseases, a CD11d+ haemophagocytic disease of macrophage origin and a CD18+ conventional disease of
interstitial dendritic cell origin. It STATED AND SPECIFIED that split WITHOUT PERFORMING IT. This report
discharges that commitment by COMPUTING WHAT THE SPLIT WOULD PRODUCE -- and the answer is that PERFORMING
IT NAIVELY WOULD CLOSE THE PROGRAMME'S LAST OPEN ROW WITH NO EVIDENCE AT ALL.

The mechanism, which is a property of the code and not of the biology
----------------------------------------------------------------------
``growth_bar_for`` resolves a disease against ``per_disease_bars_19``, then against report 348's bounded
bars, and FAILING BOTH RETURNS THE PACKAGE DEFAULT. Its own docstring is explicit that passing an unknown
disease "keeps the global default rather than inventing a bar". That is the right behaviour for a key
whose bar has never been derived. IT IS THE WRONG BEHAVIOUR FOR A KEY CREATED BY SPLITTING ONE THAT HAD A
DERIVED BAR, because the new key inherits the default SILENTLY while looking exactly like a decided row.

Report 377 established why the conventional entity cannot simply be given its own derived bar. Inverting a
survival median returns NET progression, growth minus delivered kill, so a cohort on effective therapy
yields A FLOOR UNDER GROWTH AND NO CEILING. Every conventional-histiocytic-sarcoma cohort in hand is
actively and effectively treated, so THE CONVENTIONAL LITERATURE CONTAINS NO COHORT FROM WHICH A GROWTH
CEILING CAN BE READ. The split therefore produces one key with a derived bar and one key with NO
DERIVABLE BAR WHATEVER.

What the arithmetic then does
-------------------------------
The haemophagocytic key keeps the bar derived from its own entity, and report 378 already showed the
fastest systemic arm in the extended programme falls short of it while the only supra-bar arm is a
localised beam. THAT ROW STAYS OPEN.

The conventional key, having no entry in either table, receives the package default -- and the fastest
systemic arm CLEARS THAT DEFAULT COMFORTABLY. So a split performed as a registry edit alone would report
the conventional entity as a row whose growth is out-killed, ON THE STRENGTH OF A FALLBACK CONSTANT THAT
ENCODES NO OBSERVATION OF THAT DISEASE. The programme's last open row would close because a dictionary
lookup missed, which is EXACTLY THE SILENT PROMOTION INVARIANT 7 REFUSES.

The correct consequence of the split is TWO OPEN ROWS
------------------------------------------------------
A bar is a CEILING REQUIREMENT, and closure requires bar-meeting evidence. A key for which NO CEILING CAN
BE DERIVED has no bar to meet, so its routes CANNOT BE CLOSED -- not because the disease is known to be
fast, but because nothing in hand bounds it. Under invariant 7 that is reported OPEN. So the split, done
honestly, takes the programme from ONE open histiocytic row to TWO, and report 375's recommendation
IMPROVES THE ENTITY ACCOUNTING WHILE MAKING THE VERDICT TABLE WORSE.

That is the finding, and it is why this report performs the COMPUTATION and not the registry edit. A
split is warranted on entity grounds and must not be shipped until the conventional key has either a
derived ceiling or an explicit undecidable marker that the closure machinery honours. Naming the trap is
the deliverable; walking into it is not.

No bar is changed, no verdict is flipped, and no route is closed.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.the_only_supra_bar_arm_cannot_follow_the_tumour import ArmAgainstTheBar
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "A_FALLBACK_CONSTANT_IS_NOT_AN_OBSERVATION",
    "THE_CORRECT_CONSEQUENCE_IS_TWO_OPEN_ROWS",
    "THE_SPLIT_ROWS",
    "WHY_THE_CONVENTIONAL_KEY_CANNOT_BE_GIVEN_A_BAR",
    "HistiocyticSplitRow",
    "the_split_would_close_a_row_by_accident",
]

#: The registry key that currently carries both entities.
_JOINT_KEY = "histiocytic_sarcoma"

#: A key the registry does not hold, used to read what a newly split key would be handed.
_A_KEY_THE_REGISTRY_DOES_NOT_HOLD = "histiocytic_sarcoma_conventional_probe"


@dataclass(frozen=True)
class HistiocyticSplitRow:
    """One entity the split would create, and the bar the resolver would hand it.

    ``bar_is_an_observation`` is the whole point: a row can carry a numerically sensible bar that encodes
    no measurement of its own disease, and such a row must not be allowed to decide anything.
    """

    entity: str
    marker: str
    bar: float
    bar_is_an_observation: bool
    basis: str

    def __post_init__(self) -> None:
        if self.bar <= 0.0:
            raise ValueError(f"{self.entity}: a growth bar must be positive")
        if not self.marker.strip() or not self.basis.strip():
            raise ValueError(f"{self.entity}: a split row needs a marker and a basis")

    def fastest_systemic_arm(self) -> float:
        """The fastest arm in the extended programme that is not geometrically restricted.

        The geometry predicate and the localised-arm name belong to report 378's ``ArmAgainstTheBar``,
        so they are REUSED HERE RATHER THAN RESTATED: AGENTS.md requires one owner per quantity, and a
        second private copy of that string is exactly the collision the constant census catches.
        """
        arms = extend_with_forward_candidates(PROGRAM_ARM_SETS[_JOINT_KEY]())
        graded = tuple(
            ArmAgainstTheBar(name=a.name, kill_per_day=a.kill_per_day, bar=self.bar)
            for a in arms.arms
        )
        return max(a.kill_per_day for a in graded if a.can_follow_the_tumour)

    @property
    def a_systemic_arm_clears_this_bar(self) -> bool:
        """Whether the programme's fastest systemic arm out-kills this row's bar."""
        return self.fastest_systemic_arm() > self.bar

    @property
    def closure_would_rest_on_a_fallback(self) -> bool:
        """The trap: the bar is cleared AND the bar encodes no observation of this disease."""
        return self.a_systemic_arm_clears_this_bar and not self.bar_is_an_observation


def _split_rows() -> tuple[HistiocyticSplitRow, ...]:
    """Build the two rows by asking the resolver, rather than by transcribing numbers."""
    return (
        HistiocyticSplitRow(
            entity="haemophagocytic histiocytic sarcoma",
            marker="CD11d+",
            bar=growth_bar_for(_JOINT_KEY),
            bar_is_an_observation=True,
            basis=(
                "report 348 derived this bar by inverting the burden relation on the ONLY canine "
                "histiocytic cohort whose therapy its own authors found ineffective, and report 375 "
                "established that THAT COHORT IS THIS ENTITY -- a CD11d+ disease of macrophage origin "
                "in spleen with or without bone marrow"
            ),
        ),
        HistiocyticSplitRow(
            entity="conventional histiocytic sarcoma",
            marker="CD18+",
            bar=growth_bar_for(_A_KEY_THE_REGISTRY_DOES_NOT_HOLD),
            bar_is_an_observation=False,
            basis=(
                "NO DERIVED BAR EXISTS FOR THIS ENTITY. Report 377 established that inverting a "
                "survival median returns NET progression, so an effectively treated cohort yields a "
                "FLOOR UNDER GROWTH AND NO CEILING, and every conventional cohort in hand is "
                "effectively treated. The value here is THE PACKAGE DEFAULT RETURNED BY A MISSED "
                "LOOKUP, and it encodes no observation of this disease"
            ),
        ),
    )


#: The two rows a registry split would create.
THE_SPLIT_ROWS: tuple[HistiocyticSplitRow, ...] = _split_rows()

#: Why the second row cannot simply be given a bar of its own.
WHY_THE_CONVENTIONAL_KEY_CANNOT_BE_GIVEN_A_BAR: str = (
    "Report 377 established that inverting a survival median returns NET PROGRESSION, growth minus "
    "delivered kill, so a cohort on effective therapy yields A FLOOR UNDER GROWTH AND NO CEILING. Every "
    "conventional-histiocytic-sarcoma cohort in hand is actively and effectively treated, so THE "
    "CONVENTIONAL LITERATURE CONTAINS NO COHORT FROM WHICH A GROWTH CEILING CAN BE READ. The split "
    "therefore produces one key with a derived bar and one key with NO DERIVABLE BAR WHATEVER."
)

#: The trap, stated as the code property it is.
A_FALLBACK_CONSTANT_IS_NOT_AN_OBSERVATION: str = (
    "growth_bar_for resolves a disease against per_disease_bars_19, then against report 348's bounded "
    "bars, and FAILING BOTH RETURNS THE PACKAGE DEFAULT; its own docstring is explicit that an unknown "
    "disease 'keeps the global default rather than inventing a bar'. That is right for a key whose bar "
    "was never derived and WRONG FOR A KEY CREATED BY SPLITTING ONE THAT HAD A DERIVED BAR, because the "
    "new key inherits the default SILENTLY while looking exactly like a decided row. A split performed as "
    "a registry edit alone would report the conventional entity as a row whose growth is out-killed, ON "
    "THE STRENGTH OF A FALLBACK CONSTANT THAT ENCODES NO OBSERVATION OF THAT DISEASE: the programme's "
    "last open row would close BECAUSE A DICTIONARY LOOKUP MISSED, which is EXACTLY THE SILENT PROMOTION "
    "INVARIANT 7 REFUSES."
)

#: What the split actually costs, done honestly.
THE_CORRECT_CONSEQUENCE_IS_TWO_OPEN_ROWS: str = (
    "A bar is a CEILING REQUIREMENT and closure requires bar-meeting evidence, so a key for which NO "
    "CEILING CAN BE DERIVED has no bar to meet and its routes CANNOT BE CLOSED -- not because the disease "
    "is known to be fast, but because NOTHING IN HAND BOUNDS IT -- and under invariant 7 that is reported "
    "OPEN. So the split, done honestly, takes the programme from ONE open histiocytic row to TWO, and "
    "report 375's recommendation IMPROVES THE ENTITY ACCOUNTING WHILE MAKING THE VERDICT TABLE WORSE. "
    "That is why this report performs THE COMPUTATION AND NOT THE REGISTRY EDIT: the split is warranted "
    "on entity grounds and must not be shipped until the conventional key has either a derived ceiling or "
    "an explicit undecidable marker that the closure machinery honours. NAMING THE TRAP IS THE "
    "DELIVERABLE; WALKING INTO IT IS NOT."
)


def the_split_would_close_a_row_by_accident() -> dict[str, object]:
    """Compute the split's consequence, and report that one row would close on a fallback."""
    rows = THE_SPLIT_ROWS
    haemophagocytic, conventional = rows
    systemic = haemophagocytic.fastest_systemic_arm()
    return {
        "rows_the_split_would_create": len(rows),
        "markers": tuple(r.marker for r in rows),
        "derived_bar": haemophagocytic.bar,
        "bar_handed_to_the_new_key": conventional.bar,
        "the_new_key_bar_is_an_observation": conventional.bar_is_an_observation,
        "fastest_systemic_arm": systemic,
        "haemophagocytic_row_stays_open": not haemophagocytic.a_systemic_arm_clears_this_bar,
        "conventional_row_would_report_closed": conventional.a_systemic_arm_clears_this_bar,
        "that_closure_would_rest_on_a_fallback": conventional.closure_would_rest_on_a_fallback,
        "margin_the_fallback_would_grant": round(systemic - conventional.bar, 4),
        "shortfall_against_the_derived_bar": round(haemophagocytic.bar - systemic, 4),
        "honest_consequence_is_open_rows": 2,
        "the_registry_was_edited": False,
        "routes_closed_by_this_report": 0,
    }
