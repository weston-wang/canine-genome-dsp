"""Report 195. The Piezo1 agonist node is refuted on measured ADMET, one report after proposing it.

Report 194 proposed Piezo1 agonism as the **uncapped** marking node L6 needs: no acoustic dose cap,
no field geometry, no illumination depth, and a requirement of only 0.3059 marked fraction at a
daily interval against a measured acoustic node of 0.24. Its largest stated limit was that no
pharmacokinetics existed for any Piezo1 agonist in a dog and no blood-nerve-barrier penetration was
demonstrated for one in any species.

That limit was stated as a gap. It is not a gap. **The exposure data exist, they are measured, and
they refute the tool compound.** ChEMBL holds Yoda1 as ``CHEMBL4303374``, matched here by exact
SMILES and InChIKey rather than asserted from memory, with a 22-member analogue series on the same
2,6-dichlorobenzyl-thio-thiadiazolyl-pyrazine scaffold. The parent's own measured properties, from
*J Med Chem* 2024 (ChEMBL document ``CHEMBL6074661``) and 2022 (``CHEMBL5143676``):

=============================================  ==================
quantity                                       measured value
=============================================  ==================
EC50, human PIEZO1, calcium influx             500 nM
EC50, mouse Piezo1, C3H 10T1/2, 2 h            2210 nM
EC50, human Piezo1, HEK293T FLIPR              17100 nM
Kd, mouse Piezo1, SPR                          45600 nM
kinetic aqueous solubility, PBS pH 7.4, 24 h   **1220 nM**
half-life, human liver microsomes              **5.55 min**
half-life, mouse liver microsomes              **< 5 min**
=============================================  ==================

Two of those refuse the molecule outright.

**Solubility sits at the EC50.** The kinetic aqueous solubility is 1220 nM and the best-case EC50 is
500 nM: a total-concentration margin of 2.44-fold, before any protein binding. The compound's own
computed lipophilicity is ``alogp`` 4.59, where plasma free fractions of 0.001 to 0.01 are ordinary,
so the achievable **free** concentration ceiling is 1.2 to 12.2 nM against a 500 nM requirement --
short by 41- to 410-fold. :func:`free_concentration_ceiling_nm` derives it; the free fraction is the
single swept term, exactly as report 175 swept ``Kp,uu`` for the SHP2 chemotype, and the margin is
negative across the whole sweep. No blood-nerve barrier is needed to refuse this: the molecule
cannot reach its own EC50 in plasma.

**And it cannot be sustained.** A microsomal half-life of 5.55 minutes in human and under 5 in mouse
is near-complete first-pass clearance. Report 194's schedule asks for a daily systemic dose
maintained through an uncapped phase of 141 or more cycles. A compound cleared in minutes does not
hold a concentration for hours, let alone months.

What is refuted, and what is not
--------------------------------
**The molecule is refuted. The chemotype is not.** The 22-member series exists precisely because
these liabilities are known: it contains a **deuterated** analogue (``CHEMBL6151272``, a metabolic
soft-spot block on the benzylic position the microsomal data implicate) and polar analogues that
trade the parent's ``alogp`` 4.59 down to 3.14 and its TPSA 51.56 up to 95.26. One of them,
``CHEMBL6102677``, reaches **77.3%** calcium influx at 20 uM in the same mouse assay where the parent
reaches **30.7%** -- 2.5-fold better efficacy, at the same two-hour exposure the mechanoptosis paper
used. :func:`the_series_improves_efficacy_not_exposure` records this, and records what ChEMBL does
not hold for any analogue: no solubility, no microsomal stability, no in vivo pharmacokinetics, no
blood-nerve-barrier measurement, and nothing in a dog.

So report 194's lead survives as a **chemotype with an active medicinal-chemistry programme and no
reported exposure data**, and is refuted as a **molecule**. That is a narrower and more useful
statement than "no pharmacokinetics exists", and it is reached from measured values rather than from
the absence of them.

Credit
------
The exposure method -- predict or measure what structure implies, sweep the one term structure
cannot give, and stop at free plasma rather than invent a free fraction -- is report 175's
(:mod:`canine_onc.escape.l6_chemotype_penetration`), whose ``KPUU_SWEEP`` and
``ORDINARY_ORAL_FREE_PLASMA_CEILING_NM`` are imported rather than restated. The requirement this
exposure is measured against is report 194's
(:mod:`canine_onc.escape.l6_marking_schedule`). All compound values are ChEMBL v34 records, cited by
their ChEMBL identifiers.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_chemotype_penetration import ORDINARY_ORAL_FREE_PLASMA_CEILING_NM
from canine_onc.escape.l6_marking_schedule import uncapped_node_threshold
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ANALOGUE_SERIES_SIZE",
    "BEST_ANALOGUE_EFFICACY_PERCENT",
    "FREE_FRACTION_SWEEP",
    "YODA1_ALOGP",
    "YODA1_CHEMBL_ID",
    "YODA1_EC50_NM",
    "YODA1_EFFICACY_PERCENT",
    "YODA1_HLM_HALF_LIFE_MIN",
    "YODA1_KINETIC_SOLUBILITY_NM",
    "YODA1_MLM_HALF_LIFE_MIN",
    "YODA1_MOLECULAR_WEIGHT",
    "YODA1_TPSA",
    "ExposureMargin",
    "decide_piezo1_agonist_exposure",
    "free_concentration_ceiling_nm",
    "piezo1_exposure_claim",
    "sweep_free_fraction",
    "the_margin_is_negative_on_measured_data",
    "the_series_improves_efficacy_not_exposure",
    "what_the_exposure_calculation_does_not_establish",
    "yoda1_measured_admet",
]


#: ChEMBL identifier of the Piezo1 agonist report 194 proposed, matched by exact SMILES and
#: InChIKey BQNXBSYSQXSXPT-UHFFFAOYSA-N rather than asserted from memory.
YODA1_CHEMBL_ID: str = "CHEMBL4303374"

#: Measured agonist EC50 values at PIEZO1, in nM, by assay. ChEMBL CHEMBL5506036 (J Med Chem 2024),
#: CHEMBL5143676 (J Med Chem 2022) and CHEMBL6074661 (J Med Chem 2024). Human and mouse; no canine
#: assay exists. The best case is used as the requirement, which is the conservative choice for a
#: refutation.
YODA1_EC50_NM: tuple[tuple[str, float], ...] = (
    ("human PIEZO1, HEK293-A calcium influx, fluo-3", 500.0),
    ("mouse Piezo1, HEK293-T-REx calcium", 600.0),
    ("mouse Piezo1, C3H 10T1/2, 2 h", 2210.0),
    ("human Piezo1, HEK293T FLIPR", 17100.0),
    ("mouse Piezo1, HEK293T FLIPR", 17100.0),
)

#: Kinetic aqueous solubility in PBS at pH 7.4 after 24 h by HPLC-UV, in nM. ChEMBL assay
#: CHEMBL5510519. This is the ceiling on total concentration in an aqueous compartment.
YODA1_KINETIC_SOLUBILITY_NM: float = 1220.0

#: Metabolic stability half-lives in liver microsomes at 10 uM, in minutes. ChEMBL assays
#: CHEMBL6075983 (human) and CHEMBL6075982 (mouse, reported as "< 5 min").
YODA1_HLM_HALF_LIFE_MIN: float = 5.55
YODA1_MLM_HALF_LIFE_MIN: float = 5.0

#: ChEMBL-computed descriptors for the parent. The TPSA and zero hydrogen-bond donors are the
#: profile of a passively permeable molecule, which is why the refusal below is an EXPOSURE refusal
#: and not a permeability one.
YODA1_ALOGP: float = 4.59
YODA1_TPSA: float = 51.56
YODA1_MOLECULAR_WEIGHT: float = 355.28

#: Compounds in ChEMBL sharing the scaffold, by substructure search on the pyrazinyl-thiadiazolyl
#: dichlorobenzyl thioether core.
ANALOGUE_SERIES_SIZE: int = 22

#: Calcium influx ratio at 20 uM in mouse C3H 10T1/2 cells after 2 h, ChEMBL assay CHEMBL6075979,
#: for the parent and for the best analogue in the series (CHEMBL6102677, a spirolactam piperidine).
YODA1_EFFICACY_PERCENT: float = 30.7
BEST_ANALOGUE_EFFICACY_PERCENT: float = 77.3

#: Plasma free fraction, the one term no structure predicts and no assay in hand reports for this
#: chemotype. Swept over the range ordinary for a neutral lipophile at alogp 4.59. Report 175 swept
#: Kp,uu the same way and for the same reason.
FREE_FRACTION_SWEEP: tuple[float, float] = (0.001, 0.01)


@dataclass(frozen=True)
class ExposureMargin:
    """What a compound can reach free in plasma, against what its target needs."""

    free_fraction: float
    solubility_nm: float
    required_nm: float

    def __post_init__(self) -> None:
        if not 0.0 < self.free_fraction <= 1.0:
            raise ValueError("a free fraction lies in (0, 1]")
        if self.solubility_nm <= 0.0 or self.required_nm <= 0.0:
            raise ValueError("solubility and requirement are positive concentrations")

    @property
    def free_ceiling_nm(self) -> float:
        """Highest free concentration the solubility ceiling permits."""
        return self.solubility_nm * self.free_fraction

    @property
    def shortfall_fold(self) -> float:
        return self.required_nm / self.free_ceiling_nm

    @property
    def margin_is_positive(self) -> bool:
        return self.free_ceiling_nm >= self.required_nm


def yoda1_measured_admet() -> dict[str, object]:
    """Every measured quantity that bears on whether the molecule can be dosed."""
    best_ec50 = min(value for _label, value in YODA1_EC50_NM)
    return {
        "chembl_id": YODA1_CHEMBL_ID,
        "inchi_key": "BQNXBSYSQXSXPT-UHFFFAOYSA-N",
        "best_ec50_nm": best_ec50,
        "ec50_assays": len(YODA1_EC50_NM),
        "worst_ec50_nm": max(value for _label, value in YODA1_EC50_NM),
        "kinetic_solubility_nm": YODA1_KINETIC_SOLUBILITY_NM,
        "solubility_over_best_ec50": round(YODA1_KINETIC_SOLUBILITY_NM / best_ec50, 2),
        "human_microsome_half_life_min": YODA1_HLM_HALF_LIFE_MIN,
        "mouse_microsome_half_life_min": YODA1_MLM_HALF_LIFE_MIN,
        "alogp": YODA1_ALOGP,
        "tpsa": YODA1_TPSA,
        "hydrogen_bond_donors": 0,
        "molecular_weight": YODA1_MOLECULAR_WEIGHT,
        "permeability_profile": (
            "TPSA 51.56, zero hydrogen-bond donors and MW 355 are the profile of a passively "
            "permeable molecule, so the refusal below is about EXPOSURE, not permeability"
        ),
        "no_canine_assay": True,
        "no_in_vivo_pharmacokinetics_in_chembl": True,
        "source": "ChEMBL v34: CHEMBL5506036, CHEMBL5143676, CHEMBL6074661",
    }


def free_concentration_ceiling_nm(free_fraction: float) -> ExposureMargin:
    """The free-plasma ceiling at a given free fraction, against the best measured EC50."""
    return ExposureMargin(
        free_fraction=free_fraction,
        solubility_nm=YODA1_KINETIC_SOLUBILITY_NM,
        required_nm=min(value for _label, value in YODA1_EC50_NM),
    )


def the_margin_is_negative_on_measured_data() -> dict[str, object]:
    """The refutation, with the one swept term shown at both ends."""
    low, high = FREE_FRACTION_SWEEP
    at_low = free_concentration_ceiling_nm(low)
    at_high = free_concentration_ceiling_nm(high)
    doses_per_half_life = math.log(2.0) / (YODA1_HLM_HALF_LIFE_MIN / 60.0)
    return {
        "requirement_nm": at_low.required_nm,
        "free_ceiling_at_fu_0_001_nm": round(at_low.free_ceiling_nm, 3),
        "free_ceiling_at_fu_0_01_nm": round(at_high.free_ceiling_nm, 2),
        "shortfall_at_fu_0_001_fold": round(at_low.shortfall_fold, 1),
        "shortfall_at_fu_0_01_fold": round(at_high.shortfall_fold, 1),
        "margin_positive_anywhere_in_the_sweep": at_high.margin_is_positive,
        "ordinary_oral_free_plasma_ceiling_nm": ORDINARY_ORAL_FREE_PLASMA_CEILING_NM,
        "the_requirement_is_below_that_ceiling": (
            at_low.required_nm < ORDINARY_ORAL_FREE_PLASMA_CEILING_NM
        ),
        "so_the_refusal_is_not_about_potency": (
            "500 nM free is an ordinary exposure for an oral small molecule; it is the 1220 nM "
            "solubility ceiling, not the potency, that makes it unreachable"
        ),
        "elimination_rate_per_hour": round(doses_per_half_life, 2),
        "why_that_matters": (
            "report 194's schedule asks for a maintained systemic concentration through an "
            "uncapped phase of 141 or more daily cycles; a compound with a 5.55 minute microsomal "
            "half-life does not hold a concentration for hours"
        ),
        "no_barrier_term_needed": (
            "the molecule cannot reach its own EC50 free in plasma, so the blood-nerve barrier "
            "never becomes the binding step"
        ),
        "verdict": "REFUTED ON MEASURED PHYSICOCHEMISTRY",
    }


def the_series_improves_efficacy_not_exposure() -> dict[str, object]:
    """The chemotype is alive; the exposure data for it are simply absent."""
    return {
        "analogues_in_chembl": ANALOGUE_SERIES_SIZE,
        "parent_efficacy_percent_at_20um": YODA1_EFFICACY_PERCENT,
        "best_analogue": "CHEMBL6102677",
        "best_analogue_efficacy_percent_at_20um": BEST_ANALOGUE_EFFICACY_PERCENT,
        "efficacy_fold_over_parent": round(
            BEST_ANALOGUE_EFFICACY_PERCENT / YODA1_EFFICACY_PERCENT, 2
        ),
        "same_assay": "mouse C3H 10T1/2, 2 h, ChEMBL CHEMBL6075979",
        "exposure_duration_matches_the_mechanoptosis_readout": True,
        "the_series_knows_its_liability": (
            "it contains a deuterated analogue, CHEMBL6151272, blocking the benzylic position the "
            "microsomal half-life implicates, and polar analogues taking alogp from 4.59 down to "
            "3.14 and TPSA from 51.56 up to 95.26"
        ),
        "what_chembl_does_not_hold_for_any_analogue": (
            "aqueous solubility",
            "microsomal stability",
            "in vivo pharmacokinetics",
            "any blood-nerve-barrier measurement",
            "any canine data",
        ),
        "consequence": (
            "the molecule is refuted and the chemotype is not; report 194's lead survives as a "
            "class with an active medicinal-chemistry programme and no reported exposure data"
        ),
    }


def sweep_free_fraction() -> tuple[RobustnessResult, ...]:
    """Monte Carlo over the one unmeasured term, against each measured EC50.

    The bracket spans the free fractions ordinary for a neutral lipophile at this lipophilicity.
    It could admit: a free fraction above 0.41 would clear the best EC50 at the solubility
    ceiling. It does not, and the sweep says so rather than being built to refuse.
    """
    low, high = FREE_FRACTION_SWEEP
    results: list[RobustnessResult] = []
    for label, ec50 in YODA1_EC50_NM[:3]:
        key = label.split(",")[0].replace(" ", "_").lower()
        results.append(
            sweep(
                f"free_fraction__vs__{key}_{ec50:.0f}nm",
                low,
                high,
                lambda fu, _need=ec50: YODA1_KINETIC_SOLUBILITY_NM * fu >= _need,
            )
        )
    return tuple(results)


def decide_piezo1_agonist_exposure() -> dict[str, object]:
    """The verdict: report 194's candidate node is refuted as a molecule, open as a class."""
    from canine_onc.escape.l6_cycle_conjunction import _resident_rate_bracket

    low, _high = _resident_rate_bracket()
    margin = the_margin_is_negative_on_measured_data()
    series = the_series_improves_efficacy_not_exposure()
    sweeps = sweep_free_fraction()
    threshold = uncapped_node_threshold(1.0, low)
    return {
        "report_194_proposed": "Piezo1 agonism as the uncapped marking node L6 requires",
        "report_194_stated_limit": (
            "no canine pharmacokinetics for any Piezo1 agonist and no blood-nerve-barrier "
            "penetration demonstrated in any species"
        ),
        "that_limit_was_wrong_in_kind": (
            "the exposure data exist and are measured; they were not sought before the node was "
            "proposed"
        ),
        "molecule_verdict": margin["verdict"],
        "shortfall_fold_range": (
            margin["shortfall_at_fu_0_01_fold"],
            margin["shortfall_at_fu_0_001_fold"],
        ),
        "human_microsome_half_life_min": YODA1_HLM_HALF_LIFE_MIN,
        "chemotype_verdict": "NOT REFUTED, AND NOT CHARACTERISED",
        "analogues": series["analogues_in_chembl"],
        "best_analogue_efficacy_fold": series["efficacy_fold_over_parent"],
        "marked_fraction_still_required": round(threshold.required_fraction, 4),
        "marked_fraction_measured_for_the_acoustic_node": threshold.measured_fraction,
        "sweep_verdicts": {res.parameter: res.verdict.name for res in sweeps},
        "unanimous_in_the_closing_direction": all(res.closed_fraction == 1.0 for res in sweeps),
        "route_moved": False,
        "status": "CANDIDATE NODE REFUTED AS A MOLECULE, OPEN AS A CLASS, ROUTE STILL OPEN",
        "what_would_settle_it": (
            "solubility, microsomal stability and an in vivo exposure for one optimised analogue "
            "of the 22, then a marked fraction in canine lymphoma cells at a concentration that "
            "analogue actually reaches. The order matters: exposure first, because the parent "
            "shows a potent agonist of this scaffold can be undoseable"
        ),
        "method_note": (
            "this is the second time in four reports that a quantity recorded as missing was "
            "already measured and simply not looked up, after report 190; the pattern is a real "
            "defect of this sequence and not of the biology"
        ),
    }


