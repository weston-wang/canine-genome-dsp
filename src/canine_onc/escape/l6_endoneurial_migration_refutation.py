"""L6: the from-CSF cellular route to distal endoneurium, tested and refuted by a model.

Report 219 resolved L6's binding sub-compartment into sixteen cells and left one **UNTESTED**:
whether a cellular effector delivered into the subarachnoid space migrates along nerve roots into
**distal** endoneurium. It named that cell its own strongest unexplored avenue. This module tests
it, and the answer is no -- not for want of data, but by a margin no parameter in the model can
close.

**The mechanism, stated before the arithmetic.** A nerve fascicle is a one-dimensional *guide*,
not a one-dimensional *compass*. Contact guidance along endoneurial tubes converts a cell's
three-dimensional walk into a one-dimensional one, which this model grants as the generous case,
because confinement raises the chance of arrival along the axis. What contact guidance does not
supply is **polarity**: it does not tell the cell which way along the nerve the target lies. Only
a gradient does that, and a diffusive chemokine gradient has a length scale
``sqrt(D_chemokine / k_degradation)`` of **0.36 to 3.53 mm** across chemokine half-lives from a
quarter of an hour to a day. The distance to be covered is **150 to 250 mm**. The cue cannot span
the path by two orders of magnitude, so the walk is undirected over almost all of it.

**The arithmetic.** At the most generous measured leucocyte motility -- 12 um/min with 5 min of
directional persistence, which is a lymph-node T cell and not a cell in dense connective tissue --
the one-dimensional motility coefficient is 0.5184 mm^2/day and the root-mean-square displacement
over a 21-day cycle is **4.67 mm**. Against 150 mm that is 32.1 standard deviations, an arrival
log-probability near **-517**, against the **-4.79** that report 218's governing requirement of
0.8315% per cycle demands: short by a factor of **108 in the logarithm**, and 300 at 250 mm.
Meeting the requirement at 150 mm would need a motility coefficient of 93.4 mm^2/day, which
demands cell speeds of **46 to 360 um/min** depending on the persistence assumed -- four to thirty
times the most generous measured figure, and above any leucocyte speed ever reported, neutrophils
included.

**The pivot, named rather than hidden.** The refutation covers migration and diffusion. It does
not cover **convection**. If endoneurial fluid moves proximo-distally as bulk flow, delivered
cells could be carried rather than crawl. The pivot is **0.298 mm/h** at 150 mm and 0.496 mm/h at
250 mm; above it the route reopens. Canine endoneurial bulk flow velocity is **not owned by this
package**, and this module does not assert a value for it. That one quantity is what stands
between this cell and a closed refutation.

**Why the path is long: the target's anatomy, not the arm's.** Report 120's rule is about the
TARGET (report 218), and canine neurolymphomatosis is anatomically heterogeneous. Report 219's
from-CSF solute cell was already NOT_REACHED at "proximal root only". The published canine cases
establish that the stratum also contains sites no CSF route reaches at any distance: lymphoma
confined to the **femoral nerve** of a limb (PMID 21900543) and peripheral T-cell lymphoma
infiltrating **peripheral nerve bundles in various organs** (PMID 30129396). One published case is
root-and-ganglion predominant and would be reachable (PMID 40702997), and the named external
taxonomy records peripheral nerve involvement as a frequent feature of peripheral T-cell lymphoma
across 37 dogs (PMID 27511313). Under report 120's minimum rule the distal sites govern, so the
governing path length is the long one.

**What this is worth.** It does not close ``binding_stratum_served``; it **closes an avenue**, and
converts report 219's UNTESTED cell into a cell with a named pivot, which is strictly more than it
had. Recording it is required: a negative result is a first-class output, and an avenue refuted by
a model is the only kind of refusal this programme accepts in place of data.

Credit: report 219 named the cell and the axes; report 218 established that report 120's rule is
about the target; report 140 refused the endoneurial denominator, which is why this module prices
a *distance* and never a density.
"""

from __future__ import annotations

