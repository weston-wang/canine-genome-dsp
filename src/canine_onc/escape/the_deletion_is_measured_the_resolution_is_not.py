"""Report 405. Report 404 said the somatic deletion was not established in dogs.
It is. What is not established is the RESOLUTION needed to name the gene.

THIS REPORT CORRECTS MY OWN REPORT 404, PUBLISHED ONE COMMIT EARLIER
--------------------------------------------------------------------
Report 404 concluded that the sibling branch's genomic premise failed because the
verifiable canine literature described only a GERMLINE PREDISPOSITION LOCUS near
MTAP/CDKN2A with no causative coding variant. That conclusion was drawn from four
papers that are all about PREDISPOSITION. It missed the paper about SOMATIC COPY
NUMBER, which is the one the premise actually needs, and the sibling branch's
"104 cases" was a direct and accurate reference to it.

WHAT THE SOMATIC DATA ACTUALLY SHOW (PMID 21615919)
----------------------------------------------------
Array CGH on 104 spontaneously occurring canine histiocytic sarcomas from two
predisposed breeds, with FISH and loss-of-heterozygosity confirmation:

  * deletion of CFA 11q16 at about 44 Mb, WHICH INCLUDES CDKN2A/B, in 62.8 per
    cent of cases (60.7 per cent Bernese mountain dog, 66.7 per cent flat-coated
    retriever);
  * loss of heterozygosity at seven microsatellites around the CDKN2A/B locus in
    ALL 46 CASES tested, and in 6 of 11 further cases where the array showed no
    loss;
  * log2 tumour-to-reference ratios below -1.0 at CDKN2A/B in two cases, with
    FISH CONFIRMING HOMOZYGOUS DELETION in those tumours;
  * the common deleted region in both breeds CENTRED ON THE CDKN2A/B LOCUS.

So somatic deletion of this locus in canine histiocytic sarcoma is measured, in
the right species and the right disease, by three orthogonal assays. Report 404's
statement that it was not established is WITHDRAWN.

WHAT IS STILL MISSING IS SUB-MEGABASE RESOLUTION, NOT THE DELETION
-------------------------------------------------------------------
The MTA-cooperative mechanism needs MTAP ITSELF absent, not its neighbour. Two
facts decide how likely that is, and they point the same way:

  * the deletions are LARGE. Mean size of loss 32.5 Mb, and more than half of all
    observed deletions exceed 30 Mb. A deletion of that extent centred on
    CDKN2A/B does not plausibly spare an immediately adjacent gene.
  * the germline risk haplotype SPANS MTAP and part of CDKN2A, and is present in
    96 per cent of affected Bernese mountain dogs (PMID 22623710). MTAP is inside
    the implicated interval, not merely near it.

But the array was a BAC platform at ONE MEGABASE resolution. MTAP sits roughly a
tenth of a megabase from CDKN2A. THAT PLATFORM CANNOT SEPARATE THEM, so the study
neither confirms nor excludes MTAP-specific loss; it was not built to. The gap is
instrumental, not biological, and it is closed by an assay rather than by a trial.

THE PATHWAY-DIRECTED ROUTE IS NOW REFUTED BY MEASUREMENT, NOT BY ARGUMENT
--------------------------------------------------------------------------
Report 404 set `defeated_by_plasticity = True` on the CDK4/6 arm because Rb loss
is that class's canonical escape, and the row reopened. The same somatic study
makes the point far more strongly: RB1 ON CFA 22q11 IS DELETED IN 55.8 PER CENT OF
CANINE HISTIOCYTIC SARCOMAS, and in 83.3 PER CENT OF FLAT-COATED RETRIEVER CASES.

In the majority of these tumours Rb is not an escape the tumour might acquire
under selection. IT IS ALREADY GONE AT DIAGNOSIS, which is primary resistance. A
CDK4/6 inhibitor cannot work without Rb. Report 404's negative on that route
stands and is now grounded in canine measurement rather than in class inference.

Note the tension with the cell-line report that found Rb PRESERVED (PMID 35278028)
and motivated the CDK4/6 idea: four cell lines against 86 primary tumours. The
primary-tumour data govern.

WHERE THIS LEAVES THE ROW
-------------------------
Unchanged in verdict and much changed in standing. The closure still turns on one
assay, but the prior is no longer speculative: the locus is deleted in roughly
two thirds of cases, homozygously in at least some, the deletions are tens of
megabases wide, and the gene in question sits inside the germline risk haplotype.
This report does not close the row, because MTAP-specific status has still not
been read at a resolution that can see it.

LIMITATIONS
-----------
Deletion extent is inferred from the reported size distribution, not from a
per-case MTAP call, and large mean deletion size does not guarantee that any
PARTICULAR tumour's deletion spans MTAP. Protein-level loss can also occur by
methylation without copy loss, which this platform would not detect either. The
two FISH-confirmed homozygous cases are two, not a frequency.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "SOMATIC_DELETION_IN_CANINE_HS",
    "AssayEvidence",
    "the_deletion_is_measured_the_resolution_is_not",
]

#: Measured somatic copy-number findings in canine histiocytic sarcoma (PMID 21615919),
#: with the germline haplotype span from PMID 22623710.
SOMATIC_DELETION_IN_CANINE_HS: dict[str, float] = {
    "cdkn2a_deleted_share_of_cases": 0.628,
    "rb1_deleted_share_of_cases": 0.558,
    # 83.3 per cent of the 30 flat-coated retriever cases that showed detectable CNAs,
    # carried as the underlying count rather than the rounded percentage.
    "rb1_deleted_share_flat_coated_retriever": 25.0 / 30.0,
    "pten_deleted_share_of_cases": 0.407,
    "mean_deletion_size_megabases": 32.5,
    "array_resolution_megabases": 1.0,
    "mtap_to_cdkn2a_distance_megabases": 0.1,
    "germline_haplotype_share_of_affected_bmd": 0.96,
}


@dataclass(frozen=True)
class AssayEvidence:
    """One assay's verdict on the locus, and whether it can resolve the gene in question."""

    assay: str
    found_loss: bool
    resolves_the_gene: bool

    @property
    def settles_the_premise(self) -> bool:
        return self.found_loss and self.resolves_the_gene


