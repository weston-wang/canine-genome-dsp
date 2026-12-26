# Report 405 — Report 404 said the deletion wasn't established in dogs. It is. The gap is resolution.

**Status:** completed. **Routes closed: 0. This report corrects my own report 404, one commit earlier.**

## What 404 got wrong

Report 404 concluded the sibling branch's genomic premise failed because the
canine literature described only a **germline predisposition locus** near
MTAP/CDKN2A with no causative coding variant. That came from four papers that are
all about *predisposition*. **It missed the paper about somatic copy number** —
and the branch's "104 cases" was a direct, accurate reference to it.

## What the somatic data show (PMID 21615919)

Array CGH on **104 spontaneous canine histiocytic sarcomas**, with FISH and LOH:

| finding | value |
|---|---|
| deletion of CFA 11q16 **including CDKN2A/B** | **62.8%** of cases (60.7% BMD, 66.7% FCR) |
| LOH at 7 microsatellites around CDKN2A/B | **all 46 cases tested**, plus 6 of 11 where the array showed no loss |
| log₂ tumour:reference < −1.0 at the locus | 2 cases, **FISH-confirmed homozygous deletion** |
| common deleted region | **centred on CDKN2A/B** in both breeds |
| mean deletion size | **32.5 Mb**; >50% of deletions exceed 30 Mb |

**Somatic deletion of this locus in canine HS is measured — right species, right
disease, three orthogonal assays.** Report 404's claim to the contrary is withdrawn.

## What is actually missing: sub-megabase resolution

The MTA-cooperative mechanism needs **MTAP itself** gone, not its neighbour.

- The deletions are **large**: mean 32.5 Mb against an MTAP–CDKN2A spacing of ~0.1 Mb — **325×**. A deletion that wide, centred on CDKN2A/B, does not plausibly spare an immediately adjacent gene.
- The **germline risk haplotype spans MTAP** and part of CDKN2A, in **96% of affected BMD** (PMID 22623710). MTAP is *inside* the implicated interval.

But the platform was a **1 Mb BAC array**. It cannot separate two genes 0.1 Mb
apart, so it neither confirms nor excludes MTAP-specific loss — it was not built
to. **The gap is instrumental, not biological, and an assay closes it, not a trial.**

## The CDK4/6 route is now refuted by measurement, not argument

Report 404 set `defeated_by_plasticity = True` because Rb loss is that class's
canonical escape. The same somatic study makes it far stronger:

> **RB1 on CFA 22q11 is deleted in 55.8% of canine HS — and 83.3% of flat-coated retriever cases.**

In most of these tumours Rb is not an escape acquired under selection. **It is
already gone at diagnosis** — primary resistance. A CDK4/6 inhibitor cannot work
without Rb.

Note the tension with the cell-line study that found Rb *preserved* (PMID 35278028)
and motivated the idea: four cell lines against 86 primary tumours. **The
primary-tumour data govern.**

## Where the row stands

Verdict unchanged, standing much improved. The closure still turns on one assay,
but the prior is no longer speculative: the locus is deleted in ~two-thirds of
cases, homozygously in at least some, the deletions are tens of megabases wide,
and the gene sits inside the germline risk haplotype. **This report does not close
the row**, because MTAP-specific status has not been read at a resolution that can
see it.

## Falsification

MTAP immunohistochemistry, or copy number at sub-megabase resolution, on canine
HS tissue. MTAP-intact tumours make the PRMT5 class inert and the row stays open.

## Limitations

Deletion extent is inferred from the reported size distribution, not a per-case
MTAP call; a large *mean* does not guarantee any particular tumour's deletion
spans MTAP. Protein loss can also occur by methylation without copy loss, which
this platform would equally miss. The two FISH-confirmed homozygous cases are two
cases, not a frequency.
