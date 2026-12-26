"""L4's missing arm class exists, is approved and orally dosable -- and still cannot close it.

Report 086 left L4 with exactly one arm surviving its escape conjunction (TP53-null AND
CD20-negative): the oncolytic virus at 0.0255/day, 0.283x the bar. The nine-arm table is the
*program*, not the universe of options, so this module asks the question report 086 did not:
is there an agent class with the required two-property profile -- MOMP-independent AND
antigen-independent -- that the program simply never priced?

There is, and it is better evidenced than expected.

**Ferroptosis.** According to PubMed, Yang et al. (Cell 2014, PMID 24439385) identify ferroptosis
as "a form of nonapoptotic cell death" regulated by GPX4, and their sensitivity profiling across
**177 cancer cell lines** found that *"diffuse large B cell lymphomas and renal cell carcinomas
are particularly susceptible to GPX4-regulated ferroptosis."* Non-apoptotic means it does not
traverse BAX/BAK, so an anti-apoptotic buffer at MOMP -- L4's swept parameter -- does not block
it, and TP53-null founders do not defeat it. A small molecule needs no surface antigen, so it
survives CD20 loss too. That is precisely the profile L4's conjunction demands, and DLBCL is a
LINEAGE-LEVEL sensitivity hit rather than a one-off line.

**And it is dosable.** Altretamine (hexamethylmelamine) has been approved since 1990, is oral,
Ro5-compliant with zero violations (MW 210.3, ALogP 0.07, QED 0.70, ChEMBL CHEMBL1455, ATC
L01XX03). According to PubMed, Li et al. (Br J Cancer 2026, PMID 42393460) show it induces
ferroptosis by DNMT3A-mediated epigenetic silencing of the GPX4 gene AND HSC70-dependent
lysosomal degradation of GPX4 protein; PMID 37703744 calls it "an FDA-approved ferroptosis
inducer". So the class is not confined to covalent tool compounds such as RSL3 or ML210.

**It still does not close L4, and the reason is coverage, not potency.**

GPX4 inhibition needs a cell that depends on GPX4. According to PubMed, Kinowaki et al. (Lab
Invest 2018, PMID 29463878) measured GPX4 expression in **33 of 93 DLBCL cases (35.5%, Wilson 95%
CI 0.265-0.456)**, with GPX4-positive patients having significantly worse overall and
progression-free survival, and showed GPX4-overexpressing cells resistant to ROS-induced death
while GPX4-knockdown cells were sensitive. So a GPX4-directed arm has a target in at most about a
third of cases; in the rest, GPX4 is not the load-bearing defence (alternative axes such as
FSP1-CoQ10 or GCH1-BH4 carry it) and the arm has no leverage.

A durability verdict is a conjunction over the POPULATION. Any dog in the uncovered fraction
retains L4's escape state with only the oncolytic against it. So:

====================  ===================  ======================  =============
ferroptosis arm rate  covered dogs         uncovered dogs          closes for all
====================  ===================  ======================  =============
0.0645/day            0.0900/day, 1.00x    0.0255/day, 0.283x      **no**
0.1500/day            0.1755/day, 1.95x    0.0255/day, 0.283x      **no**
0.5000/day            0.5255/day, 5.84x    0.0255/day, 0.283x      **no**
5.0000/day            5.0255/day, 55.8x    0.0255/day, 0.283x      **no**
====================  ===================  ======================  =============

**No rate closes it.** At 5.0/day -- 56x the bar, far beyond anything any agent delivers -- the
route is still open, because the uncovered 64.5% is untouched. This is the answer a simulation
gives when asked to extrapolate until closure: the obstruction is not a number that more potency
reaches, it is a population the arm does not reach at all. The required coverage is 1.0000 and
the transferred figure is 0.3548, a shortfall of **64.5 percentage points**.

The same structure already decides L2 (antigen loss) and L7 (clonal founders): a
dependency-limited arm cannot close a route whose verdict quantifies over every dog. Recording it
here makes that a general property of this platform rather than three separate findings.

**Three further gaps, each named rather than waved at.**

1. **No canine GPX4 target exists in ChEMBL.** A gene-symbol search returns five GPX4 targets --
   one human SINGLE PROTEIN, one mouse, three human protein-protein interactions -- and no
   *Canis familiaris* entry. There is no canine bioactivity record to transfer from.
2. **No canine lymphoma ferroptosis study exists.** A PubMed search for canine lymphoma
   ferroptosis returns a single record, and it is a doxorubicin-cardiotoxicity review (PMID
   42893846), not a lymphoma arm. Canine lymphoma necroptosis returns zero.
3. **The 35.5% is human.** Invariant 2 makes human data transfer input only. The canine
   GPX4-expressing fraction in multicentric B-cell lymphoma is unmeasured, and this module does
   not substitute the human value for it -- the figure is carried as a transfer with its CI and
   its species label attached.

**Ledger effect: none.** L4 stays OPEN. What changes is the open site, and it changes a lot: from
*"no agent class has the required profile"* to *"an approved, orally dosable agent has exactly
the required profile against a target whose lineage is a top-ranked sensitivity hit in a 177-line
human panel, and the route still fails because the dependency is a minority of cases."* The
experiment this names is no longer a kill-rate assay. It is a prevalence measurement: the
GPX4-dependent fraction of canine multicentric B-cell lymphoma, which is immunohistochemistry on
archived nodes, and the FSP1/GCH1 axes in the remainder.

Mathematical assumptions
------------------------
* Coverage and rate are treated as independent: an arm either has a target in a dog or does not,
  and where it does it contributes its full rate Bliss-independently. This is optimistic, since
  partial GPX4 dependency would give partial benefit rather than none, but it cannot rescue the
  verdict -- the table above shows the route open even at absurd rates.
* The uncovered stratum is credited with the oncolytic alone, which is report 086's corrected
  surviving set.

Limitations
-----------
No rate for any ferroptosis-inducing agent in canine lymphoma exists in any species as an in-vivo
net rate for this disease, so no rate is asserted here; the table sweeps it and the conclusion is
rate-independent by construction. Altretamine carries a black box warning and has no canine PK or
tolerability record. Whether GPX4-negative cases are ferroptosis-RESISTANT (alternative defences)
or already ferroptosis-PRIMED is not settled by the cited work; the survival data cut against the
primed reading, but under either reading coverage is at most 1.0 and the canine value is unknown.
"""

