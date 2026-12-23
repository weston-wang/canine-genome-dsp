"""Measured canine uptake heterogeneity, and the range optimum it creates (report 301).

Report 300 claimed the nine non-thyroid ``L6`` diseases "have no equivalent of the
sodium-iodide symporter". **That claim was made without searching, and it is wrong for at
least two of them.** The same defect report 300 diagnosed in reports 297-299 recurred in
report 300 itself.

What the search found
---------------------
**Osteosarcoma has a transporter-equivalent arm and it has been tested in dogs repeatedly
since 1996.** Bone-seeking phosphonates localise to mineralising bone without any lesion being
found:

* **Barnard 2007** (PMID 17571994), 35 dogs, 37 MBq/kg Sm-153-EDTMP: 63% had improved
  lameness, but median survival was 100 days against 134 days for a historical cohort of 162
  dogs treated by amputation alone -- **not significantly different**. A measured canine
  negative for survival.
* **Vancil 2012** (PMID 22607597), 20 dogs with skull tumours: 4 subjective improvements and
  **13 with progressive disease**, median survival 144 days.
* **Milner 1998** (PMID 9646255), 9 dogs: one complete involution persisting to 20 months, two
  non-responders, the rest progressed. Tumour-to-contralateral-limb uptake ratios were
  measured by Tc-99m-MDP scintigraphy.
* **Moe 1996** (PMID 8736231), 1 dog: surgery plus two Sm-153-EDTMP injections, no recurrence
  or metastasis at 21 months.

**Pheochromocytoma has one too** -- the noradrenaline transporter, via MIBG. **Bommarito 2011**
(PMID 22058369), 1 dog, two 370 MBq doses of I-131-MIBG: "a diffuse area of **moderate**
uptake", stable disease for 1.5 months, progression by 5 months, death 3 weeks after the
second dose.

The measurement that matters
----------------------------
**Kvinnsland 2002** (PMID 11926381) did what report 299 said nobody had done: it measured
radionuclide uptake *inside* a spontaneous canine osteosarcoma, by digital-silicon-detector
autoradiography of tissue sections carrying both tumour and normal bone. The finding:

    "In the primary tumour, the uptake of 153Sm was **highly heterogeneous**, while 89Sr was
    more uniformly distributed."

Report 299's model has no term for this. It assumed a uniform source, so it can only be wrong
in the optimistic direction: a region with no uptake receives dose only from its neighbours.

The range optimum
-----------------
Heterogeneity does not simply subtract. It pushes the *opposite* way from deposit size, and
that is the non-obvious result here.

* A **short** range maximises the fraction of emitted energy retained in a small deposit
  (report 299's ``phi``), so small deposits want a short range.
* A short range **cannot bridge a cold region**. Cross-fire from neighbouring hot regions is
  what rescues a cold one, and that needs range of order the heterogeneity correlation length.

So the two requirements fight, and there is an interior optimum. Modelled coarsely as

    eta(R, L, f) = f + (1 - f) * min(1, R / L)
    effective(d, R) = phi(d, R) * eta(R, L, f)

the optimum sits near ``R ~ 4r/3``, the deposit's own mean chord length -- about 130 micrometres
for a 200 micrometre deposit. **Both candidate emitters miss it, in opposite directions.**
Sm-153's few-millimetre beta range is far too long; Ac-225 and At-211, at 70 and 60
micrometres, are shorter than optimal and pay a heterogeneity penalty report 299 never scored.

The informative negative
------------------------
**There is no canine Radium-223 literature at all** -- a PubMed search for radium-223 in dogs
returns zero records, whereas beta-emitting bone-seekers have been given to dogs since 1996.
Ra-223 is a bone-seeking **alpha** emitter: it is the range-matched, transporter-equivalent arm
report 299's geometry asks for, in the one disease that already has the targeting vector, and
nobody has given it to a dog. That is the specific buildable study, and its absence is why the
route cannot close on evidence.

Standing: this report **closes nothing**. It corrects report 300's unsearched claim, adds a
measured canine failure mode that makes the reservoir problem harder rather than easier, and
names the study that would settle it.

Credit: the absorbed-fraction model is report 299's; the coverage criterion is report 298's.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.the_reservoir_dosimetry_model import absorbed_fraction

__all__ = [
    "HETEROGENEITY_CORRELATION_LENGTH_UM",
    "TRANSPORTER_ARMS",
    "UPTAKE_FRACTION_BRACKET",
    "TransporterArm",
    "coverage_efficiency",
    "effective_absorbed_fraction",
    "optimal_range_um",
    "the_range_optimum",
    "uptake_heterogeneity_report",
]


@dataclass(frozen=True)
class TransporterArm:
    """A targeting vector that localises without the lesion being found, tested in dogs."""

    disease: str
    vector: str
    nuclide: str
    emission: str
    n_dogs: int
    pmid: str
    canine_result: str
    improved_survival: bool


TRANSPORTER_ARMS: tuple[TransporterArm, ...] = (
    TransporterArm(
        "osteosarcoma",
        "bone-seeking phosphonate (EDTMP), localises to mineralising bone",
        "Sm-153",
        "beta",
        35,
        "17571994",
        "63% improved lameness; median survival 100 d vs 134 d for 162 amputation-only "
        "historical controls -- NOT significantly different. NEGATIVE for survival.",
        False,
    ),
    TransporterArm(
        "osteosarcoma",
        "bone-seeking phosphonate (EDTMP), skull tumours",
        "Sm-153",
        "beta",
        20,
        "22607597",
        "4 subjective improvements, 13 progressive disease, median survival 144 d.",
        False,
    ),
    TransporterArm(
        "osteosarcoma",
        "bone-seeking phosphonate (EDTMP), with measured uptake ratios",
        "Sm-153",
        "beta",
        9,
        "9646255",
        "1 complete involution to 20 months, 2 non-responders, remainder progressed.",
        False,
    ),
    TransporterArm(
        "osteosarcoma",
        "bone-seeking phosphonate (EDTMP), adjuvant to surgery",
        "Sm-153",
        "beta",
        1,
        "8736231",
        "No recurrence or metastasis at 21 months after maxillectomy plus two doses (n=1).",
        True,
    ),
    TransporterArm(
        "pheochromocytoma",
        "noradrenaline transporter, via metaiodobenzylguanidine",
        "I-131",
        "beta",
        1,
        "22058369",
        "Moderate uptake; stable disease 1.5 months, progression by 5 months, death 3 weeks "
        "after the second dose (n=1).",
        False,
    ),
)

# Correlation length of intratumoural uptake heterogeneity, micrometres. ASSUMPTION on a
# stated value: Kvinnsland 2002 (PMID 11926381) reports Sm-153 uptake in a spontaneous canine
# osteosarcoma as "highly heterogeneous" by section autoradiography but does not publish a
# correlation length. This is set to the deposit scale as a neutral choice and swept.
HETEROGENEITY_CORRELATION_LENGTH_UM: float = 200.0

# Fraction of deposit volume with uptake. ASSUMPTION on a swept bracket.
UPTAKE_FRACTION_BRACKET: tuple[float, float] = (0.25, 0.75)


def coverage_efficiency(
    range_um: float, correlation_length_um: float, uptake_fraction: float
) -> float:
    """Fraction of a heterogeneously-labelled deposit that receives dose.

    ``eta = f + (1 - f) * min(1, R / L)``: the labelled fraction always receives dose, and the
    unlabelled fraction receives it only insofar as the particle range bridges a cold region.
    Coarse by construction -- it is a first-order correction to report 299's uniform-source
    assumption, not a transport calculation.
    """
    if range_um <= 0 or correlation_length_um <= 0:
        raise ValueError("range and correlation length must be positive")
    if not 0.0 <= uptake_fraction <= 1.0:
        raise ValueError("uptake fraction must lie in [0, 1]")
    bridged = min(1.0, range_um / correlation_length_um)
    return uptake_fraction + (1.0 - uptake_fraction) * bridged


def effective_absorbed_fraction(
    deposit_diameter_um: float,
    range_um: float,
    correlation_length_um: float = HETEROGENEITY_CORRELATION_LENGTH_UM,
    uptake_fraction: float = 0.5,
) -> float:
    """Report 299's absorbed fraction, penalised by measured uptake heterogeneity."""
    phi = absorbed_fraction(deposit_diameter_um, range_um)
    eta = coverage_efficiency(range_um, correlation_length_um, uptake_fraction)
    return phi * eta


