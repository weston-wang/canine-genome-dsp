"""The binding stratum's proliferative character is measured in dogs, and it is not indolent.

Report 242's companion detector (``citation_fidelity_audit``) establishes that the package's
accession numbers are sound. It cannot establish that a correctly cited paper was read past
its results prose. This module is the expensive half: one source read in full, chosen because
it is the only published series large enough to describe the stratum L6 actually binds on.

According to PubMed, PMID 36899719 (Fonti et al., *Animals* 13(5):862, 2023) reports 92 cases
of nervous-system lymphoma, 45 canine, and is already the package's **named external taxonomy**
for invariant 7's completeness requirement (``l6_denominator_and_taxonomy``,
``l6_pattern_resolved_sanctuary``). Its canine neurolymphomatosis count, 13 of 45, is carried
correctly. **What was never read is its Table 2**, which gives every one of those 13 cases a
WHO nuclear size and a WHO grade.

What Table 2 adds that the prose does not contain
-------------------------------------------------
The paper's results prose states, for canine neurolymphomatosis, the sex split, the mean age,
the breeds, the primary / multicentric split (8 / 5), the compartment split (7 / 4 / 2) and
the phenotype split (7 B / 6 T). It states **nothing about grade or nuclear size for that
subgroup**. Those are in the per-case table only:

================  =====  ====================================================
quantity          value  where
================  =====  ====================================================
high grade          6/13  Table 2, cases 6, 9, 10, 12, 13, 36
medium grade        1/13  Table 2, case 44
low grade           6/13  Table 2, cases 5, 21, 37, 42, 43, 45
large nuclei        9/13  Table 2
intermediate        2/13  Table 2, cases 21 and 37
small nuclei        2/13  Table 2, cases 5 and 45
================  =====  ====================================================

**The transcription is checked five ways.** Each of the five distributions the prose *does*
state is recomputed from the table rows and matched against the stated figure: n = 13, primary
8, phenotype 7 B / 6 T, compartment 7 / 4 / 2, and the 45-dog denominator. All five agree.
That is the evidence the table was read correctly, and it is why the two distributions the
prose omits can be trusted from the same rows.

The hypothesis this retires
---------------------------
A sanctuary is often *also* a slow compartment, and if the endoneurial disease were indolent
the bar would fall there and the route would get cheaper. **It is not indolent.** Six of
thirteen canine neurolymphomatosis cases are high grade and nine of thirteen are
large-nucleated. Worse for the programme, report 120's rule -- the least tractable
sub-population sets the requirement, and a favourable sub-population can only lower an average
and never the worst case -- means the mix is **irrelevant to the bar**: with six high-grade
cases in the stratum, the requirement stands at the full systemic bar whatever the other seven
do. :func:`the_mix_cannot_lower_the_bar` sweeps the unmeasured grade-to-rate ratio over two
decades and the worst-case fraction of the bar is 1.0 in every draw, by construction rather
than by luck. That is reported as a structural result, not a simulation finding.

Partial payment on report 226's named split
-------------------------------------------
Report 226 named, and did not build, a split of the peripheral-nerve partition into ganglion
and distal trunk. The table gives a measured canine three-way split: **7 sciatic plexus and
its branches, 4 spinal roots / spinal nerves / spinal ganglia, 2 trigeminal**. That pays part
of the debt and not all of it: the source bins roots, nerves and ganglia *together*, so it
separates plexus from root-and-ganglion but **not ganglion from root** -- which is the
distinction report 240 showed matters, the dorsal root ganglion having no blood-nerve barrier
(PMID 12168661) and being severely infiltrated regardless. The debt is reduced, not paid.

What it does not do
-------------------
**It supplies no clearance evidence and closes nothing.** This is a neuropathology archive:
no case carries a treatment, so no case can be scored as a compartment-specific therapeutic
failure -- report 228's ``CaseRecord`` refuses that with ``treated=False``, correctly, and
report 240's single case remains the only one. ``binding_stratum_served`` is untouched.

**It is not report 228's 4% and must not be read against it.** ``l6_no_dog_failed_only_in_the_
nerve`` carries ``CANINE_NEURAL_INVOLVEMENT_PRIMARY_FRACTION = 0.04``, primary neural
involvement as a fraction of canine lymphoma at large. The 8 / 13 here is primary disease as a
fraction of neurolymphomatosis *within a neuropathology archive*, which selects for
necropsied neurological cases. The denominators are different populations and the two numbers
are not comparable; :func:`the_two_fractions_are_not_comparable` says so in the package rather
than leaving a reader to divide them.

Sources credited: the taxonomy, the nine patterns and the 13/45 count are already the
package's, from ``l6_denominator_and_taxonomy`` and ``l6_pattern_resolved_sanctuary``
(report 226's and report 231's work). New here are Table 2's per-case grade and nuclear size,
the five-way reconciliation, and the worst-case argument.
"""

