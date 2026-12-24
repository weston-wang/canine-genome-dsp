# 346 — What the provenance audit got wrong

**Status:** completed, computationally_predicted. **Corrects report 345, published an hour earlier.
Retracts one of its three findings and reverses the implication of another.**

## 1. Retracted

Report 345 called leukemia's TBI arm *"the clearest single instance of the defect this report is
about"* — a source saying the arm **"CANNOT close the disease alone"** while carrying the highest
per-day rate in its disease.

**It is not an instance.** The arm sets `rests_on_a_ceiling=True` and appears in
`ProgramArmSet.ceiling_arms`. A per-day kill and a cumulative dose ceiling are different quantities,
and the lattice holds both deliberately — TBI can have the highest instantaneous rate in its disease
*and* be unable to close it alone, with no tension whatever. The source prose is the **explanation of
the flag**, not a confession against the rate. Count **1 → 0**.

The detector matched a phrase and never asked whether the object already resolved it. That is the
second time in two reports a string-matching detector of mine produced a finding that reading the
object refutes.

## 2. Reversed — and this is the real correction

Report 345's headline: **42 of 80 arms carry no PMID in their own source**, graded traceability, with
the gloss that a reader holding the arm cannot get from the rate to a paper.

The count is right. **The implication is wrong.** Of those 42, **forty name their provenance in the
source anyway**:

- `"BUILDABLE, not deployable today; per-day rate is MODELLED"` — hemangiosarcoma's vaccine arm
- `"BUILDABLE for canine myeloma, not licensed … MODELLED rate"` — the bortezomib-class arm
- `"NO canine clinical trial — Takada 2018 states such trials are warranted — so the anchor is cell
  lines plus an orthotopic xenograft, and the per-day rate is MODELLED"` — the trametinib-class arm,
  which also carries **three** PMIDs
- `"report 041 transfer, bracket FLOOR (pessimistic)"`, `"a normal-B depletion rate; generous"`,
  `"in vitro; PMID:32064697 a measured negative"`, `"CHOP arm allocation (report 037)"`

I reached the wrong framing by classifying arms on the presence of a PMID, then — for the eight I went
on to question — **by their names rather than their sources.** Reading the sources dissolves six of
the eight: they declare their tier explicitly, several in more detail than my audit did.

After this report cites the last two, the honest census is:

| | |
|---|---|
| arms | **80** |
| carrying a PMID | 40 |
| naming a citation, tier, or numbered derivation | **80** |
| **silently unprovenanced** | **0** |

## 3. Verdinexor — the package had already done this, better

Verdinexor is priced at **0.270/day**, the highest of all 80 arms, against a 0.090/day bar, and its
source said *"phase-II ORR 37% contradicts it (report 036)."*

Re-deriving from canine trials gives two routes. According to PubMed:

- **ORR route.** Sadowski 2018 (*BMC Vet Res*, phase II, 58 dogs): single-agent ORR **37%**, so 63%
  did not reach even a 30% diameter reduction. cRECIST PR is a volume factor of 0.343; the net rate
  that just reaches it by day 28 is 0.0382/day → kill **0.128/day**.
  [PMID 30143046](https://pubmed.ncbi.nlm.nih.gov/30143046/) · [DOI](https://doi.org/10.1186/s12917-018-1587-9)
- **Time-to-progression route.** Vlodaver 2024 (*Vet Dermatol*, 8 dogs): Laverdia-CA1 called
  **palliative**, mean time to progression **56 ± 41 d**. Progression means the burden is back at
  baseline, so the time-averaged net rate is ≤ 0 → kill ≤ bar = **0.090/day**.
  [PMID 39074816](https://pubmed.ncbi.nlm.nih.gov/39074816/) · [DOI](https://doi.org/10.1111/vde.13280)

Bracket **0.090–0.128/day**: a *delivered* 0.270 would be overstated **2.1–3.0×**.

**It is not a defect.** `delivery_calibration` already resolved it, by a better method — it derives
the delivered fraction of an in-vitro additive kill from CHOP's measured PFS and re-prices every arm
through it, and the suite already asserts verdinexor's delivered rate falls **below** 0.090/day as an
*"artefact of pricing an in-vitro rate."* `regimen_margin` carries the derivation with both citations.
0.270 is an **intrinsic input** to that layer, not a claim about what reaches a dog.

**The rate is left at 0.270.** Discounting it in the arm would double-count the penalty the delivery
layer already applies. What this report adds is independent corroboration from two canine trials
rather than CHOP's PFS, landing in the same place, with the citations moved into the arm object.

And a negative result: lymphoma opens **8 routes at every price in the bracket** — 0.270, 0.128,
0.090 alike. The inflated intrinsic rate was never load-bearing, which is why leaving it alone is a
defensible decision rather than a convenient one.

## 4. What still stands from 345

- **3 arms rest on a canine transplant model.**
- **Leukemia moves from self-sufficient to dependent.** That was *measured* — 9 routes open with the
  two transplant-model arms excluded, 0 with the forward layer restored — not inferred from a string.
  The self-sufficient count stays **5**.

## 5. The one inconsistency that survives contact

**`PROGRAM_ARM_SETS` is not a licensed tier.** Reports 344 *and* 345 both called it "licensed arms
alone." It contains an arm literally named **`FORWARD alpha-emitter radioimmunotherapy`**, several
declared BUILDABLE and not licensed, and human drugs used extra-label — which is ordinary veterinary
practice. It is each disease's own **program**; the licensed/forward split lives in
`extend_with_forward_candidates`. The tier language in both reports is retired here. The mislabel was
visible in the arm table from the start of both reports.

Within that, one genuine inconsistency remains. **Report 343 refused to add an engager arm to any
disease** because the canine evidence is in-vitro and murine (PMID 34497115) — while lymphoma's
program already carries **`tandem CD19/CD20 effector` at 0.141/day**, sourced as *"report 041
transfer, bracket FLOOR (pessimistic)."* Refusing a class in one report while carrying a member of it
in another cannot be justified on the evidence; it can be justified only on the pessimistic floor,
which is a different argument from the one report 343 made. **Reported OPEN.**

## 6. A guard in the package caught this report too

Wiring verdinexor's citations in, I included its cell-line IC50 range. The suite rejected it:
report 230's guard asserts no arm source may contain `IC50` or `EC50`, because quoting a potency
figure in an arm's provenance implies the exposure-response conversion the package explicitly
refuses to perform (*"an IC50 is not a flux suppression fraction"*; `arms_priced_from_an_ic50_via_a_pd_model == 0`).

The guard is right and the citation was changed to comply — PMID 40872651 is named as the cell-line
anchor with its potency figure deliberately omitted, and the omission is explained in the source so
a later reader does not restore it. That is three times in this arc that the package's existing
machinery was more careful than the audit inspecting it.

## 7. Limitations

- Route counts are modelled, at `draws=48, seed=7`.
- The ORR route assumes a 28-day assessment window and treats cRECIST diameter response as a
  spherical volume change. Both are conventions, stated rather than hidden; the module reports the
  rate at 14, 28 and 56 days.
- "Silently unprovenanced = 0" says every arm *names* its basis. It does not verify that each named
  basis supports its number — that is per-arm work, and three reports have now shown that the
  difference between those two claims is where my errors live.
