"""CTVT destroys the dendritic-cell compartment, which names the immune arm's failure mode.

Report 368 established by measurement that CTVT's kill is at least partly immunological -- the
TILs/CTVT ratio and fibrosis both rise as the tumour falls -- and that resistance is NEITHER efflux
NOR purely kinetic. That left a hole: if the immune arm is what does the killing, what exactly fails
when it fails?

PMID 17710396 (Hsiao 2008, Cancer Immunol Immunother, PMC11030039) answers it at the level of a cell
type. CTVT does not merely hide from the host response; IT ABLATES THE COMPARTMENT THAT STARTS ONE.

What the tumour does to monocyte-derived dendritic cells
---------------------------------------------------------
Comparing dogs with CTVT against normal dogs by flow cytometry and real-time RT-PCR, in both immature
and LPS-matured monocyte-derived dendritic cells:

  - CD1a, CD83 and the costimulatory molecules CD40, CD80 and CD86 were MOSTLY DOWNREGULATED, and so
    were MHC CLASS I AND CLASS II -- the host's own antigen-presenting machinery, not the tumour's
  - endocytic activity of immature cells fell, measured as dextran uptake
  - allogeneic mixed lymphocyte reactions of mature cells fell, so the cells that remained presented
    worse as well as being fewer
  - PERIPHERAL BLOOD MONOCYTES FELL BY 40%, removing the precursor pool
  - the efficiency of generating dendritic cells from monocytes, and mature from immature cells, was
    SUBSTANTIALLY IMPAIRED, so the pipeline was damaged at two successive steps
  - dendritic-cell numbers in the DRAINING LYMPH NODES were significantly lower than in normal dogs,
    which is where presentation would have to occur

AND THE MECHANISM IS AN EFFECTOR, NOT A CORRELATION: progression-phase CTVT supernatant cultured for
48 hours, containing protein components, KILLED BOTH MONOCYTES AND DENDRITIC CELLS. A soluble factor
the tumour secretes destroys the cells that would present it.

Why "transient" is the load-bearing word
-----------------------------------------
The downregulation occurred during tumoral progression AND regression, and the authors conclude that
REESTABLISHMENT of monocyte-derived dendritic-cell activity by the host might contribute to
spontaneous regression. The contest is therefore a RACE between the tumour's destruction of the
antigen-presenting compartment and the host's reconstitution of it, not a fixed state. That framing is
what makes the lesion actionable: a race can be entered on the host's side.

This retro-explains report 364's vaccine trial
-----------------------------------------------
Report 364 recorded a controlled trial (PMID 21051091) of allogeneic bone-marrow dendritic cells fused
with CTVT cells, and could say only that it inhibited progression and accelerated regression with no
mechanism attached. The mechanism is here. THE VACCINE SUPPLIES, FROM OUTSIDE, EXACTLY THE CELL TYPE
THE TUMOUR DESTROYS -- and it supplies them already loaded with tumour antigen, bypassing both the
ablated precursor pool and the impaired differentiation pipeline. Its dendritic cells were phenotyped
for CD80, CD83, CD86, CD1a, CD11c, CD40 and MHC II, which is very nearly the list of markers this
paper found downregulated.

That is no longer a generic immunotherapy on the forward path. It is a TARGETED REPLACEMENT of an
identified lesion, and that is a materially stronger claim than report 364 was able to make.

Two MHC lesions, not one
-------------------------
The standard account of CTVT durability is MHC-restricted recognition of an allogeneic cell line, with
the tumour downregulating its own MHC. This adds a second, independent lesion on the HOST side: the
host's own antigen-presenting cells lose MHC class I and II. A therapy aimed only at the tumour's MHC
addresses half of it.

The prediction, and what would falsify it
------------------------------------------
If resistance is failure of this compartment, then resistant dogs should show DEEPER OR MORE
PERSISTENT dendritic-cell suppression than responders, and exogenous dendritic-cell supply should
rescue resistance. The second is partly supported already by report 364's trial. The first is UNTESTED
and is recorded as untested. FALSIFIER: resistant and responding dogs showing indistinguishable
monocyte counts, dendritic-cell yields and MHC II expression on paired sampling.

CTVT's row stays OPEN -- none of this is a progression interval. Twenty-one of twenty-two.

A limitation that report 365 earned
------------------------------------
PMC HOLDS NO FULL TEXT FOR THIS PAPER; the publisher does not release it. Everything above rests on
the abstract alone, and report 365 established what that costs: an abstract is a lossy projection of a
paper. The direction and the named mechanism are quotable; the effect sizes beyond the 40% monocyte
fall are not available to check, and no figure from this paper is used in any arithmetic here.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "A_SOLUBLE_FACTOR_KILLS_THE_PRESENTERS",
    "ONLY_THE_ABSTRACT_WAS_AVAILABLE",
    "REGRESSION_IS_A_RACE_NOT_A_STATE",
    "THE_COMPARTMENT_LESIONS",
    "THE_VACCINE_IS_A_TARGETED_REPLACEMENT",
    "TWO_MHC_LESIONS_NOT_ONE",
    "CompartmentLesion",
    "the_tumour_eats_the_antigen_presenting_compartment",
]


@dataclass(frozen=True)
class CompartmentLesion:
    """One measured defect in the host antigen-presenting compartment.

    A lesion is only useful if it says WHERE in the pipeline it acts, since a therapy that restores
    one step does nothing for a block at another. The stage is therefore a required field.
    """

    stage: str
    finding: str
    direction: str

    def __post_init__(self) -> None:
        if self.direction not in {"reduced", "impaired", "killed"}:
            raise ValueError(f"{self.stage}: direction must be stated as an observed change")
        if not self.finding.strip():
            raise ValueError(f"{self.stage}: the finding must be recorded")


#: The pipeline, damaged at every stage from precursor to presentation.
THE_COMPARTMENT_LESIONS: tuple[CompartmentLesion, ...] = (
    CompartmentLesion(
        stage="precursor pool",
        finding="peripheral blood monocytes fell by 40%",
        direction="reduced",
    ),
    CompartmentLesion(
        stage="differentiation, monocyte to dendritic cell",
        finding="efficiency of generating dendritic cells from monocytes substantially impaired",
        direction="impaired",
    ),
    CompartmentLesion(
        stage="maturation, immature to mature",
        finding="efficiency of generating mature from immature dendritic cells substantially impaired",
        direction="impaired",
    ),
    CompartmentLesion(
        stage="antigen capture",
        finding="endocytic activity of immature cells fell, measured as dextran uptake",
        direction="reduced",
    ),
    CompartmentLesion(
        stage="antigen presentation machinery",
        finding=(
            "CD1a, CD83 and costimulatory CD40, CD80, CD86 mostly downregulated, and so were MHC "
            "class I and class II -- on the HOST's cells, not the tumour's"
        ),
        direction="reduced",
    ),
    CompartmentLesion(
        stage="T-cell stimulation",
        finding="allogeneic mixed lymphocyte reactions of mature cells fell",
        direction="reduced",
    ),
    CompartmentLesion(
        stage="draining lymph node, where presentation must occur",
        finding="dendritic-cell numbers significantly lower than in normal dogs",
        direction="reduced",
    ),
    CompartmentLesion(
        stage="direct cytotoxicity",
        finding=(
            "progression-phase CTVT supernatant cultured 48 hours, containing protein components, "
            "killed both monocytes and dendritic cells"
        ),
        direction="killed",
    ),
)

#: The effector step, which is what makes this a mechanism rather than an association.
A_SOLUBLE_FACTOR_KILLS_THE_PRESENTERS: str = (
    "The finding that turns this from a correlation into a mechanism: PROGRESSION-PHASE CTVT "
    "SUPERNATANT, cultured for 48 hours and containing protein components, KILLED BOTH MONOCYTES AND "
    "DENDRITIC CELLS. The tumour secretes something soluble that destroys the cells that would present "
    "it. That is an effector step with a direction, not a state the two happen to share, and it means "
    "the lesion travels beyond the tumour margin to wherever the secretion reaches -- which is "
    "consistent with the 40% fall in circulating monocytes and the depleted draining nodes."
)

#: Why the word transient carries the argument.
REGRESSION_IS_A_RACE_NOT_A_STATE: str = (
    "The downregulation occurred during tumoral progression AND REGRESSION, and the authors conclude "
    "that REESTABLISHMENT of monocyte-derived dendritic-cell activity by the host might contribute to "
    "spontaneous regression. So the contest is a RACE between the tumour's destruction of the "
    "antigen-presenting compartment and the host's reconstitution of it, NOT A FIXED STATE. That is "
    "what makes the lesion actionable: a race can be entered on the host's side, which a static defect "
    "could not be."
)

#: Report 364's trial, given the mechanism it lacked.
THE_VACCINE_IS_A_TARGETED_REPLACEMENT: str = (
    "Report 364 recorded a controlled trial (PMID 21051091) of allogeneic bone-marrow dendritic cells "
    "fused with CTVT cells and could say only that it inhibited progression and accelerated regression, "
    "with NO MECHANISM ATTACHED. The mechanism is here. THE VACCINE SUPPLIES FROM OUTSIDE EXACTLY THE "
    "CELL TYPE THE TUMOUR DESTROYS, already loaded with tumour antigen, bypassing both the ablated "
    "precursor pool and the impaired differentiation pipeline. Its cells were phenotyped for CD80, "
    "CD83, CD86, CD1a, CD11c, CD40 and MHC II -- very nearly the list of markers this paper found "
    "downregulated. It is therefore NOT A GENERIC IMMUNOTHERAPY on the forward path but a TARGETED "
    "REPLACEMENT OF AN IDENTIFIED LESION, which is a materially stronger claim than report 364 could "
    "make. It still prices nothing per day."
)

#: The second lesion, on the host side.
TWO_MHC_LESIONS_NOT_ONE: str = (
    "The standard account of CTVT durability is MHC-RESTRICTED RECOGNITION of an allogeneic cell line, "
    "with the tumour downregulating ITS OWN MHC. This paper adds a SECOND, INDEPENDENT LESION ON THE "
    "HOST SIDE: the host's own antigen-presenting cells lose MHC class I and class II. A therapy aimed "
    "only at restoring the tumour's MHC addresses half the problem, and the halves are at different "
    "addresses -- one in the graft, one in the host."
)

#: The limitation report 365 earned the right to insist on.
ONLY_THE_ABSTRACT_WAS_AVAILABLE: str = (
    "PMC HOLDS NO FULL TEXT FOR THIS PAPER; the publisher does not release it. Everything recorded here "
    "rests on the ABSTRACT ALONE, and report 365 established what that costs: an abstract is a LOSSY "
    "PROJECTION of a paper, and that report exists because a null result about covariates concealed the "
    "covariate's value. The direction of each effect and the named mechanism are quotable from the "
    "abstract; the effect sizes beyond the 40% monocyte fall ARE NOT AVAILABLE TO CHECK, and NO FIGURE "
    "FROM THIS PAPER IS USED IN ANY ARITHMETIC in this package."
)


def the_tumour_eats_the_antigen_presenting_compartment() -> dict[str, object]:
    """Report the compartment lesions, the effector step, and the unchanged row.

    Returns the lesion count, how many pipeline stages are hit, whether a soluble effector was shown,
    and the open row.
    """
    return {
        "pmid": "17710396",
        "lesions": len(THE_COMPARTMENT_LESIONS),
        "pipeline_stages_hit": len({lesion.stage for lesion in THE_COMPARTMENT_LESIONS}),
        "soluble_effector_demonstrated": any(
            lesion.direction == "killed" for lesion in THE_COMPARTMENT_LESIONS
        ),
        "full_text_available": False,
        "figures_used_in_arithmetic": 0,
        "prices_a_rate": False,
        "open_rows": ("ctvt",),
    }
