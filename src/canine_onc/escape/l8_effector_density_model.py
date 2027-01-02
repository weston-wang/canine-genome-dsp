"""Report 098's deciding quantity was mis-specified, and its own source refutes it.

Report 098 priced a phagocytic arm, declined to close any route, and named the remaining
blocker as one number: *"the fraction of an M2-polarised canine macrophage's phagocytic
capacity that CD47 blockade restores against canine B-cell lymphoma."* That quantity was
graded ASSUMED and load-bearing, which is why the route stayed open.

**The quantity presupposes a suppressed engulfment capacity waiting to be restored, and the
paper it was built from shows engulfment already happening.**

Three facts from PMID 34438760, none of them new, all of them already in report 098's citation:

1. **The M2 markers are phagocytic receptors.** The study identifies M2 macrophages by CD204
   and CD163. CD204 is scavenger receptor A; CD163 is the haemoglobin-haptoglobin scavenger
   receptor. The excess the study measures in high-grade disease is an excess of *uptake
   machinery*, which is not what a phagocytosis deficit looks like.
2. **The paper attributes M2 polarisation TO phagocytosis.** "One of the pathways of
   polarization of macrophages to the M2 phenotype is phagocytosis of the apoptotic bodies
   resulting from apoptosis, a phenomenon that increases together with the mitotic activity of
   the tumor." On the paper's own causal account the M2 state is downstream of eating lymphoma
   cells, not a barrier to it.
3. **Tingible body macrophages, in large amounts, in exactly the deciding stratum.** "The
   highest number of M2 macrophages has been found in high-grade lymphomas where large amounts
   of tingible body macrophages linked to apoptosis are present." A tingible body macrophage is
   *defined* by a cytoplasm full of engulfed apoptotic lymphocyte debris. Macrophages in canine
   high-grade nodal lymphoma are histologically observed mid-engulfment of this target.

So the association report 098 recorded is real but was read in the wrong register. M2
polarisation is genuinely bad for *anti-tumour immunity* -- no IL-12, no antigen presentation,
no T-cell recruitment -- and that is what the prognostic literature measures. It is not an
engulfment deficit. Report 098 conflated the immunological consequence with the mechanical act,
and the arm it was grading uses only the mechanical act.

What replaces it
----------------
With no suppressed capacity to restore, the phagocytic rate is not an opaque fraction. It is a
product of three countable factors:

    k = rho * lambda * epsilon

* ``rho`` -- macrophages per tumour cell in the compartment (an effector-to-target ratio);
* ``lambda`` -- engulfment events per macrophage per day (throughput, digestion-limited);
* ``epsilon`` -- fraction of encounters that end in engulfment, which is what CD47 blockade raises.

Per-capita kill follows because ``M * lambda * epsilon`` cells are removed per day from a
population of ``N``, so ``k = (M/N) * lambda * epsilon``. None of the three is a fudge factor:
each is measured by a standard assay, and two already have canine anchors.

The in-vivo rate bounds the throughput, which bounds the requirement
---------------------------------------------------------------------
Report 098's derived net rate is itself ``rho_NSG * lambda * epsilon``. Running that backwards
with any *upper* bound on the macrophage fraction in a murine lymphoma deposit yields a *lower*
bound on ``lambda * epsilon``, and that in turn yields the canine effector density the bar
requires. The chain uses the measurement against its own best case at every step: a generous
ceiling on the murine effector fraction produces a conservative floor on throughput, which
produces a demanding density requirement.

And the compartment argument is structural, not rhetorical
------------------------------------------------------------
NSG mice carry the ``Il2rg`` null allele. According to PMID 34261794, the same lesion in humans
abolishes lymphoid tissue inducer cells, and the postmortem of a child with gammac-SCID found
lymphoid structure in the thymus, spleen and appendix but **"in neither lymph nodes nor Peyer
patches"**. Canine multicentric lymphoma is a disease *of lymph nodes* -- generalised
lymphadenopathy is its definition -- and PMID 34438760's canine effector density was counted in
lymph node sections.

So report 098's rate was measured in an animal that structurally lacks the compartment the
canine disease occupies and in which the canine effector was counted. That is a property of the
genotype rather than an argued direction, and it is the strongest available statement that the
murine rate understates the canine one with respect to effector availability. It is not a
measurement of the canine rate, and this module does not treat it as one.

What this module does NOT do
-----------------------------
It does not close L8 or any other route. The requirement it derives is a hyperbola in two
measurable quantities, and the specific canine count that would settle it **has been performed
and published** -- PMID 34438760 counted Iba1+ cells in ten high-power fields per sample in 25
dogs -- but reported as figures, with only the Poisson log-link contrasts given as numbers.
"Measured, reported graphically, not extractable here" is a different and more honest blocker
than either "no measured data" or a closure.
"""

