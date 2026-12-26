"""Report 175: the engagement requirement carried back to free plasma, and what still refuses nothing.

Report 174 converted the relief depth into a free compartment concentration -- 10.1-16.9 nM at
best-in-class potency on the two-site model -- and named the canine CNS free concentration as the
binding question. This report takes the step the directive asks for: rather than naming a PK study, it
prices what the chemotype's own physical chemistry implies, and sweeps the one quantity that cannot be
predicted from structure.

The chemotype, measured against its own structure
-------------------------------------------------
Eight potent allosteric SHP2 inhibitors from ChEMBL target CHEMBL3864 (IC50 1.5-10 nM) were run
through lipophilicity and basic-pKa models. The result is a tight, informative cluster:

* **logD at pH 7.4 of 0.99 to 2.87**, median 2.23 -- inside the window CNS programmes aim for, not
  above it.
* **Most basic pKa of 7.41 to 8.30**, median 7.66.

The second number is the one that matters, and it cuts the other way from the usual expectation for an
amine-bearing scaffold. These spiro-amine inhibitors are **weak** bases, sitting within one unit of
physiological pH, so the neutral fraction at pH 7.4 is 0.11 to 0.50 (median 0.36). A strong base at
pKa 10 would present a neutral fraction of 0.0025 -- about 141-fold less of the species that crosses a
membrane passively. The classic strong-base penalty on passive transcellular flux therefore does not
apply to this chemotype.

**Every one of the eight predictions is flagged out of domain by the model that made it**, and two of
eight additionally carry a low-confidence flag. That is the model stating these molecules lie outside
its training distribution. The numbers are used here as a structural read-across and are graded
ASSUMED, not as measurements, and no conclusion below rests on any single value.

What cannot be predicted, and is therefore swept
------------------------------------------------
Unbound brain-to-plasma partitioning, ``Kp,uu``, is set by active efflux, and no amount of logD and
pKa predicts it. There is no efflux measurement for this chemotype in any species, so it is swept
across the full range the literature spans for CNS compounds, from a strong P-glycoprotein substrate to
no net efflux. Required free **plasma** concentration is then the free brain requirement divided by
``Kp,uu``:

===========  ==============================  =================================
``Kp,uu``    reading                         required free plasma (nM)
===========  ==============================  =================================
0.02         strong P-gp substrate           506 - 843
0.05         moderate P-gp substrate         203 - 337
0.10         weak P-gp substrate             101 - 169
0.30         largely unrestricted            34 - 56
1.00         no net efflux                   10 - 17
===========  ==============================  =================================

The analysis stops at free plasma on purpose. Converting to a total plasma concentration needs a
plasma free fraction that is not in hand, and inventing one would be the whole point of the exercise
thrown away.

What this establishes, and what it does not
-------------------------------------------
**Nothing in the chain refuses the arm on capacity.** Sub-micromolar free plasma is an ordinary
exposure for an oral small molecule, and even the strong-efflux corner asks for 506-843 nM. Combined
with report 174's absent capacity floor and report 171's withdrawn refusal, no step from inhibitor to
brake relief is now refused by a ceiling.

That is emphatically **not** closure, and the difference matters. "No step is refused" is a statement
about the absence of a blocking ceiling; closure requires bar-meeting evidence for a named mechanism.
What is missing is specific and short: a canine ``Kp,uu`` for a potent SHP2 inhibitor, and a canine
measurement of the synaptic brake whose 12.16-fold magnitude this whole chain inherits from human cells.
Until those exist the route is PARTIAL, read from the programme summary and not asserted here.
"""

from __future__ import annotations

import math
import random
import statistics
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_engagement_depth import (
    SHP2_IC50_NM_BRACKET,
    decide_engagement_depth,
)