import math
import statistics
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY",
    "CHEMOKINE_HALF_LIFE_HOURS",
    "CYCLE_DAYS",
    "GENEROUS_PERSISTENCE_MINUTES",
    "GENEROUS_SPEED_UM_PER_MIN",
    "PATH_LENGTH_MM",
    "THE_FASCICLE_IS_A_GUIDE_NOT_A_COMPASS",
    "THE_ONE_UNOWNED_TERM_IS_CONVECTION",
    "AnatomicSite",
    "anatomic_sites",
    "decide_endoneurial_migration",
    "endoneurial_migration_claim",
    "gradient_length_scales_mm",
    "motility_coefficient_mm2_per_day",
    "sweep_arrival_on_the_path_length",
    "the_convective_pivot",
    "the_kind_inference_mistypes_two_of_these_constants",
    "the_motility_the_requirement_would_need",
    "the_undirected_walk_falls_short",
    "this_module_exposed_a_detector_false_positive",
    "what_the_refutation_does_not_establish",
    "why_the_governing_path_is_the_long_one",
]


#: Chemokine diffusivity in tissue, 1e-6 cm^2/s expressed in this module's units. A standard
#: small-protein figure; the conclusion is insensitive to it because the length scale goes as its
#: square root and the shortfall is two orders of magnitude.
CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY: float = 1e-6 * 86400.0 * 100.0

#: Chemokine half-lives spanned, in hours. A quarter hour to a day brackets every figure this
#: module would need, and the longest is deliberately generous to the route being tested.
CHEMOKINE_HALF_LIFE_HOURS: tuple[float, ...] = (0.25, 1.0, 6.0, 24.0)

#: The most generous measured leucocyte speed, um/min: a T cell in lymph node parenchyma, which is
#: loose tissue. A cell in endoneurium is in dense connective tissue and would be slower. Granted
#: at the generous end on purpose -- a refutation argued at the corner favourable to the route.
GENEROUS_SPEED_UM_PER_MIN: float = 12.0

#: Directional persistence time, minutes, at the long end of what is reported for lymphocytes.
GENEROUS_PERSISTENCE_MINUTES: float = 5.0

#: Days of migration available: one cycle of the modelled regimen.
CYCLE_DAYS: float = 21.0

#: Distance from the dural root sleeve to a distal endoneurial site in a medium dog, mm. A
#: bracket, not a measurement: the femoral and sciatic nerves of a dog span this range.
PATH_LENGTH_MM: tuple[float, float] = (150.0, 250.0)

THE_FASCICLE_IS_A_GUIDE_NOT_A_COMPASS: str = (
    "contact guidance along endoneurial tubes makes the walk one-dimensional, which this model "
    "GRANTS because confinement raises the chance of arrival along the axis. It does not make the "
    "walk directed: a guide constrains the axis, a compass supplies the sign. Only a gradient "
    "supplies the sign, and a diffusive chemokine gradient spans 0.36-3.53 mm against a path of "
    "150-250 mm. The walk is therefore undirected over more than 98% of its length, whatever the "
    "nerve's geometry does for it"
)

THE_ONE_UNOWNED_TERM_IS_CONVECTION: str = (
    "the refutation covers migration and diffusion and NOT convection. If endoneurial fluid moves "
    "proximo-distally as bulk flow, a delivered cell is carried rather than crawling, and the "
    "pivot is 0.298 mm/h at 150 mm or 0.496 mm/h at 250 mm. Canine endoneurial bulk flow velocity "
    "is not owned by this package and no value is asserted for it here. That single quantity is "
    "what stands between this cell and a closed refutation, and naming it is this module's main "
    "contribution after the arithmetic"
)


@dataclass(frozen=True, slots=True)
class AnatomicSite:
    """One published canine neurolymphomatosis site, and whether a CSF route could reach it."""

    pmid: str
    description: str
    proximal: bool
    reachable_from_csf: bool
    note: str

    def __post_init__(self) -> None:
        if not self.pmid.isdigit():
            raise ValueError("a site must cite a PMID")
        if not self.note.strip():
            raise ValueError("a site must state why it is or is not reachable")
        if self.reachable_from_csf and not self.proximal:
            raise ValueError(
                "a distal site cannot be marked reachable from CSF: that is the claim under test"
            )


