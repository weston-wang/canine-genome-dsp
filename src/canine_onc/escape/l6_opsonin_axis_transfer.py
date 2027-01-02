"""L6: the trained readout IS phagocytosis, but the opsonin axis is a separate question.

Report 165. Attacks the objection report 164 left binding, and finds it narrower than report 163
stated and still not discharged.

Report 163 bounded the persistence of a trained resident-myeloid state and named one limitation as
binding: what has been measured to persist is epigenetic reprogramming and an inflammatory
transcriptional phenotype, while the requirement is on a **phagocytic index against an opsonised
target**. It said no published work connects their decay constants. That was too strong in one
direction and not strong enough in another.

Too strong: the trained readout has been measured as phagocytosis
--------------------------------------------------------------------
Four studies measure engulfment itself, not cytokines:

* **PMID 34740960** trained differentiated mouse bone-marrow macrophages with beta-glucan, washed
  the agonist out, rested the cells three days, and found they "phagocytosed significantly more
  pHrodo-labelled bacteria particles over time than control BMDM", confirmed by viable bacterial
  counts. Protection lasted at least 7 days and physiologic protection at least 14.
* The same paper **adoptively transferred** those trained macrophages into naive mice and reproduced
  the protective phenotype, which shows the state is carried by the cell rather than by the milieu
  it was trained in -- an interruption test, not a correlation.
* That paper also argues the readout report 163 worried about is the *less* reliable one: "examination
  of direct antimicrobial functions, such as phagocytosis ... rather than reliance on cytokine
  production alone, is a more accurate metric". The field's own methodological position runs against
  report 163's framing.
* **PMID 36297197** is the bridge. In channel catfish, beta-glucan changed H3K4me1/me3 and
  H3K27ac/me3 distributions, and KEGG analysis mapped those changes onto "genes controlling
  phagocytosis, phagosome functions", with flow-cytometric phagocytosis raised and protection at one
  month. The epigenetic readout and the phagocytic readout are tied **in the same experiment**.
* **PMID 31883447** adds a second large domestic mammal: caprine monocytes trained with a yeast
  beta-glucan showed "enhanced cell survival and high phagocytic ability", with newborn goats
  responding in vivo.

Report 163's second objection narrows as well. **PMID 38279580** trained mice systemically with
beta-glucan and found histone modification in **alveolar macrophages** and enhanced efferocytosis --
the same resident mucosal pool PMID 30794653 found untrained after aerosol BCG. A resident pool at a
mucosal site can be trained; that negative result is specific to its stimulus, not a property of
resident pools.

Not strong enough: the opsonin axis is a different receptor system
------------------------------------------------------------------
Every one of those measurements engages pattern-recognition or complement receptors against a
**microbial** target. Report 162's requirement is on CD47-blockade-licensed, calreticulin/LRP1-driven
engulfment of an **antibody-opsonised tumour cell**. Nothing above tests that axis. Report 163 asked
whether the inflammatory readout transfers to the phagocytic one; the sharper question is whether a
trained *phagocytic* capacity transfers across opsonin axes.

The model
---------
Let ``sigma`` be the fraction of the trained enhancement that acts **downstream of receptor choice**
-- phagosome maturation, actin remodelling, the metabolic and mitochondrial capacity to engulf, and
lysosomal processing -- and so applies whichever receptor initiates engulfment. Then only
``sigma * e`` of the measured index increase is available, and the requirement becomes::

    sigma * e * tau * A  >=  required_priming_fraction()

``required_shared_fraction`` inverts that. **Report 164's threshold is this report's ``sigma = 1``
boundary**, recovered to the last digit, which is what makes this a refinement of report 164 rather
than a competing calculation.

What it costs, and it is not cheap
----------------------------------
At report 164's worst region and the cellular-ceiling persistence, the governing MGMT-proficient
stratum needs:

=========================  ====================  ==========================
reference induction t1/2   worst-region mean A   required shared fraction
=========================  ====================  ==========================
0.25 d                     0.8133                0.6144
0.5 d                      0.7348                0.6800
1.0 d                      0.6015                0.8308
2.0 d                      0.4368                1.1439  (impossible)
3.0 d                      0.3423                1.4599  (impossible)
=========================  ====================  ==========================

So more than six-tenths of the trained phagocytic enhancement must be receptor-independent even at
the fastest induction considered, more than four-fifths at a one-day induction half-time, and beyond
two days no value of ``sigma`` suffices. The MGMT-deficient stratum needs only 0.13 to 0.31. **This
tightens the route's residue rather than relieving it**: two unmeasured quantities now trade off
against each other inside a joint feasible region, and the governing stratum sits near its edge.

What argues that sigma is substantial, without measuring it
-----------------------------------------------------------
PMID 34740960 attributes the trained phenotype to "sustained enhancements in glycolytic and oxidative
metabolism, increased mitochondrial mass, and membrane potential" and reports the training to be
independent of Dectin-1 and TLR-2 -- that is, independent of the receptors that *initiated* it.
PMID 36297197's KEGG mapping names phagosome function, which is downstream of every engulfment
receptor. Both point at capacity rather than recognition. Neither assigns a number, and this report
does not assign one either: it publishes the threshold and sweeps the parameter.

Limitations
-----------
No canine measurement of anything here. No measurement of ``sigma`` in any species. No trained-
phagocytosis observation against an antibody-opsonised target, let alone a CD47-blocked tumour cell.
The persistence observations with a phagocytic readout run 7 days to one month, far short of the six
months report 163 cited for an epigenetic readout, so the long persistence and the right readout have
not been demonstrated in the same experiment. And the goat and catfish results are large-mammal and
teleost respectively, which widens taxonomic coverage without narrowing the transfer to dog.

Source credit: report 160 (index magnitudes and the priming requirement), report 162 (activation
model), report 163 (persistence bounds and the readout objection this report sharpens), report 164
(the worst-region activation this report consumes, and the sigma = 1 limit it recovers).
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_persistence_ceiling import worst_cellular_ceiling_days
from canine_onc.escape.l6_molecular_penetration import POLYAMINE_IGG_MULTIPLIER_BRACKET
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    KINETIC_TRANSFER_FLOOR,
    required_priming_fraction,
)
from canine_onc.escape.l6_space_time_composition import (
    largest_reference_induction_half_time,
    regional_activation,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "ADOPTIVE_TRANSFER_SHOWS_THE_STATE_IS_CELL_INTRINSIC",
    "A_RESIDENT_MUCOSAL_POOL_WAS_TRAINED_AFTER_ALL",
    "SHARED_MACHINERY_SWEEP",
    "THE_EPIGENETIC_TO_PHAGOCYTIC_BRIDGE_EXISTS_IN_ONE_EXPERIMENT",
    "THE_FIELD_PREFERS_THE_PHAGOCYTIC_READOUT",
    "THE_OPSONIN_AXIS_IS_THE_RESIDUAL",
    "TRAINED_PHAGOCYTIC_OBSERVATIONS",
    "PhagocyticObservation",
    "SharedMachineryRequirement",
    "axis_transfer_monte_carlo",
    "decide_opsonin_axis_transfer",
    "largest_reference_induction_half_time_at",
    "opsonin_axis_transfer_claim",
    "report_164_is_the_fully_shared_limit",
    "required_shared_fraction",
    "shared_fraction_grid",
    "sweep_shared_machinery_fraction",
    "the_joint_feasible_region",
    "the_readout_mismatch_is_narrower_than_report_163_stated",
    "the_site_objection_is_narrower_too",
    "what_still_separates_the_axes",
    "what_the_axis_transfer_does_not_show",
]

SHARED_MACHINERY_SWEEP: tuple[float, float] = (0.1, 1.0)
"""Bracket for the receptor-independent fraction of the trained enhancement."""

THE_FIELD_PREFERS_THE_PHAGOCYTIC_READOUT: str = (
    "PMID 34740960 argues the readout report 163 treated as the available one is the less reliable "
    "one: 'examination of direct antimicrobial functions, such as phagocytosis, ROS production, "
    "microbial killing, and leukocyte recruitment, rather than reliance on cytokine production "
    "alone, is a more accurate metric of the ability of an agent to confer trained immunity.' The "
    "field's own methodological position runs against report 163's framing of the mismatch."
)

ADOPTIVE_TRANSFER_SHOWS_THE_STATE_IS_CELL_INTRINSIC: str = (
    "PMID 34740960 trained differentiated macrophages ex vivo, washed the agonist out, rested them "
    "three days, and transferred them into naive mice, where they reproduced the protective "
    "phenotype. The trained state therefore travels with the cell rather than with the milieu that "
    "induced it. That is an interruption test of the mechanism, not a correlation, and it is the "
    "strongest single reason to treat the state as a property of the effector."
)

THE_EPIGENETIC_TO_PHAGOCYTIC_BRIDGE_EXISTS_IN_ONE_EXPERIMENT: str = (
    "PMID 36297197 measured H3K4me1/me3 and H3K27ac/me3 redistribution and mapped it by KEGG onto "
    "'genes controlling phagocytosis, phagosome functions', with flow-cytometric phagocytosis raised "
    "and protection at one month. The readout that persists and the readout the requirement is on "
    "are tied in a single experiment. It is a teleost, so it widens taxonomic coverage without "
    "narrowing the transfer to dog."
)

THE_OPSONIN_AXIS_IS_THE_RESIDUAL: str = (
    "Every trained-phagocytosis measurement here engages pattern-recognition or complement receptors "
    "against a microbial target. The requirement is on CD47-blockade-licensed, calreticulin/LRP1-"
    "driven engulfment of an antibody-opsonised tumour cell. Report 163 asked whether the "
    "inflammatory readout transfers to the phagocytic one; the sharper question, and the one that "
    "remains open, is whether a trained phagocytic capacity transfers across opsonin axes."
)

A_RESIDENT_MUCOSAL_POOL_WAS_TRAINED_AFTER_ALL: str = (
    "Report 163 carried PMID 30794653's untrained bovine alveolar macrophages as an open counter-"
    "finding. PMID 38279580 trained mice systemically with beta-glucan and found histone "
    "modification in alveolar macrophages and enhanced efferocytosis -- the same resident mucosal "
    "pool. A resident pool at a mucosal site can be trained, so the bovine negative is specific to "
    "its stimulus and readout rather than a property of resident pools. The objection narrows; it "
    "does not vanish, because the two results are in different species with different agonists."
)


# --------------------------------------------------------------------------------------
# The observations
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class PhagocyticObservation:
    """One published measurement of a trained myeloid state whose readout is engulfment."""

    compartment: str
    species: str
    observed_days: float
    target: str
    receptor_axis: str
    pmid: str
    is_resident_pool: bool
    carries_an_epigenetic_measurement: bool
    target_is_antibody_opsonised: bool

    def __post_init__(self) -> None:
        if self.observed_days <= 0.0:
            raise ValueError("observed_days must be positive")
        if not self.target or not self.receptor_axis:
            raise ValueError("target and receptor_axis must both be named")
        if not self.pmid.isdigit():
            raise ValueError("pmid must be digits")

    @property
    def is_the_required_axis(self) -> bool:
        """Whether this is the axis the requirement is on: an antibody-opsonised target.

        A declared field, not a substring test on ``receptor_axis``. A match on prose would read
        "not antibody-opsonised" as a positive, which is the kind of defect this package's own
        detectors exist to catch.
        """
        return self.target_is_antibody_opsonised


TRAINED_PHAGOCYTIC_OBSERVATIONS: tuple[PhagocyticObservation, ...] = (
    PhagocyticObservation(
        compartment="differentiated bone-marrow macrophages, agonist washed out, rested 3 days",
        species="mouse",
        observed_days=7.0,
        target="pHrodo-labelled S. aureus particles and viable P. aeruginosa",
        receptor_axis="pattern recognition; training itself Dectin-1 and TLR-2 independent",
        pmid="34740960",
        is_resident_pool=False,
        carries_an_epigenetic_measurement=False,
        target_is_antibody_opsonised=False,
    ),
    PhagocyticObservation(
        compartment="macrophages and neutrophils",
        species="channel catfish",
        observed_days=30.0,
        target="Edwardsiella ictaluri and E. piscicida",
        receptor_axis="pattern recognition, with phagosome gene sets named by KEGG",
        pmid="36297197",
        is_resident_pool=False,
        carries_an_epigenetic_measurement=True,
        target_is_antibody_opsonised=False,
    ),
    PhagocyticObservation(
        compartment="circulating monocytes, trained in vitro",
        species="caprine (newborn goat)",
        observed_days=11.0,
        target="LPS challenge with phagocytic ability and respiratory burst as readouts",
        receptor_axis="pattern recognition",
        pmid="31883447",
        is_resident_pool=False,
        carries_an_epigenetic_measurement=False,
        target_is_antibody_opsonised=False,
    ),
    PhagocyticObservation(
        compartment="alveolar macrophages, a resident mucosal pool",
        species="mouse",
        observed_days=7.0,
        target="apoptotic cells (efferocytosis)",
        receptor_axis="apoptotic-cell recognition, not antibody-opsonised",
        pmid="38279580",
        is_resident_pool=True,
        carries_an_epigenetic_measurement=True,
        target_is_antibody_opsonised=False,
    ),
)
"""Trained-state observations whose readout is engulfment rather than cytokine output."""


def the_readout_mismatch_is_narrower_than_report_163_stated() -> dict[str, object]:
    """What report 163 said no work connects, and what in fact connects part of it."""
    with_epigenetics = tuple(
        o.pmid for o in TRAINED_PHAGOCYTIC_OBSERVATIONS if o.carries_an_epigenetic_measurement
    )
    return {
        "report_163_claim": (
            "what persists is an inflammatory and epigenetic phenotype, the requirement is on a "
            "phagocytic index, and no published work ties their decay constants"
        ),
        "n_observations_with_a_phagocytic_readout": len(TRAINED_PHAGOCYTIC_OBSERVATIONS),
        "observations_also_carrying_an_epigenetic_measurement": with_epigenetics,
        "longest_phagocytic_readout_days": max(
            o.observed_days for o in TRAINED_PHAGOCYTIC_OBSERVATIONS
        ),
        "what_survives_of_the_objection": (
            "the decay-constant half. No experiment shows a phagocytic enhancement persisting for "
            "the six months report 163 cited for an epigenetic readout; the phagocytic observations "
            "run 7 days to one month. The long persistence and the right readout have not been "
            "demonstrated together."
        ),
        "what_does_not_survive": (
            "the claim that nothing connects the readouts. PMID 36297197 ties histone redistribution "
            "to phagocytosis and phagosome gene sets in one experiment, and PMID 34740960 shows the "
            "phagocytic enhancement is carried by the cell through adoptive transfer."
        ),
        "the_field_prefers_this_readout": THE_FIELD_PREFERS_THE_PHAGOCYTIC_READOUT,
        "bridge": THE_EPIGENETIC_TO_PHAGOCYTIC_BRIDGE_EXISTS_IN_ONE_EXPERIMENT,
        "interruption_test": ADOPTIVE_TRANSFER_SHOWS_THE_STATE_IS_CELL_INTRINSIC,
    }


def the_site_objection_is_narrower_too() -> dict[str, object]:
    """Report 163's bovine counter-finding, set beside a resident mucosal pool that was trained."""
    trained_resident = tuple(
        o for o in TRAINED_PHAGOCYTIC_OBSERVATIONS if o.is_resident_pool
    )
    return {
        "report_163_counter_finding": "PMID 30794653: bovine alveolar macrophages not trained by aerosol BCG",
        "counter_to_the_counter": tuple(o.pmid for o in trained_resident),
        "same_compartment": "alveolar macrophages, a resident mucosal pool",
        "difference_in_stimulus": (
            "aerosol BCG in the bovine negative, systemic beta-glucan in the murine positive. A "
            "systemic agonist reaches the resident pool through the circulation and through "
            "progenitor reprogramming; an aerosol one does not necessarily train the cell it lands "
            "on."
        ),
        "difference_in_readout": (
            "cytokine response to secondary stimulation in the bovine negative, efferocytosis and "
            "histone modification in the murine positive"
        ),
        "status": "NARROWED, NOT DISCHARGED",
        "why_not_discharged": (
            "the two results are in different species with different agonists and different "
            "readouts, so neither refutes the other. What changes is that 'resident pools cannot be "
            "trained' is no longer a tenable reading of the bovine result."
        ),
        "finding": A_RESIDENT_MUCOSAL_POOL_WAS_TRAINED_AFTER_ALL,
    }


