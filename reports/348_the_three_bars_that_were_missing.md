# Report 348 — The three bars that were missing

Report 347 found that halving every modelled rate opens routes in exactly three diseases —
hemangiosarcoma, histiocytic sarcoma and lymphoma — and that these are exactly the three for which
`per_disease_bars_19` derives no bar. Each inherits the global default `_BAR = 0.090`/day.
`growth_bar_for` says why in its own docstring:

> three of the 22 diseases are not in the 19-disease table and **must not be given a value they
> have no basis for**.

That was the right refusal. This report supplies the basis and finds the refusal was costing a
factor of two in one disease.

## The inversion is the package's own algebra

`l5_burden_scale.lethal_burden_upper_bound_logs` already owns the relation. For a cohort on a
therapy that cannot kill at a negative rate, `k = g − ln(10)·L/T ≥ 0`, hence

```
L <= g * T / ln(10)        the package's form: the log span bounded by a known bar
g <= L * ln(10) / T        the same line solved for the bar
```

The package runs it leftward, taking lymphoma's bar as known and bounding the presenting-to-lethal
span at **1.9543 logs**. Run rightward against a disease whose survival was never used to set a
bar, the same line bounds that disease's bar from above. Nothing new is assumed; one equation is
read in the other direction.

## The anchors

Each is a canine cohort whose therapy was absent, palliative, or stated by its own authors to have
achieved nothing — the closest obtainable approximation to untreated natural history.

| disease | PMID | cohort | n | median |
|---|---|---|---|---|
| lymphoma | 34125606 | Canine Lymphoma Steroid Only trial, 15 institutions, previously untreated, **prednisone alone** | 109 | 50 d (CI 41–59) |
| hemangiosarcoma | 26225611 | splenic HSA, **splenectomy alone**, no adjuvant chemotherapy | 154 of 208 | 1.6 months |
| histiocytic_sarcoma | 30478839 | Flat-coated Retrievers, haemophagocytic HS, lomustine, **authors record no discernible clinical benefit** | 10 | 24 d (range 4–67) |

The histiocytic sarcoma anchor is the rarest and most useful of the three: a treated cohort whose
own authors report the treatment did nothing is natural history with a citation.

**All three PMIDs were already in `data/pubmed_record_fixture.json` and already cited in other
modules before this report.** The basis `growth_bar_for` recorded as absent was present in the
repository; what was missing was the inversion.

## What it finds

| disease | inherited | bound | verdict |
|---|---|---|---|
| lymphoma | 0.090 | 0.09 | **circular** — see below |
| hemangiosarcoma | 0.090 | 0.09 | **at its ceiling**; the bound permits no more |
| histiocytic_sarcoma | 0.090 | **0.19** | **2.11× understated**; the default sits at less than half its ceiling |

**The lymphoma leg is circular and is reported as such.** PMID 34125606's 50-day median is the very
figure `l5_burden_scale` consumed to obtain the log span, holding the bar at 0.090. Feeding the
span back through the same equation returns 0.090 by construction. Lymphoma's bar is *consistent*
with the prednisone trial, not independently derived from it. `THE_LYMPHOMA_LEG_IS_CIRCULAR`
records this rather than counting it as a third confirmation, so the report rests on **two
independent legs, not three**.

Hemangiosarcoma's is the one genuinely independent confirmation, and it vindicates the default: the
inherited 0.090 is not a lucky guess but the strictest value its own cohort permits.

Histiocytic sarcoma's is the finding. The package took the bottom of a range whose top is 0.19 and
stated no reason. For a durability conjunction the low end is the **optimistic** choice, so the
package was granting itself a margin the data does not support.

## The consequence, with the forward layer included at every step

Reports 310–332 and report 347 each went wrong by measuring a program other than the verdict's, so
every figure here degrades the verdict program — the disease's own arms extended with the forward
candidates — with the forward layer never dropped and never left at full strength while the rest is
discounted.

Every anchored disease **closes at the strictest bar its own cohort permits**:

| disease | at inherited bar | at its bound |
|---|---|---|
| lymphoma | 0 open | 0 open |
| hemangiosarcoma | 0 open | 0 open |
| histiocytic_sarcoma | 0 open | **0 open at 0.19** |

Doubling histiocytic sarcoma's bar does not open a route at the modelled rates. What it removes is
the margin above them:

| rate multiplier | open routes (HS at 0.19) |
|---|---|
| 1.00 | 0 |
| 0.95 | **7** |
| 0.90 | 7 |
| 0.75 | 7 |
| 0.50 | 7 |