from __future__ import annotations

import math
import random
import statistics
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "GENEROUS_MURINE_EFFECTOR_FRACTION",
    "MIS_SPECIFIED_QUANTITY",
    "THROUGHPUT_SWEEP_PER_DAY",
    "DensityRequirement",
    "density_requirement_monte_carlo",
    "effector_density_required",
    "nsg_lacks_the_compartment_the_rate_must_apply_in",
    "report_098s_deciding_quantity_was_mis_specified",
    "the_count_that_would_settle_it_has_been_performed",
    "throughput_floor_from_the_in_vivo_rate",
    "what_the_density_model_moves",
]

#: The quantity report 098 named as its remaining blocker, retired here.
MIS_SPECIFIED_QUANTITY: str = (
    "the fraction of an M2-polarised CANINE macrophage's phagocytic capacity that CD47 "
    "blockade restores against canine B-cell lymphoma"
)

#: A deliberately generous ceiling on the macrophage fraction of a murine lymphoma deposit.
#: Generous on the effector side makes the derived throughput floor CONSERVATIVE, which makes
#: the canine density requirement harder rather than easier. 10% is far above what a
#: xenograft deposit in a lymph-node-less host would plausibly carry.
GENEROUS_MURINE_EFFECTOR_FRACTION: float = 0.10

#: Engulfment events per macrophage per day, swept. Engulfment takes minutes and digestion
#: hours, and a tingible body macrophage visibly holds several bodies at once, so the band is
#: wide on purpose and is never collapsed to a point.
THROUGHPUT_SWEEP_PER_DAY: tuple[float, float] = (1.0, 24.0)


@dataclass(frozen=True)
class DensityRequirement:
    """The effector density the bar demands at a stated throughput and efficiency."""

    throughput_per_day: float
    efficiency: float
    effector_per_target: float
    macrophages_per_hundred_targets: float

    def __post_init__(self) -> None:
        if self.throughput_per_day <= 0:
            raise ValueError("throughput must be a positive per-day rate")
        if not 0.0 < self.efficiency <= 1.0:
            raise ValueError("engulfment efficiency must lie in (0, 1]")
        if self.effector_per_target <= 0:
            raise ValueError("a derived density requirement must be positive")
        if self.effector_per_target > 1.0:
            raise ValueError(
                f"throughput {self.throughput_per_day}/day at efficiency {self.efficiency} "
                f"demands {self.effector_per_target:.3f} macrophages per tumour cell -- more "
                "effectors than targets, which no tissue carries; the requirement is "
                "unreachable at this throughput rather than merely demanding"
            )


def report_098s_deciding_quantity_was_mis_specified() -> dict[str, object]:
    """Why the blocker report 098 named presupposes something its own source refutes."""
    return {
        "quantity_retired": MIS_SPECIFIED_QUANTITY,
        "what_it_presupposes": (
            "a suppressed engulfment capacity in M2-polarised macrophages, waiting to be "
            "restored by blockade"
        ),
        "why_the_source_refutes_it": (
            "PMID 34438760 identifies M2 macrophages BY CD204 and CD163 -- scavenger receptor A "
            "and the haemoglobin-haptoglobin scavenger receptor. The high-grade excess it "
            "measures is an excess of uptake machinery. The paper also attributes M2 "
            "polarisation TO phagocytosis of apoptotic bodies, and reports tingible body "
            "macrophages -- cells defined by a cytoplasm full of engulfed apoptotic lymphocyte "
            "debris -- in large amounts in exactly the high-grade stratum that decides."
        ),
        "what_report_098_got_right": (
            "the association between M2 density and poor outcome is real and is measured. M2 "
            "polarisation is genuinely bad for anti-tumour immunity: no IL-12, no antigen "
            "presentation, no T-cell recruitment. That is what the prognostic literature "
            "measures."
        ),
        "what_it_conflated": (
            "the immunological consequence with the mechanical act. The arm being graded uses "
            "only the mechanical act, so the prognostic association does not bear on it."
        ),
        "the_correction_is_not_a_promotion": (
            "retiring a mis-specified blocker does not close a route. It replaces one unmeasured "
            "number with two measurable ones, which is where the rest of this module goes."
        ),
    }


