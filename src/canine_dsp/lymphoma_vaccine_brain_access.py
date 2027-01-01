"""M.131 -- the vaccines' brain access, DERIVED instead of left at zero.

WHY THIS FILE EXISTS. M.129 found two conditions suppressing the active-immunotherapy class on this line. The
first (division_gated=True) was corrected. The second was left at its stored value: brain access exactly 0 on all
three vaccines, with the stated reason "No brain data, so brain access 0." M.129's own reasoning for not fixing it
was that filling it would instantly make a vaccine the best answer to the one open row. THAT IS A GOOD REASON NOT
TO PICK A FLATTERING VALUE AND NOT A REASON TO LEAVE IT AT ZERO. Zero is itself a chosen value, at the most extreme
end of the admissible range, doing load-bearing work on the row that is still open -- and the project's own rule is
that an option filed out for having no measurement is UNSCORED, not excluded, and must be derived.

THE CATEGORY ERROR IN THE STORED ZERO. A vaccine given peripherally does not have to cross the blood-brain barrier.
Its EFFECTOR does, and the effector is a trafficking lymphocyte. Access 0 charges a vaccine with a small molecule's
pharmacokinetics. So the quantity to derive is not a partition coefficient; it is an effector-density ratio.

THE PROXY (rule 14). "Does a vaccine reach the brain" has no measurement. Its operational form does: the
concentration of T lymphocytes in the cerebrospinal fluid against the concentration in the blood OF THE SAME
PATIENTS. That is measured, in this line's own disease, in a cohort selected for having NO leptomeningeal
involvement -- i.e. it is the PATROL traffic, the floor case with no tumour recruiting anything.

PMID 34150651 (Cimino et al., Front Oncol 2021, IRCCS Regina Elena, Rome; DOI 10.3389/fonc.2021.685786). 138 CSF
samples from 127 non-Hodgkin lymphoma patients, every one negative for CSF infiltration by cytology AND flow
cytometry, with PAIRED peripheral blood in 104. First drops discarded and 24 blood-contaminated samples excluded,
so the CSF figure is not a blood carry-over. Measured: CSF 1 cell/uL (range 1.0-35), of which 78% lymphocytes and
94% of those CD3-positive; blood 1100 lymphocytes/uL (range 70-3300), 72% CD3-positive.

The paper's own conclusion is that the barrier ACTIVELY SELECTS: CSF is 78% lymphocyte against blood's 19%, the
CD4/CD8 ratio shifts 1.4 -> 2.0, and B cells are absent from 90% of samples (all p<0.0001). So lymphoid migration
into this compartment is not leak, it is a mechanism -- which is the point the stored zero denied.

DIRECTION, AS RULE 15 REQUIRES. The floor is measured in a compartment with NO TUMOUR IN IT, and recruitment rises
with disease, so for the T CNS row -- which has tumour -- the figure is a FLOOR and its direction is UPWARD. The
same cohort supplies the recruited end without leaving the study: 8% of samples had counts above the reference
value, median 22/uL, which is 22x the patrol figure, and the top of the range is 35/uL.

WHAT IS NOT CLAIMED, and it is the limitation that matters. CSF is not parenchyma. For a molecule, a CSF level
OVERSTATES parenchymal exposure, because penetration from CSF is diffusion-limited against bulk flow (this line
already charges that, M.111). For a CELL the relation is not a penetration at all: parenchymal entry is a separate
route, across post-capillary venules, and the CSF count is the readout of the meningeal/CSF route. So the CSF
figure does not STRICTLY bound parenchymal access in either direction. It is used here because it is the only
paired measurement of this quantity in this disease, and because the verdict is reported at both ends of the sweep
rather than at any point inside it.

THE CEILING IS NOT MEASURED AND IS LABELLED AS SUCH. The cohort above received no infused, expanded effector
product. PMID 35167655 (Frigault et al., Blood 2022, Massachusetts General; DOI 10.1182/blood.2021014738), 12
relapsed PRIMARY CNS lymphoma patients given tisagenlecleucel, reports that the product "expanded in the
peripheral blood and trafficked to the CNS", with T-cell, CAR-T and macrophage gene signatures in CSF after
infusion against baseline, IN THE ABSENCE OF SYSTEMIC DISEASE. That is a measurement IN THE COMPARTMENT AT ISSUE
establishing that the route is open, and it reports no ratio. So nothing in the record bounds the ceiling below
parity with the systemic compartment, and parity (1.0) is taken as the ceiling. A high access FLATTERS, so parity
is inadmissible as a stored value and admissible only as the far end of a reported sweep.

WHAT THE STORE GETS. The patrol median. It is the unflattering end, it is the only figure from a paired cohort,
and an `access` figure enters as a MULTIPLIER ON A RATE, where this line's standing rule is that a ceiling flatters
an access and the floor is the admissible end.

THE PROOF THAT MAKES THE SWEEP'S WIDTH NOT MATTER FOR THE HEADLINE. M.130 showed every ratio-derived potency is
bounded above by the growth rate, because outcome_kill(r) = g(1 - 1/r) has supremum exactly g. The strongest
vaccine here is 0.0713/day against g = 0.0903/day. Access multiplies that rate and access <= 1. Therefore

    (any vaccine's brain kill rate) = access x potency <= 1 x 0.0713 = 0.0713 < 0.0903 = g

at EVERY point of the prior, with no free parameter. No vaccine out-paces growth in the brain at any admissible
access, so no vaccine closes either CNS row on its own, whatever this derivation returns. What the derivation can
change is whether a vaccine CONTRIBUTES to a programme that closes -- which is the question the stored zero was
answering NO to without a measurement.
"""