# --------------------------------------------------------------------------------------
# The shared-machinery requirement
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class SharedMachineryRequirement:
    """What one (stratum, induction speed) pair demands of receptor-independent capacity."""

    stratum: str
    index_increase: float
    reference_induction_half_time_days: float
    worst_region_mean_activation: float
    required_shared_fraction: float

    def __post_init__(self) -> None:
        if self.required_shared_fraction <= 0.0:
            raise ValueError("the required shared fraction must be positive")

    @property
    def is_reachable(self) -> bool:
        """A fraction above one asks for more enhancement than was measured."""
        return self.required_shared_fraction <= 1.0


def required_shared_fraction(index_increase: float, mean_activation: float) -> float:
    """Receptor-independent fraction needed, given an index increase and a mean activation.

    Inverts ``sigma * e * tau * A >= required_priming_fraction()`` at the kinetic transfer floor.
    """
    if index_increase <= 0.0:
        raise ValueError("the index increase must be positive")
    if not 0.0 < mean_activation <= 1.0:
        raise ValueError("mean activation must lie in (0, 1]")
    return required_priming_fraction() / (index_increase * KINETIC_TRANSFER_FLOOR * mean_activation)


def _worst_region_activation(reference_days: float) -> float:
    """Mean activation in report 164's worst region at the cellular-ceiling persistence."""
    return regional_activation(
        reference_days, POLYAMINE_IGG_MULTIPLIER_BRACKET[0], worst_cellular_ceiling_days()
    ).achieved_mean_activation