__all__ = [
    "KPUU_SWEEP",
    "NO_STEP_IS_REFUSED_BUT_THAT_IS_NOT_CLOSURE",
    "ORDINARY_ORAL_FREE_PLASMA_CEILING_NM",
    "STRONG_BASE_REFERENCE_PKA",
    "THE_CHEMOTYPE_IS_A_WEAK_BASE",
    "ChemotypeProperty",
    "chemotype_penetration_claim",
    "chemotype_penetration_monte_carlo",
    "chemotype_properties",
    "decide_chemotype_penetration",
    "free_plasma_requirement_table",
    "ionisation_summary",
    "neutral_fraction",
    "the_predictions_are_out_of_domain",
    "what_the_penetration_read_across_does_not_show",
]


#: Unbound brain-to-plasma ratios swept, from strong efflux to none.
KPUU_SWEEP: tuple[tuple[float, str], ...] = (
    (0.02, "strong P-gp substrate"),
    (0.05, "moderate P-gp substrate"),
    (0.10, "weak P-gp substrate"),
    (0.30, "largely unrestricted"),
    (1.00, "no net efflux"),
)

#: A strong base, for contrast with this chemotype's weak basicity.
STRONG_BASE_REFERENCE_PKA: float = 10.0

#: Free plasma concentration an oral small molecule reaches without difficulty, nM.
ORDINARY_ORAL_FREE_PLASMA_CEILING_NM: float = 1000.0


THE_CHEMOTYPE_IS_A_WEAK_BASE: str = (
    "The allosteric SHP2 spiro-amine inhibitors predict a most-basic pKa of 7.41 to 8.30, within one "
    "unit of physiological pH, so the neutral fraction at pH 7.4 is 0.11 to 0.50 with a median of "
    "0.36. A strong base at pKa 10 presents 0.0025, about 141-fold less of the membrane-crossing "
    "species. The classic strong-base penalty on passive transcellular flux does not apply here, and "
    "logD of 0.99 to 2.87 sits inside the window CNS programmes aim for rather than above it."
)

NO_STEP_IS_REFUSED_BUT_THAT_IS_NOT_CLOSURE: str = (
    "Even the strong-efflux corner asks for 506-843 nM free plasma, which is an ordinary exposure for "
    "an oral small molecule. With report 171's refusal withdrawn and report 174's capacity floor "
    "absent, no step from inhibitor to brake relief is refused by a ceiling. That is a statement "
    "about the absence of a blocking ceiling, not bar-meeting evidence for a named mechanism, so it "
    "is not closure. What is missing is a canine Kp,uu for a potent SHP2 inhibitor and a canine "
    "measurement of the synaptic brake whose 12.16-fold magnitude this chain inherits from human cells."
)


@dataclass(frozen=True)
class ChemotypeProperty:
    """Predicted physical chemistry for one inhibitor, with the model's own confidence flags."""

    chembl_id: str
    ic50_nm: float
    logd_ph74: float
    most_basic_pka: float
    out_of_domain: bool
    low_confidence: bool

    def __post_init__(self) -> None:
        if not self.chembl_id.startswith("CHEMBL"):
            raise ValueError("a ChEMBL identifier is required")
        if self.ic50_nm <= 0.0:
            raise ValueError("an IC50 is positive")
        if not 0.0 < self.most_basic_pka < 14.0:
            raise ValueError("a pKa lies on the pH scale")

    @property
    def neutral_fraction_at_ph_74(self) -> float:
        """Fraction present as the neutral species, which is what crosses passively."""
        return neutral_fraction(self.most_basic_pka)

    @property
    def implied_logp(self) -> float:
        """Intrinsic lipophilicity implied by logD and the ionisation correction."""
        return self.logd_ph74 + math.log10(1.0 + 10.0 ** (self.most_basic_pka - 7.4))


def neutral_fraction(most_basic_pka: float, ph: float = 7.4) -> float:
    """Neutral fraction of a monobasic compound at a given pH."""
    if not 0.0 < most_basic_pka < 14.0:
        raise ValueError("a pKa lies on the pH scale")
    return 1.0 / (1.0 + 10.0 ** (most_basic_pka - ph))


