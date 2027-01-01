"""EVERY VERSION OF THE CNS TREATMENT THIS BRANCH HAS HELD, SIDE BY SIDE, FROM THE COMMITS.

Wes, 2027-01-01: "Compare all versions of the treatments and make sure this is really the best." The
instruction behind it matters more than the table: DO NOT REPORT A VERSION AS BEST BECAUSE IT IS THE
LATEST. So each version is scored on the two things a later version could have lost -- how robustly it
closed the CNS rows, and what it charged in treatment death -- and both questions are answered against
the commits rather than against the current record's memory of them.

THE TWO HONEST ANSWERS, BOTH OF WHICH COUNT AGAINST A SIMPLE STORY OF PROGRESS:
  NO SUPERSEDED VERSION CLOSED THE CNS ROWS MORE ROBUSTLY. The October version reported the largest
  margins this line has ever held, +0.59 and +0.61 per day, and they were margins: statements that
  the treatment out-paced growth WHILE GIVEN, on a kill rate of 1.17/day derived by reading a total
  plasma peak as free brain drug. Corrected against its own source that rate is 0.063/day. Nothing
  before 31 December computed a share of a joint space at all, so there is no earlier robustness
  figure to beat -- which is itself the finding.
  ONE SUPERSEDED VERSION DID CHARGE LESS DEATH, AND IT HAD NOT EARNED IT. On 31 December the ledger
  read 0.2445 against today's 0.2723, about a tenth lower, because the craniotomy carried a
  conditioning range of 0.5 to 1.0 -- a halving for an otherwise-healthy dog with no published
  stratification behind it. It was withdrawn as a discount rather than superseded by a better model.
  A LOWER CHARGE OBTAINED BY DISCOUNTING IS NOT A LOWER CHARGE.

AND THE BEST VERSION IS NOT THE ONE ON RECORD EITHER, which is the part that answers his question
rather than defending the branch: the same programme at 2.5 Gy per fraction scores higher than the
ten-fraction course of record on net survival, at every reading of the late ceiling and at both ends
of the late transfer. It is tonight's work and is NOT yet the recorded programme, because adopting it
re-scores every row that reads COURSE_OF_RECORD and that is a deliberate change rather than a
bundled one.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Version:
    """One version of the CNS treatment, as the commits hold it."""

    commit: str
    when: str
    agents: str
    evidence_class: str
    field_and_dose: str
    window: str
    #: Median treatment death at one year, computed by running THAT COMMIT'S OWN net_survival in a
    #: worktree at that commit, not by re-deriving it from the current module.
    treatment_death: float | None
    brain_tissue: str
    fluid_inside_the_skull: str
    spine: str
    why_it_was_superseded: str
    outside_the_skull: str = ""
    notes: tuple[str, ...] = field(default_factory=tuple)


VERSIONS = (
    Version(
        commit="63151e4", when="1 October 2026",
        agents="systemic agents only; local delivery plus continuous dosing considered and not given",
        evidence_class="margins: kill rate against growth rate, while dosing",
        field_and_dose="no radiation field in the arithmetic",
        window="continuous dosing assumed",
        treatment_death=None,
        brain_tissue="OPEN, -0.0491/day", fluid_inside_the_skull="OPEN, -0.0360/day",
        spine="not a compartment in the model",
        why_it_was_superseded="not superseded: it is the honest starting point, and it says the brain "
                              "does not close on systemic drugs, which is still true.",
        outside_the_skull="0 of 10 routes closed"),
    Version(
        commit="06667f7", when="2 October 2026",
        agents="paxalisib, a sagopilone-class agent, RGN3067; no implant, no catheter, no sonication",
        evidence_class="margins, on a DERIVED 1.17/day cytotoxic rate",
        field_and_dose="none",
        window="continuous",
        treatment_death=None,
        brain_tissue="CLOSED, +0.59/day", fluid_inside_the_skull="CLOSED, +0.61/day",
        spine="not a compartment in the model",
        why_it_was_superseded="CORRECTED on 30 December by reading the source in full: the 1.17/day "
                              "read a 20 uM TOTAL plasma peak as free brain drug at 97.4-98.2% "
                              "binding, against a 616 nM IC50 from a 144-hour assay. The real figure "
                              "is 0.063/day, eighteen-fold lower. Twelve of its sixteen closures were "
                              "also STRUCTURAL -- the escape cannot apply to the drug -- rather than "
                              "the drug removing cells.",
        outside_the_skull="all 16 routes reported closed",
        notes=("This is the version Wes remembers as the one that closed everything, and it is the "
               "one whose central figure its own source does not support. Saying so is not the same "
               "as saying the work was wasted: the delivery insight in it is what the line still "
               "runs on.",)),
    Version(
        commit="fb154e9", when="30 December 2026",
        agents="mebendazole, a pulsed proteasome inhibitor, focused ultrasound at gain 4.95",
        evidence_class="margins, on measured canine spinal-fluid levels and a canine glioma potency",
        field_and_dose="no field; the ultrasound route instead",
        window="278 days, the longest documented in this disease at this site in a dog",
        treatment_death=None,
        brain_tissue="CLOSED, +0.1490/day", fluid_inside_the_skull="CLOSED, +0.1664/day",
        spine="not yet a compartment",
        why_it_was_superseded="three separate corrections: the proteasome recovery half-life read "
                              "from its own source (030c184), the beam's tissue gain wrongly applied "
                              "in the fluid (db3c418), and finally the gain credited every day for a "
                              "route paid six times (565a6a3).",
        outside_the_skull="all but one route closed"),
    Version(
        commit="3caa43a", when="31 December 2026, 02:21",
        agents="as above, with treatment mortality scored for the first time on this line",
        evidence_class="margins, plus a net-survival comparison",
        field_and_dose="10 x 4 Gy appears in the harm ledger and contributes ZERO to the kill",
        window="278 days",
        treatment_death=0.2445,
        brain_tissue="CLOSED on a margin", fluid_inside_the_skull="CLOSED on a margin",
        spine="not yet a compartment",
        why_it_was_superseded="the craniotomy's conditioning range of 0.5 to 1.0 was WITHDRAWN: there "
                              "is no published stratification in that cohort from which an "
                              "otherwise-healthy rate could be derived, so halving it was a discount "
                              "and not a derivation. THIS IS THE LOWEST TREATMENT DEATH THE BRANCH "
                              "HAS EVER HELD AND IT IS LOWER FOR THAT REASON ALONE.",
        outside_the_skull="unchanged"),
    Version(
        commit="565a6a3", when="31 December 2026, 23:23",
        agents="mebendazole and the proteasome inhibitor, delivery credit confined to what it buys",
        evidence_class="reaching zero, on cells-lost readouts per term",
        field_and_dose="still no field in the kill arithmetic",
        window="278 days",
        treatment_death=0.3028,
        brain_tissue="NOT HELD, -0.0076/day", fluid_inside_the_skull="+0.0688 against 0.0745 needed",
        spine="not yet a compartment",
        why_it_was_superseded="nothing was wrong with it: it is the low point of the record and the "
                              "most honest version before the field was credited. It was superseded "
                              "by FINDING THE RADIATION COURSE THE PROGRAMME ALREADY PAID FOR.",
        outside_the_skull="0 reach zero, 34 open"),
    Version(
        commit="f620be1", when="31 December 2026, 23:50",
        agents="operation, 10 x 4 Gy to the bed, 5-10 whole-brain sessions, spine, tablets at 100 mg/kg",
        evidence_class="reaching zero; the field's kill is a CLASS radiosensitivity prior, swept",
        field_and_dose="bed 10 x 4 Gy; whole brain 20-40 Gy; spine 10 x 4 Gy",
        window="278 days for the tablets, 12 days for the course",
        treatment_death=0.3028,
        brain_tissue="reaches zero; clears 10.0 logs against 6.5 needed",
        fluid_inside_the_skull="reaches zero on 10 whole-brain sessions, open between 5.3 and 8 logs "
                               "on 6",
        spine="reaches zero when nothing is visible",
        why_it_was_superseded="not in substance. The sonication sessions and the barrier opening were "
                              "then dropped for buying no kill, which took the death charge from "
                              "0.3028 to 0.2723 at unchanged depth -- a real improvement, and the "
                              "only one in this table that lowers mortality without discounting "
                              "anything.",
        outside_the_skull="5 of 8 places in hand"),
    Version(
        commit="ae2b271", when="1 January 2027, 04:25",
        agents="as above without the sonication sessions or the barrier opening",
        evidence_class="reaching zero; forward rows on derived rather than swept readings",
        field_and_dose="bed 10 x 4 Gy, whole brain and spine sharing the sessions; 16 episodes",
        window="278 days, reported at half and double",
        treatment_death=0.2723,
        brain_tissue="reaches zero, 0.739 of the class prior",
        fluid_inside_the_skull="0.54 of the joint space once the frozen bracket was fixed",
        spine="reaches zero when nothing is visible",
        why_it_was_superseded="the death charge was reported as a pass against standard care rather "
                              "than decomposed, and the late brain injury it loads was charged at "
                              "zero because the ledger has no row for it.",
        outside_the_skull="5 in hand, 3 forward"),
    Version(
        commit="fa89518", when="1 January 2027, 05:29",
        agents="as above; the operation scored in and out rather than assumed",
        evidence_class="reaching zero, with the late-effect ceiling enforced in biologically "
                       "effective dose",
        field_and_dose="the fractionation SOLVED rather than inherited: 2.5 Gy per fraction at the "
                       "bed's own late ceiling, 28 episodes",
        window="278 days, at half, at and double, on every CNS row separately",
        treatment_death=0.2723,
        brain_tissue="0.905 of the joint space",
        fluid_inside_the_skull="0.879 with nothing visible, 0.606 with deposits visible",
        spine="0.925 and 0.792",
        why_it_was_superseded="current.",
        outside_the_skull="5 in hand, 3 forward; unchanged by anything in the CNS work"),
)


def the_comparison() -> dict:
    """The two questions Wes asked, answered from the table rather than from the order of the rows."""
    charged = [v for v in VERSIONS if v.treatment_death is not None]
    lowest = min(charged, key=lambda v: v.treatment_death)
    current = VERSIONS[-1]
    return {
        "versions_held": len(VERSIONS),
        "versions_that_charged_any_treatment_death": len(charged),
        "versions_with_no_mortality_term_at_all": len(VERSIONS) - len(charged),
        "lowest_treatment_death_ever_held": {
            "commit": lowest.commit, "when": lowest.when, "charge": lowest.treatment_death},
        "did_any_superseded_version_close_the_cns_more_robustly": (
            "NO, and not because the later ones are later. Robustness in the sense this line now "
            "uses it -- the share of a joint space in which a row reaches zero -- was not computed "
            "anywhere before 31 December, so the earlier versions have no robustness figure to "
            "compare. What they have are MARGINS, and the largest of them, October's +0.59 and "
            "+0.61 per day, rests on a kill rate eighteen times too high by its own source's "
            "numbers. A margin is also a different claim: it says the treatment out-paces growth "
            "while it is given, which Wes ruled is not a closure."),
        "did_any_superseded_version_charge_less_death": (
            f"YES, ONE: {lowest.commit} on {lowest.when} charged {lowest.treatment_death} against "
            f"{current.treatment_death} now, about a tenth less. The whole difference is the "
            f"craniotomy's conditioning range of 0.5 to 1.0, a halving for an otherwise-healthy dog "
            f"with no published stratification behind it. It was withdrawn as a discount. THE ONLY "
            f"REAL REDUCTION IN THIS TABLE is 0.3028 to 0.2723, from dropping the sonication "
            f"sessions and the barrier opening because they bought no kill, at unchanged depth."),
        "is_the_current_version_the_best": (
            "ON THE RECORDED PROGRAMME, yes: it is the only version that reaches zero rather than "
            "out-pacing growth, the only one that charges every procedure it gives, and the only one "
            "with a robustness figure per row. BUT THE BEST VERSION IS NOT THE RECORDED ONE. The "
            "same programme at 2.5 Gy per fraction scores 0.570 on net survival against 0.537 for "
            "the ten-fraction course, at every reading of the late ceiling and at both ends of the "
            "late transfer, and it carries twelve more anaesthetic episodes while doing so. That is "
            "tonight's arithmetic and is not yet the recorded programme, because adopting it "
            "re-scores every row that reads the course of record."),
        "what_the_october_version_still_contributes": (
            "The delivery insight. Its central kill rate does not survive its source, and twelve of "
            "its sixteen closures were structural, but the thing it found -- that this line is "
            "limited by where a drug can be put rather than by which drug it is -- is what the "
            "current version runs on, now in the form of a radiation field with an address rather "
            "than a molecule that crosses. Wes remembered that correctly."),
    }