def shared_fraction_grid(
    reference_induction_half_times: tuple[float, ...] = (0.25, 0.5, 1.0, 2.0, 3.0),
) -> tuple[SharedMachineryRequirement, ...]:
    """What each stratum demands of receptor-independent capacity, across induction speeds."""
    rows: list[SharedMachineryRequirement] = []
    for label, increase in (
        ("MGMT-proficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]),
        ("MGMT-deficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1]),
    ):
        for reference in reference_induction_half_times:
            activation = _worst_region_activation(reference)
            rows.append(
                SharedMachineryRequirement(
                    stratum=label,
                    index_increase=increase,
                    reference_induction_half_time_days=reference,
                    worst_region_mean_activation=activation,
                    required_shared_fraction=required_shared_fraction(increase, activation),
                )
            )
    return tuple(rows)


def largest_reference_induction_half_time_at(shared_fraction: float) -> float | None:
    """Slowest best-region induction the worst region tolerates at a given shared fraction.

    Returns ``None`` when no induction speed suffices, which happens once the shared fraction falls
    below the value that even perfect activation would need. Both bracket endpoints are tested
    before the search runs, so a saturated endpoint can never be returned as an answer.
    """
    if not 0.0 < shared_fraction <= 1.0:
        raise ValueError("the shared fraction must lie in (0, 1]")
    needed_activation = required_shared_fraction(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], 1.0
    ) / shared_fraction
    if needed_activation > 1.0:
        return None
    lo, hi = 1e-4, 1000.0
    if _worst_region_activation(lo) < needed_activation:
        return None
    if _worst_region_activation(hi) >= needed_activation:
        raise RuntimeError(
            "induction slower than the search bracket's top still clears; widen the bracket rather "
            "than returning its endpoint"
        )
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if _worst_region_activation(mid) >= needed_activation:
            lo = mid
        else:
            hi = mid
    return lo


def the_joint_feasible_region(
    shared_fractions: tuple[float, ...] = (0.5, 0.6, 0.7, 0.8, 0.9, 1.0),
) -> tuple[dict[str, object], ...]:
    """The frontier over the two unmeasured quantities, at the governing stratum."""
    return tuple(
        {
            "shared_fraction": fraction,
            "max_reference_induction_half_time_days": (
                largest_reference_induction_half_time_at(fraction)
            ),
            "feasible": largest_reference_induction_half_time_at(fraction) is not None,
        }
        for fraction in shared_fractions
    )


def report_164_is_the_fully_shared_limit() -> dict[str, object]:
    """Consistency check: report 164's threshold is this report's ``sigma = 1`` boundary."""
    here = largest_reference_induction_half_time_at(1.0)
    there = largest_reference_induction_half_time(worst_cellular_ceiling_days())
    assert here is not None and there is not None
    return {
        "report_164_threshold_days": there,
        "this_report_at_sigma_one_days": here,
        "relative_difference": abs(here - there) / there,
        "they_agree": math.isclose(here, there, rel_tol=1e-6),
        "why_this_matters": (
            "report 164 priced the composition assuming the whole measured index increase is "
            "available. That is this report's sigma = 1 corner. Recovering it exactly is what makes "
            "this a refinement of report 164 rather than a competing calculation, in the same way "
            "report 162 recovered report 161 as its memoryless limit."
        ),
    }


def what_still_separates_the_axes() -> dict[str, object]:
    """The residual, with the mechanistic argument for a substantial shared fraction."""
    return {
        "the_measured_axis": (
            "pattern-recognition and complement-mediated engulfment of microbial targets, plus one "
            "apoptotic-cell efferocytosis readout"
        ),
        "the_required_axis": (
            "CD47-blockade-licensed, calreticulin/LRP1-driven engulfment of an antibody-opsonised "
            "tumour cell"
        ),
        "arguments_that_sigma_is_substantial": (
            (
                "PMID 34740960 attributes the trained phenotype to sustained enhancements in "
                "glycolytic and oxidative metabolism, increased mitochondrial mass and membrane "
                "potential -- capacity to engulf, not capacity to recognise"
            ),
            (
                "the same paper reports the training to be independent of Dectin-1 and TLR-2, i.e. "
                "independent of the receptors that initiated it, which is evidence that the state "
                "is not receptor-specific even on the inducing side"
            ),
            (
                "PMID 36297197's KEGG mapping names phagosome function, which lies downstream of "
                "every engulfment receptor"
            ),
        ),
        "why_none_of_them_is_a_number": (
            "each shows that part of the enhancement is downstream of recognition. None partitions "
            "the enhancement, and a partition is what sigma is. This report publishes the threshold "
            "and sweeps the parameter rather than assigning it."
        ),
        "what_would_measure_it": (
            "the same trained-macrophage preparation assayed against an antibody-opsonised target "
            "with and without CD47 blockade, compared against its microbial-target enhancement in "
            "the same experiment. That is one assay, and its result would be a number."
        ),
        "finding": THE_OPSONIN_AXIS_IS_THE_RESIDUAL,
    }


# --------------------------------------------------------------------------------------
# Robustness
# --------------------------------------------------------------------------------------


def _shared_fraction_closes(shared_fraction: float) -> bool:
    """Whether the governing stratum clears at this shared fraction and a one-day induction."""
    return (
        required_shared_fraction(
            ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], _worst_region_activation(1.0)
        )
        <= shared_fraction
    )