def throughput_floor_from_the_in_vivo_rate(
    *,
    murine_effector_fraction: float = GENEROUS_MURINE_EFFECTOR_FRACTION,
) -> dict[str, float | str]:
    """Run the measured rate backwards to bound engulfment throughput from below.

    Report 098's derived net rate is ``rho_NSG * lambda * epsilon``. An *upper* bound on the
    murine effector fraction therefore gives a *lower* bound on ``lambda * epsilon``. The
    direction matters: a generous effector ceiling yields a conservative throughput floor,
    which in turn yields a *more* demanding canine density requirement, so the chain is run
    against the arm's own best case.
    """
    if not 0.0 < murine_effector_fraction <= 1.0:
        raise ValueError("the murine effector fraction must lie in (0, 1]")
    bracket = net_rate_bracket()
    lo = min(b.net_rate_per_day for b in bracket)
    hi = max(b.net_rate_per_day for b in bracket)
    return {
        "murine_effector_fraction_ceiling": murine_effector_fraction,
        "net_rate_floor_per_day": lo,
        "net_rate_ceiling_per_day": hi,
        "throughput_times_efficiency_floor_per_day": lo / murine_effector_fraction,
        "throughput_times_efficiency_at_the_rate_ceiling_per_day": hi / murine_effector_fraction,
        "direction_of_the_argument": (
            "generous on the effector side -> conservative on throughput -> demanding on the "
            "canine density requirement. Reversing any step would make the arm look better, "
            "which is why it is not reversed."
        ),
    }


def effector_density_required(
    *, throughput_per_day: float, efficiency: float = 1.0
) -> DensityRequirement:
    """Macrophages per tumour cell needed for the phagocytic arm alone to meet the bar.

    ``rho >= bar / (lambda * epsilon)``. Expressed per hundred targets as well, because that is
    the form a pathologist counts in.
    """
    rho = LYMPHOMA_BAR_PER_DAY / (throughput_per_day * efficiency)
    return DensityRequirement(
        throughput_per_day=throughput_per_day,
        efficiency=efficiency,
        effector_per_target=rho,
        macrophages_per_hundred_targets=rho * 100.0,
    )


def nsg_lacks_the_compartment_the_rate_must_apply_in() -> dict[str, object]:
    """A structural property of the genotype, not an argued direction."""
    return {
        "genotype": "NSG mice carry the Il2rg null allele",
        "consequence": (
            "the same lesion in humans abolishes lymphoid tissue inducer cells. PMID 34261794 "
            "reports a postmortem of a child with gammac-SCID showing lymphoid structure in the "
            "thymus, spleen and appendix but 'in neither lymph nodes nor Peyer patches'."
        ),
        "why_it_matters_here": (
            "canine multicentric lymphoma is a disease OF lymph nodes -- generalised "
            "lymphadenopathy is its definition -- and PMID 34438760's canine effector density "
            "was counted in lymph node sections. Report 098's rate was therefore measured in an "
            "animal that structurally lacks the compartment the canine disease occupies and in "
            "which the canine effector was counted."
        ),
        "what_it_does_establish": (
            "that the murine measurement understates canine effector AVAILABILITY, as a "
            "property of the genotype rather than a judgement about macrophage quality"
        ),
        "what_it_does_not_establish": (
            "the canine rate. The mouse retains a spleen, which is macrophage-rich red pulp, so "
            "the murine effector fraction is not zero and no multiplier between the two "
            "compartments is derived here. A direction is not a magnitude."
        ),
        "source": "PMID 34261794 (Berteloot et al., PNAS 2021)",
    }


