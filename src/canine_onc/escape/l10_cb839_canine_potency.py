"""L10's missing rate is not missing -- and the paper that supplies it also refutes the closure.

Report 067 (``l10_dependency_product``) states the blocker plainly:

    "It is that ``s`` has no rate anywhere in this repository: CB-839 in canine large-cell
     alimentary lymphoma lines is recorded as 'dose-dependent growth suppression, G0/G1 arrest
     and apoptosis' (PMID 40988645), which is qualitatively far more than 14.3% and
     **quantitatively nothing**."

**That is a factual error against its own citation.** According to PubMed, Sakai et al.
(*Vet Med Sci* 2025, PMID 40988645) report, in section 3.2: *"The 50% inhibitory concentrations of
CB-839 in CLC, Ema and Nody-1 were 2.5 x 10^-1 uM, > 10 uM and 3.0 x 10^-2 uM, respectively."*
Three canine IC50 values, one per cell line. The repository had summarised them away.

Correcting the record does **not** close L10, and the reason is the middle number.

Why an IC50 still does not supply ``s``
---------------------------------------
``s`` is a *fraction*: the suppression of compensatory re-routing of asparagine flux. An IC50 is a
*concentration* at which total viability falls by half. The two are different quantities, and the
conversion is not available: at the IC50 the drug's total effect is 0.50 by construction, but the
model's ``s`` multiplies only the compensatory term, so 0.50 bounds the drug's whole effect rather
than naming that term's share. Reading an IC50 as ``s`` would be a units error dressed as evidence.
So the honest correction is narrower than it first looks: the repository was wrong that there is no
canine number, and right that there is no canine ``s``.

The middle number, which decides the route
------------------------------------------
**Ema's IC50 is > 10 uM -- above the highest concentration tested.** The same paper reports that at
1 uM, Ema showed no significant change in any cell-cycle phase fraction and no significant change in
any apoptosis category, while CLC and Nody-1 showed G0/G1 arrest and late apoptosis. One of three
canine lines is refractory, and the authors say so: *"Future studies should focus on elucidating the
molecular mechanisms underlying CB-839 resistance in Ema cells."*

A durability verdict is a conjunction over every dog and every cell, so it is decided at the worst
corner. The worst corner here is measured, and it is refractory. **L10's blocker therefore moves
from "no canine rate exists" to "canine rates exist in three lines and one of them does not
respond"** -- which is a stronger OPEN than an absent number, because an absent number invites a
later measurement while a refractory line is a result.

The transfer gap, which is independent of all of that
-----------------------------------------------------
These are large-cell **alimentary** lymphoma lines, and the same paper notes canine large-cell AL
"shares features including cell morphology, immunophenotype, lesion localisation, biological
behaviour and prognosis with human enteropathy-associated **T-cell** lymphoma". This ledger's
disease is multicentric **B-cell** lymphoma. So any use of these numbers is a transfer across both
anatomical form and lineage, which invariant 2 requires be graded and justified rather than
silently substituted. This module does not make that transfer; it records what the numbers are and
what crossing them would cost.

What the metabolomics does settle
---------------------------------
Report 067's criticism of its own model -- *"The model gives glutamine no term of its own"* -- is
now corroborated by canine measurement rather than argued. In Nody-1 cells CB-839 significantly
raised intracellular glutamine and significantly lowered succinate, fumarate, malate, citrate and
cis-aconitate, with isocitrate trending down. Glutamine was feeding the TCA cycle independently, so
a model in which glutamine appears only as a rescue route for asparagine is structurally wrong in
the direction report 067 suspected.

One further detail cuts the other way and is recorded for that reason: **2-oxoglutarate did not
change significantly** while the TCA intermediates downstream of it fell. That is the signature of
anaplerotic compensation AT the 2-oxoglutarate node -- which is precisely the compensatory
re-routing ``s`` is meant to capture, now observed in a canine cell rather than posited.

Ledger effect: none. L10 stays PARTIAL, with a corrected citation and a measured refractory corner.
SUPERSEDED in report 104: L10 is now CLOSED, by an arm that imposes no metabolic dependency.
This report's own effect -- none -- is unchanged and the refractory corner it measured stands.

Limitations
-----------
* Three immortalised cell lines, one laboratory, 72-h viability endpoint. A cell-line IC50 is not
  an in-vivo rate and carries no persistence, delivery or stromal term.
* Ema's IC50 is right-censored at the highest tested concentration. ">10 uM" is not a value, and
  this module does not impute one; no canine CB-839 pharmacokinetics is cited here, so whether any
  achievable exposure reaches it is neither established nor assumed.
* The susceptible lines' IC50s are potencies, not suppression fractions, and the module refuses the
  conversion rather than performing it badly.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

__all__ = [
    "CB839_HIGHEST_TESTED_UM",
    "CB839_IC50_UM",
    "L10_REQUIRED_S_AT_WORST_PLASTICITY",
    "REPO_STATEMENT_CORRECTED",
    "CellLinePotency",
    "an_ic50_is_not_a_flux_suppression_fraction",
    "measured_potencies",
    "metabolomics_corroborates_the_structural_criticism",
    "the_refractory_line_decides",
    "the_repo_under_recorded_its_own_citation",
    "the_transfer_gap",
    "what_the_potency_moves",
]

#: Highest CB-839 concentration tested (PMID 40988645, 0-10 uM viability series).
CB839_HIGHEST_TESTED_UM: float = 10.0

#: Measured 50% inhibitory concentrations, uM. ``None`` marks a RIGHT-CENSORED value
#: (">10 uM"), which is not a number and is not imputed.
CB839_IC50_UM: dict[str, float | None] = {
    "CLC": 0.25,
    "Ema": None,
    "Nody-1": 0.030,
}

#: L10's co-inhibition requirement at the worst swept plasticity (report 091).
L10_REQUIRED_S_AT_WORST_PLASTICITY: float = 0.142945

REPO_STATEMENT_CORRECTED: str = (
    "l10_dependency_product: CB-839's canine readout is 'qualitatively far more than 14.3% and "
    "quantitatively nothing'. PMID 40988645 section 3.2 reports three IC50 values "
    "(CLC 2.5e-1 uM, Ema > 10 uM, Nody-1 3.0e-2 uM), so 'quantitatively nothing' is wrong."
)


@dataclass(frozen=True)
class CellLinePotency:
    """One canine line's measured response, with censoring kept explicit."""

    line: str
    ic50_um: float | None
    censored_above_um: float | None
    cycle_arrest_at_1um: bool
    apoptosis_at_1um: bool

    def __post_init__(self) -> None:
        if self.ic50_um is not None and self.ic50_um <= 0.0:
            raise ValueError("an IC50 must be positive")
        if (self.ic50_um is None) != (self.censored_above_um is not None):
            raise ValueError(
                "a line must have either a measured IC50 or a censoring bound, never both or "
                "neither -- conflating the two is how '>10 uM' becomes '10 uM'"
            )

    @property
    def refractory(self) -> bool:
        """No IC50 inside the tested range and no significant effect at the assayed dose."""
        return self.ic50_um is None and not self.cycle_arrest_at_1um and not self.apoptosis_at_1um

    @property
    def fold_below_highest_tested(self) -> float:
        if self.ic50_um is None:
            return math.nan
        return CB839_HIGHEST_TESTED_UM / self.ic50_um