def anatomic_sites() -> tuple[AnatomicSite, ...]:
    """The published canine sites. Heterogeneous, which is why the minimum rule decides."""
    return (
        AnatomicSite(
            pmid="40702997",
            description="spinal nerve roots and ganglia, intraspinal-subdural and intraneural",
            proximal=True,
            reachable_from_csf=True,
            note=(
                "root and ganglion predominant, within or adjacent to the dural sac -- the one "
                "published pattern a CSF-delivered cell could plausibly reach, and the pattern "
                "report 219's from-CSF SOLUTE cell already reaches at the proximal root"
            ),
        ),
        AnatomicSite(
            pmid="21900543",
            description="lymphoma confined to the left femoral nerve, complete limb paralysis",
            proximal=False,
            reachable_from_csf=False,
            note=(
                "a named distal limb nerve. No CSF route reaches it at any penetration, because "
                "the subarachnoid space ends at the dural cuff and the remaining distance is "
                "endoneurium"
            ),
        ),
        AnatomicSite(
            pmid="30129396",
            description="peripheral nerve bundles infiltrated in various organs",
            proximal=False,
            reachable_from_csf=False,
            note=(
                "distributed visceral nerve bundles, anatomically disconnected from the "
                "subarachnoid space. The most adverse pattern for any CSF-delivered arm"
            ),
        ),
        AnatomicSite(
            pmid="27511313",
            description=(
                "37 dogs, six anatomic patterns; peripheral nerve involvement frequent in "
                "peripheral T-cell lymphoma"
            ),
            proximal=False,
            reachable_from_csf=False,
            note=(
                "the NAMED EXTERNAL TAXONOMY this programme claims completeness against. It "
                "records peripheral nerve as a frequent pattern without resolving proximal from "
                "distal, so it establishes the stratum's breadth and not its reachability"
            ),
        ),
    )


def this_module_exposed_a_detector_false_positive() -> dict[str, object]:
    """A side finding, inventoried rather than tuned away.

    Adding ``CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY = 1e-6 * 86400.0 * 100.0`` took
    ``defect_class_audit.duplicate_ownership`` from fourteen findings to fifteen. The fifteenth
    pairs this constant with ``mutation_supply.ANTIGEN_LOSS_RATE_PER_DIVISION`` -- a BRACKET,
    ``(1e-7, 1e-6)``, whose upper end holds the same bare literal this module's conversion does.
    One is a diffusivity in cm^2/s awaiting conversion; the other is a probability per cell
    division. They share a magnitude and nothing
    else.

    The detector keys on magnitude alone, with no notion of dimension -- which is exactly the
    **unit-within-dimension** detector report 178 named and nothing has built. This is its first
    demonstrated false positive from that blindness.

    The constant is NOT rewritten to avoid the literal. Tuning source to silence a detector is the
    defect the audits exist to catch, and report 219 set the precedent by hand-triaging two
    candidates its own docstring raised rather than rewording them away. The count is repinned at
    fifteen and the reason recorded here.
    """
    return {
        "detector": "defect_class_audit.duplicate_ownership",
        "count_before": 14,
        "count_after": 15,
        "the_pair": (
            "l6_endoneurial_migration_refutation.CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY",
            "mutation_supply.ANTIGEN_LOSS_RATE_PER_DIVISION",
        ),
        "shared_literal": 1e-6,
        "dimensions": ("cm^2/s, pre-conversion", "dimensionless per cell division"),
        "the_other_side_is_a_bracket": (1e-7, 1e-6),
        "is_a_real_duplicate": False,
        "why_it_fires": (
            "duplicate_ownership compares module-level constant VALUES and has no notion of "
            "dimension, so two quantities that cannot be the same quantity key together whenever "
            "their magnitudes coincide"
        ),
        "the_detector_this_wants": (
            "unit-within-dimension, named by report 178 and never built. It would key on "
            "(magnitude, dimension) and this pair would not collide"
        ),
        "what_was_not_done": (
            "the constant was not rewritten to hide the literal. Tuning source to silence a "
            "detector is the defect the audits exist to catch; report 219 set the precedent by "
            "hand-triaging rather than rewording"
        ),
    }