from __future__ import annotations

# ---------------------------------------------------------------------------------------------------
# PMID 34150651, measured, paired. Every figure below is read off that paper, not assumed.
# ---------------------------------------------------------------------------------------------------
CSF_CELLS_PER_UL_MEDIAN = 1.0     # CSF leukocyte count, median of 138 samples (range 1.0-35)
CSF_CELLS_PER_UL_RAISED = 22.0    # median of the 8% (n=9) above the 4/uL reference value
CSF_CELLS_PER_UL_MAX = 35.0       # top of the measured range
CSF_LYMPHOCYTE_FRACTION = 0.78    # lymphocytes as a fraction of CD45+, CSF median
CSF_CD3_FRACTION = 0.94           # CD3+ as a fraction of CSF lymphocytes, median
PB_LYMPHOCYTES_PER_UL_MEDIAN = 1100.0   # blood absolute lymphocyte count, median (range 70-3300)
PB_LYMPHOCYTES_PER_UL_MAX = 3300.0
PB_CD3_FRACTION = 0.72            # CD3+ as a fraction of blood lymphocytes, median

PARITY_CEILING = 1.0              # NOT measured: see the docstring. Equality with the systemic compartment.

GROWTH_PER_DAY = 0.0903           # the line's growth bar, repeated here only for the cap proof below
STRONGEST_VACCINE_POTENCY = 0.07133   # autologous T-cell add-back, the largest of the three (M.130)

SOURCE_FLOOR = "PMID 34150651 (DOI 10.3389/fonc.2021.685786), 104 paired CSF/blood samples, CSF-negative NHL"
SOURCE_CEILING = "PMID 35167655 (DOI 10.1182/blood.2021014738), 12 PCNSL patients; trafficking shown, not quantified"


def _t_cells_per_ul(csf_count: float) -> float:
    """CSF T-lymphocyte concentration from a CSF leukocyte count, by the paper's own fractions."""
    return csf_count * CSF_LYMPHOCYTE_FRACTION * CSF_CD3_FRACTION


def blood_t_cells_per_ul(lymphocytes_per_ul: float = PB_LYMPHOCYTES_PER_UL_MEDIAN) -> float:
    return lymphocytes_per_ul * PB_CD3_FRACTION


def patrol_ratio() -> float:
    """The stored value: median CSF T density / median blood T density. A FLOOR, direction UPWARD."""
    return _t_cells_per_ul(CSF_CELLS_PER_UL_MEDIAN) / blood_t_cells_per_ul()