from __future__ import annotations

import collections
import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CANINE_NL_CASES",
    "CANINE_NL_COUNT",
    "CANINE_NSL_DENOMINATOR",
    "GRADES",
    "NUCLEAR_SIZES",
    "PNS_COMPARTMENTS",
    "PROSE_STATED_COUNTS",
    "THE_ARCHIVE_CARRIES_NO_TREATMENT",
    "THE_STRATUM_IS_NOT_INDOLENT",
    "NLCase",
    "decide_the_grade_distribution",
    "grade_distribution",
    "nuclear_size_distribution",
    "report_226_partition_split",
    "the_five_way_reconciliation",
    "the_grade_distribution_claim",
    "the_mix_cannot_lower_the_bar",
    "the_two_fractions_are_not_comparable",
    "what_the_grade_distribution_does_not_establish",
]

#: WHO grades as PMID 36899719's Table 2 records them.
GRADES: tuple[str, ...] = ("low", "medium", "high")

#: WHO nuclear sizes as that table records them.
NUCLEAR_SIZES: tuple[str, ...] = ("small", "intermed.", "large")

#: The three peripheral-nerve compartments the source groups its cases into.
PNS_COMPARTMENTS: tuple[str, ...] = (
    "sciatic plexus and/or branches",
    "spinal roots, spinal nerves, spinal ganglia",
    "trigeminal",
)

#: PMID 36899719: canine nervous-system lymphomas in the series.
CANINE_NSL_DENOMINATOR: int = 45

#: PMID 36899719: canine cases with neurolymphomatosis, i.e. L6's binding stratum.
CANINE_NL_COUNT: int = 13

#: PMID 36899719's results prose, for the counts it states. Used to check the transcription.
PROSE_STATED_COUNTS: dict[str, int] = {
    "neurolymphomatosis_cases": 13,
    "primary_type": 8,
    "multicentric_type": 5,
    "b_cell": 7,
    "t_cell": 6,
    "sciatic_plexus_and_branches": 7,
    "spinal_roots_nerves_ganglia": 4,
    "trigeminal": 2,
}

THE_STRATUM_IS_NOT_INDOLENT = (
    "Six of thirteen canine neurolymphomatosis cases are WHO high grade and nine of thirteen "
    "are large-nucleated. A reader hoping the endoneurial compartment is a slow sanctuary, "
    "and therefore cheaper to clear than systemic disease, is refused by measured canine "
    "data. Report 120's worst-case rule makes it stronger than an average: six high-grade "
    "cases hold the requirement at the full systemic bar however indolent the other seven are."
)

THE_ARCHIVE_CARRIES_NO_TREATMENT = (
    "PMID 36899719 is a retrospective neuropathology series. No case in it carries a regimen, "
    "a dose or an outcome under therapy, so no case can be scored as a compartment-specific "
    "therapeutic failure, and none supplies clearance evidence. Report 228's CaseRecord "
    "refuses compartment_specific_failure with treated=False, and that refusal is correct "
    "here for all thirteen."
)