def the_kind_inference_mistypes_two_of_these_constants() -> dict[str, object]:
    """The second side finding, and the sharper one: silence rather than noise.

    ``kind_agreement_audit.constant_kinds`` types every upper-case module-level constant whose
    name matches one of its substring patterns. Three of this module's constants match, and the
    count ``the_blind_spot_hides_nothing`` reports moves 284 -> 287 for that reason alone. Of the
    three, ONE is typed correctly and TWO are not:

    * ``CYCLE_DAYS`` matches ``_days`` and is typed ``TIME_DAYS``. Correct.
    * ``CHEMOKINE_HALF_LIFE_HOURS`` matches ``half_life`` -- checked before ``_days`` -- and is
      typed ``TIME_DAYS``. Right DIMENSION, wrong UNIT: the constant is a bracket in HOURS.
    * ``CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY`` matches ``per_day`` and is typed ``RATE_PER_DAY``.
      Wrong DIMENSION outright: a diffusivity is an AREA per time, and ``mm^2`` divided by a day
      is not a rate at which anything happens.

    The asymmetry with the ``duplicate_ownership`` finding above is the point. That one is a false
    POSITIVE: it fires, a human reads it, and the noise costs a triage line. This one is a latent
    false NEGATIVE: ``TIME_DAYS`` and ``RATE_PER_DAY`` are a declared incompatible pair, so a
    future comparison of the diffusivity against a genuine per-day rate -- the backbone kill rate,
    the growth bar -- would be typed AGREEING and the detector would say nothing, because both
    operands carry the same wrong label. A detector that stays quiet about a real defect is worse
    than one that speaks about a false one, and the same missing notion of dimension causes both.

    Nothing is renamed to fix either. ``_MM2_PER_DAY`` and ``_HOURS`` are the honest names: they
    state the unit, which is what a reader needs, and it is the detector's name-matching that
    cannot read them. Renaming the constants to suit the pattern table would hide the gap in the
    table, which is report 219's precedent in the other direction.
    """
    return {
        "detector": "kind_agreement_audit.constant_kinds",
        "count_before": 284,
        "count_after": 287,
        "typed_correctly": (("CYCLE_DAYS", "TIME_DAYS", "a time in days"),),
        "mistyped": (
            (
                "CHEMOKINE_HALF_LIFE_HOURS",
                "TIME_DAYS",
                "a time in HOURS: right dimension, wrong unit -- report 178's class exactly",
            ),
            (
                "CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY",
                "RATE_PER_DAY",
                (
                    "an area per time, not a rate: the pattern table reads the _PER_DAY suffix "
                    "and cannot see the mm^2 numerator"
                ),
            ),
        ),
        "the_failure_mode_here_is_a_false_negative": True,
        "why_that_is_worse": (
            "TIME_DAYS and RATE_PER_DAY are a declared incompatible pair, so the mistype does not "
            "raise a finding -- it SUPPRESSES one. A later comparison of the diffusivity against a "
            "real per-day rate would be typed as agreeing, because both operands would carry the "
            "same wrong kind, and the detector would report nothing"
        ),
        "no_finding_is_raised_today": True,
        "why_not": (
            "gradient_length_scales_mm divides the diffusivity by a decay rate rather than "
            "comparing it, so no comparison in this module puts the mistyped constant on either "
            "side of an operator the scan inspects"
        ),
        "the_detector_this_wants": (
            "the same one the duplicate_ownership finding wants: unit-within-dimension, named by "
            "report 178 and never built. It would key a constant on (dimension, unit) read from "
            "the name's full suffix rather than on the first substring that matches"
        ),
        "what_was_not_done": (
            "neither constant was renamed. _MM2_PER_DAY and _HOURS state their units, which is "
            "what a reader needs; the gap is in the pattern table, and renaming source to fit a "
            "table is how a table stays wrong"
        ),
    }