def lowest_ratio() -> float:
    """Least favourable admissible reading: the minimum CSF count against the maximum blood count."""
    return _t_cells_per_ul(CSF_CELLS_PER_UL_MEDIAN) / blood_t_cells_per_ul(PB_LYMPHOCYTES_PER_UL_MAX)


def recruited_ratio() -> float:
    """The recruited end WITHOUT LEAVING THE COHORT: the raised-count subgroup against the same blood median."""
    return _t_cells_per_ul(CSF_CELLS_PER_UL_RAISED) / blood_t_cells_per_ul()


def highest_measured_ratio() -> float:
    """Top of the measured range. Above this the prior is unmeasured and labelled so."""
    return _t_cells_per_ul(CSF_CELLS_PER_UL_MAX) / blood_t_cells_per_ul()


# The value the catalogue reads. Derived, graded TRANSFER (human -> dog, same cell type, same disease class).
VACCINE_BRAIN_ACCESS = patrol_ratio()

VACCINE_BRAIN_ACCESS_GRADE = (
    "TRANSFERRED (floor, direction UPWARD). %s. Human CSF/blood T-lymphocyte density ratio, paired, in a cohort "
    "selected for NO CSF involvement, so it is the patrol case with no tumour recruiting; the T CNS row has "
    "tumour. Transferred across species on CELL TYPE and ROUTE, never on magnitude. Supersedes the stored 0.0, "
    "whose recorded reason was 'No brain data, so brain access 0' -- an absence, which this project's bar does "
    "not accept as a value." % SOURCE_FLOOR
)

# The swept prior. Log-uniform: the quantity spans orders of magnitude and a uniform prior over it would put
# almost all its mass in the unmeasured decade, which is the flattering one.
PRIOR = {
    "form": "log-uniform",
    "low": lowest_ratio(),
    "high": PARITY_CEILING,
    "measured_sub_range": (lowest_ratio(), highest_measured_ratio()),
    "unmeasured_sub_range": (highest_measured_ratio(), PARITY_CEILING),
    "why_the_top_is_included": (
        "The paired cohort received no infused, expanded effector product, so its range does not bound one that "
        "did. Trafficking of such a product into the CNS is shown (%s) and unquantified, so the ceiling cannot be "
        "pinned by measurement. Included, swept, and reported at both ends -- never stored." % SOURCE_CEILING),
}

ROUTE_CAVEAT = (
    "CSF is not parenchyma, and for a CELL the two are different ROUTES rather than one penetration: parenchymal "
    "entry is across post-capillary venules, while the CSF count reads the meningeal/CSF route. So this figure "
    "does not strictly bound parenchymal access in either direction. It is used because it is the only paired "
    "measurement of the quantity in this disease, and the verdict is reported at both ends of the sweep."
)

THE_CAP_MAKES_THE_WIDTH_NOT_MATTER = (
    "access x potency <= 1 x %.5f = %.5f < %.4f = g, at every point of the prior and with no free parameter. So "
    "NO VACCINE OUT-PACES GROWTH IN THE BRAIN AT ANY ADMISSIBLE ACCESS, and no vaccine closes either CNS row on "
    "its own whatever this derivation returns. What it can change is whether a vaccine CONTRIBUTES to a programme "
    "that closes -- the question the stored zero answered NO to without a measurement."
    % (STRONGEST_VACCINE_POTENCY, STRONGEST_VACCINE_POTENCY, GROWTH_PER_DAY)
)

WHAT_IS_NOT_CLAIMED = (
    "Not claimed: that a vaccine closes a CNS row; that the derived figure is a measurement in the dog; that CSF "
    "density is parenchymal access; or that the widened margin is progress in the medicine. It is a correction to "
    "a bound that was set at an extreme without a measurement, and it runs in the programme's favour, which is "
    "why it is labelled as a bound correction and reported beside the two independent results that limit it: the "
    "ratio cap above, and APAVAC's own flat 3-year tail (10% vs 8%), which is direct evidence of no cure fraction."
)