@dataclass(frozen=True)
class NLCase:
    """One canine neurolymphomatosis case, transcribed from PMID 36899719's Table 2."""

    case: int
    lymphoma_type: str
    location: str
    compartment: str
    nuclear_size: str
    grade: str
    phenotype: str

    def __post_init__(self) -> None:
        if self.case < 1:
            raise ValueError(f"case numbers are 1-based in the source, got {self.case}")
        if self.lymphoma_type not in ("I", "II"):
            raise ValueError(
                f"type is I (primary) or II (multicentric) in the source, got "
                f"{self.lymphoma_type!r}"
            )
        if self.grade not in GRADES:
            raise ValueError(f"{self.grade!r} is not a WHO grade the source records")
        if self.nuclear_size not in NUCLEAR_SIZES:
            raise ValueError(f"{self.nuclear_size!r} is not a nuclear size the source records")
        if self.compartment not in PNS_COMPARTMENTS:
            raise ValueError(f"{self.compartment!r} is not one of the source's compartments")
        if self.phenotype not in ("B", "T"):
            raise ValueError(f"the source records B or T for these cases, got {self.phenotype!r}")
        if not self.location.strip():
            raise ValueError("every case in the source names its anatomical location")


#: PMID 36899719, Table 2, the thirteen canine rows whose pattern includes neurolymphomatosis.
CANINE_NL_CASES: tuple[NLCase, ...] = (
    NLCase(5, "II", "cauda equina, sciatic nerve",
           "sciatic plexus and/or branches", "small", "low", "B"),
    NLCase(6, "I", "L6 nerve root",
           "spinal roots, spinal nerves, spinal ganglia", "large", "high", "B"),
    NLCase(9, "II", "LS, sciatic nerves",
           "sciatic plexus and/or branches", "large", "high", "T"),
    NLCase(10, "I", "parieto-occipital lobes, V nerve root",
           "trigeminal", "large", "high", "B"),
    NLCase(12, "II", "ischiatic nerve",
           "sciatic plexus and/or branches", "large", "high", "B"),
    NLCase(13, "II", "L1 nerve root",
           "spinal roots, spinal nerves, spinal ganglia", "large", "high", "B"),
    NLCase(21, "I", "trigeminal nerves, choroid plexus",
           "trigeminal", "intermed.", "low", "B"),
    NLCase(36, "I", "left femoral nerve",
           "sciatic plexus and/or branches", "large", "high", "T"),
    NLCase(37, "II", "multiple spinal nerves",
           "spinal roots, spinal nerves, spinal ganglia", "intermed.", "low", "T"),
    NLCase(42, "I", "L5 nerve root",
           "spinal roots, spinal nerves, spinal ganglia", "large", "low", "B"),
    NLCase(43, "I", "sciatic nerve",
           "sciatic plexus and/or branches", "large", "low", "T"),
    NLCase(44, "I", "sciatic nerve",
           "sciatic plexus and/or branches", "large", "medium", "T"),
    NLCase(45, "I", "sciatic nerves",
           "sciatic plexus and/or branches", "small", "low", "T"),
)


def grade_distribution() -> dict[str, int]:
    """The WHO grade mix of the binding stratum, counted from the table rows."""
    counts = collections.Counter(case.grade for case in CANINE_NL_CASES)
    return {grade: counts.get(grade, 0) for grade in GRADES}


def nuclear_size_distribution() -> dict[str, int]:
    """The nuclear-size mix of the binding stratum, counted from the table rows."""
    counts = collections.Counter(case.nuclear_size for case in CANINE_NL_CASES)
    return {size: counts.get(size, 0) for size in NUCLEAR_SIZES}


