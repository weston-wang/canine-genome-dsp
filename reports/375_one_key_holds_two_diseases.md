# Report 375 — the residual's bar answers a different question

Report 374 reported the histiocytic sarcoma bar as contradicted four ways and declined to change it,
saying a principled re-derivation was its own work with its own scrutiny. **This is that work.** It does
not change the bar either — and the reason is better than report 374's: **the number is not simply too
high. It is the right answer to a different question.**

## Where the bar actually comes from

Report 348 derived it from PMID 30478839 (Elliott 2018, *Aust Vet J*): ten Flat-coated Retrievers with
presumptive **haemophagocytic** HS on lomustine, no patient deriving discernible clinical benefit,
**median survival 24 days** from diagnosis (range 4–67). Through the inversion, **0.19/day**.

Report 348 called it the rarest and most useful of its three anchors — a treated cohort whose own
authors report the treatment did nothing is natural history with a citation. **That reasoning was sound.
The defect is in what the cohort is.**

## Defect one: the key holds two diseases

| | haemophagocytic HS | conventional HS |
|---|---|---|
| marker | **CD11d+** | **CD18+** |
| cell of origin | **macrophage** | **interstitial dendritic cell** |
| primary site | spleen ± bone marrow | lung, node, joint, soft tissue |
| anchor | PMID 30478839, **n=10** | PMID 17338159, **n=59** |

Elliott's abstract states it exactly: HPHS "occurs in the spleen ± other sites such as bone marrow, and
is a **CD11d+ disease of macrophage origin**," presenting with regenerative anaemia, "uniformly poor"
and "rapidly fatal."

Report 374's contradicting cohorts are **not that disease**. Skorupski confirmed diagnosis with an
antibody against **CD18**; Murray's population is primary pulmonary disease resected with curative
intent.

**So the apparent four-to-five-fold contradiction is not mainly a disagreement about one disease's
speed. It is one registry key carrying two biologically distinct entities whose progression differs by
about that factor.** The bar is plausibly correct for the variant it came from and wrong for the variant
the program's arms are priced against.

## Defect two: the inversion's span assumption fails on this cohort

Independent of the first, and visible in the same abstract. The inversion `g ≤ L·ln(10)/T` takes `T` as
a presenting-to-lethal interval spanning the full log burden `L`. Elliott's cohort does not supply that.

HPHS presents as regenerative anaemia and was **provisionally diagnosed as immune-mediated haemolytic
anaemia**: concurrent medications "included **corticosteroids in all cases, prior to the diagnosis** of
HPHS." Diagnosis therefore came after a period of misattributed illness and steroid treatment — **late**.

If the clock starts nearer the lethal burden than the inversion assumes, the true span is smaller than
`L`, and dividing by the full `L` **overstates** the inferred bar. **The direction of the bias is
determined, not guessed:** a shorter true span with the same measured `T` means a smaller `g`. The
24-day median bounds something, **but not the quantity the inversion returns.**

## Why the bar is still not changed

**The fix is a split, not a number.** If one key holds two diseases, choosing between their bars is
**choosing which disease to delete.** The repair is to separate the entities — own keys, own bars, own
arms, own escape universes, own verdicts — a registry change touching arms, escapes and closure across
the package, not a constant to overwrite.

And report 374's convenience objection still stands: the lower bar would clear the last open row in the
22-disease program. A derivation that would do that must be unusually well examined. **This report
states the defects and specifies the repair instead of performing it. Histiocytic sarcoma's six routes
are reported OPEN at the assigned bar.**

## What the split would have to produce

1. **Two keys** — CD11d+ splenic macrophage, and CD18+ interstitial dendritic cell.
2. **A bar for each, derived from a cohort of that entity alone.**
3. For the haemophagocytic key, **a presenting-burden correction or an anchor whose clock does not start
   after a steroid-treated misdiagnosis.**
4. **Program arms for each, priced against therapy actually given to that entity** — noting lomustine is
   reported ineffective in the haemophagocytic one (report 374), so conventional arms **cannot simply be
   copied across.**

## Limitations

Both entities are described from abstracts, not full texts. The marker distinction is as the source
papers state it; this report does not verify that every dog in either cohort was marker-typed — Elliott's
diagnoses were explicitly **presumptive**, by cytology. The span-assumption defect gives a determined
*direction* but **no corrected magnitude**: nothing here says what the haemophagocytic bar should be. The
split is specified, not performed, so the package still carries the conflation. **No bar changed, no
verdict changed, no route promoted.**

> **Partly reinforced at report 377.** The entity conflation and late-clock defects identified here STAND.
> But report 374's numerical contradiction, which this report relied on as context, is withdrawn: those
> cohorts were actively treated, so their medians floor the growth rate rather than cap it. Report 348's
> choice of the only ineffective-therapy cohort was methodologically correct, and no conventional-HS cohort
> can replace the bar.

> **Refined at report 379.** PMID 39202410 reports PTPN11/SHP2 mutations at comparable prevalence in BOTH
> entities (55.8% conventional, 46.2% haemophagocytic) and in-vitro response of both to the same MEK
> inhibitor. The split is therefore NOT TOTAL: different cell of origin, marker, site and natural history,
> but a SHARED DRIVER PATHWAY that a split registry must carry on both keys.

> **Computed at report 383, and not performed.** The split recommended here would hand the new CD18+ key the
> package default of 0.090/day -- a constant encoding no observation of that disease -- which the fastest
> systemic arm clears by 0.080, CLOSING THE PROGRAMME S LAST OPEN ROW BECAUSE A DICTIONARY LOOKUP MISSED. The
> honest consequence of the split is TWO OPEN ROWS, not one closed one. It must not ship until the conventional
> key has a derived ceiling or an explicit undecidable marker.

> **Corroborated from below at report 386.** PMID 19453368 reports a MEDIAN TIME TO RELAPSE OF 201 DAYS in 10
> of 16 dogs who progressed while receiving adjuvant CCNU. Relapse under a delivered arm means net > 0, hence
> g > K_delivered -- a floor needing NO BURDEN SPAN, only the sign. With CCNU priced at 0.170/day, the 0.190
> bar sits just 0.020 above that floor. The worry that late diagnosis INFLATED the bar is answered from a
> design sharing nothing with this derivation. A FLOOR IS STILL NOT A CEILING: nothing is closed.
