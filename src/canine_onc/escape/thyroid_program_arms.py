"""Canine thyroid carcinoma: the arm archetype report 313 said did not exist.

Report 317. Disease 8 of 22 (reports 310-316).

Report 313 concluded that urothelial carcinoma fails GEOMETRICALLY: radiation beats every trait
in the lattice -- a double-strand break is not an efflux substrate, engages no surface antigen,
is not blunted by stromal contact, and kills by mitotic catastrophe rather than through MOMP --
and reaches only the field. The prescription that followed was *give a systemic arm radiation's
trait-indifference*, and it was called the hardest of the three asks because nothing in the
current canine armamentarium is simultaneously trait-indifferent and systemically distributed.

**Thyroid carcinoma is the counterexample, and it is licensed today.** I-131 is a systemic
targeted radionuclide: the cell is killed by beta-particle DNA damage, so the KILL is as
trait-indifferent as external-beam radiation, while the DELIVERY is systemic. It is the arm
archetype report 313 looked for.

The caveat is the whole point, and it is a different axis from the ones before it. I-131 is
concentrated by the sodium-iodide symporter, so its delivery depends on **iodine avidity**.
Medullary and anaplastic canine thyroid carcinomas are not iodine-avid, and avidity can be lost.
In the trait lattice that maps onto ``defeated_by_antigen_loss``: the uptake target is a
molecular feature of the cell that can be absent, exactly like an antigen. The arm is therefore
**trait-indifferent in its kill and target-dependent in its delivery** -- a third category beside
"systemic but trait-vulnerable" (chemotherapy) and "trait-indifferent but local" (radiation).

The forward consequence for urothelial is now concrete rather than aspirational: what urothelial
needs is a radionuclide delivered by a urothelial-expressed target, and this repository already
carries the dosimetry for exactly that calculation (the Ra-223 and Sm-153 models of reports
303-307, with the mean-chord absorbed-fraction and Poisson-TCP machinery). The gap is a delivery
target, not a physics model.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "THYROID_ARMS",
    "thyroid_arm_set",
]

#: Thyroid's distant burden is pulmonary and nodal -- well perfused.
_DISTANT_ACCESS_SYSTEMIC: float = 0.85

THYROID_ARMS: tuple[Arm, ...] = (
    Arm(
        "I-131 (systemic targeted radionuclide)",
        0.170,
        "canine I-131 protocol for iodine-avid pulmonary metastasis; per-day rate is MODELLED. "
        "Beta-particle DNA damage, so the KILL is trait-indifferent; NIS-mediated uptake, so "
        "the DELIVERY is target-dependent",
        # Not an efflux substrate: the lesion is a strand break, like external-beam radiation.
        defeated_by_chemo_resistance=False,
        # THE distinguishing call. Iodine avidity is a molecular feature that can be absent --
        # medullary and anaplastic canine thyroid carcinoma are not iodine-avid -- so loss of the
        # uptake target defeats delivery even though nothing defeats the kill.
        defeated_by_antigen_loss=True,
        # A beta particle does not require its target to divide.
        quiescent_retention=0.80,
        # Stromal contact does not shield against ionising radiation.
        adherent_retention=1.00,
        # AND it is systemic -- the property external-beam radiation lacks.
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        # Radiation death in solid tumours is mitotic catastrophe, not MOMP-gated apoptosis.
        momp_dependent=False,
    ),
    Arm(
        "hypofractionated external-beam radiation",
        0.200,
        "linear-quadratic class pricing over a hypofractionated course; MODELLED per-day rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.50,
        adherent_retention=1.00,
        # Local, as in urothelial (313), MCT (314) and CTVT (316).
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "doxorubicin",
        0.150,
        "anthracycline class pricing (modelled per-day, not measured); canine thyroid cytotoxic",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.50,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
    ),
    Arm(
        "toceranib",
        0.120,
        "PMID:19470739 London 2009 class activity (MCT), TRANSFERRED; per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.20,
        adherent_retention=0.60,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
        # A transfer from the MCT indication bounds the canine value from above -- report 314's
        # distinction, applied on the transferred side this time.
        rests_on_a_ceiling=True,
    ),
)


def thyroid_arm_set() -> ProgramArmSet:
    """The canine thyroid carcinoma program as specified above."""
    return ProgramArmSet(
        "canine thyroid: I-131 + hypofractionated RT + doxorubicin + toceranib",
        THYROID_ARMS,
    )