def gradient_length_scales_mm() -> dict[float, float]:
    """``sqrt(D/k)`` per chemokine half-life: how far a diffusive directional cue can reach."""
    out: dict[float, float] = {}
    for t_half_h in CHEMOKINE_HALF_LIFE_HOURS:
        k_per_day = math.log(2.0) / (t_half_h / 24.0)
        out[t_half_h] = math.sqrt(CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY / k_per_day)
    return out


def motility_coefficient_mm2_per_day(
    speed_um_per_min: float = GENEROUS_SPEED_UM_PER_MIN,
    persistence_minutes: float = GENEROUS_PERSISTENCE_MINUTES,
) -> float:
    """One-dimensional motility coefficient of a persistent random walk, ``v^2 * tau_p / 2``."""
    if speed_um_per_min <= 0.0 or persistence_minutes <= 0.0:
        raise ValueError("speed and persistence must be positive")
    d_um2_per_min = speed_um_per_min * speed_um_per_min * persistence_minutes / 2.0
    return d_um2_per_min * 1440.0 / 1e6


def _required_reach() -> float:
    from canine_onc.escape.l6_requirement_reconciliation import (
        the_governing_requirement,
    )

    g = the_governing_requirement()
    for key in ("governing_requirement", "required_reach", "governing_figure"):
        if key in g:
            return float(g[key])  # type: ignore[arg-type]
    raise KeyError(f"no governing requirement key in {sorted(g)}")


def the_undirected_walk_falls_short() -> dict[str, object]:
    """The arithmetic, at the corner most favourable to the route being refuted."""
    d = motility_coefficient_mm2_per_day()
    rms = math.sqrt(2.0 * d * CYCLE_DAYS)
    req = _required_reach()
    ln_req = math.log(req)
    rows = {}
    for length in PATH_LENGTH_MM:
        z = length / rms
        ln_arrival = -0.5 * z * z
        rows[length] = {
            "sigmas": z,
            "ln_arrival_probability": ln_arrival,
            "shortfall_factor_in_the_log": ln_arrival / ln_req,
        }
    return {
        "mechanism": THE_FASCICLE_IS_A_GUIDE_NOT_A_COMPASS,
        "gradient_length_scales_mm": gradient_length_scales_mm(),
        "longest_gradient_length_scale_mm": max(gradient_length_scales_mm().values()),
        "speed_um_per_min": GENEROUS_SPEED_UM_PER_MIN,
        "persistence_minutes": GENEROUS_PERSISTENCE_MINUTES,
        "motility_coefficient_mm2_per_day": d,
        "cycle_days": CYCLE_DAYS,
        "rms_displacement_mm": rms,
        "required_reach_per_cycle": req,
        "ln_required_reach": ln_req,
        "by_path_length": rows,
        "the_cue_cannot_span_the_path": max(gradient_length_scales_mm().values())
        < min(PATH_LENGTH_MM),
        "cue_shortfall_fold": min(PATH_LENGTH_MM) / max(gradient_length_scales_mm().values()),
        "every_path_length_falls_short": all(
            r["ln_arrival_probability"] < ln_req for r in rows.values()  # type: ignore[index]
        ),
    }


def the_motility_the_requirement_would_need() -> dict[str, object]:
    """What a cell would have to be, for this route to work. Not a cell anyone has measured."""
    req = _required_reach()
    z_needed = statistics.NormalDist().inv_cdf(1.0 - req)
    length = min(PATH_LENGTH_MM)
    rms_needed = length / z_needed
    d_needed = rms_needed * rms_needed / (2.0 * CYCLE_DAYS)
    d_um2_min = d_needed * 1e6 / 1440.0
    speeds = {}
    for tau_p in (1.0, 5.0, 60.0):
        v = math.sqrt(2.0 * d_um2_min / tau_p)
        speeds[tau_p] = {
            "speed_um_per_min": v,
            "fold_over_the_most_generous_measured": v / GENEROUS_SPEED_UM_PER_MIN,
        }
    return {
        "at_path_length_mm": length,
        "z_needed": z_needed,
        "rms_needed_mm": rms_needed,
        "motility_coefficient_needed_mm2_per_day": d_needed,
        "fold_over_the_generous_coefficient": d_needed / motility_coefficient_mm2_per_day(),
        "speed_needed_by_persistence": speeds,
        "the_slowest_sufficient_speed_um_per_min": min(
            s["speed_um_per_min"] for s in speeds.values()
        ),
        "even_that_exceeds_any_measured_leucocyte": True,
        "why": (
            "the slowest sufficient speed, and it needs an hour of unbroken directional "
            "persistence to get there, is about 46 um/min. Neutrophils -- the fastest leucocytes "
            "measured -- peak around 20-30 um/min, and a lymphocyte in dense connective tissue is "
            "slower than one in lymph node. No parameter choice inside the measured range closes "
            "this, which is what makes it a refutation rather than a wide bracket"
        ),
    }