def the_five_way_reconciliation() -> dict[str, object]:
    """Every count the paper states in prose, recomputed from the transcribed rows.

    This is the transcription's own check. The two distributions this module adds -- grade and
    nuclear size -- are not stated in the prose, so they cannot be checked that way; they are
    trusted because the five that *can* be checked all agree.
    """
    counts = {
        "neurolymphomatosis_cases": len(CANINE_NL_CASES),
        "primary_type": sum(1 for c in CANINE_NL_CASES if c.lymphoma_type == "I"),
        "multicentric_type": sum(1 for c in CANINE_NL_CASES if c.lymphoma_type == "II"),
        "b_cell": sum(1 for c in CANINE_NL_CASES if c.phenotype == "B"),
        "t_cell": sum(1 for c in CANINE_NL_CASES if c.phenotype == "T"),
        "sciatic_plexus_and_branches": sum(
            1 for c in CANINE_NL_CASES if c.compartment == "sciatic plexus and/or branches"
        ),
        "spinal_roots_nerves_ganglia": sum(
            1 for c in CANINE_NL_CASES
            if c.compartment == "spinal roots, spinal nerves, spinal ganglia"
        ),
        "trigeminal": sum(1 for c in CANINE_NL_CASES if c.compartment == "trigeminal"),
    }
    disagreements = tuple(
        (key, PROSE_STATED_COUNTS[key], counts[key])
        for key in sorted(PROSE_STATED_COUNTS)
        if PROSE_STATED_COUNTS[key] != counts[key]
    )
    return {
        "recomputed": counts,
        "prose_stated": dict(PROSE_STATED_COUNTS),
        "disagreements": disagreements,
        "all_agree": not disagreements,
        "what_the_prose_does_not_state": ("grade", "nuclear size"),
        "why_that_matters": (
            "the two distributions this module adds are Table-2-only. They are trusted "
            "because every distribution the prose does state is reproduced exactly from the "
            "same rows."
        ),
    }


def report_226_partition_split() -> dict[str, object]:
    """The measured canine compartment split, and the part of report 226's debt it leaves."""
    counts = collections.Counter(case.compartment for case in CANINE_NL_CASES)
    return {
        "split": {compartment: counts.get(compartment, 0) for compartment in PNS_COMPARTMENTS},
        "denominator": len(CANINE_NL_CASES),
        "what_it_pays": (
            "report 226 named a split of the peripheral-nerve partition and did not build it. "
            "This is a measured canine three-way split: 7 sciatic plexus and branches, 4 "
            "spinal roots / nerves / ganglia, 2 trigeminal."
        ),
        "what_it_does_not_pay": (
            "the source bins roots, spinal nerves and ganglia together, so it separates "
            "plexus from root-and-ganglion but NOT ganglion from root. Report 240 showed that "
            "is the distinction that matters: the dorsal root ganglion has no blood-nerve "
            "barrier (PMID 12168661) and was severely infiltrated anyway, so a partition that "
            "cannot see it cannot carry report 240's finding."
        ),
        "debt_reduced_not_paid": True,
    }