def density_requirement_monte_carlo(
    *,
    draws: int = 20_000,
    seed: int = 20261218,
    murine_effector_fraction: float = GENEROUS_MURINE_EFFECTOR_FRACTION,
) -> dict[str, object]:
    """Characterise the required canine density over the admissible throughput region.

    Throughput is drawn log-uniform over the swept band and additionally floored by the
    in-vivo inversion, efficiency uniform on (0, 1], and the required density computed per
    draw. Draws whose requirement exceeds one macrophage per tumour cell are counted as
    unreachable rather than silently dropped.

    **No fraction returned here is a probability of closure.** Invariant 7 makes durability a
    conjunction. What the draw gives is the scale of the count that would settle the route.
    """
    if draws < 1000:
        raise ValueError("too few draws to characterise the region")
    rng = random.Random(seed)
    floors = throughput_floor_from_the_in_vivo_rate(
        murine_effector_fraction=murine_effector_fraction
    )
    lam_floor = float(floors["throughput_times_efficiency_floor_per_day"])
    lo, hi = THROUGHPUT_SWEEP_PER_DAY
    required: list[float] = []
    unreachable = 0
    for _ in range(draws):
        lam = math.exp(rng.uniform(math.log(lo), math.log(hi)))
        eps = rng.random()
        if eps <= 0.0:
            continue
        product = lam * eps
        if product < lam_floor:
            # the in-vivo measurement already rules this corner out
            continue
        rho = LYMPHOMA_BAR_PER_DAY / product
        if rho > 1.0:
            unreachable += 1
            continue
        required.append(rho * 100.0)
    if not required:
        raise ValueError("no admissible draws; the sweep bounds are inconsistent")
    required.sort()
    return {
        "draws": draws,
        "admissible_draws": len(required),
        "unreachable_draws": unreachable,
        "throughput_times_efficiency_floor_per_day": lam_floor,
        "median_macrophages_per_hundred_targets": statistics.median(required),
        "p90_macrophages_per_hundred_targets": required[int(0.90 * (len(required) - 1))],
        "worst_macrophages_per_hundred_targets": required[-1],
        "best_macrophages_per_hundred_targets": required[0],
        "this_is_not_a_probability_of_closure": (
            "invariant 7: durability is a conjunction, never odds. The draw states the scale of "
            "a count, not the chance of a verdict."
        ),
    }


def the_count_that_would_settle_it_has_been_performed() -> dict[str, object]:
    """The blocker is not absent data. It is published data in a form that cannot be read."""
    return {
        "what_is_needed": (
            "Iba1+ macrophages per high-power field in canine high-grade B-cell nodal lymphoma, "
            "with a tumour-cell denominator, so the ratio rho can be formed"
        ),
        "whether_it_was_measured": (
            "yes. PMID 34438760 counted positively immunolabelled cells for each marker in 10 "
            "high-power fields per slide in 25 dogs, using ImageJ."
        ),
        "why_it_is_not_usable_here": (
            "the absolute medians appear only in Figures 1 and 4. The numeric values published "
            "in the tables are Poisson contrasts on a log link, which give density RATIOS "
            "between strata and no density. Reading a count off a figure axis is not a "
            "measurement this module will claim."
        ),
        "the_second_quantity": (
            "engulfment events per macrophage per day. PMID 27856424's canine phagocytosis assay "
            "is the right design but reports percent-of-macrophages-positive at a single 2-hour "
            "timepoint, which bounds the event rate only if the per-macrophage event count is "
            "also reported."
        ),
        "the_honest_blocker": (
            "measured, reported graphically, not extractable here -- which is neither 'no "
            "measured data' nor a closure. Both numbers are routine outputs of assays already "
            "run on this disease, and either a tumour-cell denominator added to the published "
            "counts or an event-count readout of the existing phagocytosis assay would settle "
            "the route."
        ),
    }


