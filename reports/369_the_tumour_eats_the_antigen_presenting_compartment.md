# Report 369 — CTVT destroys the dendritic-cell compartment, which names the immune arm's failure

Report 368 established by measurement that CTVT's kill is at least partly immunological, and that
resistance is **neither efflux nor purely kinetic**. That left a hole: if the immune arm does the
killing, **what exactly fails when it fails?**

PMID 17710396 (Hsiao 2008, *Cancer Immunol Immunother*, PMC11030039) answers at the level of a cell
type. **CTVT does not merely hide from the host response — it ablates the compartment that starts one.**

## The pipeline, damaged at every stage

Dogs with CTVT against normal dogs, flow cytometry and real-time RT-PCR, immature and LPS-matured
monocyte-derived dendritic cells:

| stage | finding |
|---|---|
| precursor pool | **peripheral blood monocytes fell by 40%** |
| monocyte → DC | generation efficiency **substantially impaired** |
| immature → mature | generation efficiency **substantially impaired** |
| antigen capture | endocytic activity fell (dextran uptake) |
| **presentation machinery** | CD1a, CD83, CD40, CD80, CD86 mostly downregulated — **and MHC class I and II, on the *host's* cells** |
| T-cell stimulation | allogeneic mixed lymphocyte reactions fell |
| draining lymph node | **DC numbers significantly lower** than normal dogs |
| direct cytotoxicity | **progression-phase supernatant killed monocytes and DCs** |

**Eight lesions, eight distinct stages** — precursor through presentation. A test pins that each lesion
names a distinct stage, since a therapy restoring one step does nothing for a block at another.

## The effector step is what makes this a mechanism

**Progression-phase CTVT supernatant, cultured 48 hours and containing protein components, killed both
monocytes and dendritic cells.** The tumour secretes something soluble that destroys the cells that
would present it.

That is a *direction*, not a state the two happen to share — and it means **the lesion travels beyond
the tumour margin** to wherever the secretion reaches, which is consistent with the 40% fall in
circulating monocytes and the depleted draining nodes.

## "Transient" is the load-bearing word

Downregulation occurred during progression **and regression**, and the authors conclude that
**reestablishment** of DC activity by the host might drive spontaneous regression.

So the contest is a **race** between the tumour's destruction of the antigen-presenting compartment and
the host's reconstitution of it — **not a fixed state**. That is what makes the lesion actionable: a
race can be entered on the host's side; a static defect cannot.

## This retro-explains report 364's vaccine trial

Report 364 recorded a controlled trial of allogeneic bone-marrow DCs fused with CTVT cells, and could
say only that it inhibited progression and accelerated regression — **with no mechanism attached**.

**The mechanism is here. The vaccine supplies, from outside, exactly the cell type the tumour
destroys** — already loaded with tumour antigen, bypassing both the ablated precursor pool and the
impaired differentiation pipeline. Its cells were phenotyped for **CD80, CD83, CD86, CD1a, CD11c, CD40
and MHC II**, which is very nearly the list of markers found downregulated here.

**That is no longer a generic immunotherapy on the forward path. It is a targeted replacement of an
identified lesion** — a materially stronger claim than report 364 could make. **It still prices nothing
per day**, and a test pins that the upgrade did not quietly become a priced arm.

## Two MHC lesions, not one

The standard account of CTVT durability is MHC-restricted recognition of an allogeneic cell line, with
the tumour downregulating **its own** MHC. This adds a **second, independent lesion on the host side**:
the host's own antigen-presenting cells lose MHC class I and II.

A therapy aimed only at the tumour's MHC addresses half the problem — **and the halves are at different
addresses, one in the graft and one in the host.**

## The prediction, and what would falsify it

If resistance is failure of this compartment, resistant dogs should show **deeper or more persistent**
DC suppression than responders, and exogenous DC supply should rescue resistance. The second is partly
supported by report 364's trial. **The first is untested, and recorded as untested.**

**Falsifier:** resistant and responding dogs showing indistinguishable monocyte counts, DC yields and
MHC II expression on paired sampling.

**CTVT's row stays OPEN. Twenty-one of twenty-two.**

## Limitations — one of them earned by report 365

**PMC holds no full text for this paper; the publisher does not release it.** Everything above rests on
**the abstract alone**, and report 365 established what that costs: an abstract is a lossy projection,
and that report exists because a null result about covariates concealed the covariate's value. The
direction of each effect and the named mechanism are quotable; **effect sizes beyond the 40% monocyte
fall are not available to check, and no figure from this paper is used in any arithmetic in this
package** — a test asserts that count is zero.

Further: the in vitro supernatant result does not establish which protein is responsible. Marker
downregulation was measured on cultured monocyte-derived cells, not on DCs recovered from tissue. This
prices no rate and closes no route.

> **Confirmed by a second instrument at report 370.** FABIA biclustering of CTVT mRNA-seq (PMID 31193204)
> finds ANTIGEN PRESENTATION the top enriched term separating vincristine-regressed from progressive
> tumours (FDR <= 0.001) -- this lesion found by mRNA sequencing rather than flow cytometry.