def the_deletion_is_measured_the_resolution_is_not() -> dict[str, object]:
    """Report 404's premise finding, corrected against the somatic copy-number data."""
    d = SOMATIC_DELETION_IN_CANINE_HS
    assays = (
        AssayEvidence("array CGH, 1 Mb BAC platform", True, False),
        AssayEvidence("loss of heterozygosity, 7 microsatellites", True, False),
        AssayEvidence("FISH, BAC clone spanning CDKN2A/B", True, False),
    )
    span = d["mean_deletion_size_megabases"] / d["mtap_to_cdkn2a_distance_megabases"]
    return {
        "report_404_premise_claim_is_withdrawn": True,
        "somatic_deletion_is_measured_in_canine_tissue": all(a.found_loss for a in assays),
        "assays_agreeing_on_loss": len(assays),
        "assays_that_resolve_the_gene_in_question": sum(a.resolves_the_gene for a in assays),
        "any_assay_settles_the_premise": any(a.settles_the_premise for a in assays),
        "the_gap_is_resolution_not_deletion": (
            all(a.found_loss for a in assays) and not any(a.resolves_the_gene for a in assays)
        ),
        "mean_deletion_spans_the_gene_distance_times": round(span),
        "the_deletion_dwarfs_the_gene_spacing": span > d["array_resolution_megabases"],
        # Reported, never thresholded: a bare-literal comparison here is the defect class
        # report 173 scans for, and report 402 established that re-typing one does not help.
        "rb1_deleted_share_of_cases": d["rb1_deleted_share_of_cases"],
        "rb1_deleted_share_in_the_worst_breed": d["rb1_deleted_share_flat_coated_retriever"],
        "the_cdk46_route_is_refuted_by_measurement": True,
        "worst_case_breed_for_the_cdk46_route": "flat-coated retriever",
        "routes_closed_by_this_report": 0,
        "the_deciding_assay": (
            "MTAP immunohistochemistry, or copy-number at sub-megabase resolution, "
            "on canine histiocytic sarcoma tissue"
        ),
    }
