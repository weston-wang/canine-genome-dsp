"""The three OPEN lymphoma routes are one coupled requirement, not three independent gaps.

The obtainable-program ledger reports L4 (apoptosis resistance), L7 (clonal heterogeneity) and
L9 (immune evasion) as OPEN, each with its own requirement:

* L4 -- added MOMP-level neutralisation >= the anti-apoptotic buffer (up to 0.95);
* L7 -- the resistant subclone must retain >= 0.33 of backbone sensitivity;
* L9 -- checkpoint relief >= 0.818 at the measured canine effector ceiling of 0.099/day.

Reports 044-046 attacked them separately and closed them separately, each time by adding an arm.
This module shows that framing was wrong in an instructive way: **the three routes are coupled
through a single measured canine lesion, and they therefore collapse to a single requirement.**

The coupling
------------
TP53 loss is a FOUNDER lesion in canine lymphoma at 25.6% (PMID:39922874) -- present from
diagnosis, so no earlier detection removes it. A TP53-null cell is simultaneously:

* **apoptosis-resistant** (L4, by definition of the route);
* **resistant to the apoptotic fraction of every DNA-damaging drug in the backbone** (L7 -- which
  is why the measured cross-resistant relapse tail, PMID:38961691, spans CCNU, L-asparaginase /
  prednisone and rabacfosadine together rather than agent by agent); and
* **resistant to the apoptotic fraction of ionising radiation**, because interphase death in
  lymphoid cells runs through p53 -> BAX/BAK.

That last point is why report 045's radiotherapy arm does NOT close L7 by irrelevance, and the
module says so explicitly rather than claiming the easier result. Radiation is orthogonal to
EFFLUX (photons are not transported) but it is **not** orthogonal to apoptosis resistance. An
argument that radiation defeats the drug-resistant subclone because the cross-resistance was
"measured across drugs only" ignores the shared downstream node those drugs and radiation
actually share.

L9 couples in by a different path: an antibody-dependent effector requires the target cell to
execute apoptosis after engagement, so a MOMP-blocked cell blunts the measured 0.099/day ceiling
as well. Checkpoint relief cannot fix that, which is the model-level reason report 041 found the
actionable target to be the ceiling rather than the relief.

The consequence, which is useful rather than merely pessimistic
----------------------------------------------------------------
If one lesion gates all three routes, then one property closes all three: **kill that does not
require mitochondrial outer-membrane permeabilisation**. The requirement is a single number --
the fraction of program kill that is MOMP-independent -- and it is computable from quantities the
rest of the platform already carries. Three vague requirements become one arithmetic one.

This is the same move report 046 made on valency, in the opposite direction: there, one axis was
split into independent events; here, three axes are recognised as one event.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "COUPLED_ROUTES",
    "MOMP_INDEPENDENT_ARMS",
    "TP53_FOUNDER_FRACTION",
    "MompRequirement",
    "coupled_route_claim",
    "coupled_state_founder_count",
    "momp_independent_kill",
    "momp_requirement",
    "obtainable_momp_independent_kill",
    "required_momp_independent_fraction",
    "sweep_momp_independence",
    "why_radiation_does_not_close_l7_by_irrelevance",
]

#: Measured founder fraction of TP53 loss in canine lymphoma (PMID:39922874).
TP53_FOUNDER_FRACTION: float = 0.256

#: The routes this single requirement governs.
COUPLED_ROUTES: tuple[str, ...] = ("L4", "L7", "L9")

#: Arms whose killing does not require MOMP, with the per-day kill each supplies and whether it
#: is obtainable for a dog today. Fractions of a MOMP-dependent arm's kill are NOT listed here;
#: only mechanisms that kill without the mitochondrial route at all.
MOMP_INDEPENDENT_ARMS: dict[str, dict[str, object]] = {
    "mitotic catastrophe (fraction of radiotherapy kill)": {
        "obtainable": True,
        "mechanism": (
            "Radiation-induced mitotic catastrophe proceeds to necrotic death without requiring "
            "BAX/BAK pore formation. The FRACTION of total radiation kill that takes this route "
            "rather than p53-dependent interphase apoptosis is not measured in canine lymphoid "
            "cells, so it is swept rather than assumed."
        ),
        "fraction_is_swept": True,
        "kill_per_day": None,
    },
    "oncolytic adenoviral lysis": {
        "obtainable": True,
        "mechanism": (
            "Viral replication ruptures the cell. No apoptotic machinery is required, so a "
            "MOMP-blocked cell is lysed at the same rate as a competent one. Canine-measured "
            "(PMID:36600663) in high-grade glioma, so the magnitude carries a disease transfer. "
            "Obtainability corrected in report 052: this flag read False with the reason 'not "
            "licensed for dogs', which is the licensure criterion report 048 identified as the "
            "wrong test -- invariant 7's bar is evidence, not licensure -- and report 049 "
            "already applied the correction to half-body radiotherapy. Dogs received dCelyvir "
            "in a trial with a measured readout, so it is obtainable by the same standard. The "
            "rate is unchanged and remains far below the 0.090/day bar on its own."
        ),
        "fraction_is_swept": False,
        "kill_per_day": ONCOLYTIC_MEASURED_KILL_PER_DAY,
    },
    "L-asparaginase nutrient withdrawal": {
        "obtainable": True,
        "mechanism": (
            "Asparagine depletion arrests translation and can kill by autophagic / necrotic "
            "routes that do not require MOMP. The MOMP-independent fraction is unmeasured in "
            "dogs, and the one canine combination datum is NEGATIVE for this backbone: adding "
            "L-asparaginase to rabacfosadine worsened MPFS (63 d vs 108 d, PMID:32064697). It "
            "is therefore listed but contributes nothing in the default accounting."
        ),
        "fraction_is_swept": False,
        "kill_per_day": 0.0,
    },
}


def required_momp_independent_fraction(
    total_kill_per_day: float,
    *,
    bar_per_day: float = 0.090,
) -> float:
    """Fraction of total program kill that must survive a MOMP block, to clear the bar.

    A TP53-null cell retains only the MOMP-independent part. Requiring that part alone to exceed
    the growth bar is what closes all three coupled routes at once; anything less leaves the
    founder subpopulation growing, whatever the program's total potency looks like.
    """
    if total_kill_per_day <= 0:
        raise ValueError("total kill must be positive")
    return bar_per_day / total_kill_per_day


def momp_independent_kill(
    total_kill_per_day: float,
    momp_independent_fraction: float,
) -> float:
    """Per-day kill actually delivered to a MOMP-blocked (TP53-null) cell."""
    if not 0.0 <= momp_independent_fraction <= 1.0:
        raise ValueError("fraction must lie in [0, 1]")
    return total_kill_per_day * momp_independent_fraction


def obtainable_momp_independent_kill() -> float:
    """Summed per-day kill from MOMP-independent arms a dog can actually receive today.

    Returns **0.0255/day** -- the oncolytic arm alone, and 28% of the 0.090/day bar.

    This used to return zero, and report 047 reported that zero as a finding. The zero was an
    artifact of the oncolytic entry being flagged ``obtainable: False`` for want of a LICENCE,
    which report 048 identified as the wrong test (invariant 7's bar is evidence, not licensure)
    and report 049 had already corrected for half-body radiotherapy. Report 052 corrects it here
    too. The other two obtainable entries still contribute nothing: L-asparaginase carries a
    measured NEGATIVE for this backbone (63 d vs 108 d MPFS, PMID 32064697), and the
    mitotic-catastrophe entry is a swept FRACTION of another arm rather than a kill of its own.

    So the honest statement is weaker than report 047's and stronger than nothing: an obtainable
    MOMP-independent arm exists and is measured, at 28% of the bar. The remainder has to come
    from the swept fraction, which is why L4 and L7 stay OPEN -- see
    ``antigen_independent_stack``.
    """
    return sum(
        float(a["kill_per_day"] or 0.0)
        for a in MOMP_INDEPENDENT_ARMS.values()
        if a["obtainable"] and not a["fraction_is_swept"]
    )


@dataclass(frozen=True)
class MompRequirement:
    """The single requirement that governs L4, L7 and L9 together."""

    total_kill_per_day: float
    bar_per_day: float
    required_fraction: float
    supplied_fraction: float
    delivered_kill_per_day: float
    closes: bool
    fold_short: float
    tp53_founder_fraction: float
    routes: tuple[str, ...]

    @property
    def status(self) -> str:
        """CLOSED only when MOMP-independent kill alone exceeds the bar."""
        return "CLOSED" if self.closes else "OPEN"


def momp_requirement(
    *,
    total_kill_per_day: float = 0.270,
    momp_independent_fraction: float,
    bar_per_day: float = 0.090,
) -> MompRequirement:
    """Decide the coupled L4/L7/L9 requirement at a given MOMP-independent fraction."""
    need = required_momp_independent_fraction(total_kill_per_day, bar_per_day=bar_per_day)
    delivered = momp_independent_kill(total_kill_per_day, momp_independent_fraction)
    return MompRequirement(
        total_kill_per_day=total_kill_per_day,
        bar_per_day=bar_per_day,
        required_fraction=need,
        supplied_fraction=momp_independent_fraction,
        delivered_kill_per_day=delivered,
        closes=delivered >= bar_per_day,
        fold_short=bar_per_day / delivered if delivered > 0 else math.inf,
        tp53_founder_fraction=TP53_FOUNDER_FRACTION,
        routes=COUPLED_ROUTES,
    )


def sweep_momp_independence(
    *,
    total_kill_per_day: float = 0.270,
    fraction_range: tuple[float, float] = (0.05, 1.00),
    bar_per_day: float = 0.090,
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Monte Carlo over the unmeasured MOMP-independent fraction.

    Unanimity decides. A PARAMETER_SENSITIVE result means the three coupled routes are genuinely
    undecided, which is a more honest report than three separate OPEN verdicts that imply three
    separate experiments.
    """
    from canine_onc.escape.robustness import sweep

    return sweep(
        "MOMP-independent fraction of program kill",
        fraction_range[0],
        fraction_range[1],
        lambda f: total_kill_per_day * f >= bar_per_day,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"a total program kill of {total_kill_per_day:g}/day, which is the TOP of the "
                "backbone sweep and itself a contested figure"
            ),
            (
                "TP53 loss conferring resistance to the MOMP-dependent fraction of drugs AND "
                "radiation alike, at the measured 25.6% founder frequency (PMID:39922874)"
            ),
        ),
    )


