"""M.156. THE HDAC CLASS IS CLOSED OUT OF THE B CNS ROW ON MEASUREMENT, BY AN INEQUALITY, WITH NO QUOTIENT.

Rule 13 allows a class to be excluded only for a stated scientific reason -- its kill contradicted, a named escape
defeating it, or unaffordable toxicity -- and never for absent canine data. Both HDAC inhibitors in the B CNS pool
now have one, and BOTH REASONS COME FROM MEASUREMENTS IN THE COMPARTMENT AT ISSUE rather than from the model.

THE SAME PAPER REFUTES BOTH, WHICH IS WHY IT IS WORTH ONE SECTION. PMID 32493453 (DOI
10.1186/s40478-020-00953-2, Vienna) measured seven oral agents in the CSF of brain-tumour patients via Ommaya
reservoir, by HPLC-MS, with a limit of detection well under 1 ug/L. Read in full at M.153.
  - PANOBINOSTAT: NOT DETECTED. Refuted at M.153; its brain access is now a measured ceiling of 0.030 against a
    stored mouse Kp,uu of 0.25, and the closure it appeared to give needed access >= ~0.20.
  - VORINOSTAT: DETECTED, AND THAT IS WHAT REFUTES IT. Mean 75.4 nM total, range 6.4-197.2, across 2 patients and
    9 samples, with the paper's own law-of-mass-action calculation putting ~99% of it unbound -- so unbound mean
    74.6 nM, unbound maximum 195.2 nM. Those are free concentrations in the compartment the row needs.

THE INEQUALITY, AND IT NEEDS NO ACCESS FIGURE AT ALL. This is the reason the finding is worth more than its size:
the B CNS row's other candidate hangs on a brain-to-tumour QUOTIENT whose denominator has not been read (M.155),
whereas vorinostat can be settled by comparing a measured concentration directly against a measured IC50.
Canine IC50 0.6-4.8 uM = 600-4800 nM (PMID 18593248), and THE SOURCE SAYS T-CELL LINES WERE THE MOST SENSITIVE,
so for a B-CELL row the relevant end is the LEAST sensitive one.
      against the most sensitive line (600 nM):   8.0x below at the mean, 3.1x below AT THE MAXIMUM
      against the least sensitive (4800 nM):      64x below at the mean,  25x below AT THE MAXIMUM
So even reading the measurement at its HIGHEST observed value and the target at its MOST favourable value,
vorinostat sits a factor of 3 below its own IC50 in this compartment; at the end that actually applies to a
B-cell row it is 25-64x below. No revision of an access figure can cross that, because no access figure enters
the comparison -- the concentration was measured where the row needs it.
The trial's own authors reach the same place independently: they state vorinostat's CSF concentration "was about
10-fold lower as compared to IC50 values in preclinical models of medulloblastoma".

AND THE MEASUREMENT IS READ AT ITS FAVOURABLE END IN EVERY OTHER RESPECT, which is what makes the inequality
safe rather than merely unflattering. Both vorinostat patients had leptomeningeal metastasis and prior
craniospinal irradiation, and the paper notes leptomeningeal disease "might influence BBB penetration resulting
in a less effective blood-CSF barrier" -- i.e. these are patients whose barrier is likely COMPROMISED, so the
concentration measured is an OVER-estimate of what an intact compartment would see. Vorinostat is also not a P-gp
or BCRP substrate, so there is no efflux story to fix. The shortfall is potency at an achievable exposure, and
that is not an engineering problem.

WHAT THE MODEL ALREADY SAID, CHECKED RATHER THAN ASSUMED. The catalogue gives vorinostat potency 0.026/day and
CNS access 0.06, so 0.00156/day in the compartment -- consistent with the measurement, not contradicted by it.
Added to the B CNS programme it makes the row WORSE, not better: requirement 0.120 against 0.11933 with
hydroxychloroquine alone, which is M.152's finding again -- an agent contributing negligible kill still occupies
organ budget and de-rates what does reach. So the store and the literature agree, and the class is closed.

WHAT IS NOT CLAIMED. This closes the HDAC class FOR THIS ROW AND THIS COMPARTMENT. Vorinostat's systemic access
is 1.0 and it remains the only HDAC inhibitor in this catalogue reaching E5, so nothing here touches its standing
on the body rows. And the B CNS row's STATE IS UNCHANGED -- open at M.147, open now; removing a candidate does
not move a verdict.
"""
from __future__ import annotations