def measured_potencies() -> tuple[CellLinePotency, ...]:
    """The three canine lines as reported, with per-line flow-cytometry outcomes at 1 uM."""
    return (
        CellLinePotency("CLC", 0.25, None, cycle_arrest_at_1um=True, apoptosis_at_1um=True),
        CellLinePotency(
            "Ema", None, CB839_HIGHEST_TESTED_UM,
            cycle_arrest_at_1um=False, apoptosis_at_1um=False,
        ),
        CellLinePotency("Nody-1", 0.030, None, cycle_arrest_at_1um=True, apoptosis_at_1um=True),
    )


def the_repo_under_recorded_its_own_citation() -> dict:
    """What report 067 said the paper contains, against what it contains."""
    return {
        "repo_statement": REPO_STATEMENT_CORRECTED,
        "what_the_paper_reports": {
            line: (">10 uM (right-censored)" if ic50 is None else f"{ic50:g} uM")
            for line, ic50 in CB839_IC50_UM.items()
        },
        "source": "PMID 40988645 section 3.2 (Sakai et al., Vet Med Sci 2025)",
        "error_class": (
            "a summary that dropped the quantitative result of the section it was summarising. "
            "Not a grading error and not a fabrication -- an under-reading, and it understated "
            "what the repository already had."
        ),
        "does_this_close_l10": False,
    }


def an_ic50_is_not_a_flux_suppression_fraction() -> dict:
    """Why correcting the record still does not supply ``s``."""
    return {
        "s_is": "a fraction: the suppression of compensatory re-routing of asparagine flux",
        "an_ic50_is": "a concentration at which total viability falls by half",
        "required_s": L10_REQUIRED_S_AT_WORST_PLASTICITY,
        "why_no_conversion": (
            "at the IC50 the drug's TOTAL effect is 0.50 by construction, but s multiplies only "
            "the compensatory term, so 0.50 bounds the whole effect rather than naming that "
            "term's share. Reading an IC50 as s would be a units error dressed as evidence."
        ),
        "corrected_blocker": (
            "the repository was wrong that there is no canine NUMBER, and right that there is no "
            "canine s"
        ),
        "conversion_performed": False,
    }


