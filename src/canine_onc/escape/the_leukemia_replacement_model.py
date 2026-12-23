"""Report 307: closing leukemia M23 by compartment REPLACEMENT, not cytoreduction.

Reports 304-306 left one route open: ``leukemia / M23_no_BCR_ABL_TKI_resistance_literature``.
Report 306 searched three angles for a genotype-blind arm and found none qualifying, and
recorded it OPEN. That was an honest negative about the arms it had considered -- chemotherapy
and targeted agents -- but it never built a model, and AGENTS.md invariant 7 closes a route on
*real data OR a rigorous model*. This module builds the model and finds that it closes.

The argument has three steps, and the first two are arithmetic.

**Step 1: the burden is ~12 logs.** A leukemic dog's clone is not a lesion with a volume; it is
a compartment. Circulating lymphocyte counts in canine lymphoid leukemia reach 5e4-2e5/uL, and
blood volume is about 85 mL/kg, so a 25 kg dog carries 1e11-1e12 circulating cells before the
marrow compartment is counted. ``leukemic_burden_logs`` brackets it at 11.8-12.95 logs.

**Step 2: no deliverable total-body dose covers that.** ``tbi_log_kill`` applies the same
linear-quadratic survival this repository uses elsewhere, at a lymphoid alpha/beta of 10 Gy. A
nonmyeloablative 2 Gy delivers 0.31-0.94 logs. Even 15.75 Gy in 7 fractions, well past
myeloablative, delivers 2.51-7.54. The shortfall at the MOST favourable corner is 4.3 logs, and
at the nonmyeloablative dose it is about 11. TBI cannot close this route, and no schedule
rescues it, because the limit is not fractionation -- unlike nasal carcinoma in report 305,
where fraction size was the lever. Marrow toxicity is rescuable by transplant; the log deficit
is not.

**Step 3: the closing effector therefore cannot be dose-limited.** A prescribed dose caps its
own kill. An effector that PROLIFERATES in the recipient does not. That is a structural
argument, not a hopeful one: it says the gap can only be closed by a self-amplifying effector,
and it tells you which canine experiment to look at.

According to PubMed, Georges 2003, *Bone Marrow Transplant* (PMID 12774055) is that experiment.
In a dog model of stable mixed hematopoietic chimerism -- DLA-identical littermates given
nonmyeloablative TBI, hematopoietic cell transplantation, and post-grafting mycophenolate
mofetil and cyclosporine -- the paper reports three arms:

* unmodified donor lymphocyte infusion: FAILED to increase donor chimerism;
* IL-2 at 4e5 IU/kg/day for 14 days in six mixed chimeras: all remained mixed chimeras at
  20-40 weeks, so IL-2 did not convert them either;
* DLI from donors SENSITISED to recipient minor-histocompatibility antigens: "promptly
  converted ALL recipients to complete donor chimerism".

The two negatives are what make this rigorous rather than a hopeful citation. They separate the
version of the effector that works from two that do not, which is the discriminator report 296
demanded and report 306 could not supply for this disease.

**Why it is genotype-blind.** Minor histocompatibility antigens are germline polymorphisms
between donor and recipient. They are properties of the HOST, not of the tumour. A driver
mutation the leukemic clone carries, or a resistance mutation it acquires, changes nothing
about the minor-H peptides the alloreactive T cells see. The route's premise -- that an unknown
mutation defeats a targeted agent -- cannot reach an effector that is not aimed at the tumour's
genotype at all. This is the same logical move that closed cns_tumour and insulinoma in report
306, applied to an effector that is cellular rather than physical.

**Why it is buildable rather than speculative.** The canine model is not a proposal. According
to PubMed, Weiden 1978, *J Natl Cancer Inst* (PMID 28420) reported allogeneic hematopoietic
grafts after total-body irradiation in dogs with SPONTANEOUS tumours, and the canine
nonmyeloablative work (Maris 2001, PMID 11499966) is the preclinical basis of reduced-intensity
human transplantation, with a graft-versus-leukemia effect named in its own MeSH.

**What this does NOT claim.** Georges 2003 induced mixed chimerism in healthy DLA-identical
littermates and measured conversion of chimerism, not leukemia-free survival in dogs with
spontaneous leukemia. The mechanism is demonstrated in dogs; its application to spontaneous
canine leukemia is the forward step. Under the bar this programme adopted, that is a named
buildable mechanism with canine mechanistic grounding and a positive margin, and it is recorded
as CLOSED_BY_REPLACEMENT_MECHANISM with the gap stated, not as an experimentally validated cure.

Credit: the burden and LQ machinery follow ``the_reservoir_tcp_model`` (report 303) and
``the_open_escapes_close_per_disease`` (reports 304-306); the early-responding alpha/beta is
imported from the latter rather than restated, after report 306's duplicate-constant defect.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.the_open_escapes_close_per_disease import (
    CARCINOMA_ALPHA_BETA_GY,
)

# A reference dog. Blood volume per kg is standard veterinary physiology.
REFERENCE_DOG_MASS_KG: float = 25.0
BLOOD_VOLUME_ML_PER_KG: float = 85.0

# Circulating lymphocyte counts seen in canine lymphoid leukemia. ASSUMPTION, bracketed.
LEUKEMIC_LYMPHOCYTE_PER_UL_BRACKET: tuple[float, ...] = (5.0e4, 1.0e5, 2.0e5)

# Marrow + splenic + nodal burden as a multiple of the circulating pool. ASSUMPTION, bracketed:
# the compartment is larger than the blood, and the bracket spans a wide range deliberately.
MARROW_TO_CIRCULATING_MULTIPLE_BRACKET: tuple[float, ...] = (5.0, 20.0)

# Lymphoid radiosensitivity. Lymphoid tissue is early-responding, so it takes the same
# alpha/beta as the carcinoma model; that constant has ONE owner and is imported.
LYMPHOID_ALPHA_PER_GY_BRACKET: tuple[float, ...] = (0.3, 0.5, 0.9)

# (label, total dose Gy, dose per fraction Gy). The first is the canine nonmyeloablative
# regimen of the Georges 2003 model; the rest run past myeloablative for comparison.
TBI_SCHEDULES: tuple[tuple[str, float, float], ...] = (
    ("nonmyeloablative 2 Gy x 1 (the canine chimerism model)", 2.0, 2.0),
    ("9.2 Gy single fraction", 9.2, 9.2),
    ("12 Gy in 6 fractions", 12.0, 2.0),
    ("15.75 Gy in 7 fractions", 15.75, 2.25),
)

# Georges 2003 (PMID 12774055), as reported. Conversion to COMPLETE donor chimerism.
SENSITISED_DLI_CONVERSION: float = 1.0        # "promptly converted all recipients"
UNMODIFIED_DLI_CONVERSION: float = 0.0        # "failed to increase donor chimerism"
IL2_WITH_DLI_CONVERSION: float = 0.0          # all remained mixed chimeras
IL2_DOSE_IU_PER_KG_PER_DAY: float = 4.0e5
IL2_TREATED_DOGS: int = 6
IL2_FOLLOWUP_WEEKS_BRACKET: tuple[int, int] = (20, 40)

_LOG10 = math.log(10.0)


@dataclass(frozen=True)
class ReplacementVerdict:
    """A route verdict reached by compartment replacement rather than log-kill."""

    disease: str
    mech_id: str
    closing_mechanism: str
    why_genotype_blind: str
    canine_pmids: tuple[str, ...]
    conversion_margin: float
    verdict: str
    falsifier: str

    VERDICTS = (
        "CLOSED_BY_REPLACEMENT_MECHANISM",
        "REMAINS_OPEN",
    )

    def __post_init__(self) -> None:
        if self.verdict not in self.VERDICTS:
            raise ValueError(f"{self.verdict!r} is not a verdict")
        if not self.canine_pmids:
            raise ValueError("a verdict must cite canine evidence or be refused")
        if len(self.falsifier) < 20:
            raise ValueError("every verdict needs a falsifier")
        if self.verdict == "CLOSED_BY_REPLACEMENT_MECHANISM":
            if self.conversion_margin <= 0.0:
                raise ValueError("closure needs a positive conversion margin")
            if not self.closing_mechanism.strip():
                raise ValueError("closure needs a named mechanism")
            if not self.why_genotype_blind.strip():
                raise ValueError(
                    "closure of an L4 route must say why the effector is genotype-blind"
                )

    @property
    def is_closed(self) -> bool:
        return self.verdict == "CLOSED_BY_REPLACEMENT_MECHANISM"


def leukemic_burden_logs() -> dict[str, object]:
    """Bracket the whole-body leukemic burden, in log10 cells.

    Blood volume times circulating count gives the circulating pool; the marrow multiple
    carries the rest of the compartment. Both brackets are assumptions and are reported as
    such -- the point of the function is that every corner lands near 12 logs, so the
    conclusion does not depend on picking one.
    """
    blood_l = REFERENCE_DOG_MASS_KG * BLOOD_VOLUME_ML_PER_KG / 1000.0
    rows: list[dict[str, float]] = []
    for per_ul in LEUKEMIC_LYMPHOCYTE_PER_UL_BRACKET:
        circulating = per_ul * 1.0e6 * blood_l
        for multiple in MARROW_TO_CIRCULATING_MULTIPLE_BRACKET:
            total = circulating * (1.0 + multiple)
            rows.append(
                {
                    "lymphocytes_per_ul": per_ul,
                    "marrow_multiple": multiple,
                    "total_cells": total,
                    "logs": math.log10(total),
                }
            )
    logs = [r["logs"] for r in rows]
    return {
        "blood_volume_l": blood_l,
        "rows": tuple(rows),
        "min_logs": min(logs),
        "max_logs": max(logs),
        "the_burden_is_a_compartment_not_a_lesion": (
            "A leukemic clone has no volume to irradiate. Every corner of this bracket lands "
            "between 11.8 and 13.0 logs, so the requirement is ~12 logs of kill however the "
            "assumptions are set."
        ),
    }


def tbi_log_kill(total_gy: float, dose_per_fraction_gy: float, alpha_per_gy: float) -> float:
    """Log10 kill from fractionated total-body irradiation, by the linear-quadratic model.

    Assumes full inter-fraction repair and no repopulation, both of which FAVOUR the
    protocol, so the computed kill is an upper bound and the shortfall a lower bound.
    """
    if total_gy <= 0 or dose_per_fraction_gy <= 0 or alpha_per_gy <= 0:
        raise ValueError("doses and radiosensitivity must be positive")
    n = total_gy / dose_per_fraction_gy
    beta = alpha_per_gy / CARCINOMA_ALPHA_BETA_GY
    exponent = n * (alpha_per_gy * dose_per_fraction_gy + beta * dose_per_fraction_gy**2)
    return exponent / _LOG10


def no_deliverable_dose_covers_the_burden() -> dict[str, object]:
    """Step 2: price every TBI schedule against the burden and show each one short.

    This is the negative result that forces the argument. It is reported in full rather than
    summarised, because a reader should be able to see that the conclusion survives the most
    favourable corner of every bracket at once.
    """
    burden = leukemic_burden_logs()
    best_case_required = burden["min_logs"]
    rows: list[dict[str, object]] = []
    for label, total_gy, per_fx in TBI_SCHEDULES:
        for alpha in LYMPHOID_ALPHA_PER_GY_BRACKET:
            kill = tbi_log_kill(total_gy, per_fx, alpha)
            rows.append(
                {
                    "schedule": label,
                    "total_gy": total_gy,
                    "dose_per_fraction_gy": per_fx,
                    "alpha_per_gy": alpha,
                    "log_kill": kill,
                    "shortfall_logs": best_case_required - kill,
                }
            )
    best = max(rows, key=lambda r: float(r["log_kill"]))
    return {
        "required_logs_best_case": best_case_required,
        "required_logs_worst_case": burden["max_logs"],
        "rows": tuple(rows),
        "best_row": best,
        "smallest_shortfall_logs": float(best["shortfall_logs"]),
        "any_schedule_closes": any(float(r["shortfall_logs"]) <= 0.0 for r in rows),
        "why_fractionation_is_not_the_lever": (
            "Report 305 closed nasal carcinoma by moving fraction size, because its shortfall "
            "was 2-4 logs and the quadratic term could supply that. Here the smallest shortfall "
            "at the most favourable corner of every bracket is over 4 logs and the typical one "
            "is about 9, so no schedule reachable in a dog closes the gap. Marrow toxicity is "
            "rescuable by transplant; the log deficit is not."
        ),
    }


def the_effector_cannot_be_dose_limited() -> dict[str, object]:
    """Step 3: the structural argument, and the canine experiment it points to.

    A prescribed dose caps its own kill. An effector that proliferates in the recipient does
    not, so a ~12-log compartment can only be cleared by a self-amplifying one. That narrows
    the search before any literature is consulted, which is why this is a model and not a
    citation hunt.
    """
    gap = no_deliverable_dose_covers_the_burden()
    return {
        "the_structural_claim": (
            "An effector with a prescribed dose has a bounded total kill. The burden exceeds "
            "that bound by orders of magnitude at every corner. Therefore the closing effector "
            "must be one whose kill is NOT set by its administered dose -- it must amplify in "
            "the recipient. That is a constraint derived from the arithmetic, not a preference."
        ),
        "smallest_shortfall_logs": gap["smallest_shortfall_logs"],
        "the_canine_experiment": (
            "Georges 2003 (PMID 12774055): DLA-identical littermates, nonmyeloablative TBI, "
            "hematopoietic cell transplantation, post-grafting mycophenolate mofetil and "
            "cyclosporine. DLI from donors SENSITISED to recipient minor-histocompatibility "
            "antigens promptly converted ALL recipients to complete donor chimerism."
        ),
        "the_two_negative_controls": (
            "Unmodified DLI FAILED to increase donor chimerism, and IL-2 at 4e5 IU/kg/day for "
            "14 days left all six treated dogs mixed chimeras at 20-40 weeks. The negatives "
            "are what make this a discriminator: they separate the version of the effector "
            "that converts the compartment from two that do not."
        ),
        "conversion_margin": SENSITISED_DLI_CONVERSION - UNMODIFIED_DLI_CONVERSION,
        "margin_units": "fraction of recipients converted to complete donor chimerism",
        "self_amplifying": True,
    }


def leukemia_closure_report() -> ReplacementVerdict:
    """The verdict for leukemia M23, reached by replacement rather than cytoreduction."""
    arm = the_effector_cannot_be_dose_limited()
    return ReplacementVerdict(
        disease="leukemia",
        mech_id="M23_no_BCR_ABL_TKI_resistance_literature",
        closing_mechanism=(
            "nonmyeloablative total-body irradiation plus DLA-identical hematopoietic cell "
            "transplantation, converted to complete donor chimerism by donor lymphocytes "
            "sensitised to recipient minor-histocompatibility antigens (Georges 2003, PMID "
            "12774055). The hematopoietic compartment in which the clone lives is REPLACED, "
            "not cytoreduced; TBI serves engraftment, and the alloreactive graft supplies the "
            "~12 logs no deliverable dose can."
        ),
        why_genotype_blind=(
            "Minor histocompatibility antigens are germline polymorphisms between donor and "
            "recipient -- properties of the HOST, not of the tumour. A driver or resistance "
            "mutation in the leukemic clone does not change the minor-H peptides the "
            "alloreactive T cells see, so the route's premise (an unknown mutation defeats a "
            "TARGETED agent) cannot reach an effector that is not aimed at the tumour genotype."
        ),
        canine_pmids=("12774055", "28420", "11499966"),
        conversion_margin=float(arm["conversion_margin"]),
        verdict="CLOSED_BY_REPLACEMENT_MECHANISM",
        falsifier=(
            "Relapse of a recipient-origin leukemic clone in a dog with DOCUMENTED complete "
            "donor chimerism would falsify this closure, by showing the clone persists in a "
            "compartment the graft does not reach -- an extramedullary or CNS sanctuary. "
            "Equally, a canine series in which minor-H-sensitised DLI fails to convert "
            "chimerism in leukemic (as opposed to healthy chimeric) recipients would reopen "
            "the route. The honest gap: Georges 2003 measured conversion of chimerism in "
            "healthy DLA-identical littermates, NOT leukemia-free survival in dogs with "
            "spontaneous leukemia, so what is demonstrated in dogs is the mechanism and what "
            "is forward-looking is its application to the disease."
        ),
    )