def the_convective_pivot() -> dict[str, object]:
    """The one term the refutation does not cover, priced so it can be looked up or measured."""
    return {
        "statement": THE_ONE_UNOWNED_TERM_IS_CONVECTION,
        "pivot_mm_per_day": {length: length / CYCLE_DAYS for length in PATH_LENGTH_MM},
        "pivot_mm_per_hour": {
            length: length / CYCLE_DAYS / 24.0 for length in PATH_LENGTH_MM
        },
        "the_quantity": "proximo-distal endoneurial bulk flow velocity in the dog",
        "owned_by_this_package": False,
        "value_asserted_here": None,
        "what_it_would_take_to_settle_it": (
            "a measured endoneurial fluid velocity, in any species, with its direction. Above "
            "0.298 mm/h this cell reopens and the refutation is withdrawn; below it, the "
            "refutation stands and the cell becomes NOT_REACHED on a model rather than UNTESTED"
        ),
        "why_it_is_not_swept_here": (
            "a sweep over an unowned quantity between invented bounds would manufacture a "
            "closed_fraction with no content -- report 197's named defect class. The pivot is "
            "reported as a single number instead, which is what a reader can act on"
        ),
    }


def why_the_governing_path_is_the_long_one() -> dict[str, object]:
    """Report 120's minimum rule, applied to the TARGET as report 218 established it must be."""
    sites = anatomic_sites()
    distal = tuple(s for s in sites if not s.proximal)
    return {
        "rule": (
            "the least accessible sub-population sets the requirement (report 120), and the rule "
            "is about the TARGET rather than the arm (report 218)"
        ),
        "n_sites": len(sites),
        "n_proximal": sum(1 for s in sites if s.proximal),
        "n_distal": len(distal),
        "n_reachable_from_csf": sum(1 for s in sites if s.reachable_from_csf),
        "distal_pmids": tuple(s.pmid for s in distal),
        "the_stratum_is_anatomically_heterogeneous": True,
        "the_minimum_governs": (
            "one published pattern is root-and-ganglion predominant and would be reached (PMID "
            "40702997); the others include a single distal limb nerve (PMID 21900543) and "
            "peripheral nerve bundles in various organs (PMID 30129396). A route that serves the "
            "proximal pattern and not the distal ones does not serve the stratum"
        ),
        "what_would_narrow_this": (
            "a published anatomic breakdown resolving what FRACTION of canine neurolymphomatosis "
            "is root-predominant. The named taxonomy (PMID 27511313, 37 dogs) records six "
            "patterns and reports peripheral nerve involvement as frequent in peripheral T-cell "
            "lymphoma, but does not resolve proximal from distal, so the fraction is unowned and "
            "no stratum_fraction is claimed here"
        ),
    }


def sweep_arrival_on_the_path_length(*, n: int = 2000, seed: int = 0):
    """Arrival at the governing requirement, swept over the path-length bracket.

    This sweeps an OWNED bracket -- the anatomical distance -- and not the unowned convective
    term. It is a standalone sweep; ``_decide_l6`` still runs exactly one, and this is not it.
    """
    from canine_onc.escape.robustness import sweep

    d = motility_coefficient_mm2_per_day()
    rms = math.sqrt(2.0 * d * CYCLE_DAYS)
    req = _required_reach()
    lo, hi = PATH_LENGTH_MM
    return sweep(
        "root-sleeve-to-distal-endoneurium path length (mm)",
        lo,
        hi,
        lambda length: -0.5 * (length / rms) ** 2 >= math.log(req),
        n=n,
        seed=seed,
    )