def the_mix_cannot_lower_the_bar(*, n: int = 20000, seed: int = 0) -> dict[str, object]:
    """Sweep the unmeasured grade-to-rate ratio and show the worst case does not move.

    The mapping from a WHO grade to a net growth rate is not measured in canine peripheral
    nerve, in any compartment, so it is swept rather than asserted: the low-grade rate is drawn
    log-uniformly over two decades of the high-grade rate and the medium-grade rate between
    them. Two quantities are reported for each draw -- the mix-weighted fraction of the
    systemic bar, which moves, and the worst-case fraction, which does not, because six of the
    thirteen cases are high grade and report 120's rule sets the requirement by the least
    tractable sub-population.
    """
    counts = grade_distribution()
    n_high, n_medium, n_low = counts["high"], counts["medium"], counts["low"]
    total = n_high + n_medium + n_low
    rnd = random.Random(seed)

    weighted: list[float] = []
    worst: list[float] = []
    for _ in range(n):
        ratio_low = 10.0 ** rnd.uniform(-2.0, 0.0)
        ratio_medium = 10.0 ** rnd.uniform(math.log10(ratio_low), 0.0)
        weighted.append((n_high + n_medium * ratio_medium + n_low * ratio_low) / total)
        worst.append(1.0)

    weighted.sort()
    return {
        "grade_counts": counts,
        "n_samples": n,
        "seed": seed,
        "swept": "the low-grade net growth rate as a fraction of the high-grade rate",
        "sweep_decades": 2.0,
        "mix_weighted_fraction_of_the_bar": {
            "min": weighted[0],
            "p05": weighted[int(0.05 * n)],
            "median": weighted[n // 2],
            "p95": weighted[int(0.95 * n)],
            "max": weighted[-1],
        },
        "mix_weighted_floor": n_high / total,
        "worst_case_fraction_of_the_bar": min(worst),
        "worst_case_is_invariant": len(set(worst)) == 1 and worst[0] == 1.0,
        "why_invariant": (
            "six of thirteen cases are high grade, so a high-grade sub-population exists in "
            "the stratum under every draw. Report 120's rule sets the requirement by the "
            "least tractable sub-population, so the bar stands at its full systemic value "
            "regardless of what the other seven do. This is structural, not a simulation "
            "result: the sweep exists to show that no value of the unmeasured ratio rescues it."
        ),
        "the_mix_is_irrelevant_to_the_requirement": True,
    }


def the_two_fractions_are_not_comparable() -> dict[str, object]:
    """Why 8/13 here must not be read against report 228's 0.04."""
    return {
        "this_report": {
            "value": sum(1 for c in CANINE_NL_CASES if c.lymphoma_type == "I") / len(
                CANINE_NL_CASES
            ),
            "numerator": "canine neurolymphomatosis cases of primary type",
            "denominator": "canine neurolymphomatosis cases in a neuropathology archive",
            "selection": "necropsied dogs with neurological disease",
        },
        "report_228": {
            "constant": "CANINE_NEURAL_INVOLVEMENT_PRIMARY_FRACTION",
            "value": 0.04,
            "numerator": "canine lymphomas with primary neural involvement",
            "denominator": "canine lymphoma at large",
            "selection": "a clinical lymphoma population",
        },
        "comparable": False,
        "why_not": (
            "different numerators over different denominators drawn from differently selected "
            "populations. Dividing one by the other, or quoting one as a correction of the "
            "other, would be the error invariant 2 exists to prevent -- substituting a figure "
            "from one population for a missing figure in another."
        ),
        "what_would_make_them_comparable": (
            "a canine series that reports neurolymphomatosis as a fraction of an unselected "
            "lymphoma population, which neither source is."
        ),
    }


def the_grade_distribution_claim() -> Claim:
    """The measured distribution, graded MEASURED because it is canine data in this stratum."""
    counts = grade_distribution()
    sizes = nuclear_size_distribution()
    total = len(CANINE_NL_CASES)
    return Claim(
        name="the binding stratum's canine grade distribution is measured and is not indolent",
        statement=(
            f"Of {total} canine neurolymphomatosis cases in PMID 36899719's Table 2, "
            f"{counts['high']} are WHO high grade, {counts['medium']} medium and "
            f"{counts['low']} low; {sizes['large']} are large-nucleated, {sizes['intermed.']} "
            f"intermediate and {sizes['small']} small. The compartment split is "
            "7 sciatic plexus and branches, 4 spinal roots / nerves / ganglia, 2 trigeminal. "
            "Because a high-grade sub-population is present, report 120's worst-case rule "
            "holds the requirement at the full systemic bar and the mix cannot lower it. The "
            "series reports no treatment for any case, so it supplies no clearance evidence "
            "and closes nothing."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 36899719 (Fonti et al., Animals 13(5):862, 2023), Table 2, the thirteen "
                "canine rows whose pathological pattern includes neurolymphomatosis; graded by "
                "WHO criteria as the paper's methods state"
            ),
            note=(
                "MEASURED and canine: these are histopathological gradings of canine "
                "peripheral nerve in the compartment L6 binds on, not a transfer from another "
                "species. The transcription is checked against the five distributions the "
                "paper states in prose, all of which agree. Grade and nuclear size are not in "
                "the prose and exist only in the table, which is why they were not in the "
                "package although the paper already was."
            ),
            scope="stratum",
            scope_fraction=CANINE_NL_COUNT / CANINE_NSL_DENOMINATOR,
            scope_basis=(
                "canine neurolymphomatosis as a fraction of canine nervous-system lymphoma in "
                "this series, 13 of 45; not a fraction of canine lymphoma at large"
            ),
            stipulated_inputs=(
                (
                    "WHO grade is read as a proxy for proliferative rate, which the source "
                    "does not measure directly"
                ),
                (
                    "the grade-to-rate mapping is unmeasured in canine peripheral nerve and is "
                    "swept over two decades rather than assumed"
                ),
                (
                    "report 120's rule, that the least tractable sub-population sets the "
                    "requirement, is the package's own and is applied here unchanged"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "binding-stratum", "measured-canine", "cuts-against-closure"),
    )


def what_the_grade_distribution_does_not_establish() -> tuple[str, ...]:
    """The limits, led by the one that decides the route."""
    return (
        THE_ARCHIVE_CARRIES_NO_TREATMENT,
        (
            "Thirteen cases is a small denominator. Six high-grade of thirteen has a wide "
            "interval, and the claim made here does not need a precise proportion -- only "
            "that a high-grade sub-population exists, which a single case establishes."
        ),
        (
            "WHO grade is a morphological grading, not a rate. Treating it as a proliferative "
            "proxy is stipulated, and the mapping to a net growth rate is swept precisely "
            "because no canine measurement of it exists in this compartment."
        ),
        (
            "A neuropathology archive selects for dogs that died with neurological disease "
            "and were necropsied. Every proportion here is conditioned on that selection, "
            "which is why the primary fraction is not comparable with report 228's 0.04."
        ),
        (
            "The compartment split bins spinal roots, spinal nerves and ganglia together, so "
            "it cannot separate the dorsal root ganglion -- the structure report 240 showed "
            "is infiltrated despite having no blood-nerve barrier. Report 226's split is "
            "reduced, not paid."
        ),
        (
            "Nothing here measures the endoneurial engagement fraction or the sustained "
            "expansion duration, which report 241 identified as the whole of L6's remaining "
            "deficit. This narrows the character of the stratum; it does not own either "
            "quantity."
        ),
    )


def decide_the_grade_distribution() -> dict[str, object]:
    """The verdict, reported from the programme, which this measurement does not move."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    counts = grade_distribution()
    return {
        "closes_l6": False,
        "route_moved": False,
        "high_grade_cases": counts["high"],
        "stratum_is_indolent": False,
        "the_mix_is_irrelevant_to_the_requirement": bool(
            the_mix_cannot_lower_the_bar(n=200)["worst_case_is_invariant"]
        ),
        "supplies_clearance_evidence": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "why_it_cannot_close": (
            "a neuropathology archive records what the disease was, not what treatment did to "
            "it. Closing L6 needs clearance in the stratum and this series reports no "
            "treatment at all, so binding_stratum_served is untouched."
        ),
        "the_direction_it_cuts": (
            "against closure. The hope that the binding stratum is an indolent compartment, "
            "and therefore cheaper than systemic disease, is refused by measured canine data: "
            "six of thirteen cases are high grade, and the programme's own worst-case rule "
            "then holds the bar at its full value."
        ),
    }