def what_the_density_model_moves() -> tuple[Claim, ...]:
    """Graded claims. One blocker retired, one structural fact, one gap that remains."""
    floors = throughput_floor_from_the_in_vivo_rate()
    lam_floor = float(floors["throughput_times_efficiency_floor_per_day"])
    requirement = effector_density_required(throughput_per_day=lam_floor)
    return (
        Claim(
            name="m2_polarisation_is_not_an_engulfment_deficit",
            statement=(
                "The M2 excess PMID 34438760 measures in high-grade canine nodal lymphoma is "
                "identified by CD204 and CD163 -- both scavenger receptors -- and the paper "
                "attributes M2 polarisation to phagocytosis of apoptotic bodies, reporting "
                "tingible body macrophages in large amounts in that stratum. Engulfment of this "
                "target in this compartment is histologically observed, so report 098's "
                "remaining blocker presupposed a suppressed capacity that its own source shows "
                "is not suppressed."
            ),
            provenance=Provenance(
                grade=Grade.MEASURED,
                source="PMID 34438760 (Vazquez et al., Animals 2021)",
                note=(
                    "The prognostic association between M2 density and poor outcome is real and "
                    "unchallenged; what is corrected is reading it as a deficit of the "
                    "mechanical act rather than of anti-tumour immunity."
                ),
            ),
            tags=("L8", "correction", "phagocytosis"),
        ),
        Claim(
            name="the_rate_decomposes_into_two_countable_quantities",
            statement=(
                f"With no suppressed capacity to restore, the phagocytic kill is "
                f"rho * lambda * epsilon. Inverting report 098's in-vivo rate against a generous "
                f"10% ceiling on the murine effector fraction floors lambda*epsilon at "
                f"{lam_floor:.4f}/day, which puts the canine requirement at "
                f"{requirement.macrophages_per_hundred_targets:.3f} macrophages per hundred "
                f"tumour cells for the arm to meet the {LYMPHOMA_BAR_PER_DAY}/day bar alone."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="canine_onc.escape.l8_effector_density_model",
                note=(
                    "Derived from report 098's transferred rate by a stated, non-circular "
                    "inversion. Generous on the effector side and therefore conservative on "
                    "throughput, which makes the density requirement harder rather than easier."
                ),
            ),
            tags=("L8", "model-form"),
        ),
        Claim(
            name="the_rate_was_measured_without_the_compartment_it_must_apply_in",
            statement=(
                "NSG mice carry the Il2rg null allele, and PMID 34261794 reports that the same "
                "lesion in humans leaves lymphoid structure in thymus, spleen and appendix but "
                "'in neither lymph nodes nor Peyer patches'. Canine multicentric lymphoma is a "
                "disease of lymph nodes, and the canine effector density was counted in lymph "
                "node. The murine measurement understates canine effector availability as a "
                "property of the genotype."
            ),
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="PMID 34261794 (Berteloot et al., PNAS 2021)",
                note=(
                    "Transfer is of a developmental consequence of a shared genetic lesion, "
                    "human to murine, which is the direction the mouse model itself was built "
                    "on. It establishes a DIRECTION and no magnitude: the mouse keeps a "
                    "macrophage-rich spleen, so no multiplier between compartments is derived."
                ),
                transfer_direction="human gammac-SCID -> murine Il2rg-null, same lesion",
                stipulated_inputs=(
                    (
                        "that the murine Il2rg-null phenotype includes the lymph node agenesis "
                        "reported for the human lesion"
                    ),
                ),
            ),
            tags=("L8", "compartment"),
        ),
        Claim(
            name="the_deciding_count_is_published_as_a_figure",
            statement=(
                "The route now turns on two routine measurements: macrophages per high-power "
                "field with a tumour-cell denominator, and engulfment events per macrophage per "
                "day. The first has been performed in this exact disease in 25 dogs, but its "
                "absolute medians appear only in figures; the published numbers are Poisson "
                "contrasts on a log link, which give ratios and no density. The second needs "
                "the existing canine phagocytosis assay read as an event count rather than as "
                "percent-positive at one timepoint."
            ),
            provenance=Provenance(
                grade=Grade.ASSUMED,
                source="canine_onc.escape.l8_effector_density_model",
                note=(
                    "Deliberately ASSUMED and load-bearing, so the route reads OPEN. The "
                    "blocker is 'measured, reported graphically, not extractable here', which "
                    "is neither an absence of data nor a closure. Reading a count off a figure "
                    "axis is not a measurement this module will claim."
                ),
            ),
            tags=("L8", "open"),
        ),
    )