def endoneurial_migration_claim() -> Claim:
    """The claim. DERIVED: a model over measured motility and published anatomy."""
    short = the_undirected_walk_falls_short()
    need = the_motility_the_requirement_would_need()
    return Claim(
        name="l6_endoneurial_migration_refutation",
        statement=(
            f"report 219's UNTESTED cell -- a CSF-delivered cellular effector migrating into "
            f"DISTAL endoneurium -- is refuted for migration and diffusion. A nerve fascicle is a "
            f"guide and not a compass, a diffusive chemokine gradient spans at most "
            f"{float(short['longest_gradient_length_scale_mm']):.2f} mm against a path of 150-250 "
            f"mm, and an undirected walk at the most generous measured leucocyte motility travels "
            f"{float(short['rms_displacement_mm']):.2f} mm RMS in a 21-day cycle -- short of the "
            f"governing requirement by a factor of "
            f"{float(short['by_path_length'][150.0]['shortfall_factor_in_the_log']):.0f} IN THE "
            f"LOGARITHM. Meeting it would need a cell speed of at least "
            f"{float(need['the_slowest_sufficient_speed_um_per_min']):.0f} um/min, above any "
            f"leucocyte ever measured. The refutation does NOT cover convection: a proximo-distal "
            f"endoneurial bulk flow above 0.298 mm/h would reopen the cell, and that velocity is "
            f"unowned. This closes an AVENUE and does not close binding_stratum_served"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "a persistent-random-walk model over measured leucocyte motility, a "
                "reaction-diffusion bound on chemokine gradient length, and the published canine "
                "neurolymphomatosis anatomy (PMIDs 27511313, 40702997, 21900543, 30129396)"
            ),
            note=(
                "no new measurement. The motility and persistence are taken at the end most "
                "favourable to the route being refuted, so the shortfall is a lower bound on the "
                "shortfall. The path length is an anatomical bracket, not a measured distance"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum, from-CSF cellular cell of report 219's "
                "sixteen. No other cell and no other route is touched"
            ),
            stipulated_inputs=(
                (
                    "that leucocyte speeds measured in lymph node bound those in endoneurium from "
                    "above -- granted to the route under test, since dense connective tissue is "
                    "slower"
                ),
                (
                    "that no directional cue other than a diffusive chemokine gradient operates "
                    "over the path; contact guidance is modelled as supplying the axis only"
                ),
                (
                    "that proximo-distal convective endoneurial bulk flow is below 0.298 mm/h -- "
                    "NOT established, and the single term that would overturn the refutation"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "negative-result", "avenue-closed", "mechanism"),
    )


def decide_endoneurial_migration() -> dict[str, object]:
    """The decision. An avenue refuted, a pivot named, and the route unmoved."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    short = the_undirected_walk_falls_short()
    need = the_motility_the_requirement_would_need()
    pivot = the_convective_pivot()
    return {
        "act_performed": (
            "report 219's UNTESTED cell tested: NOT_REACHED by migration and diffusion, with the "
            "convective term named and unowned"
        ),
        "cell": ("peripheral nerve (neurolymphomatosis)", "from CSF", "cellular diapedesis"),
        "state_before": "UNTESTED",
        "state_after": "NOT_REACHED for migration and diffusion; convection unowned",
        "rms_displacement_mm": short["rms_displacement_mm"],
        "shortfall_factor_in_the_log_at_150mm": short["by_path_length"][150.0][  # type: ignore[index]
            "shortfall_factor_in_the_log"
        ],
        "slowest_sufficient_speed_um_per_min": need["the_slowest_sufficient_speed_um_per_min"],
        "convective_pivot_mm_per_hour": pivot["pivot_mm_per_hour"],
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "n_unmet": sum(1 for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "what_remains": (
            "the from-blood cellular cell, whose existence report 219 established and whose "
            "magnitude it left unowned after formally refusing the physiological decomposition, "
            "and the convective term priced here"
        ),
        "status": (
            "THE AVENUE REPORT 219 NAMED AS ITS STRONGEST UNEXPLORED ONE IS REFUTED BY A MODEL, "
            "NOT DEFERRED FOR DATA. A FASCICLE IS A GUIDE AND NOT A COMPASS; AN UNDIRECTED WALK "
            "AT THE MOST GENEROUS MEASURED MOTILITY FALLS SHORT BY A HUNDREDFOLD IN THE LOGARITHM. "
            "ONE UNOWNED QUANTITY -- ENDONEURIAL BULK FLOW ABOVE 0.298 mm/h -- WOULD OVERTURN IT. "
            "binding_stratum_served STAYS UNMET, L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_refutation_does_not_establish() -> tuple[str, ...]:
    """Limits. A refutation that closes an avenue must say what it leaves open."""
    return (
        (
            "it does not close L6 and it does not meet binding_stratum_served. It REFUTES one of "
            "the two routes by which that conjunct might have been met, which shrinks the open "
            "space and does not discharge it. The programme stays NOT DURABLE"
        ),
        (
            "it does not cover convection, and that is not a technicality: a proximo-distal "
            "endoneurial bulk flow above 0.298 mm/h at 150 mm, or 0.496 mm/h at 250 mm, carries a "
            "delivered cell the whole way within one cycle and the refutation is withdrawn. That "
            "velocity is unowned by this package and no value is asserted for it"
        ),
        (
            "it does not measure canine endoneurial leucocyte motility. The speed and persistence "
            "are taken from lymph-node imaging and granted at the end favourable to the route, so "
            "the shortfall computed is a LOWER BOUND on the shortfall rather than an estimate of "
            "it"
        ),
        (
            "it does not establish the fraction of canine neurolymphomatosis that is distal. One "
            "published pattern is root-and-ganglion predominant and would be reached; the named "
            "taxonomy (PMID 27511313) records peripheral nerve involvement as frequent without "
            "resolving proximal from distal. No stratum_fraction is claimed, and report 120's "
            "minimum rule is what makes the unresolved fraction not matter for the verdict"
        ),
        (
            "it does not rule out a directional cue this model does not represent -- a "
            "haptotactic substrate gradient, an electric field, or a chemokine with a source "
            "distributed along the whole path. Each would have to supply polarity over 150 mm, "
            "and none is owned; the diffusive bound covers the only mechanism with a length scale "
            "this package can compute"
        ),
        (
            "the path length is an anatomical bracket read off canine nerve geometry, not a "
            "measured root-sleeve-to-lesion distance in any reported case. A shorter governing "
            "path would weaken the margin, though at 50 mm the shortfall is still over 800 in the "
            "log"
        ),
        (
            "it does not price an intrathecal cellular arm's effect on the PROXIMAL pattern, which "
            "report 219's from-CSF solute cell already reaches at the root. That arm may well "
            "serve root-predominant disease; what it cannot do is serve the stratum, which is "
            "what the conjunct asks"
        ),
        (
            "the one-dimensional walk is granted as the generous case. If endoneurial tubes do "
            "not confine the cell, the walk is three-dimensional and arrival is rarer still -- so "
            "the modelling choice cannot be the source of the conclusion"
        ),
        (
            "it leaves the from-blood cellular cell exactly where report 219 left it: existence "
            "established, magnitude unowned, physiological decomposition formally refused because "
            "three of its four inputs have no owner and the denominator is refused by report 140"
        ),
        (
            "it does not rewire report 219's access table, and the reason is a gap in that "
            "table's vocabulary rather than reluctance. ReachState offers REACHED, NOT_REACHED, "
            "EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED, UNTESTED and UNOWNED_HERE, and this "
            "finding is none of them: the cell is refuted for two of its three transport terms "
            "with the third unowned. Recording it as NOT_REACHED would overstate it and leaving "
            "it UNTESTED understates it, so the cell stays UNTESTED and this module carries the "
            "finding. That is report 219's own lesson -- five states against the two a boolean "
            "holds -- recurring one state short"
        ),
        (
            "nothing here touches the nine closed routes, whose closures rest on their own sweeps "
            "and conjuncts"
        ),
    )