Reports 339–342 published a tolerance of 0.50. Report 347 corrected it to 0.75. On the bounded bar
it is **under five per cent**, and the disease that sets it is the one whose bar had no basis until
now. The all-22 conjunction still holds at the modelled rates — but it holds with essentially no
headroom, and report 347's four anchor-implied arm prices (2–5× overstated) sit directly against
that.

## Limitations

A bound is not a point estimate: this establishes that histiocytic sarcoma's bar *may* be as high as
0.19, not that it is. Each window is a median from one cohort, so each bound inherits that cohort's
staging and breed mix — the histiocytic sarcoma anchor is Flat-coated Retrievers with the
haemophagocytic form, the most aggressive presentation. That matches `per_disease_bars_19`'s stated
convention of pricing the fastest-progressing subset, but it is not the whole disease, and the
cohort is ten dogs.

The log span is a **cross-disease transfer**, declared and not smuggled: it is a burden geometry
derived in canine nodal lymphoma, and a ruptured spleen is lethal at a different burden than a nodal
mass. It is canine-to-canine throughout; no human value is substituted.

`per_disease_bars_19` is deliberately **not** modified. Its 19 bars are literature-informed
consensus estimates; these three are cohort-anchored bounds. Merging the tables would blur exactly
the provenance distinction that reports 345 and 346 were spent recovering, so the bounds live in
their own module and `growth_bar_for` consults it as a second lookup.

## What the corrected bar overturned downstream

Giving one bar a basis moved twelve tests, and the second-order consequences are larger than the
bar change itself. Each is recorded rather than smoothed over.

**Report 335's "the ONLY irreplaceable arm" is false.** At the corrected bar, **four of the six
forward arms are load-bearing**, not one: the triple adhesion blocker (15 irreplaceable routes),
and the non-substrate cytotoxic, quadruple checkpoint blockade and autophagy blocker (7 each —
exactly the routes histiocytic sarcoma contributes). Only the GPX4 inhibitor and the CNS-penetrant
molecule still close nothing alone. **The forward layer was carrying more weight than the package
could see at a bar that had no basis.** The report-335 contrast it was built to show survives and
sharpens: the checkpoint arm closes four times as much alone as the adhesion blocker (80 routes vs
19) yet is irreplaceable for less than half as many.

**Report 336's title claim is reversed.** That report held that antigen-directedness is *not* what
makes the adhesion arm load-bearing. At histiocytic sarcoma's bounded bar it is — and it opens more
routes than either other probe (8 against 7). A disease with no margin is sensitive to every probe.

**Report 338's "no single arm is now irreplaceable" is false** — four are. That report's real
finding, that the conjunction no longer hangs on a single *transfer*, is untouched.

**Report 341 is vindicated and report 342's correction of it was the artefact.** Report 342 found
MOMP independence was not individually necessary and corrected report 341's diagnosis on that
basis. At the bounded bar it *is* necessary — and so is **every one of the six properties**, because
a disease with no margin cannot give any of them up. Report 341's mechanism was right; what was
wrong was the bar it was tested against. Report 342's margin does **not** close at the corrected
bar, though the arms it added still close the routes report 341 diagnosed at the modelled rates.

**The antigen-independent NK arm collapses completely.** It is assigned 0.095/day against
histiocytic sarcoma's bounded bar of 0.19/day — *an arm cannot close a disease it grows slower
than*. It now fails to cover the gap at its assigned rate **and at every rate in the sweep**
(`minimum_rate_that_covers` is `None`), and it closes fewer routes at a halving than before (15, down
from 21). Report 347 found the arm was in no disease's program and not in the verdict; report 348
finds it could not have carried the program even if it were. Not even the **swept** program survives
a halving now, so the NK arm was never the thing holding that result up.

**The tolerance, in three steps:** reports 339–342 published **0.50**; report 347 corrected it to
**0.75** by dropping the arm the verdict lacks; report 348 takes it to **1.00** by giving the last
bar a basis. The all-22 conjunction holds at the modelled rates and tolerates no collective rate
degradation at all.

> **The histiocytic sarcoma leg audited at report 375.** Its anchor (PMID 30478839) is CD11d+ macrophage-origin
> HAEMOPHAGOCYTIC disease in ten dogs of one breed, not the CD18+ interstitial-dendritic-cell entity the
> `histiocytic_sarcoma` key is otherwise used for -- and all ten had corticosteroids before diagnosis, so the
> survival clock starts late and the inversion overstates the bar. The derivation was sound; the cohort was
> the wrong one for the key.
