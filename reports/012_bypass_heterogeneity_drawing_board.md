# 012 — Bypass (L3) and clonal-heterogeneity (L7) routes: drawing-board pass

Closes the two routes that reports 008–011 had addressed only structurally (via the
construction-closure PARTIALs), with a dedicated 2026 canine-literature search for a
"different combination." One concrete, on-point L3 bypass mechanism was found and
wired in as a named candidate combination; L7 returned no new closer.

## 1. L3 — parallel-pathway / MAPK-reactivation bypass

The L3 route is the one that defeats a targeted agent *even when the driver is hit*:
the tumour reroutes around the blocked node. Historically this has been asserted for
canine tumours by analogy to humans. According to PubMed there is now a direct,
mechanistic canine demonstration:

- **Canine mucosal melanoma escapes MEK inhibition by a compensatory cyclin D1→D2
  switch plus PI3K/AKT/mTOR crosstalk.** Under trametinib, sensitive lines lose cyclin
  D1 and arrest; resistant lines up-regulate cyclin **D2** to keep cycling. Cyclin D2
  knockdown, or mTORC1/2 inhibition (which also collapses the D2 response), restores
  trametinib sensitivity. Five cell lines, in vitro. Wei et al. 2025, *Cancers*
  ([10.3390/cancers17142357](https://doi.org/10.3390/cancers17142357), PMID 40723239).

This is a genuine upgrade to the L3 entry for melanoma: the bypass is no longer a
hand-wave but a **named node (cyclin D2 / mTOR crosstalk)** with a **candidate
vertical combination** — MEK + mTOR inhibitor, or MEK + a cyclin-D2-directed CDK4/6
inhibitor. It is wired onto `melanoma_escapes.py` L3.

**It does not close L3.** The evidence is in-vitro (cell lines), with no in-dog
corroboration and no eradication endpoint; a combination that reverses resistance in
culture is a hypothesis, not a bar-meeting closure. L3 stays OPEN with the mechanism
and candidate combo recorded — the honest, decision-relevant output (it tells a trial
designer exactly which combination to test and why).

Mechanistic note (why L3 is structurally hard to close): any single-node inhibitor
creates selection pressure for a parallel input to the same effector (here, cyclin D
→ RB phosphorylation → cycle entry). Closing L3 requires co-suppressing the
compensatory node *and* showing the combination holds the net growth rate ≤ 0 in
dogs — exactly the falsification target now named for melanoma.

## 2. L7 — clonal heterogeneity

Search for a 2026 canine closer (minimal-residual-disease-guided therapy, clonal-
evolution-directed combination) returned **no therapy**. The nearest hits are
diagnostic/immunophenotyping advances — e.g. a double-staining immunocytochemistry
assay for CD20/CD3ε on canine smears (Benaduce Emanuelli Mello et al. 2026,
*Res Vet Sci*, [10.1016/j.rvsc.2026.106358](https://doi.org/10.1016/j.rvsc.2026.106358),
PMID 42575081) — which improve detection of residual/mixed populations but do not
*close* the route.

This is the expected result on mechanism: heterogeneity is itself the substrate of
resistance, so it cannot be closed by a single agent; it is closed only when every
*other* route is closed for every subclone, or by a modality that is clone-agnostic
(the construction-closure PARTIALs already encode this where a physical modality is
orthogonal to subclonal drug-resistance — L7 PARTIAL for surgically/RT-controlled
diseases, OPEN otherwise, e.g. melanoma L7 stays OPEN for antigen-loss under
single-antigen immune pressure, a different mechanism). No promotion.

## 3. Net

| Route | New 2026 finding | Grade | Status |
|---|---|---|---|
| L3 (melanoma) | cyclin D1→D2 / PI3K-mTOR bypass of MEK-i; MEK+mTOR candidate combo (PMID 40723239) | in-vitro, below bar | OPEN (named + candidate) |
| L7 | no therapy; diagnostic advances only (PMID 42575081) | — | OPEN / PARTIAL (unchanged) |

No ledger status changed; both routes remain correctly OPEN. The L3 entry is now
materially more useful (named node + testable combination), and the L7 negative is
recorded as a first-class result. With this, every route L1–L10 has had a dedicated
drawing-board search this campaign (reports 008–012). No new platform-vs-branch
discrepancy arises: no branch claims an L3 or L7 closure on these diseases.