from __future__ import annotations

import math

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "ALTRETAMINE_CHEMBL_ID",
    "FERROPTOSIS_IS_MOMP_INDEPENDENT",
    "GPX4_POSITIVE_DLBCL",
    "NAMED_CANINE_GAPS",
    "ONCOLYTIC_PER_DAY",
    "REQUIRED_COVERAGE",
    "coverage_limited_closure",
    "gpx4_coverage_transfer",
    "no_rate_closes_a_coverage_gap",
    "the_arm_class_exists_and_is_dosable",
]

#: ChEMBL identifier for altretamine, approved 1990, oral, zero Ro5 violations, QED 0.70.
ALTRETAMINE_CHEMBL_ID: str = "CHEMBL1455"

#: Ferroptosis is non-apoptotic (PMID 24439385), so it does not traverse BAX/BAK.
FERROPTOSIS_IS_MOMP_INDEPENDENT: bool = True

#: GPX4-expressing DLBCL cases, human (PMID 29463878). A TRANSFER input, not a canine figure.
GPX4_POSITIVE_DLBCL: tuple[int, int] = (33, 93)

#: The only arm surviving L4's conjunction after report 086's flag correction.
ONCOLYTIC_PER_DAY: float = ONCOLYTIC_MEASURED_KILL_PER_DAY

#: A population conjunction closes only at full coverage; anything less leaves dogs uncovered.
REQUIRED_COVERAGE: float = 1.0

#: Canine gaps this module names rather than fills.
NAMED_CANINE_GAPS: dict[str, str] = {
    "no canine GPX4 target in ChEMBL": (
        "a GPX4 gene-symbol search returns 5 targets -- 1 human SINGLE PROTEIN, 1 mouse, 3 human "
        "protein-protein interactions -- and no Canis familiaris entry, so there is no canine "
        "bioactivity record to transfer from"
    ),
    "no canine lymphoma ferroptosis study": (
        "PubMed returns one record for canine lymphoma ferroptosis and it is a "
        "doxorubicin-cardiotoxicity review (PMID 42893846), not a lymphoma arm; canine lymphoma "
        "necroptosis returns zero"
    ),
    "the GPX4-dependent fraction is human": (
        "33/93 DLBCL cases (PMID 29463878) is a human prevalence; the canine fraction in "
        "multicentric B-cell lymphoma is unmeasured and is NOT substituted here"
    ),
}


def gpx4_coverage_transfer(
    *, positive: int | None = None, total: int | None = None
) -> dict:
    """The GPX4-dependent fraction as a graded transfer, with its Wilson interval."""
    k = GPX4_POSITIVE_DLBCL[0] if positive is None else positive
    n = GPX4_POSITIVE_DLBCL[1] if total is None else total
    if n <= 0:
        raise ValueError("the cohort size must be positive")
    if not 0 <= k <= n:
        raise ValueError("the positive count must lie in [0, cohort size]")
    p = k / n
    z = 1.959963985
    den = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1.0 - p) / n + z * z / (4 * n * n)) / den
    return {
        "species": "human",
        "grade": "TRANSFERRED",
        "fraction": p,
        "cohort": (k, n),
        "wilson_95_ci": (centre - half, centre + half),
        "source": "PMID 29463878 (Kinowaki et al., Lab Invest 2018)",
        "canine_value": None,
        "never_substituted": (
            "invariant 2: this is transfer input. The canine GPX4-dependent fraction in "
            "multicentric B-cell lymphoma is unmeasured and is not replaced by this value."
        ),
    }


