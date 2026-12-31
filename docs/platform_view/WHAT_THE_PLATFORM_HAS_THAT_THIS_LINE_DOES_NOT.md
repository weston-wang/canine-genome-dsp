# Read-only comparison: `platform/spleen` against this line

Wes (2026-12-31): "for the 3 existing branches, do a read only operation on the same 3 new
branches split from the 22 to see if theres anything the 22 got that we might in the original 3."

Source read: `origin/platform/spleen:docs/platform_view/SPLEEN_FROM_THE_PLATFORM.md` at `3e8d7f5`.
**Nothing was merged or cherry-picked in either direction.** This file is analysis written on
this branch; it imports no code and no text from the platform branch.

The verdicts are not compared. The platform scores splenectomy plus doxorubicin, this line
scores a designed programme, so a disagreement there is scope rather than fact. The route list
and the arm list are what matter.

## 1. Routes: 9 of the platform's 10 are already here, and one is not

Its ten routes against this line's 25-item escape list (`hsa_coverage_verification.ESCAPE_CHECKS`
plus `hsa_escape_audit`):

| platform route | here? |
|---|---|
| L1 P-glycoprotein / ABCB1 efflux | yes, "multidrug efflux against the anthracycline" |
| L2 no recurrent druggable driver | yes, worked harder: excluded on PREVALENCE with the numbers (PIK3CA 15%, 26% with AKT1, against the 87% a closure needs) |
| L3 angiogenic / VEGF bypass | yes, under "pathway feedback, bypass and target-site resistance" |
| L4 apoptosis resistance | yes |
| L5 drug-tolerant persister / dormancy | yes, two separate checks |
| L6 early haematogenous reservoir | yes, "disease outside the resected organ" |
| L7 clonal heterogeneity | yes, "new resistance driver by clonal evolution" |
| L8 angiogenic microenvironment | yes, "suppressive myeloid cells and regulatory T cells" |
| L9 immune evasion | yes, five separate checks |
| **L10 metabolic dependency escape** | **NOT as its own class.** Covered only through its ferroptosis instance |

**The one genuine route gap is L10.** This line reaches metabolic escape only through
ferroptosis sensitivity, which is one dependency, not the class. Worth adding as a class with
its own grade even if the conclusion is unchanged, because rule 9 asks for the candidate
universe to be enumerated rather than reached incidentally.

**One reframing worth taking even though the route is present.** The platform's note on L3 is
that in *this* disease an anti-angiogenic attacks the malignant **lineage** rather than its
stroma, because the tumour is itself of endothelium. That is a different argument from the one
this line uses, which treats anti-angiogenics as a microenvironment agent and rejects them on
the clinical record. The clinical rejection stands either way, but the mechanism note is right
and this line does not state it.

## 2. Arms: four real canine anchors here that this line does not have

Seven of the platform's eleven arms are FORWARD proposals that it discloses appear in all 22
decided sets, so they are templated and carry nothing disease-specific. Of the rest, these
citations are absent from this branch and each has a genuine canine anchor:

1. **Cytarabine's measured canine CSF partition. The most importable item on the branch.**
   A CSF steady state of 8.3 ± 1.1 µM against plasma 14.1 ± 4.2 µM during a 12 h infusion in
   healthy dogs, a **CSF:plasma ratio of 0.62 ± 0.14**, CSF elimination half-life 165 ± 28 min
   (PMID 1742843); and a schedule effect in 80 dogs, 3-month survival 37/41 on a 24 h
   constant-rate infusion against 22/39 on intermittent subcutaneous dosing (PMID 27240905).
   Why it matters here: C8's brain leg is open and route 8's brain-chemotherapy leg rests on
   lomustine with an unresolved flag about methylguanine-transferase resistance. Rule 14 says to
   prefer a measurement in the compartment at issue over an inference into it, and this is a
   measured canine ratio for an obtainable cytotoxic. The limits are real and have to travel
   with it: the ratio is from HEALTHY dogs, and the 80-dog comparison is inflammatory brain
   disease with a historical comparator, so it evidences delivery and schedule, not tumour kill.
2. **Hydroxychloroquine as an autophagy blocker, with canine clinical data.** Phase I of
   hydroxychloroquine with doxorubicin in 30 pet dogs with spontaneous lymphoma: response rate
   93.3%, median progression-free interval 5 months, and a **100-fold tumour-to-plasma ratio**
   (PMID 24991836). This line has "autophagy" in two files and no agent against it. The drug is
   licensed, oral and cheap, the partner is the drug already in this programme, and the
   dependency is independent of cycling, which is the property this line's brake problem keeps
   running into. Cross-disease, so a transfer, but an obtainable-today one.
3. **The non-substrate premise, measured in canine cells.** A canine lymphoid line made
   doxorubicin-resistant showed strongly increased P-gp with unchanged MRP-1 and BCRP,
   resistance fully reversed by a P-gp inhibitor, and was **not resistant to prednisolone**
   (PMID 24975508). This line carries the efflux route but has no measured basis for the claim
   that a non-substrate agent keeps working when P-gp is up. One cell line, in vitro.
4. **Two further canine anti-PD-L1 trials.** This line cites one of the three (PMID 33580183);
   the pilot (PMID 28827658) and the 12-dog advanced-tumour study (PMID 37792729, objective
   response 2/8, any-grade adverse events 66.7% including one grade 4 thrombocytopenia) are
   absent. The last of those is a **harm** number for the checkpoint arm this programme runs for
   three months, and grade 4 thrombocytopenia lands on the axis that binds here.

Also absent and weaker: plerixafor mobilising cells from the CXCL12/CXCR4 niche in dogs
(PMID 16105977), which is measured on normal haematopoietic progenitors, so the step to tumour
de-adhesion is a transfer and not a measurement.

## 3. Where this line is ahead, so nothing is taken back

- **Thalidomide is read more sharply here.** The platform credits 5 of 15 dogs past one year
  (PMID 29210452). This line has the same trial and adds the comparison that matters: the median
  is identical to the negative toceranib arm, and across the anti-angiogenic class the split
  runs along the partner drug rather than the anti-angiogenic (`hsa_antiproliferative`).
- **Delivery is an axis here and cannot be expressed there.** The platform's `Arm` has no dose,
  schedule, duration or route, which it discloses. This line worked delivery across five
  languages and disqualified it on measured grounds.
- **Non-English literature.** The platform states that none has ever been searched on that
  branch. This line has searched English, Japanese, Chinese, Korean and German.
- **Route statuses.** The platform's are hand-written literals that its own conjunction reads
  rather than computes, which it discloses. This line's are scored against a whole-course
  toxicity gate with loads derived from trial event counts.
- **Harm pricing.** 1 of 11 arms priced there, which is why its gate returns
  CLOSED_BUT_COST_UNDETERMINED. Every agent in this programme carries a load or an explicit
  class assumption.

## 4. Recommendation, not an import

In order: the cytarabine CSF measurement, because it bears on the one leg of C8 that is open and
it is a measurement in the compartment at issue; then hydroxychloroquine, because it is
obtainable today and cycling-independent; then the third anti-PD-L1 trial, because it is a harm
number on the binding axis; then the non-substrate premise and L10 as a route class. Plerixafor
and the seven templated FORWARD arms are not worth taking.

**Caution on the PMID counts.** The dossier lists 198 PMIDs for the modules that name this
disease and only 14 are shared with this branch's 199. That is not a measure of what this line
is missing: those modules reason across all 22 diseases at once, so most of their citations are
about other diseases or about general mechanism. The four items in section 2 come from reading
the platform's own disease-specific arm sources, not from the size of the difference.
