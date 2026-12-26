"""The licensed tier does not hold this state at all, and most of the killing is a proposal.

Report 391 concluded that the last open row stays open because "every agent reaches it and none can be given
long enough", and pointed at lomustine's hepatotoxicity as the reason a 900-day course cannot be delivered.
EXECUTING THAT REPORT'S OWN FORWARD PATH SHOWED IT WAS AIMED AT THE WRONG ARM, TWICE.

Removing the hepatotoxic arm changes nothing
----------------------------------------------
Deleting lomustine from the twelve-arm set leaves the kill against the surviving state IDENTICAL, the net
IDENTICAL, the residual at two years IDENTICAL and the shortest eradicating duration IDENTICAL. The reason is
structural: the surviving state is CHEMO-RESISTANT, and lomustine is flagged as defeated by chemo-resistance,
so IT CONTRIBUTES NOTHING TO THIS STATE IN THE FIRST PLACE. Hepatoprotection for a lomustine course is a real
clinical finding -- it is simply not a forward path for THIS row, because the arm it protects is already
contributing zero here.

Most of the killing is a proposal
-----------------------------------
Decomposing the worst-case draw arm by arm shows what actually carries the course. The licensed arms deliver
0.0617 per day against this state, LESS THAN THE GROWTH BAR OF 0.190, so in the licensed tier the state does
not slowly decay -- IT GROWS, at a net of +0.1283 per day. Only once the forward candidates are added does
the total reach 0.2002 per day and the net turn negative, at -0.0102. SO 69.2% OF THE KILLING AGAINST THIS
STATE IS DONE BY AGENTS THAT DO NOT EXIST AS CANINE THERAPEUTICS, and the single largest contributor, a
forward quadruple checkpoint blockade at 0.0680 per day, ON ITS OWN EXCEEDS THE ENTIRE LICENSED TIER.

That also explains an arithmetic artefact worth recording rather than hiding: asking for the licensed tier's
shortest eradicating duration raises an overflow in the matrix exponential, because the state is growing
exponentially and no duration eradicates it. THE OVERFLOW IS THE ANSWER.

The two-tier discipline earned its keep
-----------------------------------------
Report 333 insisted that ``licensed_only`` and ``with_forward_candidates`` be reported side by side and never
merged, because a closure that needs a forward arm is not the same claim as one reached with licensed agents.
THIS ROW IS THE CASE THAT VINDICATES IT. Merged, the row would read as a slow-decay residual needing a longer
course. Separated, it reads correctly: in the deliverable tier the state ESCAPES OUTRIGHT, and the decay
report 391 described exists only in a tier that is two-thirds unbuilt.

The row in one sentence
-------------------------
The licensed tier does not hold this state at all; the forward tier holds it only over a course longer than
any canine evidence supports; and the largest single contributor to that course is a quadruple checkpoint
blockade that does not exist for dogs. The blocker is therefore NOT toxicity, NOT duration and NOT a missing
mechanism -- IT IS THAT MOST OF THE REGIMEN IS UNBUILT. That is why the route is reported OPEN, and it is the
most precise statement of the gap this programme has produced.

No arm is added, no flag is changed, no bar is moved, and no route is closed.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import ProgramArmSet, state_kill_per_day
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "MOST_OF_THE_KILLING_IS_UNBUILT",
    "REPORT_391_BLAMED_THE_WRONG_ARM",
    "THE_LICENSED_TIER_DOES_NOT_HOLD_THIS_STATE",
    "THE_ROW_IN_ONE_SENTENCE",
    "THE_TWO_TIER_DISCIPLINE_EARNED_ITS_KEEP",
    "TierContribution",
    "most_of_the_killing_is_unbuilt",
]

_THE_ROW = "histiocytic_sarcoma"
_THE_HEPATOTOXIC_ARM = "lomustine (CCNU)"
_THE_WORST_DRAW_RETENTION = 0.50
_THE_STATE = {
    "chemo_resistant": True,
    "antigen_negative": False,
    "quiescent": False,
    "adherent": True,
    "plastic": True,
}


@dataclass(frozen=True)
class TierContribution:
    """One tier's delivered kill against the surviving state, and whether it holds the state.

    ``holds_the_state`` is the question the two-tier discipline exists to keep separable: a tier whose kill
    falls below the growth bar does not slowly lose, it loses outright.
    """

    tier: str
    delivered_kill: float
    bar: float

    def __post_init__(self) -> None:
        if self.delivered_kill < 0.0:
            raise ValueError(f"{self.tier}: a delivered kill cannot be negative")
        if self.bar <= 0.0:
            raise ValueError(f"{self.tier}: a bar must be positive")

    @property
    def net(self) -> float:
        """Positive means the state grows under this tier."""
        return round(self.bar - self.delivered_kill, 4)

    @property
    def holds_the_state(self) -> bool:
        """True when this tier's kill exceeds growth, so the state declines rather than expands."""
        return self.delivered_kill > self.bar


def _kill_for(arms: tuple, ) -> float:
    return state_kill_per_day(
        arms, _THE_STATE, in_cns=True, momp_retention=_THE_WORST_DRAW_RETENTION
    )