def the_refractory_line_decides() -> dict:
    """A conjunction is decided at its worst corner, and here that corner is measured."""
    lines = measured_potencies()
    refractory = tuple(p.line for p in lines if p.refractory)
    responsive = tuple(p.line for p in lines if not p.refractory)
    return {
        "n_lines": len(lines),
        "responsive": responsive,
        "refractory": refractory,
        "worst_corner": refractory[0] if refractory else None,
        "worst_corner_ic50": ">10 uM, above the highest concentration tested",
        "worst_corner_at_1um": (
            "no significant change in any cell-cycle phase fraction and no significant change in "
            "any apoptosis category, while CLC and Nody-1 showed G0/G1 arrest and late apoptosis"
        ),
        "authors_agree_it_is_resistance": (
            "'Future studies should focus on elucidating the molecular mechanisms underlying "
            "CB-839 resistance in Ema cells' (PMID 40988645, discussion)"
        ),
        "blocker_before": "s has no rate anywhere in this repository",
        "blocker_after": (
            "canine rates exist in three lines and one of them does not respond. That is a "
            "stronger OPEN than an absent number: an absent number invites a later measurement, "
            "a refractory line is a result."
        ),
        "status": "PARTIAL",
    }


def the_transfer_gap() -> dict:
    """Independent of potency: these lines are not this ledger's disease or lineage."""
    return {
        "source_disease": "canine large-cell ALIMENTARY lymphoma (gastrointestinal)",
        "source_lineage_note": (
            "the same paper reports canine large-cell AL 'shares features including cell "
            "morphology, immunophenotype, lesion localisation, biological behaviour and "
            "prognosis with human enteropathy-associated T-cell lymphoma'"
        ),
        "ledger_disease": "canine multicentric B-cell lymphoma",
        "axes_crossed": ("anatomical form", "lineage"),
        "transfer_made_here": False,
        "why_not": (
            "invariant 2 requires a cross-disease or cross-lineage transfer to be graded and "
            "justified rather than silently substituted. This module records what the numbers "
            "are and what crossing them would cost; it does not cross them."
        ),
    }


def metabolomics_corroborates_the_structural_criticism() -> dict:
    """Report 067 argued its own model was structurally wrong. Canine data now says so too."""
    return {
        "report_067_criticism": "the model gives glutamine no term of its own",
        "canine_observation": (
            "in Nody-1 cells CB-839 significantly RAISED intracellular glutamine and "
            "significantly LOWERED succinate, fumarate, malate, citrate and cis-aconitate, with "
            "isocitrate trending down -- glutamine was feeding the TCA cycle independently"
        ),
        "so_the_criticism_is": "corroborated by measurement rather than argued",
        "the_detail_that_cuts_the_other_way": (
            "2-oxoglutarate did NOT change significantly while the intermediates downstream of it "
            "fell. That is the signature of anaplerotic compensation AT the 2-oxoglutarate node, "
            "which is precisely the compensatory re-routing s is meant to capture -- now observed "
            "in a canine cell rather than posited. It is recorded because it supports the model's "
            "compensatory term while the rest of this result undermines its structure."
        ),
        "structural_fix_still_needed": (
            "an independent glutamine-dependency term. The data justify adding one; they do not "
            "populate it."
        ),
    }


def what_the_potency_moves() -> dict:
    """Ledger effect: none. A citation is corrected and a blocker is upgraded."""
    return {
        "routes_promoted": (),
        "routes_demoted": (),
        "l10_status_before": "PARTIAL",
        "l10_status_after": "PARTIAL",
        "citation_corrected": True,
        "what_changed": (
            "report 067 recorded PMID 40988645 as supplying 'quantitatively nothing'. It supplies "
            "three IC50 values. Correcting that does not close L10, because an IC50 is a "
            "concentration and s is a fraction, and because the middle value -- Ema at > 10 uM "
            "with no significant cycle or apoptosis change at 1 uM -- is a measured refractory "
            "corner, and a conjunction is decided at its worst corner."
        ),
        "claim_level": "computationally_predicted",
        "falsifier": (
            "a CB-839 dose-response in canine multicentric B-cell lymphoma reporting the "
            "suppression of compensatory flux as a FRACTION, in a cohort with no refractory "
            "stratum, would close L10. A fourth canine line refractory at achievable exposure "
            "would harden the present verdict."
        ),
    }