def sweep_shared_machinery_fraction() -> object:
    """Sweep the receptor-independent fraction from a tenth to the whole enhancement.

    The bracket can refuse: at the floor almost nothing transfers across opsonin axes and the
    governing stratum fails, at the ceiling everything transfers and the requirement reduces to
    report 164's. The threshold sits strictly inside.
    """
    lo, hi = SHARED_MACHINERY_SWEEP
    return sweep(
        "receptor-independent fraction of the trained phagocytic enhancement",
        lo,
        hi,
        _shared_fraction_closes,
        contingent_on=(
            "a one-day best-region induction half-time",
            "report 164's worst region and the cellular-ceiling persistence",
            "the MGMT-proficient stratum, which report 120's rule makes governing",
        ),
    )


def axis_transfer_monte_carlo(n: int = 20000, seed: int = 165) -> dict[str, object]:
    """Sample the shared fraction and the induction half-time jointly, at the worst region.

    Both are unmeasured and both priors admit failure. The shared fraction is drawn uniformly, which
    is the natural prior for a partition of a fixed quantity; the induction half-time log-uniformly,
    as in report 164.
    """
    rng = random.Random(seed)
    ref_lo, ref_hi = 0.1, 20.0
    met = {"MGMT-proficient": 0, "MGMT-deficient": 0}
    for _ in range(n):
        shared = rng.uniform(*SHARED_MACHINERY_SWEEP)
        reference = math.exp(rng.uniform(math.log(ref_lo), math.log(ref_hi)))
        activation = _worst_region_activation(reference)
        for label, increase in (
            ("MGMT-proficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]),
            ("MGMT-deficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1]),
        ):
            if required_shared_fraction(increase, activation) <= shared:
                met[label] += 1
    return {
        "n_samples": n,
        "shared_fraction_prior": f"uniform on {SHARED_MACHINERY_SWEEP}",
        "induction_prior_days": (ref_lo, ref_hi),
        "fraction_meeting_the_governing_stratum": met["MGMT-proficient"] / n,
        "fraction_meeting_the_permissive_stratum": met["MGMT-deficient"] / n,
        "both_priors_admit_failure": True,
        "the_governing_stratum_is_the_minority_outcome": met["MGMT-proficient"] < n // 2,
        "what_this_is_not": (
            "a probability that the arm works. Both priors are stipulations over unmeasured "
            "quantities, so the figure is a property of the brackets as much as of the biology. The "
            "publishable quantities are the thresholds in shared_fraction_grid and the frontier in "
            "the_joint_feasible_region."
        ),
    }


# --------------------------------------------------------------------------------------
# Decision
# --------------------------------------------------------------------------------------


def what_the_axis_transfer_does_not_show() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "That L6 is closed. It narrows both of report 163's remaining objections and discharges "
            "neither. The route remains PARTIAL and the programme NOT DURABLE."
        ),
        (
            "Any value for the receptor-independent fraction. Nothing measures it in any species. "
            "What this report adds is a threshold -- 0.61 at the fastest induction considered, 0.83 "
            "at a one-day induction half-time, and unreachable beyond two days -- which makes the "
            "requirement harder to meet, not easier."
        ),
        (
            "A trained-phagocytosis measurement on the required axis. Every observation here engages "
            "pattern-recognition or complement receptors against a microbial target, or apoptotic-"
            "cell recognition. None involves an antibody-opsonised target and none involves CD47 "
            "blockade."
        ),
        (
            "The long persistence and the right readout in the same experiment. The phagocytic "
            "observations run 7 days to one month; report 163's six-month figure is for an "
            "epigenetic and inflammatory readout. Those have not been demonstrated together."
        ),
        (
            "That PMID 38279580 refutes PMID 30794653. They differ in species, agonist and readout, "
            "so neither refutes the other. What it establishes is only that a resident mucosal pool "
            "CAN be trained, which removes one reading of the bovine negative."
        ),
        (
            "Any canine number. Mouse, caprine and teleost here; mouse, human and bovine in report "
            "163. The goat result widens taxonomic coverage without narrowing the transfer to dog."
        ),
        (
            "That the Monte Carlo fraction is a probability the arm works. Both priors are "
            "stipulations over unmeasured quantities. The thresholds and the frontier are the "
            "publishable quantities; the fraction is reported so the prior-dependence is visible."
        ),
    )


