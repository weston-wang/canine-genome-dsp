"""Marizomib's brain access, as a prior over the TRANSFER rather than a borrowed number.

WHY THIS MODULE EXISTS, AND A CORRECTION TO SECTION 0t AS FIRST WRITTEN

`full_ledger.margin_with_potency_penalty` computed ONE access figure from the `kp_uu` range and
applied it in two places. The first reading of that was that the second application -- to a MEASURED
DOG CSF concentration of mebendazole -- double-discounted a barrier the drug had already crossed.
THAT READING WAS WRONG, and `survivable._occupancy` is what shows it: there the same factor is applied
to the edge term and deliberately NOT to the spinal-fluid term.

    occ_e += csf * kp / ic50      # invading edge, inside parenchyma
    occ_c += csf / ic50           # spinal fluid, where no further step is needed

So for mebendazole the factor is a CSF-TO-PARENCHYMA transfer, not a repeat of the plasma-to-brain
step: a drug measured in spinal fluid still has to enter tissue, and tissue entry from a fluid surface
is a few millimetres. Removing it would assume free equilibration between fluid and tissue, which
nothing supports, and would RAISE every edge margin on an assumption. It stays.

WHAT IS GENUINELY WRONG is narrower and runs the other way. The real defect is that ONE PRIOR SERVES
TWO PHYSICALLY DIFFERENT TRANSFERS: plasma-to-unbound-brain for the systemic agents, and
CSF-to-parenchyma for mebendazole. The `kp_uu` range (0.31, 1.0) was built for the first of those,
from paxalisib, an oral non-substrate small molecule. Marizomib is a different chemotype, and its own
reported figure is about a third of that range's midpoint. Reading marizomib's access off paxalisib's
prior is the flattering half, and marizomib is the ONLY agent carrying the hardest ledger row, so it
is the half that decides.

THE PRIOR BELOW

There is no measured unbound brain:plasma ratio for marizomib in any species, so this is a transfer
whichever way it is done, and the honest treatment is a prior over the transfer rather than a choice
between two numbers. Two independent anchors:

    0.30    marizomib's own rat brain concentration as a fraction of blood (PMID 26681765). This is a
            TOTAL brain:blood ratio, not an unbound ratio; where a compound binds tissue the unbound
            ratio is LOWER, so as an estimate of Kp,uu this one is an over-estimate.
    0.31    paxalisib's measured Kp,uu, the figure the old range used as its floor, standing for the
            class of oral non-substrates.

The two agree at about 0.30 while coming from different species, different drugs and different
quantities, which is why the prior is CENTRED there rather than at a chosen value. Log-uniform over
(0.10, 1.0) has a median of 0.316, so the median is PINNED by the anchors and not selected. The
ceiling is passive equilibrium for a compound that is not pumped; the floor allows a factor of three
below the anchors for the tissue binding that makes a total-brain ratio an over-estimate.
"""

import math
import random

#: The two independent anchors, both about 0.30, from different species and quantities.
ANCHORS = {
    "marizomib rat total brain:blood (PMID 26681765)": 0.30,
    "paxalisib measured Kp,uu, oral non-substrate class": 0.31,
}

#: Log-uniform. Median 0.316, pinned by the anchors above rather than chosen.
RANGE = (0.10, 1.0)

#: What the old code used: the midpoint of the paxalisib-derived (0.31, 1.0) range.
WHAT_THE_OLD_CODE_USED = 0.655


def draw(rng: random.Random) -> float:
    lo, hi = RANGE
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def median() -> float:
    lo, hi = RANGE
    return math.sqrt(lo * hi)


THE_CORRECTION = {
    "what_was_wrong": "One prior served two physically different transfers. Marizomib's "
        "plasma-to-brain access was read off paxalisib's Kp,uu range at its midpoint, 0.655, when "
        "marizomib's own reported figure is about 0.30.",
    "what_was_NOT_wrong": "The same factor applied to mebendazole's measured dog CSF level is a "
        "CSF-to-parenchyma transfer, not a repeat of the plasma-to-brain step. `_occupancy` applies "
        "it to the edge and not to the fluid compartment, which is what shows the intent. It stays.",
    "direction": "The marizomib half FLATTERS the programme; it is the half that decides, because at "
        "high tubulin-side resistance mebendazole has stopped contributing and marizomib carries the "
        "hardest row alone.",
}