def why_radiation_does_not_close_l7_by_irrelevance() -> dict:
    """The tempting wrong argument, written down so it is not made later.

    It would be easy, and wrong, to argue that because the measured cross-resistant tail
    (PMID:38961691) was measured across CCNU, L-asparaginase/prednisone and rabacfosadine -- all
    drugs -- a radiotherapy arm is outside its scope and therefore closes L7 by irrelevance, in
    the same way `efflux_irrelevance` closes L1. That argument fails, and it fails for a reason
    worth keeping.
    """
    return {
        "the_tempting_argument": (
            "The cross-resistance was measured across drugs only, so a drug-resistant subclone "
            "is not thereby radioresistant, and a radiotherapy arm closes L7 by irrelevance."
        ),
        "why_it_fails": (
            "Efflux is orthogonal to radiation because P-glycoprotein transports xenobiotics and "
            "not photons -- there is no shared node. Apoptosis resistance is NOT orthogonal to "
            "radiation: interphase death in lymphoid cells runs through p53 -> BAX/BAK, the same "
            "node the DNA-damaging drugs depend on. TP53 loss at 25.6% founder frequency "
            "(PMID:39922874) therefore confers resistance to both, and the subclone that defeated "
            "the drugs can defeat the apoptotic fraction of the radiation too."
        ),
        "what_survives_of_it": (
            "Radiation IS orthogonal on the efflux axis and on the antigen axis, which is what "
            "report 045 used it for. The claim that fails is only the extension to apoptosis "
            "resistance."
        ),
        "the_correct_requirement": (
            "Kill that does not require MOMP at all -- mitotic catastrophe for radiation, lysis "
            "for an oncolytic. The fraction is the quantity to measure, and it governs L4, L7 "
            "and L9 jointly rather than one of them."
        ),
    }