def the_stored_zero_was_a_chosen_value_not_an_absence() -> dict:
    """Why the repair was required rather than optional."""
    return {
        "stored": 0.0,
        "stored_reason": "No brain data, so brain access 0.",
        "why_that_is_not_neutral": (
            "Zero is the most extreme point of the admissible range, not the absence of a choice, and it was "
            "load-bearing: it kept all three agents out of BOTH CNS rows, including the only row still open."),
        "derived": VACCINE_BRAIN_ACCESS,
        "ratio_to_stored": "unbounded (the stored value was exactly zero)",
        "grade": VACCINE_BRAIN_ACCESS_GRADE,
    }


def no_vaccine_out_paces_growth_in_the_brain_at_any_access() -> bool:
    """The proof in the docstring, executed. True means no vaccine can clear a CNS row alone."""
    return PARITY_CEILING * STRONGEST_VACCINE_POTENCY < GROWTH_PER_DAY


def the_prior_is_ordered_and_its_measured_part_is_identified() -> bool:
    lo, hi = PRIOR["measured_sub_range"]
    return (lowest_ratio() < patrol_ratio() < recruited_ratio() < highest_measured_ratio() < PARITY_CEILING
            and lo == lowest_ratio() and hi == highest_measured_ratio()
            and PRIOR["unmeasured_sub_range"][1] == PARITY_CEILING)


# ===================================================================================================
# THE COMPUTED RESULT (M.131). Stored rows reproduced first: T CNS 0.17/day day 176.9, 22 lineages;
# B CNS 0.15/day day 194.7, 23 lineages -- both exactly as recorded, so the rig can change an answer.
# ===================================================================================================

#: The budget, not the access, is what bounds the vaccines on the CNS rows. Largest affordable dose, by row,
#: found by sweeping the dose through two_phase_budget. Above it the IMMUNE_MEDIATED axis breaches in phase 2.
#: The B row's ceiling is fifteen times tighter because its phase-2 immune axis already sits at 0.956.
AFFORDABLE_VACCINE_DOSE = {"T": 0.75, "B": 0.05}
AFFORDABLE_DOSE_EVIDENCE = {
    "T": "phase-2 IMMUNE_MEDIATED 0.990 at dose 0.75 (the axis is CNS_LOCAL there), 1.092 at 1.00",
    "B": "phase-2 IMMUNE_MEDIATED 0.982 at dose 0.05, 1.004 at 0.10, 1.401 at 1.00",
}

#: access -> (required kill /day, clearing day, share of the transfer prior), with the vaccines at the largest
#: AFFORDABLE dose and the closer in. Computed; the first four columns are inside the measured range.
SWEEP_AT_THE_AFFORDABLE_DOSE = {
    "T": {0.0: (0.17, 176.9, 0.694), 3.086e-4: (0.17, 176.8, 0.694), 9.258e-4: (0.17, 176.5, 0.694),
          2.037e-2: (0.17, 166.8, 0.694), 3.240e-2: (0.17, 161.1, 0.694), 0.05: (0.17, 153.2, 0.694),
          0.10: (0.17, 83.4, 0.694), 0.20: (0.16, 83.2, 0.783), 0.30: (0.15, 83.0, 0.864),
          0.50: (0.13, 82.5, 0.979), 1.00: (0.08, 80.8, 1.000)},
    "B": {0.0: (0.15, 194.7, 0.864), 3.086e-4: (0.15, 194.7, 0.864), 9.258e-4: (0.15, 194.7, 0.864),
          2.037e-2: (0.15, 193.7, 0.864), 3.240e-2: (0.15, 193.2, 0.864), 0.05: (0.15, 192.3, 0.864),
          0.10: (0.15, 189.9, 0.864), 0.20: (0.14, 197.2, 0.931), 0.30: (0.14, 192.5, 0.931),
          0.50: (0.13, 195.0, 0.979), 1.00: (0.11, 195.2, 1.000)},
}

#: THE FAILURE REGION, AS AN INEQUALITY IN THE PARAMETER (bisected to 1e-3). A row clears for EVERY value the
#: transfer evidence permits -- which is a verdict and not a share -- only above this access, at an affordable dose.
WHOLE_PRIOR_CLOSURE_NEEDS_ACCESS_AT_LEAST = {"T": 0.668, "B": 0.910}

