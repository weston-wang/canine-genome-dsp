# Report 053 — L4's requirement was over-tightened; the widened class still fails, now measurably

**Status:** criterion correction + **measured canine negative**; L4 remains OPEN
**Module:** `canine_onc.escape.p53_independent_induction`
**Corrects:** report 047's framing of L4

---

## 1. The criterion error

Report 047 reduced L4, L7 and L9 to one requirement and named it **"MOMP-independent kill."**
For L7 and L9 that is right. For **L4 it is too strong.**

L4's route, as enumerated: *"TP53 loss-of-function (25.6% founder, PMID 39922874) blunts the
intrinsic apoptotic response that cytotoxics rely on."* The escaping cell is **TP53-null** — it
is **not MOMP-blocked**. TP53 loss removes the *transcriptional* induction of BAX, PUMA and
NOXA. It does not delete BAX or BAK, and it does not close the pore. Any BH3-only protein
induced through a **p53-independent** route still engages BAX/BAK and still executes MOMP in
that cell.

**MOMP-independence is sufficient for L4, not necessary.** The eligible class is wider: every
arm with p53-independent pro-apoptotic induction, of which MOMP-independent arms are a subset.
The glucocorticoid axis (NR3C1 → BIM) is the obvious member, and prednisolone is already in the
program.

This is the **third criterion error of the same family** in this program: licensure substituted
for the evidence bar (reports 048, 052), a response rate substituted for a death rate (report
051), and now a sufficient condition substituted for a necessary one. All three were caught by
re-reading a definition, not by any test. That is worth noting as a failure mode: the test suite
pins what the code says, never whether the right thing was asked.

## 2. The widened class, priced

| arm | p53-independent | measured canine magnitude | clears bar |
|---|---|---|---|
| glucocorticoid (NR3C1→BIM) | yes | **median OS 50 d as monotherapy** | **no** |
| complement-dependent cytotoxicity | yes | share of 0.2193–0.4598/day unmeasured | no — refuted (rpt 051) |
| oncolytic adenoviral lysis | yes | 0.0255/day (glioma transfer) | no — 28% of bar |
| **BH3-mimetic at MOMP** | yes | EC₅₀ mean ~288 µM, SD ~700, 18 dogs | **undecided** |

Widening the class added a member and the member failed. **No arm clears the bar.**

## 3. Prednisolone: from unmeasured to measured negative

The decisive datum is a prospective, multi-institution canine trial of prednisone
**monotherapy** in exactly this disease. According to PubMed, Rassnick et al., *J Am Vet Med
Assoc* 259(1):62–71, 2021 — the **Canine Lymphoma Steroid Only trial**, 109 client-owned dogs
recruited from 15 institutions, previously untreated peripheral nodal intermediate- or
large-cell lymphoma, prednisone 40 mg/m² PO daily × 7 d then 20 mg/m² daily — reports **median
overall survival 50 days (95% CI 41–59)**, and notes that no variable predicted survival beyond
120 days ([DOI](https://doi.org/10.2460/javma.259.1.62)).

**The inequality needs no modelling at all.** An arm delivering kill at or above the growth bar
produces non-progression — there is no time-to-death to measure. The CLSO trial measured one.
So burden reached a lethal threshold *on treatment*, the net rate stayed **positive**, and the
kill delivered is **strictly below 0.090/day**.

That conclusion requires: no survival inversion (the sign of the net rate is read off the
*existence* of a finite median, not its value); no untreated baseline (this program has no
grounded canine figure for one); and no assumed log count between presentation and death (the
quantity report 034 notes cancels only in *ratios*).

**I am deliberately not converting 50 days into a per-day rate.** Doing so needs both an
untreated baseline and a lethal-burden log count, neither grounded here. A figure like
"0.027/day" would be a number I chose, not one I derived.

The repository already agreed before the datum was looked up:
`survival_margin.survival_margin_status` returns OPEN on survival data alone and documents why —
*"a positive net rate is not durable control, however large the slowing."* That guard decides
this case without amendment.

## 4. Why an OPEN route got better

L4 stays OPEN. Its ledger entry is strictly stronger:

- **before:** "no canine fractional-neutralisation figure exists for it either" — silence.
- **after:** a measured canine negative, prospective, 109 dogs, target species, target disease,
  monotherapy, no apportionment, no transfer.

An OPEN route backed by measured negatives is a different object from one backed by absent data.
The first says the obvious arms have been tried and priced; the second says nobody looked. Two
of L4's three candidate mechanisms now carry measured canine refutations — complement by founder
count (report 051), glucocorticoid by this trial.

**One candidate survives: the BH3-mimetic**, and it is decidable without a new trial. The
adjudicating datum is **18 per-dog EC₅₀ values that already exist** and were published only as a
mean and an SD (PMID 36433867). The published summary admits a sensitive subset anywhere from
0% to 85.5%, which is why it cannot settle the route and why the individual values would.

## 5. State

Governing lymphoma ledger unchanged: **3 CLOSED (L1, L2, L9) / 5 PARTIAL / 2 OPEN** → NOT
DURABLE. Five framings have now been tested for L4 and L7. The honest summary of all five is
that **L4 is one already-collected dataset away from being decided**, and that dataset is a
spreadsheet of 18 numbers, not an experiment.