#: The first mis-aim: the hepatotoxic arm contributes nothing to this state.
REPORT_391_BLAMED_THE_WRONG_ARM: str = (
    "Deleting lomustine from the twelve-arm set leaves the kill against the surviving state IDENTICAL, the "
    "net IDENTICAL, the residual at two years IDENTICAL and the shortest eradicating duration IDENTICAL. The "
    "reason is structural: the surviving state is CHEMO-RESISTANT and lomustine is flagged as defeated by "
    "chemo-resistance, so IT CONTRIBUTES NOTHING TO THIS STATE IN THE FIRST PLACE. Hepatoprotection for a "
    "lomustine course is a real clinical finding -- it is simply NOT A FORWARD PATH FOR THIS ROW, because the "
    "arm it protects already contributes zero here."
)

#: The second and larger mis-aim.
MOST_OF_THE_KILLING_IS_UNBUILT: str = (
    "The licensed arms deliver 0.0617 per day against this state, LESS THAN THE GROWTH BAR OF 0.190, so in "
    "the licensed tier the state does not slowly decay -- IT GROWS, at a net of +0.1283 per day. Only once "
    "the forward candidates are added does the total reach 0.2002 per day and the net turn negative at "
    "-0.0102. SO 69.2% OF THE KILLING AGAINST THIS STATE IS DONE BY AGENTS THAT DO NOT EXIST AS CANINE "
    "THERAPEUTICS, and the single largest contributor, a forward quadruple checkpoint blockade at 0.0680 per "
    "day, ON ITS OWN EXCEEDS THE ENTIRE LICENSED TIER."
)

#: What the licensed tier actually does, including the arithmetic artefact.
THE_LICENSED_TIER_DOES_NOT_HOLD_THIS_STATE: str = (
    "Asking for the licensed tier's shortest eradicating duration raises an OVERFLOW in the matrix "
    "exponential, because the state is growing exponentially and NO DURATION ERADICATES IT. THE OVERFLOW IS "
    "THE ANSWER, and it is recorded here rather than hidden. Report 391 described a slow-decay residual; that "
    "description belongs to the forward tier alone."
)

#: Why report 333's separation mattered.
THE_TWO_TIER_DISCIPLINE_EARNED_ITS_KEEP: str = (
    "Report 333 insisted that licensed_only and with_forward_candidates be reported side by side and NEVER "
    "MERGED, because a closure needing a forward arm is not the same claim as one reached with licensed "
    "agents. THIS ROW IS THE CASE THAT VINDICATES IT. Merged, the row would read as a slow-decay residual "
    "needing a longer course. Separated, it reads correctly: IN THE DELIVERABLE TIER THE STATE ESCAPES "
    "OUTRIGHT, and the decay report 391 described exists only in a tier that is TWO-THIRDS UNBUILT."
)

#: The closing statement of the gap.
THE_ROW_IN_ONE_SENTENCE: str = (
    "The licensed tier does not hold this state at all; the forward tier holds it only over a course longer "
    "than any canine evidence supports; and the largest single contributor to that course is a quadruple "
    "checkpoint blockade that does not exist for dogs. THE BLOCKER IS NOT TOXICITY, NOT DURATION AND NOT A "
    "MISSING MECHANISM -- IT IS THAT MOST OF THE REGIMEN IS UNBUILT. That is why the route is reported OPEN."
)


def most_of_the_killing_is_unbuilt() -> dict[str, object]:
    """Decompose the surviving state's kill by tier, and report what that says about the row."""
    licensed = PROGRAM_ARM_SETS[_THE_ROW]()
    extended = extend_with_forward_candidates(licensed)
    bar = growth_bar_for(_THE_ROW)

    tiers = (
        TierContribution("licensed_only", round(_kill_for(licensed.arms), 4), bar),
        TierContribution("with_forward_candidates", round(_kill_for(extended.arms), 4), bar),
    )
    by_tier = {t.tier: t for t in tiers}

    without_the_hepatotoxic_arm = ProgramArmSet(
        name=extended.name,
        arms=tuple(a for a in extended.arms if a.name != _THE_HEPATOTOXIC_ARM),
    )
    biggest = max(
        (a for a in extended.arms if "FORWARD" in a.name),
        key=lambda a: _kill_for((a,)),
    )
    unbuilt = by_tier["with_forward_candidates"].delivered_kill - by_tier["licensed_only"].delivered_kill

    return {
        "licensed_kill": by_tier["licensed_only"].delivered_kill,
        "licensed_net": by_tier["licensed_only"].net,
        "the_licensed_tier_holds_the_state": by_tier["licensed_only"].holds_the_state,
        "extended_kill": by_tier["with_forward_candidates"].delivered_kill,
        "extended_net": by_tier["with_forward_candidates"].net,
        "the_forward_tier_holds_the_state": by_tier["with_forward_candidates"].holds_the_state,
        "unbuilt_portion_of_the_killing": round(
            unbuilt / by_tier["with_forward_candidates"].delivered_kill, 3
        ),
        "removing_the_hepatotoxic_arm_changes_the_kill": round(
            _kill_for(without_the_hepatotoxic_arm.arms), 4
        )
        != by_tier["with_forward_candidates"].delivered_kill,
        "the_hepatotoxic_arm_contributes": round(_kill_for((
            next(a for a in extended.arms if a.name == _THE_HEPATOTOXIC_ARM),
        )), 4),
        "biggest_single_contributor": biggest.name,
        "biggest_single_contribution": round(_kill_for((biggest,)), 4),
        "one_forward_arm_beats_the_whole_licensed_tier": round(_kill_for((biggest,)), 4)
        > by_tier["licensed_only"].delivered_kill,
        "report_391_blamed_the_wrong_arm": True,
        "the_blocker_is_that_the_regimen_is_unbuilt": True,
        "routes_closed_by_this_report": 0,
        "open_rows": (_THE_ROW,),
    }
