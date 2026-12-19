"""Resolving L4's second coordinate: does glucocorticoid killing survive TP53 loss?

Report 059 reduced lymphoma route L4 to a region in two bounded coordinates -- the lethal-burden
depth ``L`` and ``phi``, the share of glucocorticoid killing that survives TP53 loss -- and
closed neither. This module resolves ``phi``, which collapses the region to a single scalar.

The question is about PATHWAY TOPOLOGY, not about a rate: does glucocorticoid-receptor signalling
route through p53 on its way to the mitochondrial pore? Two independent studies answer it
directly, in the cell type that matters.

* **PMID 8353276** (Lotem & Sachs, *Blood* 82(4):1092-6, 1993) compared apoptosis induction in
  haematopoietic cells from p53-deficient mice. Resistance appeared in irradiated thymocytes
  "but not in thymocytes treated with dexamethasone", and the authors conclude that
  "there are wild-type p53-dependent and -independent pathways of normal cell apoptosis".
* **PMID 10435642** (Mori et al., *Oncogene* 18(29):4282-5, 1999) went further: glucocorticoid-
  induced apoptosis was "enhanced in the p53 hemizygous mice and considerably increased in the
  p53 nullizygous mice", while radiation-induced apoptosis was reduced in the same animals.

So glucocorticoid-induced lymphoid apoptosis is not merely preserved without p53 -- in the second
study it is *increased*. Taking ``phi = 1.0`` is therefore the CONSERVATIVE reading, and the
route's requirement of ``phi >= 0.717`` is met.

**This is a transfer and is graded as one.** Canine is this repository's reference and mouse
thymocyte data never becomes a canine measurement (AGENTS.md invariant 2). The justification for
transferring it, as ``evidence.py`` requires in writing, is that the claim concerns the TOPOLOGY
of a conserved pathway rather than a species-specific magnitude: NR3C1 and BCL2L11 are both
conserved in the dog, the glucocorticoid receptor is itself the transcription factor that induces
BIM, and the finding is the *absence* of a p53 requirement in that route. Pathway topology
transfers across species far better than a rate does, and the claim is used only to set a floor
on a share already bounded in [0, 1] -- it contradicts no canine number, because there is none.

**The same two papers cut against the radiation arm**, which is why this module reports both.
Radiation-induced apoptosis IS p53-dependent in both studies, so in a TP53-null cell the apoptotic
component of radiation kill is exactly what is lost and only mitotic catastrophe remains. That
supplies a derived floor on the catastrophe FRACTION via the linear-quadratic split -- the
beta term is binary misrepair producing exchange aberrations that kill at mitosis -- but the
floor on the catastrophe RATE stays negligible, because report 045's radiation-rate bracket is
open at the bottom. An honest negative, recorded as one.

Limitations are in LIMITATIONS.md; the chief one is that ``phi = 1.0`` rests on a mouse-thymocyte
transfer whose grade is ``TRANSFERRED``, so a canine B-cell result showing a p53-dependent
component of glucocorticoid killing would reopen this coordinate.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_closure_region import (
    LYMPHOMA_BAR_PER_DAY,
    crossover_depth_logs,
    lethal_burden_upper_bound_logs,
    required_p53_independent_share,
)

#: The two studies that resolve the coordinate, with what each contributes.
GLUCOCORTICOID_P53_INDEPENDENCE: dict = {
    "PMID:8353276": {
        "citation": "Lotem J, Sachs L. Blood 82(4):1092-6, 1993",
        "finding": (
            "resistance to apoptosis in p53-deficient mice appeared in irradiated thymocytes but "
            "NOT in thymocytes treated with dexamethasone; the authors conclude there are "
            "wild-type p53-dependent and -independent pathways of normal cell apoptosis"
        ),
        "direction_for_L4": "glucocorticoid killing is preserved without p53",
    },
    "PMID:10435642": {
        "citation": "Mori N, et al. Oncogene 18(29):4282-5, 1999",
        "doi": "10.1038/sj.onc.1202719",
        "finding": (
            "glucocorticoid-induced apoptosis was enhanced in p53 hemizygous mice and considerably "
            "increased in p53 nullizygous mice, while radiation-induced apoptosis was reduced"
        ),
        "direction_for_L4": (
            "glucocorticoid killing is INCREASED without p53, which makes phi = 1.0 conservative"
        ),
    },
}

#: Resolved value of L4's second coordinate. Set to 1.0 and not above it: the enhancement result
#: is an in vivo thymocyte apoptosis assay, not a rate multiplier for a canine lymphoma kill rate,
#: so it is read as making 1.0 conservative rather than as licensing a value over it.
RESOLVED_P53_INDEPENDENT_SHARE: float = 1.0

#: Dose per fraction and the alpha/beta ratio conventionally used for tumour and early-responding
#: tissue. Both are radiobiological conventions, not canine lymphoma measurements.
_FRACTION_DOSE_GY: float = 2.0
_ALPHA_BETA_GY: float = 10.0


def p53_independent_share_claim() -> Claim:
    """The graded claim that fixes ``phi``. TRANSFERRED, never MEASURED."""
    return Claim(
        name="glucocorticoid killing survives TP53 loss",
        statement=(
            "The share of glucocorticoid-induced killing that survives TP53 loss in canine B-cell "
            "lymphoma is at least 1.0 of the arm, i.e. the whole of it. Glucocorticoid-induced "
            "apoptosis of thymocytes is undiminished in p53-deficient mice (PMID 8353276) and is "
            "increased in p53-nullizygous mice (PMID 10435642), while radiation-induced apoptosis "
            "in the same animals is reduced -- so the glucocorticoid route to the mitochondrial "
            "pore does not pass through p53."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:8353276,PMID:10435642",
            transfer_direction="mouse thymocyte in vivo apoptosis -> canine B-cell lymphoma",
            note=(
                "Justified as a TOPOLOGY transfer rather than a magnitude transfer: the claim is "
                "that glucocorticoid-receptor signalling does not require p53 to reach the pore. "
                "NR3C1 and BCL2L11 are conserved in the dog, the receptor is itself the "
                "transcription factor that induces BIM, and the finding is the ABSENCE of a p53 "
                "requirement in that route. It is used only to set a floor on a share already "
                "bounded in [0, 1] and contradicts no canine number, there being none. A canine "
                "B-cell result showing a p53-dependent component of glucocorticoid killing would "
                "reopen this coordinate."
            ),
        ),
        tags=("lymphoma", "L4", "report-060"),
    )


def radiation_apoptosis_is_p53_dependent() -> dict:
    """The same two papers constrain the radiation arm -- and it still contributes nothing.

    In a TP53-null cell the apoptotic component of radiation kill is precisely what is lost, so
    the surviving kill is mitotic catastrophe. The linear-quadratic split gives that share as
    ``D / ((alpha/beta) + D)``, the beta term being binary misrepair into exchange aberrations
    that kill at mitosis. The resulting floor on the catastrophe RATE is negligible, because
    report 045's radiation-rate bracket is open at the bottom.
    """
    share = _FRACTION_DOSE_GY / (_ALPHA_BETA_GY + _FRACTION_DOSE_GY)
    bracket_floor = 0.00960652678705616  # report 045, bottom of the radiation-rate bracket
    return {
        "derived_catastrophe_share": share,
        "derivation": (
            f"beta-component share of linear-quadratic kill at {_FRACTION_DOSE_GY:.0f} Gy per "
            f"fraction with alpha/beta = {_ALPHA_BETA_GY:.0f} Gy, i.e. D/((alpha/beta)+D)"
        ),
        "floor_on_the_catastrophe_rate_per_day": share * bracket_floor,
        "as_a_share_of_the_bar": share * bracket_floor / LYMPHOMA_BAR_PER_DAY,
        "honest_negative": (
            f"Radiation-induced apoptosis being p53-dependent does give the catastrophe fraction a "
            f"derived floor of {share:.4f}, which is a real gain over report 052's 'unmeasured "
            f"across 0-1'. It changes nothing: multiplied by the BOTTOM of report 045's rate "
            f"bracket it yields {share * bracket_floor:.4f}/day, "
            f"{share * bracket_floor / LYMPHOMA_BAR_PER_DAY:.1%} of the bar. A floor on a fraction "
            f"cannot rescue a rate whose own bracket reaches zero, which is report 058's asymmetry "
            f"appearing a second time."
        ),
        "caveat": (
            "both the 2 Gy fraction size and the alpha/beta of 10 Gy are radiobiological "
            "conventions for tumour and early-responding tissue, not canine lymphoma measurements"
        ),
    }


def l4_reduces_to_one_scalar() -> dict:
    """L4's final characterisation: one bounded number, and the fraction of it that closes."""
    claim = p53_independent_share_claim()
    ceiling = lethal_burden_upper_bound_logs()
    crossover = crossover_depth_logs()
    return {
        "coordinate_resolved": "phi (p53-independent share of glucocorticoid killing)",
        "resolved_value": RESOLVED_P53_INDEPENDENT_SHARE,
        "grade": claim.provenance.grade.name,
        "required_value": required_p53_independent_share(0.0),
        "requirement_met": RESOLVED_P53_INDEPENDENT_SHARE
        >= required_p53_independent_share(0.0),
        "remaining_coordinate": "L (logs of burden from presentation to death)",
        "L_ceiling_logs": ceiling,
        "L_must_be_at_most_logs": crossover,
        "fraction_of_the_admissible_depth_range_that_closes": crossover / ceiling,
        "verdict": "OPEN",
        "position": (
            f"With phi fixed at {RESOLVED_P53_INDEPENDENT_SHARE:.1f} on a TRANSFERRED topology "
            f"claim, L4's closure is a statement about ONE number: the route closes if and only if "
            f"the lethal-burden depth is at most {crossover:.4f} logs, a "
            f"{10.0**crossover:.2f}-fold rise in burden from presentation to death, against a "
            f"derived ceiling of {ceiling:.4f} logs. That is {crossover / ceiling:.1%} of the "
            f"admissible range. The depth is a measurable property of canine lymphoma geometry, "
            f"not a property of any drug, and nothing in this repository pins it."
        ),
        "why_still_open": (
            "A route is CLOSED by a named mechanism whose evidence meets the bar, not by a "
            "requirement that would be met if an unpinned parameter fell in the right part of its "
            "range. Resolving phi removed one of the two coordinates; it did not supply the other. "
            "Reporting L4 as closed here would be exactly the promotion this program has refused "
            "five times."
        ),
    }