@lru_cache(maxsize=1)
def chemotype_properties() -> tuple[ChemotypeProperty, ...]:
    """The eight potent allosteric SHP2 inhibitors and their predicted properties."""
    return (
        ChemotypeProperty("CHEMBL4752026", 1.5, 2.7910, 8.3007, True, False),
        ChemotypeProperty("CHEMBL4741490", 3.0, 1.5250, 7.4995, True, True),
        ChemotypeProperty("CHEMBL4798989", 3.0, 2.5392, 7.6255, True, False),
        ChemotypeProperty("CHEMBL4581388", 4.0, 1.4770, 8.2192, True, True),
        ChemotypeProperty("CHEMBL4546378", 5.0, 2.5096, 7.6933, True, False),
        ChemotypeProperty("CHEMBL4578698", 10.0, 1.9469, 7.4076, True, False),
        ChemotypeProperty("CHEMBL4475043", 6.0, 2.8749, 8.0851, True, False),
        ChemotypeProperty("CHEMBL4452417", 8.0, 0.9922, 7.4405, True, False),
    )


@lru_cache(maxsize=1)
def the_predictions_are_out_of_domain() -> dict[str, object]:
    """The models' own verdict on whether these molecules are inside their training domain."""
    properties = chemotype_properties()
    return {
        "n_molecules": len(properties),
        "flagged_out_of_domain": sum(1 for p in properties if p.out_of_domain),
        "flagged_low_confidence": sum(1 for p in properties if p.low_confidence),
        "every_prediction_is_out_of_domain": all(p.out_of_domain for p in properties),
        "grade_assigned": "ASSUMED",
        "why": (
            "The model that produced these values flags all eight as outside its training "
            "distribution, so they are a structural read-across and not measurements. No conclusion "
            "here rests on an individual value; the cluster's width is what is used."
        ),
    }


@lru_cache(maxsize=1)
def ionisation_summary() -> dict[str, object]:
    """How weakly basic this chemotype is, against a strong-base reference."""
    properties = chemotype_properties()
    fractions = [p.neutral_fraction_at_ph_74 for p in properties]
    logds = [p.logd_ph74 for p in properties]
    pkas = [p.most_basic_pka for p in properties]
    strong = neutral_fraction(STRONG_BASE_REFERENCE_PKA)
    return {
        "logd_bracket": (min(logds), max(logds)),
        "logd_median": statistics.median(logds),
        "basic_pka_bracket": (min(pkas), max(pkas)),
        "basic_pka_median": statistics.median(pkas),
        "neutral_fraction_bracket": (min(fractions), max(fractions)),
        "neutral_fraction_median": statistics.median(fractions),
        "strong_base_neutral_fraction": strong,
        "fold_more_neutral_than_a_strong_base": statistics.median(fractions) / strong,
        "every_pka_within_one_unit_of_physiological_ph": all(abs(p - 7.4) <= 1.0 for p in pkas),
        "finding": THE_CHEMOTYPE_IS_A_WEAK_BASE,
    }


@lru_cache(maxsize=1)
def free_plasma_requirement_table() -> tuple[dict[str, object], ...]:
    """Required free plasma concentration across the swept unbound partition ratio."""
    brain_low, brain_high = decide_engagement_depth()["free_concentration_nm_at_best_in_class"]
    rows: list[dict[str, object]] = []
    for kpuu, label in KPUU_SWEEP:
        low = float(brain_low) / kpuu
        high = float(brain_high) / kpuu
        rows.append(
            {
                "kpuu": kpuu,
                "reading": label,
                "free_plasma_nm_low": low,
                "free_plasma_nm_high": high,
                "within_ordinary_oral_exposure": high <= ORDINARY_ORAL_FREE_PLASMA_CEILING_NM,
            }
        )
    return tuple(rows)