def the_arm_class_exists_and_is_dosable() -> dict:
    """The two-property profile L4 needs, and the agent that has it."""
    return {
        "modality": "ferroptosis (GPX4-directed)",
        "momp_independent": FERROPTOSIS_IS_MOMP_INDEPENDENT,
        "momp_independence_basis": (
            "PMID 24439385 describes ferroptosis as a form of nonapoptotic cell death regulated "
            "by GPX4; it proceeds by phospholipid peroxidation and does not traverse BAX/BAK, so "
            "an anti-apoptotic buffer at MOMP does not block it"
        ),
        "antigen_independent": True,
        "antigen_independence_basis": "a small molecule requires no surface antigen",
        "lineage_evidence": (
            "PMID 24439385 profiled 177 cancer cell lines and found diffuse large B cell "
            "lymphomas particularly susceptible to GPX4-regulated ferroptosis -- a lineage-level "
            "hit, not a single line"
        ),
        "dosable_agent": "altretamine (hexamethylmelamine)",
        "agent_chembl_id": ALTRETAMINE_CHEMBL_ID,
        "agent_approved_year": 1990,
        "agent_oral": True,
        "agent_ro5_violations": 0,
        "agent_mechanism": (
            "PMID 42393460: DNMT3A-mediated epigenetic silencing of the GPX4 gene plus "
            "HSC70-dependent lysosomal degradation of GPX4 protein"
        ),
        "not_only_tool_compounds": True,
        "caveats": (
            "black box warning; no canine PK or tolerability record; veterinary approval absent"
        ),
    }


def coverage_limited_closure(
    arm_rate_per_day: float,
    *,
    coverage: float | None = None,
    other_surviving_per_day: float = ONCOLYTIC_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """Decide L4 for a ferroptosis arm at a given rate and target-dependency coverage."""
    if arm_rate_per_day < 0:
        raise ValueError("the arm rate cannot be negative")
    cov = gpx4_coverage_transfer()["fraction"] if coverage is None else coverage
    if not 0.0 <= cov <= 1.0:
        raise ValueError("coverage must be a fraction in [0, 1]")
    covered = other_surviving_per_day + arm_rate_per_day
    uncovered = other_surviving_per_day
    # An EMPTY stratum cannot keep a route open, so the uncovered side gates the verdict only
    # when some dog is actually in it. Likewise a coverage of 0 leaves no covered stratum.
    covered_is_populated = cov > 0.0
    uncovered_is_populated = cov < 1.0
    closes = (covered >= bar_per_day or not covered_is_populated) and (
        uncovered >= bar_per_day or not uncovered_is_populated
    )
    return {
        "arm_rate_per_day": arm_rate_per_day,
        "coverage": cov,
        "covered_kill_per_day": covered,
        "covered_fold": covered / bar_per_day,
        "covered_clears": covered >= bar_per_day,
        "covered_is_populated": covered_is_populated,
        "uncovered_kill_per_day": uncovered,
        "uncovered_fold": uncovered / bar_per_day,
        "uncovered_clears": uncovered >= bar_per_day,
        "uncovered_is_populated": uncovered_is_populated,
        "closes_for_every_dog": closes,
        "uncovered_fraction": 1.0 - cov,
        "why": (
            "a durability verdict is a conjunction over the population, so a dog the arm does "
            "not reach keeps the route open however hard the covered dogs are hit"
        ),
    }


def no_rate_closes_a_coverage_gap(
    rates: tuple[float, ...] = (0.0645, 0.15, 0.50, 5.0),
    *,
    coverage: float | None = None,
) -> dict:
    """Show the verdict is rate-independent while coverage is short of 1."""
    rows = tuple(coverage_limited_closure(r, coverage=coverage) for r in rates)
    cov = rows[0]["coverage"] if rows else 0.0
    return {
        "rates_tested": rates,
        "coverage": cov,
        "any_rate_closes": any(r["closes_for_every_dog"] for r in rows),
        "rows": rows,
        "required_coverage": REQUIRED_COVERAGE,
        "coverage_shortfall": REQUIRED_COVERAGE - cov,
        "the_obstruction_is_not_potency": (
            "at 5.0/day, 56x the bar and far beyond any agent, the route is still open. The "
            "obstruction is a population the arm does not reach, not a number more potency "
            "attains."
        ),
        "the_named_experiment_changed": (
            "the experiment L4 names is no longer a kill-rate assay but a prevalence "
            "measurement: the GPX4-dependent fraction of canine multicentric B-cell lymphoma, "
            "and the FSP1-CoQ10 / GCH1-BH4 axes in the remainder"
        ),
        "same_structure_as": ("L2 antigen loss", "L7 clonal founders"),
        "ledger_effect": "none; L4 stays OPEN",
    }