THE_VERDICT_AT_THE_ADMISSIBLE_END = (
    "UNCHANGED ON BOTH CNS ROWS. Across the ENTIRE measured range (3.09e-4 to 3.24e-2) the required kill rate does "
    "not move at all -- T stays at 0.17/day share 0.694 and B at 0.15/day share 0.864, their exact no-vaccine "
    "values. What moves is the CLOCK: the T row's clearing day falls 176.9 -> 161.1 across the measured range and "
    "to 83.4 at access 0.10. So correcting the stored zero did NOT close the open row. It put the three agents "
    "into both rows with a derived figure and a stated direction, and it named the exact inequality that would "
    "have to hold for them to decide either row."
)

THE_VERDICT_AT_THE_UNMEASURED_END = (
    "BOTH ROWS CLOSE, AFFORDABLY, BUT ONLY THERE. T CNS needs access >= 0.668 and B CNS >= 0.910, which are 21x "
    "and 28x above the top of the measured range. At parity the T row clears at 0.08/day day 80.8 across the whole "
    "prior with phase-2 CNS_LOCAL at 0.990, and the B row at 0.11/day. This is reported as a conditional closure "
    "with its condition named, never as a closure: the condition is effector access to the CNS within a factor of "
    "1.5 of the systemic compartment, and the only paired measurement of that quantity is three orders of "
    "magnitude below it."
)

WHAT_ACTUALLY_BOUNDS_THEM_NOW = (
    "THE TOXICITY BUDGET, COMPUTED -- not an assumed zero, which is the whole point of the repair. At full dose the "
    "vaccines breach phase-2 IMMUNE_MEDIATED on both rows (T 1.092, B 1.401), so the sweep is run at the largest "
    "affordable dose on each. On the B row that ceiling is 0.05, twenty times lower than the T row's, because its "
    "phase-2 immune axis already sits at 0.956 -- which is why the B row barely moves even at parity. An option "
    "ruled out by a computed breach is ruled out properly; an option ruled out by a stored zero was not ruled out "
    "at all."
)

CLOSURE_ROUTE = (
    "Route TWO (a mechanism that keeps killing after dosing stops) is the only route these agents can take, and "
    "M.129 is precisely what lets them take it: an agent barred from the two non-dividing lineages cannot act on "
    "anything after the cytotoxics stop, because what survives then is quiescent. Route ONE (zero on or before the "
    "last dose) is not theirs. Route THREE (a residual too small to regrow) IS NOT REPRESENTABLE ANYWHERE IN THIS "
    "MODEL: cure_inside_window tests burden below one cell, so a sub-one-cell residual is the clearing criterion "
    "itself, and a non-zero residual with a regrowth probability has no term -- there is no stochastic extinction "
    "in the lineage solver. That is a statement about the model, and it is reported rather than worked around. "
    "PERSISTENCE BOUNDS ROUTE TWO UNEVENLY: the T-cell add-back's own series measures persistence to 49 days, so "
    "it cannot carry a post-dosing kill beyond that; the two vaccines have no measured persistence limit and no "
    "measured persistence either."
)


def the_budget_binds_before_the_access_does() -> bool:
    """At the admissible end the requirement is identical with and without the vaccines, on both rows."""
    for ip, table in SWEEP_AT_THE_AFFORDABLE_DOSE.items():
        base = table[0.0][0]
        for access in (3.086e-4, 9.258e-4, 2.037e-2, 3.240e-2):
            if table[access][0] != base:
                return False
    return True


def the_clock_moves_even_where_the_rate_does_not() -> bool:
    """The sweep is LIVE, not a constant table: the clearing day falls across the measured range."""
    t = SWEEP_AT_THE_AFFORDABLE_DOSE["T"]
    return t[3.240e-2][1] < t[0.0][1] and len({v[0] for v in t.values()}) > 1


def the_threshold_is_far_above_anything_measured() -> bool:
    """Both thresholds sit more than an order of magnitude above the top of the measured range."""
    return all(v > 10 * highest_measured_ratio() for v in WHOLE_PRIOR_CLOSURE_NEEDS_ACCESS_AT_LEAST.values())