def optimal_range_um(
    deposit_diameter_um: float,
    correlation_length_um: float = HETEROGENEITY_CORRELATION_LENGTH_UM,
    uptake_fraction: float = 0.5,
    lo_um: float = 5.0,
    hi_um: float = 20000.0,
    steps: int = 4000,
) -> float:
    """The particle range maximising effective absorbed fraction, by grid search."""
    best_r, best_v = lo_um, -1.0
    for i in range(steps + 1):
        r = lo_um + (hi_um - lo_um) * i / steps
        v = effective_absorbed_fraction(
            deposit_diameter_um, r, correlation_length_um, uptake_fraction
        )
        if v > best_v:
            best_r, best_v = r, v
    return best_r


def the_range_optimum() -> dict:
    """The two requirements fight, so there is an interior optimum that both emitters miss."""
    d = 200.0
    mean_chord = 4.0 * (d / 2.0) / 3.0
    f_lo, f_hi = UPTAKE_FRACTION_BRACKET
    opt = {
        f"uptake_fraction_{f:.2f}": optimal_range_um(d, uptake_fraction=f)
        for f in (f_lo, 0.5, f_hi)
    }
    candidates = {
        "At-211 alpha (60 um)": 60.0,
        "Ac-225 alpha (70 um)": 70.0,
        "optimum (~mean chord)": mean_chord,
        "Sm-153 beta (~3000 um)": 3000.0,
        "Y-90 beta (11000 um)": 11000.0,
    }
    scored = {
        name: {
            "uniform_source_phi": absorbed_fraction(d, r),
            "with_heterogeneity_penalty": effective_absorbed_fraction(d, r),
        }
        for name, r in candidates.items()
    }
    return {
        "deposit_diameter_um": d,
        "deposit_mean_chord_um": mean_chord,
        "optimal_range_by_uptake_fraction_um": opt,
        "candidates_scored": scored,
        "the_tension": (
            "A short range maximises retention in a small deposit but cannot bridge a cold "
            "region; cross-fire needs range of order the heterogeneity correlation length. The "
            "two requirements push opposite ways, so the optimum is interior and sits near the "
            "deposit's own mean chord length."
        ),
        "both_candidates_miss_it": (
            "Sm-153's few-millimetre beta range is far too long. Ac-225 and At-211, at 70 and "
            "60 micrometres, are SHORTER than optimal and pay a heterogeneity penalty report "
            "299 never scored. Report 299's conclusion -- range-match and the route closes -- "
            "was incomplete."
        ),
    }