#: Measured in the compartment at issue, read in full (PMID 32493453).
VORINOSTAT_CSF_NM = {"total_mean": 75.4, "total_range": (6.4, 197.2), "unbound_fraction": 0.99,
                     "unbound_mean": 74.6, "unbound_max": 195.2,
                     "n": "2 patients, 9 samples", "assay": "HPLC-MS via Ommaya reservoir, LOD < 1 ug/L",
                     "state": "both patients had leptomeningeal metastasis and prior craniospinal irradiation, "
                              "which the authors say may make the blood-CSF barrier LESS effective -- so this is "
                              "an OVER-estimate of an intact compartment"}

#: The target, with the end that applies to a B-cell row named.
CANINE_IC50_NM = (600.0, 4800.0)
MOST_SENSITIVE_LINES_ARE = "T-cell (PMID 18593248), so a B-CELL row reads the LEAST sensitive end, 4800 nM"

#: The inequality, at every combination of ends.
SHORTFALL_FOLD = {("mean", "most_sensitive"): 8.0, ("max", "most_sensitive"): 3.1,
                  ("mean", "least_sensitive"): 64.0, ("max", "least_sensitive"): 25.0}

PANOBINOSTAT_WAS_REFUTED_AT = "M.153: not detected in the same assay; access ceiling 0.030 vs a needed ~0.20"

#: Checked against the store rather than assumed.
WHAT_THE_STORE_GIVES_IT = {"potency": 0.026, "cns_access": 0.06, "cns_kill_per_day": 0.00156,
                           "added_to_the_programme": "requirement 0.120, WORSE than 0.11933 with the closer alone"}

ROW_STATE_AT_M147 = "OPEN"
ROW_STATE_NOW = "OPEN"


def the_class_is_excluded_for_a_stated_scientific_reason() -> bool:
    """Guard: rule 13. Both members must be excluded by a measurement, never by absent canine data."""
    return ("not detected" in PANOBINOSTAT_WAS_REFUTED_AT
            and VORINOSTAT_CSF_NM["unbound_max"] < CANINE_IC50_NM[0])


def the_refutation_is_an_inequality_needing_no_access_figure() -> bool:
    """Guard: the comparison is measured concentration against measured IC50, so it cannot be overturned by
    revising an access figure. Must hold at the MOST favourable reading of both ends."""
    return (SHORTFALL_FOLD[("max", "most_sensitive")] > 1.0
            and all(v > 1.0 for v in SHORTFALL_FOLD.values()))


def the_b_row_reads_the_unfavourable_end_of_the_target() -> bool:
    """Guard: the source names T-cell lines as most sensitive, so a B-cell row may not quote the 600 nM end as
    though it applied. The shortfall that governs here is the 4800 nM one."""
    return ("T-cell" in MOST_SENSITIVE_LINES_ARE
            and SHORTFALL_FOLD[("mean", "least_sensitive")] > SHORTFALL_FOLD[("mean", "most_sensitive")])


def the_measurement_is_an_over_estimate_so_the_inequality_is_safe() -> bool:
    """Guard: the concentration was measured in patients whose barrier may be compromised, which makes it an upper
    estimate. An inequality built on an over-estimate is the safe direction and that must stay recorded."""
    return "OVER-estimate" in VORINOSTAT_CSF_NM["state"]


def removing_a_candidate_does_not_move_the_verdict() -> bool:
    """Guard: the row's state is unchanged. Closing a class out is not progress toward closure, and adding this
    agent made the row worse rather than better."""
    return (ROW_STATE_AT_M147 == ROW_STATE_NOW == "OPEN"
            and "WORSE" in WHAT_THE_STORE_GIVES_IT["added_to_the_programme"])
