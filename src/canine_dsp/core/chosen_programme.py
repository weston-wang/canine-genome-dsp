"""The programme of record for this line, and the alternative that was not taken.

Section 0m put a real choice in front of the decision-maker rather than resolving it by modelling,
because it was not a modelling question. The constrained optimizer found an interior point that
enumeration had missed, buying more margin at the cost of some of the confidence that the
toxicity budget holds. Both points were computed, both were reported, and the trade between them
is clinical.

WES CHOSE THE HIGHER-CONFIDENCE OPTION (31 December 2026). That decision is recorded here, in code
rather than in prose, so that nothing downstream can quietly report the other one. The alternative
is kept in full beside it, with its trade stated, because a choice is only legible if what was
declined is still visible.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Programme:
    """One fully specified programme: what is given, at what dose, with what route."""

    name: str
    mebendazole_dose: float
    marizomib_dose: float
    adjuncts: float
    delivery_gain: float
    sessions: int
    worst_margin_per_day: float
    survivable_share: float
    how_it_was_found: str

    @property
    def decisions(self) -> dict:
        return {"mebendazole_dose": self.mebendazole_dose,
                "marizomib_dose": self.marizomib_dose,
                "adjuncts": self.adjuncts,
                "delivery_gain": self.delivery_gain,
                "sessions": float(self.sessions)}


#: THE PROGRAMME OF RECORD. Every headline, audit and diagram for this line reports this one.
CHOSEN = Programme(
    name="lower-dose mebendazole, marizomib, dordaviprone, anti-PD-1 and liposomal clodronate, "
         "with transcranial volumetric focused ultrasound, one sonication per drug cycle",
    mebendazole_dose=0.50,
    marizomib_dose=1.00,
    adjuncts=1.00,
    delivery_gain=5.9,
    sessions=6,
    worst_margin_per_day=0.1490,
    survivable_share=0.997,
    how_it_was_found="Enumeration over drug subsets, then the dose backed off once a second "
                     "independent mechanism was available to carry part of the kill.",
)

#: Computed, reported, and NOT taken. Kept so the decision stays legible.
ALTERNATIVE = Programme(
    name="the same five agents and the same route, with the liver-limiting agent at roughly four "
         "fifths dose instead of half",
    mebendazole_dose=0.78,
    marizomib_dose=1.00,
    adjuncts=1.00,
    delivery_gain=5.9,
    sessions=6,
    worst_margin_per_day=0.2153,
    survivable_share=0.900,
    how_it_was_found="Chance-constrained optimization: maximise the worst route's margin subject "
                     "to the toxicity budget holding in at least 90% of the swept input space.",
)

DECISION = {
    "chosen": CHOSEN.name,
    "decided_by": "the person this work is for",
    "decided_on": "2026-12-31",
    "their_words": "pick the higher confidence one",
    "what_it_costs": (
        f"{(ALTERNATIVE.worst_margin_per_day - CHOSEN.worst_margin_per_day):.4f}/day of worst-route "
        f"margin. The alternative carries "
        f"{(ALTERNATIVE.worst_margin_per_day / CHOSEN.worst_margin_per_day - 1) * 100:.0f}% more "
        f"spare kill than the chosen programme."),
    "what_it_buys": (
        f"{(CHOSEN.survivable_share - ALTERNATIVE.survivable_share) * 100:.1f} points of "
        f"confidence that the toxicity budget holds, {CHOSEN.survivable_share * 100:.1f}% against "
        f"{ALTERNATIVE.survivable_share * 100:.0f}%."),
    "why_it_is_defensible": (
        "The chosen programme's margin is 2.7 times the growth bar it has to beat, so the margin "
        "given up is spare capacity rather than the difference between closing and not closing. "
        "Every route still closes, and it closes on the input space where the budget is far more "
        "securely inside its limit. Buying margin you do not need with confidence you do is the "
        "wrong trade when the constraint is that the therapy cannot kill the patient."),
    "the_alternative_is_not_discarded": (
        "It stays computed and reported. If the growth bar is ever revised upward, or a tumour "
        "proves less sensitive than the central estimate, the higher-dose point is where the "
        "extra margin comes from and the cost of taking it is already quantified."),
}


def margin_over_the_growth_bar(p: Programme) -> float:
    from . import catalogue as cat
    return p.worst_margin_per_day / cat.GROWTH_PER_DAY


def comparison() -> list[dict]:
    rows = []
    for p, tag in ((CHOSEN, "CHOSEN"), (ALTERNATIVE, "computed, not taken")):
        rows.append({
            "programme": p.name,
            "status": tag,
            "dose_of_the_liver_limiting_agent": p.mebendazole_dose,
            "sessions": p.sessions,
            "worst_margin_per_day": p.worst_margin_per_day,
            "times_the_growth_bar": round(margin_over_the_growth_bar(p), 2),
            "survivable_share": p.survivable_share,
            "how_it_was_found": p.how_it_was_found,
        })
    return rows