def uptake_heterogeneity_report() -> dict:
    """Capstone: correct report 300, score the penalty, name the missing study."""
    diseases_with_arms = sorted({a.disease for a in TRANSPORTER_ARMS})
    survival_improving = [a for a in TRANSPORTER_ARMS if a.improved_survival]
    largest = max(TRANSPORTER_ARMS, key=lambda a: a.n_dogs)
    return {
        "report_300_claim_corrected": (
            "Report 300 said the nine non-thyroid L6 diseases 'have no equivalent of the "
            "sodium-iodide symporter'. That was asserted without searching and it is wrong for "
            f"at least two: {', '.join(diseases_with_arms)}. Osteosarcoma's bone-seeking "
            "phosphonates have been given to dogs since 1996. The defect report 300 diagnosed "
            "in reports 297-299 recurred in report 300 itself."
        ),
        "diseases_with_a_transporter_arm": tuple(diseases_with_arms),
        "n_arms": len(TRANSPORTER_ARMS),
        "largest_series_pmid": largest.pmid,
        "largest_series_n": largest.n_dogs,
        "arms_improving_survival": len(survival_improving),
        "the_measured_negative": (
            "Barnard 2007 (PMID 17571994), 35 dogs: median survival 100 days on Sm-153-EDTMP "
            "against 134 days for 162 amputation-only historical controls, not significantly "
            "different. The arm palliates and does not extend survival."
        ),
        "the_new_failure_mode": (
            "Kvinnsland 2002 (PMID 11926381) measured Sm-153 uptake INSIDE a spontaneous canine "
            "osteosarcoma by section autoradiography and found it 'highly heterogeneous', while "
            "Sr-89 was more uniform. Report 299 assumed a uniform source, so it could only err "
            "optimistically."
        ),
        "range_optimum": the_range_optimum(),
        "the_missing_study": (
            "A PubMed search for radium-223 in dogs returns ZERO records, while beta-emitting "
            "bone-seekers have been given to dogs since 1996. Ra-223 is a bone-seeking ALPHA "
            "emitter -- the range-matched, transporter-equivalent arm the geometry asks for, in "
            "the one disease that already has the targeting vector -- and no dog has received "
            "it. That absence is why the route cannot close on evidence."
        ),
        "verdict": "PARTIAL -- 10 L6 routes stay open",
        "closes_nothing": (
            "This report corrects an unsearched claim, adds a measured canine failure mode that "
            "makes the reservoir problem HARDER, and names the buildable study. None of that is "
            "a closure, and presenting it as one would be the sub-bar promotion invariant 7 "
            "refuses."
        ),
    }