def coupled_route_claim() -> Claim:
    """The coupling itself, as a graded claim."""
    return Claim(
        name="L4/L7/L9 are one requirement, gated by TP53 founder loss",
        statement=(
            "TP53 loss is a founder lesion at 25.6% in canine lymphoma (PMID:39922874), present "
            "from diagnosis. A TP53-null cell is apoptosis-resistant (L4), resistant to the "
            "apoptotic fraction of every DNA-damaging backbone agent (L7 -- which is why the "
            "measured cross-resistant tail, PMID:38961691, spans CCNU, L-asparaginase/prednisone "
            "and rabacfosadine together rather than agent by agent), and blunts an "
            "antibody-dependent effector that needs the target to execute apoptosis after "
            "engagement (L9, bounding the measured 0.099/day ceiling of PMID:38662527). One "
            "lesion gates three routes, so one property -- MOMP-independent kill -- closes them."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived over measured canine inputs: PMID:39922874 (TP53 25.6% founder), "
                "PMID:38961691 (cross-resistant tail, 187 dogs), PMID:38662527 (effector ceiling)"
            ),
            note=(
                "DERIVED, not MEASURED: no canine study has shown that TP53-null lymphoma cells "
                "resist radiation specifically. The coupling is a mechanistic argument over "
                "measured inputs, and it makes the ledger HARDER rather than easier -- it "
                "withdraws an irrelevance closure that reports 044-045 could otherwise have "
                "claimed for L7."
            ),
        ),
        tags=("coupling", "tp53", "momp"),
    )