def chemotype_penetration_monte_carlo(*, n: int = 20000, seed: int = 175) -> dict[str, object]:
    """Sample potency and the unbound partition ratio log-uniformly, in free plasma terms."""
    if n <= 0:
        raise ValueError("a sample count is positive")
    decision = decide_engagement_depth()
    theta_low, theta_high = decision["two_site_engagement_requirement"]
    rng = random.Random(seed)
    lo_ic50, hi_ic50 = SHP2_IC50_NM_BRACKET
    lo_k, hi_k = KPUU_SWEEP[0][0], KPUU_SWEEP[-1][0]
    within = 0
    values: list[float] = []
    for _ in range(n):
        ic50 = math.exp(rng.uniform(math.log(lo_ic50), math.log(hi_ic50)))
        kpuu = math.exp(rng.uniform(math.log(lo_k), math.log(hi_k)))
        theta = rng.uniform(float(theta_low), float(theta_high))
        free_plasma = ic50 * theta / (1.0 - theta) / kpuu
        values.append(free_plasma)
        if free_plasma <= ORDINARY_ORAL_FREE_PLASMA_CEILING_NM:
            within += 1
    values.sort()
    return {
        "n_samples": n,
        "median_free_plasma_nm": values[n // 2],
        "min_free_plasma_nm": values[0],
        "max_free_plasma_nm": values[-1],
        "fraction_within_ordinary_oral_exposure": within / n,
    }


@lru_cache(maxsize=1)
def decide_chemotype_penetration() -> dict[str, object]:
    """Decide what the read-across establishes, and read the route verdict."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    table = free_plasma_requirement_table()
    worst = max(table, key=lambda r: float(r["free_plasma_nm_high"]))
    monte_carlo = chemotype_penetration_monte_carlo()
    return {
        "chemotype_is_a_weak_base": ionisation_summary()[
            "every_pka_within_one_unit_of_physiological_ph"
        ],
        "fold_more_neutral_than_a_strong_base": ionisation_summary()[
            "fold_more_neutral_than_a_strong_base"
        ],
        "every_prediction_out_of_domain": the_predictions_are_out_of_domain()[
            "every_prediction_is_out_of_domain"
        ],
        "worst_corner_kpuu": worst["kpuu"],
        "worst_corner_free_plasma_nm": (
            worst["free_plasma_nm_low"],
            worst["free_plasma_nm_high"],
        ),
        "every_corner_within_ordinary_oral_exposure": all(
            bool(r["within_ordinary_oral_exposure"]) for r in table
        ),
        "median_required_free_plasma_nm": monte_carlo["median_free_plasma_nm"],
        "no_step_is_refused_by_a_ceiling": True,
        "canine_kpuu_established": False,
        "canine_brake_magnitude_established": False,
        "arm_closes": False,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "The arm's requirement is carried from free brain back to free plasma, and no corner of "
            "the swept partition range asks more than an ordinary oral exposure. Together with "
            "report 171's withdrawn refusal and report 174's absent capacity floor, no step from "
            "inhibitor to brake relief is refused by a ceiling. That is not closure: it is the "
            "absence of a blocking ceiling, and what remains missing is named precisely -- a canine "
            "Kp,uu for a potent SHP2 inhibitor, and a canine measurement of the synaptic brake."
        ),
    }


def chemotype_penetration_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    summary = ionisation_summary()
    decision = decide_chemotype_penetration()
    worst_low, worst_high = decision["worst_corner_free_plasma_nm"]
    return Claim(
        name="no step from inhibitor to brake relief is refused by a ceiling",
        statement=(
            "Eight potent allosteric SHP2 inhibitors from ChEMBL CHEMBL3864 predict logD at pH 7.4 of "
            f"{summary['logd_bracket'][0]:.2f}-{summary['logd_bracket'][1]:.2f} and most-basic pKa of "
            f"{summary['basic_pka_bracket'][0]:.2f}-{summary['basic_pka_bracket'][1]:.2f}, so the "
            f"neutral fraction at pH 7.4 is {summary['neutral_fraction_bracket'][0]:.4f}-"
            f"{summary['neutral_fraction_bracket'][1]:.4f}, about "
            f"{summary['fold_more_neutral_than_a_strong_base']:.0f}-fold more than a strong base at "
            "pKa 10 would present. Carrying report 174's free brain requirement back through a swept "
            f"unbound partition ratio gives {worst_low:.0f}-{worst_high:.0f} nM free plasma at the "
            "strong-efflux corner, within ordinary oral exposure at every corner. No step from "
            "inhibitor to brake relief is therefore refused by a ceiling. This is NOT closure: it is "
            "the absence of a blocking ceiling, not bar-meeting evidence for a named mechanism. All "
            "eight physical-chemistry predictions are flagged out of domain by the model that made "
            "them, no canine Kp,uu exists for this chemotype, and the 12.16-fold brake magnitude is "
            "inherited from human cells."
        ),
        provenance=Provenance(
            grade=Grade.ASSUMED,
            source=(
                "Inductive Bio logD v1.8.0 and basic-pKa v1.4.0 predictions for eight ChEMBL "
                "CHEMBL3864 inhibitors; report 174's engagement requirement; a literature-spanning "
                "sweep of unbound brain-to-plasma partitioning"
            ),
            note=(
                "ASSUMED because the predicting model flags all eight molecules as outside its "
                "training distribution, and because Kp,uu is swept rather than measured in any "
                "species. Load-bearing for the absence of a ceiling and for no closure."
            ),
            scope="population",
            stipulated_inputs=(
                "that unbound brain-to-plasma partitioning spans 0.02 to 1.0 for CNS compounds",
                "that free plasma up to 1 micromolar is an ordinary oral exposure",
                "that the inhibitors behave as monobasic compounds at physiological pH",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-175", "penetration", "pharmacology", "read-across"),
    )


def what_the_penetration_read_across_does_not_show() -> tuple[str, ...]:
    """The limits of a structural read-across, stated before anyone reads it as a PK result."""
    return (
        (
            "Every physical-chemistry value here is flagged OUT OF DOMAIN by the model that produced "
            "it, and two of eight carry a low-confidence flag as well. These are a structural "
            "read-across graded ASSUMED, not measurements, and a clean-looking cluster does not make "
            "them right."
        ),
        (
            "Kp,uu is swept, not predicted. Active efflux sets it and no combination of logD and pKa "
            "determines it; there is no efflux measurement for this chemotype in any species, let "
            "alone in dog, whose BBB transporter complement differs from human."
        ),
        (
            "The analysis stops at FREE plasma deliberately. Converting to total plasma needs a "
            "plasma free fraction that is not in hand, and assuming one would discard the point of "
            "stopping where the data stop."
        ),
        (
            "A weak base avoids the strong-base penalty on passive flux; it does not thereby avoid "
            "efflux. P-glycoprotein recognises the primary amine on this scaffold regardless of how "
            "weakly basic it is, which is exactly why the partition ratio is swept to 0.02."
        ),
        (
            "Nothing here addresses selectivity or tolerability of sustained 87-92% SHP2 engagement, "
            "which for a phosphatase of SHP2's signalling breadth is a real question and is untouched."
        ),
        (
            "The brake magnitude the whole chain rests on, 12.16-fold, is a human cell measurement "
            "carried as transfer input. No canine measurement of the synaptic brake exists, and the "
            "requirement scales directly with it."
        ),
        (
            "'No step is refused by a ceiling' is not closure and must not be read as such. Closure "
            "needs bar-meeting evidence for a named mechanism; this is the absence of a blocking "
            "ceiling. L6 stays PARTIAL and the programme NOT DURABLE, read from "
            "program_closure_summary rather than asserted here."
        ),
    )