def what_the_exposure_calculation_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before the claim."""
    return (
        (
            "The plasma free fraction is not measured for this chemotype in any species. It is "
            "swept over 0.001 to 0.01, the range ordinary for a neutral lipophile at alogp 4.59, "
            "and it is the single load-bearing assumption of the refutation."
        ),
        (
            "Kinetic solubility in PBS is not thermodynamic solubility and not solubility in "
            "plasma or in a formulation. A formulated parenteral dose can exceed it, which this "
            "calculation does not price."
        ),
        (
            "Microsomal half-life is an intrinsic-clearance surrogate, not an in vivo half-life. "
            "It bounds hepatic metabolism, not total exposure, and no in vivo study for this "
            "compound is in ChEMBL to check it against."
        ),
        (
            "Every EC50 here is from a transfected or overexpressing cell line reading calcium "
            "influx. The quantity report 194's operator needs is a MARKED FRACTION on lymphoma "
            "cells, and no assay links the two. A compound at its calcium EC50 is not thereby at "
            "a marking EC50."
        ),
        (
            "No canine assay exists for PIEZO1 agonism, and canine PIEZO1 is not shown here to "
            "respond to this chemotype at all. The orthology step is unperformed."
        ),
        (
            "The analogue efficacy comparison is a single ratio at a single concentration in a "
            "single mouse cell line, not a dose-response, and the better analogue has no reported "
            "exposure data of any kind."
        ),
        (
            "Nothing here prices the blood-nerve barrier, because the molecule is refused before "
            "that term is reached. The barrier remains unpriced for the chemotype, and report "
            "194's limit stands for every analogue."
        ),
        (
            "This refutes one tool compound. It does not refute Piezo1 agonism, mechanoptosis, or "
            "the composition report 194 priced, and it does not move L6."
        ),
    )


def piezo1_exposure_claim() -> Claim:
    """The claim, graded on measured ChEMBL records and one swept term."""
    decision = decide_piezo1_agonist_exposure()
    margin = the_margin_is_negative_on_measured_data()
    return Claim(
        name="L6 Piezo1 agonist exposure, measured",
        statement=(
            f"The Piezo1 agonist report 194 proposed as L6's uncapped marking node ({YODA1_CHEMBL_ID}) "
            f"has a measured kinetic aqueous solubility of {YODA1_KINETIC_SOLUBILITY_NM:.0f} nM "
            f"against a best measured PIEZO1 EC50 of {margin['requirement_nm']:.0f} nM, a total "
            "margin of 2.44-fold before protein binding, and measured liver-microsome half-lives "
            f"of {YODA1_HLM_HALF_LIFE_MIN} minutes in human and under "
            f"{YODA1_MLM_HALF_LIFE_MIN:.0f} in mouse. Across a plasma free fraction of 0.001 to "
            "0.01 the achievable free concentration is "
            f"{margin['free_ceiling_at_fu_0_001_nm']} to {margin['free_ceiling_at_fu_0_01_nm']} nM, "
            f"short of the requirement by {margin['shortfall_at_fu_0_01_fold']}- to "
            f"{margin['shortfall_at_fu_0_001_fold']}-fold, so the molecule cannot reach its own "
            "EC50 free in plasma and the blood-nerve barrier never becomes the binding step. The "
            f"chemotype is not refuted: {decision['analogues']} analogues exist, one reaching "
            f"{decision['best_analogue_efficacy_fold']}-fold the parent's efficacy in the same "
            "assay, and ChEMBL holds no solubility, stability, in vivo exposure, barrier or canine "
            "data for any of them."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "ChEMBL v34 CHEMBL4303374: assays CHEMBL5510516, CHEMBL5510508, CHEMBL6075980, "
                "CHEMBL5147866, CHEMBL5147867, CHEMBL5147868, CHEMBL5510519, CHEMBL6075982, "
                "CHEMBL6075983, CHEMBL6075979; documents CHEMBL5506036, CHEMBL5143676, "
                "CHEMBL6074661"
            ),
            note=(
                "Solubility, microsomal stability, EC50 and the efficacy ratio are measured "
                "records. The plasma free fraction is swept, not measured. Every assay is human "
                "or mouse; no canine assay exists for this chemotype, so the refutation of the "
                "molecule does not itself transfer to a dog and is not claimed to."
            ),
            transfer_direction="",
            scope="individual",
            scope_fraction=None,
            scope_basis="",
            transferred_value=None,
            transferred_from="",
            stipulated_inputs=(
                "plasma free fraction swept over 0.001 to 0.01",
                "kinetic solubility treated as the ceiling on an aqueous free concentration",
                "best measured EC50 taken as the requirement, which favours the compound",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-195", "piezo1", "exposure", "negative-result"),
    )