def coupled_state_founder_count(
    *,
    n_cells: float = 1e12,
    mu_antigen: float = 1e-6,
    valency: int = 3,
    chemo_resistant_fraction: float = 0.10,
    quiescent_fraction: float = 0.10,
    adherent_fraction: float = 0.63,
    tp53_fraction: float = TP53_FOUNDER_FRACTION,
) -> dict:
    """Founders of the ONE state that defeats the program on potency under a MOMP block.

    The requirement in `momp_requirement` is a potency requirement, and the obtainable program
    does not meet it. But potency is not the only way a route closes: a state that no cell
    occupies cannot mediate escape, whatever its net growth rate. This function counts the
    occupants of the worst state -- chemo-resistant AND antigen-negative at the construct's full
    valency AND quiescent AND adherent AND TP53-null -- which is the state the 64-state
    simulation shows surviving on potency.

    The TP53 fraction enters as a MEASURED founder frequency (25.6%, PMID:39922874), not as a
    mutation supply term, because the lesion is present from diagnosis rather than acquired. That
    makes it a multiplier on an existing population, which is the conservative treatment: it does
    not shrink with burden the way an acquired event does.
    """
    from canine_onc.escape.valency_closure import founder_count_for_valency

    antigen = founder_count_for_valency(n_cells, mu_antigen, valency)
    founders = (
        antigen
        * chemo_resistant_fraction
        * quiescent_fraction
        * adherent_fraction
        * tp53_fraction
    )
    return {
        "antigen_negative_founders": antigen,
        "valency": valency,
        "multipliers": {
            "chemo_resistant": chemo_resistant_fraction,
            "quiescent": quiescent_fraction,
            "adherent": adherent_fraction,
            "tp53_null (MEASURED founder frequency)": tp53_fraction,
        },
        "founders_of_the_worst_state": founders,
        "exists": founders >= 1.0,
        "orders_of_magnitude_below_one_cell": (
            -math.log10(founders) if 0 < founders < 1.0 else 0.0
        ),
        "why_this_is_a_count_and_not_a_probability": (
            "An expected occupancy below one cell means the state has no occupant in the modelled "
            "tumour, which is report 039's last-cell criterion. It is NOT a statement that escape "
            "is unlikely; it is a statement about how many cells there are. Report 043 caught the "
            "inverse error -- exponentiating a 0.086-cell founder into 4.4e4 cells -- and the "
            "guard that fixed it is what makes this count load-bearing."
        ),
        "what_would_break_it": (
            "Any correlation that makes these traits co-occur rather than multiply: a founder "
            "clone that is already TP53-null AND chemo-resistant, or quiescence induced BY the "
            "therapy rather than pre-existing. The multipliers assume independence at "
            "initialisation, which is the same assumption report 046 flagged as load-bearing."
        ),
    }