def decide_opsonin_axis_transfer() -> dict[str, object]:
    """Decide what report 165 moves."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    grid = shared_fraction_grid()
    governing = tuple(r for r in grid if r.stratum == "MGMT-proficient")
    permissive = tuple(r for r in grid if r.stratum == "MGMT-deficient")
    summary = program_closure_summary()
    return {
        "term_priced": "whether a trained phagocytic capacity transfers across opsonin axes",
        "readout_mismatch_status": "NARROWED, NOT DISCHARGED",
        "site_objection_status": the_site_objection_is_narrower_too()["status"],
        "n_phagocytic_readout_observations": len(TRAINED_PHAGOCYTIC_OBSERVATIONS),
        "observations_on_the_required_axis": sum(
            1 for o in TRAINED_PHAGOCYTIC_OBSERVATIONS if o.is_the_required_axis
        ),
        "required_shared_fraction_at_a_one_day_induction": next(
            r.required_shared_fraction
            for r in governing
            if r.reference_induction_half_time_days == 1.0
        ),
        "required_shared_fraction_at_the_fastest_induction": min(
            r.required_shared_fraction for r in governing
        ),
        "governing_stratum_is_unreachable_beyond": min(
            (
                r.reference_induction_half_time_days
                for r in governing
                if not r.is_reachable
            ),
            default=None,
        ),
        "permissive_stratum_is_reachable_throughout": all(r.is_reachable for r in permissive),
        "report_164_recovered_at_sigma_one": report_164_is_the_fully_shared_limit()["they_agree"],
        "sweep_verdict": sweep_shared_machinery_fraction().verdict.name,
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL" if "L6" in summary["partial"] else "MOVED",
        "programme_verdict": summary["verdict"],
        "what_changed": (
            "report 163's binding objection is narrower than it stated: the trained readout has been "
            "measured as phagocytosis in four studies, tied to histone redistribution in one "
            "experiment, and shown cell-intrinsic by adoptive transfer, while its second objection "
            "loses the reading that resident pools cannot be trained. But the sharper question the "
            "narrowing exposes -- whether trained phagocytic capacity transfers across opsonin axes "
            "-- carries a threshold of 0.61 to 0.83 on the governing stratum and is unreachable "
            "beyond a two-day induction half-time. The residue is now two coupled unmeasured "
            "quantities with a joint feasible region, and the governing stratum sits near its edge."
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no observation is on the required opsonin "
            "axis, and the long persistence and the phagocytic readout have not been demonstrated "
            "in the same experiment"
        ),
    }


def opsonin_axis_transfer_claim() -> Claim:
    """The graded claim."""
    grid = shared_fraction_grid()
    governing = tuple(r for r in grid if r.stratum == "MGMT-proficient")
    at_one_day = next(r for r in governing if r.reference_induction_half_time_days == 1.0)
    fastest = min(r.required_shared_fraction for r in governing)
    return Claim(
        name="L6 readout objection narrows to an opsonin-axis question with a hard threshold",
        statement=(
            "Report 163 named as binding that what persists is an inflammatory and epigenetic "
            "phenotype while the requirement is on a phagocytic index, and said no work connects "
            "them. Four studies measure engulfment itself: PMID 34740960 found differentiated mouse "
            "macrophages, agonist washed out and rested three days, phagocytosed significantly more "
            "labelled bacteria, reproduced the protection by adoptive transfer into naive mice, and "
            "argued that phagocytosis rather than cytokine output is the more accurate metric of "
            "training; PMID 36297197 tied H3K4 and H3K27 redistribution by KEGG to genes controlling "
            "phagocytosis and phagosome function with raised phagocytosis at one month; PMID "
            "31883447 found enhanced phagocytic ability in caprine monocytes; PMID 38279580 found "
            "histone modification and enhanced efferocytosis in alveolar macrophages, the same "
            "resident mucosal pool PMID 30794653 found untrained, which removes the reading that "
            "resident pools cannot be trained. The objection does not vanish: the phagocytic "
            "observations run 7 days to one month against report 163's six months for an epigenetic "
            "readout, and every one engages pattern-recognition, complement or apoptotic-cell "
            "receptors against a non-tumour target, whereas the requirement is on CD47-blockade-"
            "licensed, calreticulin/LRP1-driven engulfment of an antibody-opsonised tumour cell. "
            "Writing sigma for the fraction of the enhancement acting downstream of receptor choice, "
            f"the governing stratum needs sigma >= {fastest:.4f} at the fastest induction "
            f"considered, {at_one_day.required_shared_fraction:.4f} at a one-day induction half-time, "
            "and no value of sigma suffices beyond two days; the permissive stratum needs 0.13 to "
            "0.31. Report 164's threshold is recovered exactly as this report's sigma = 1 corner. "
            "The route's residue is therefore two coupled unmeasured quantities with a joint "
            "feasible region whose edge the governing stratum sits near -- a tightening, not a "
            "relief."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 34740960 (beta-glucan-trained differentiated murine macrophages: enhanced "
                "phagocytosis after washout and rest, adoptive transfer reproduces protection, "
                "Dectin-1 and TLR-2 independent, protection at least 7 days and physiologic "
                "protection at least 14, sustained glycolytic and oxidative enhancement with "
                "increased mitochondrial mass and membrane potential); PMID 36297197 (channel "
                "catfish: H3K4me1/me3 and H3K27ac/me3 redistribution mapped to phagocytosis and "
                "phagosome gene sets, raised phagocytosis and protection at one month); PMID "
                "31883447 (caprine monocytes: enhanced survival and phagocytic ability; newborn "
                "goats in vivo); PMID 38279580 (systemic beta-glucan: histone modification in "
                "alveolar macrophages and enhanced efferocytosis); reports 160, 162, 163 and 164 for "
                "the requirement, the activation model, the persistence bounds and the worst-region "
                "activation"
            ),
            note=(
                "Narrows both of report 163's remaining objections without discharging either, and "
                "makes the requirement harder rather than easier by exposing a second unmeasured "
                "quantity. Report 164 is recovered as the sigma = 1 corner, which fixes the "
                "calibration. No observation is on the required opsonin axis and none combines the "
                "long persistence with the phagocytic readout."
            ),
            transfer_direction=(
                "murine bone-marrow and alveolar macrophages, caprine monocytes and teleost "
                "phagocytes to canine CNS resident myeloid cells; microbial, LPS and apoptotic-cell "
                "targets to an antibody-opsonised, CD47-blocked tumour cell; beta-glucan training "
                "to alkylator-induced calreticulin priming"
            ),
            scope="stratum",
            scope_fraction=0.5,
            scope_basis=(
                "the MGMT-proficient stratum, whose fraction of canine lymphoma is unmeasured and "
                "which report 120's rule makes governing at any non-zero size"
            ),
            transferred_value=max(o.observed_days for o in TRAINED_PHAGOCYTIC_OBSERVATIONS),
            transferred_from=(
                "the longest persistence of a trained state measured with a phagocytic readout, in "
                "channel catfish"
            ),
            stipulated_inputs=(
                (
                    "that the trained enhancement partitions into a receptor-specific part and a "
                    "receptor-independent part, so that a single fraction sigma describes transfer "
                    "across opsonin axes"
                ),
                (
                    "that sigma is the same for the calreticulin/LRP1 axis as for any other "
                    "non-inducing receptor, which no experiment tests"
                ),
                (
                    "report 164's worst-region activation and every stipulation beneath it, "
                    "including induction rate proportional to delivered concentration"
                ),
                (
                    "that a phagocytic enhancement measured at 7 to 30 days would still be present "
                    "at the dosing interval, which report 163's cell-intrinsic bounds support but "
                    "which no phagocytic-readout experiment has shown directly"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "trained-immunity", "opsonin-axis", "report-165"),
    )
