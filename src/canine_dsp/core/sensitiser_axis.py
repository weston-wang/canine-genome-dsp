"""An agent whose value is MULTIPLYING another agent's kill, which this model could not score.

WHY THIS MODULE EXISTS
Asked directly whether anything that makes the disease more susceptible to a therapy is considered
as an axis. The census says: in one direction only. An agent contributes `potency * access * duty`
and those contributions are SUMMED across agents. Exactly one place lets one agent change another's
potency -- `mgmt_escape` line 279, which rebuilds an agent as `potency / fold_resistance`. It
DIVIDES. Nothing anywhere multiplies.

*** SO A SENSITISER ADDED TO THE CATALOGUE WOULD CARRY ITS TOXICITY AND CONTRIBUTE A KILL OF ZERO,
AND ANY SELECTION MADE ON MARGIN WOULD DISCARD IT. That is the defect this project's own rules name
-- a modality that disappears from the arithmetic while its harm is still charged biases every
verdict against closing -- and it applied to a whole CLASS of agents rather than to one omission. ***

THE CLASS IS NOT HYPOTHETICAL HERE. O6-benzylguanine is already in `toxicity.PROFILES` carrying
MARROW 0.85, and it has no kill of its own whatsoever: its entire value is that lomustine works
after it. In canine lines its effect is a fold change in IC50 and not a rate (mgmt_escape.FOLD
sources: CL-1 >50 uM -> 11.5 uM, at least 4.3x). THE HARM WAS ALREADY BEING CHARGED WHILE THE
BENEFIT HAD NOWHERE TO GO.

WHAT THIS MODULE DOES NOT DO
It does not hand the axis a number. A fold is admitted only with the tissue it was measured in and
the agent it was measured on, and `selectivity` is PRICED rather than vetoed (Rule P: a boolean
standing where the model computes a price is how a screen outlives its argument). A sensitiser that
raises the partner's effect on NORMAL tissue too is not refused -- it is charged on the axis its
partner already loads, which is usually what kills it.
"""
from dataclasses import dataclass, replace

from .regimen import Agent


#: The gain the brain row needs at the bottom of the radiosensitivity range, recomputed rather than
#: typed wherever it is used. Stated as a RATIO so that no sensitiser's fold is ever compared
#: against a figure from a different course.
def gain_needed(threshold_per_gy: float, alpha_per_gy: float, derate: float = 1.0) -> float:
    """How many fold the effective sensitivity must rise for the row to close at this alpha."""
    return threshold_per_gy / (alpha_per_gy * derate)


@dataclass(frozen=True)
class Sensitiser:
    """An agent scored by what it does to ANOTHER agent, not by a kill of its own."""
    name: str
    acts_on: str                 # the partner agent's name, which must exist or the lookup raises
    fold: tuple                  # (low, high) on the partner's potency; swept, never a point
    measured_in: str             # the tissue and species the fold was measured in
    measured_on: str             # the partner it was measured WITH -- a fold is not portable
    spares_the_limiting_tissue: str   # what is EVIDENCED about selectivity, in words, not a flag
    charges: tuple               # (Organ-name, load) on toxicity.PROFILES' scale
    partner_harm_fold: tuple     # what it multiplies the PARTNER's harm by. (1.0, 1.0) only where
                                 # selectivity is evidenced; otherwise it tracks `fold`, because a
                                 # sensitiser with no selectivity sensitises the normal tissue too.
    evidence: str

    @property
    def own_kill(self) -> float:
        """Zero, always, and that is the point: this is why the model could not see the class."""
        return 0.0


def apply_to(agents, sensitiser: Sensitiser, end: int = 0):
    """Rebuild the programme with the partner's potency multiplied.

    *** CORRECTED 2027-01-03, AFTER ANOTHER LINE PREDICTED THIS EXACT DEFECT SIGHT-UNSEEN. I had
    written that this is "the mirror of mgmt_escape's divide, which is the proof that the move was
    always available". THAT WAS WRONG IN THE HALF THAT MATTERS. mgmt_escape.under_mgmt takes a
    BOOLEAN state and, where it is true, divides the potency of agents whose lesion is MGMT's
    substrate. The fold belongs to the STATE, not to an agent, and O6-benzylguanine APPEARS NOWHERE
    IN THAT FUNCTION: its benefit is expressed by flipping COMPETENT to SILENCED -- A COVERAGE
    SWITCH, NOT A MULTIPLIER. So no object in this model has ever carried "this agent makes that one
    N times better", and the gap is WORSE than I reported rather than better: not a multiplier
    pointed the wrong way, but no agent-level multiplier at all. The other line found the same shape
    on its own package -- its efflux reverser and density inducer both flip a boolean too -- and
    warned that a coverage switch "reads like a multiplier until you look". It did. ***

    `end` selects which end of the swept fold -- 0 low, 1 high. A verdict is owed at both.

    `end` selects which end of the swept fold -- 0 low, 1 high. A verdict is owed at both.
    """
    names = [a.name for a in agents]
    if sensitiser.acts_on not in names:
        raise KeyError(
            f"{sensitiser.name} acts on {sensitiser.acts_on!r}, which is not in this programme "
            f"({names}). A sensitiser with no partner present multiplies nothing, and falling "
            f"through to a default here would credit a gain to a programme that cannot receive it.")
    f = sensitiser.fold[end]
    return [replace(a, potency=a.potency * f) if a.name == sensitiser.acts_on else a
            for a in agents]


def the_partners_harm_after_sensitising(partner_load: float, sensitiser: Sensitiser,
                                        end: int = 0) -> float:
    """The half a sensitiser argument usually omits. Where selectivity is not evidenced, the
    partner's own harm rises by the same fold, because the normal tissue in the field is sensitised
    with the tumour."""
    return partner_load * sensitiser.partner_harm_fold[end]


#: A control that MUST pass, and one that MUST fail, so the machinery is proved to bite in both
#: directions before any real candidate is scored. This project requires a solver handed a
#: should-pass agent to return it; a sensitiser axis wired without this would be a sweep that
#: always returns the same answer.
CONTROL_THAT_SHOULD_PASS = Sensitiser(
    name="CONTROL -- a perfectly selective doubling",
    acts_on="radiation",
    fold=(3.0, 3.0),
    measured_in="NOT REAL -- a control, to prove the arithmetic can return a closure at all",
    measured_on="radiation",
    spares_the_limiting_tissue="by construction, perfectly, which is why it is not a candidate",
    charges=("NONE", 0.0),
    partner_harm_fold=(1.0, 1.0),
    evidence="NONE. A planted agent. If the brain row does not close with this in place, the wiring "
             "is wrong and no real candidate's score can be believed.")

CONTROL_THAT_SHOULD_FAIL = Sensitiser(
    name="CONTROL -- a non-selective doubling",
    acts_on="radiation",
    fold=(3.0, 3.0),
    measured_in="NOT REAL -- a control",
    measured_on="radiation",
    spares_the_limiting_tissue="nothing: it sensitises normal brain by the same fold",
    charges=("NONE", 0.0),
    partner_harm_fold=(3.0, 3.0),
    evidence="NONE. A planted agent. It must NOT close the row: tripling the tumour's sensitivity "
             "and normal brain's together is a larger dose, not a better one, and a model that "
             "reports a closure here is crediting a gain it has not paid for.")
