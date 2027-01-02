# Report 386 — the bar is corroborated from below, by a design sharing nothing with its derivation

Report 375 found two derivational defects in the histiocytic sarcoma growth bar and argued that the late
diagnosis in its source cohort meant the inversion **overstated** the rate. Report 377 then showed no
conventional cohort could **replace** the bar, because every one in hand is effectively treated and a
treated median inverts to **net**, giving a floor and no ceiling. Both left the same worry standing: **the
bar might be too high**, and nothing in the conventional literature could speak to it.

Something can — found by asking a different question of the same literature. Not what a cohort's
**survival** was, but whether any cohort reports **progression under documented therapy.**

## The observation

According to PubMed, **PMID 19453368** (Skorupski 2009, *Vet Comp Oncol*,
[DOI](https://doi.org/10.1111/j.1476-5829.2009.00186.x)) followed **16 dogs with localized histiocytic
sarcoma** treated with aggressive local therapy **plus adjuvant CCNU**. Two had local recurrence and eight
developed metastatic disease, and the authors report a **median time to relapse of 201 days in those 10
dogs.** Median disease-free interval was 243 days, median survival 568 days, and the paper records that
distant metastasis occurs in **70–91%** of dogs with this disease.

## Why this bounds the bar from below with no burden assumption

Every previous attempt to read a rate out of this literature needed a **magnitude over a duration** — how
many logs of burden in how many days. Residual micrometastatic burden after surgery is unknown, so that
quantity cannot be formed here either, and **no numeric rate is claimed from the 201 days.**

But a floor doesn't need the magnitude. It needs only **the sign.** Relapse means the disease regrew
*while adjuvant therapy was being delivered*, so net progression was **positive**:

```
net = g − K_delivered > 0   ⟹   g > K_delivered
```

That inequality holds **whatever the burden span was**, because the span affects only *how fast*, never
*whether*. Ten of sixteen dogs relapsed on adjuvant CCNU, so for those dogs **growth exceeded CCNU's
delivered kill rate.**

## What it does to the worry

CCNU is priced in this programme's histiocytic arm set at **0.170/day**; the assigned bar is **0.190/day**.
If CCNU delivered anything approaching its priced rate, then **g > 0.170**, and a bar of 0.190 sits **just
0.020 above that floor rather than far above it.**

So the conventional literature, read for progression rather than survival, **corroborates the bar from
below.** Report 375's worry was that late diagnosis inflated it; the one conventional observation that can
speak to the question says the bar is **not generous** — it is barely clear of a floor set by a different
entity, a different design and a different endpoint.

**The two derivations are unrelated, and they agree.** Report 348 derived the bar from a **survival**
median in an **ineffective-therapy** cohort of a **CD11d⁺ haemophagocytic** entity. This is a
**time-to-relapse** endpoint in an **effectively-treated** cohort of **localized** disease.

## What it emphatically does not do

**A floor is not a ceiling.** This cannot replace the bar, cannot lower it, and **cannot close a route.**
Report 377's asymmetry is unchanged — and is precisely what makes this report possible rather than
contradictory: floors and ceilings are different objects, so supplying the first conventional-entity floor
leaves the ceiling resting where it did, on report 348's derivation and report 377's argument.

The relapse fraction — **10 of 16** under aggressive local therapy *plus* adjuvant chemotherapy, against a
literature rate of 70–91% distant metastasis — is also **route-level evidence** consistent with report
378's finding that the clonal and bypass routes stay **OPEN** at this bar.

## Limitations

The floor's numeric value **inherits this programme's pricing of CCNU** (0.170/day); if CCNU under-delivered
in those dogs — dose reductions and hepatopathy are common, and **PMID 21689156** (Skorupski 2011, *JVIM*,
[DOI](https://doi.org/10.1111/j.1939-1676.2011.0743.x)) reports increased liver enzymes in **84%** of dogs
on CCNU alone, with treatment delayed or discontinued significantly more often — then the true floor is
**lower** and the corroboration weaker. **The sign argument is unaffected by that; only the number is.**
The cohort is **16 dogs, retrospective**, and the relapsing subset is **10**. Localized disease treated with
curative intent is **not** the disseminated presentation the bar is applied to, so this corroborates the
**magnitude** without resolving report 375's **entity** defect. **No bar was changed, no verdict flipped,
and no route closed.**

A process note: the first draft named this finding with a constant containing the token `SHARE`, which the
typed-constant census correctly classified as a stage share and which took the prose set from 20 to 21.
AGENTS.md requires fixing the name rather than the pin; the constant was renamed and every census pin is
back at its committed value.

> **Qualified at report 387.** The entity label used here cannot be verified: CD11d, the marker that defines
> the haemophagocytic form, needs FRESH FROZEN TISSUE, which retrospective cohorts do not keep (PMID 32986268).
> No retrospective cohort can be certified free of that form, so the claim that the two derivations are
> UNRELATED rests on clinical presentation, not marker evidence. THE FLOOR SURVIVES UNCHANGED, because it came
> from the SIGN of net progression, which holds whatever the entity was. The entity label is withdrawn.

> **Labelled at report 388.** Epistemically sound and VERDICT-IRRELEVANT: the histiocytic row does not depend
> on the bar at any value from 0.190 down to 0.030, so this reports provenance rather than a verdict.
