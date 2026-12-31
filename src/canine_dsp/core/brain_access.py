"""Marizomib's brain access: why NO access ratio belongs on its kill term at all.

THE HISTORY, TRACED BECAUSE WES REMEMBERED AN ARGUMENT AND HE WAS RIGHT

He recalled that the brain-access question had been asked and answered on this line with a strong
justification. It had been, and the justification is not a defence of borrowing a number -- it is a
reason why no borrowed number belongs there. Three things in the branch say so.

  1. `independent_mechanism.py` carries `MARIZOMIB_BRAIN_TO_BLOOD = 0.30  # rat, TOTAL drug
     (PMID 26681765)` and its docstring says the module "INVERTS the question" because no exposure
     figure can be derived the way the other agents' were. The line's own earlier work therefore
     never borrowed an access ratio for this agent.

  2. `pulsed_kill.PEAK_OCCUPANCY` is `(0.30, 0.60)`, and its docstring states the source plainly:
     "Measured in brain tissue of non-human primates: more than 30% of baseline chymotrypsin-like
     activity (PMID 26681765)." So `kill_rate` is computed from TARGET OCCUPANCY MEASURED IN BRAIN.
     The drug's arrival in brain is already inside that number.

  3. `full_ledger` and `route_verdict` nevertheless multiplied that kill by `_mid((0.31, 1.0))`.
     That line entered in commit fb154e9, "Bring every enumerated route into the computed model",
     as part of a bulk consolidation. No commit message and no section of the status document ever
     argued for it.

So the defect is the opposite of what the previous section said. It is not that the WRONG ratio was
borrowed. It is that ANY ratio there DOUBLE-CHARGES THE BARRIER: a measured brain occupancy already
accounts for what crossed, and discounting it again by a plasma-to-brain ratio charges the same
crossing twice.

WHAT THE STRONG JUSTIFICATION WAS ACTUALLY ABOUT, and why it does not transfer

The status document's own table records "paxalisib | Kp,uu 0.31 | MEASURED, confirmed P-gp/BCRP
non-substrate (PMID 27638506)", and the prior's text explains the ceiling: 1.0 is passive equilibrium
for a compound that is not pumped. That argument is sound, and it is sound FOR THE CLASS IT WAS MADE
ABOUT, oral non-substrate small molecules whose brain concentration has to be inferred from plasma.
Marizomib is not in that class and its brain effect was not inferred from plasma. This is the same
compartment-versus-quantity pattern found earlier tonight, one step further back.

AND A CORRECTION TO MY OWN PREVIOUS ANSWER

The prior that replaced the borrowed figure was centred on two anchors said to agree at about 0.30
"from different species, different drugs and different quantities". THEY ARE NOT INDEPENDENT. The
0.30 rat total brain:blood ratio and the 0.30 floor of the brain occupancy range ARE THE SAME PAPER,
PMID 26681765, reporting two different quantities that happen to share a value. An agreement between
a number and itself pins nothing. That prior is withdrawn.

WHAT REPLACES IT

No access ratio on the marizomib term. The residual uncertainty is real but it is a different
uncertainty, and it is bounded ABOVE at 1.0 for a reason rather than by convention:

    species        the occupancy was measured in non-human primates and is being read for a dog
    compartment    it was measured in NORMAL brain, not in tumour

The second of those runs in the programme's favour. A tumour's vasculature is leaky where normal
brain's is not, so occupancy measured in normal brain is the CONSERVATIVE compartment and cannot be
exceeded in the direction that would flatter the model. That is why the transfer factor below has its
ceiling at 1.0 and its floor at a halving, rather than spanning an order of magnitude.

NOTE ON THE OTHER AGENT, unchanged from the previous section and still correct. The same factor
applied to mebendazole's MEASURED DOG CSF level is a CSF-to-parenchyma transfer, a real and different
second step, and `survivable._occupancy` shows the intent by applying it to the edge term and not to
the fluid term. It stays.
"""

from __future__ import annotations

import random

#: No access ratio belongs on the marizomib kill term: the occupancy it is built from was measured in
#: brain tissue. This constant exists so that the claim is greppable and testable rather than implicit.
OCCUPANCY_IS_ALREADY_BRAIN_REFERENCED = True

#: Primate to dog, and normal brain to tumour. Ceiling 1.0 because tumour vasculature is leakier than
#: normal brain, so the measured compartment is the conservative one.
SPECIES_AND_TUMOUR_TRANSFER = (0.5, 1.0)

#: What the code did instead, from commit fb154e9 until this correction.
WHAT_THE_OLD_CODE_USED = 0.655

#: The range it was taken from, and the agent that range was built for.
THE_RANGE_IT_WAS_BORROWED_FROM = (0.31, 1.0)
THE_AGENT_THAT_RANGE_WAS_BUILT_FOR = "paxalisib, an oral P-gp and BCRP non-substrate (PMID 27638506)"

#: Both 0.30 figures come from here. They are not two anchors; they are one paper.
THE_PAPER_BEHIND_BOTH_THIRTY_PERCENT_FIGURES = "PMID 26681765"


def transfer(rng: random.Random) -> float:
    lo, hi = SPECIES_AND_TUMOUR_TRANSFER
    return rng.uniform(lo, hi)


def central() -> float:
    """The central multiplier on the marizomib kill term: no barrier discount."""
    return 1.0


THE_CORRECTION = {
    "what_was_wrong": "An access ratio was applied to a kill rate already built from occupancy "
        "MEASURED IN BRAIN TISSUE, which charges the barrier twice.",
    "where_it_came_from": "commit fb154e9, a bulk consolidation; never argued for in any commit "
        "message or status section.",
    "what_the_real_argument_was": "The 0.31 to 1.0 range is paxalisib's, and it is sound for oral "
        "non-substrate small molecules whose brain concentration must be inferred from plasma. "
        "Marizomib's brain effect was not inferred from plasma.",
    "my_own_error": "The replacement prior was centred on two anchors claimed to agree at 0.30. They "
        "are the SAME PAPER reporting two different quantities. An agreement between a number and "
        "itself pins nothing, so that prior is withdrawn.",
    "direction": "Removing the double charge RAISES every margin that contains this agent, including "
        "the hardest ledger row.",
}
