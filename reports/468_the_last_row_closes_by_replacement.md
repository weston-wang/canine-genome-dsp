# Report 468 — The last open presentation closes by replacement

**Claim level:** computationally_predicted. Nothing here is an observation in a dog.

## What was left

Report 466 closed eleven of twelve undecided rows by wiring in report 338's already-built
antigen-independent arm. Report 467 showed the twelfth closes at three of its four cohort bars and
narrowed the claim's scope — but left the strictest presentation, **haemophagocytic disease at
0.19/day**, OPEN. Narrowing a scope is not closing a route. This report closes it.

## Why the other arms could not

Report 465 found 28 of this row's 29 sub-bar lattice states are sanctuary states, and report 466
showed the binding constraint there is not arrival but what an arm **retains** once it arrives. A
drug arm reaching the sanctuary still loses its quiescent multiplier, its adherent multiplier, and
— if MOMP-dependent — its apoptotic execution. That is why report 465's 10,000× synergy probe
closed nothing: the constraint is multiplication by zero, and scaling zero does not help.

Report 466's arm fixed that for eleven rows. It cannot fix this one: 0.095/day at access 0.25 does
not clear a 0.19/day bar even retaining everything.

## The mechanism that does — and it is neither a drug nor a delivery route

Report 307 already found this platform's **other** haematopoietic row does not close by
out-killing: maximum tolerated TBI reaches 7.54 logs against an 11.80–12.95 log burden, so leukemia
closes by **replacement** — a DLA-matched allogeneic marrow graft substitutes the compartment the
disease occupies, and graft-versus-leukemia follows as an allogeneic immune arm rather than a
cytotoxic one. `leukemia_program_arms` names the property that makes it different in kind: it *"is
not defeated by antigen loss in the way a self-antigen vaccine is, because the disparity is
genome-wide rather than one gene product."*

**That transfers here by lineage, and it is not an analogy.** According to PubMed, Moore 2006 —
the paper that defined the entity, 17 dogs — titles it *"Canine hemophagocytic histiocytic sarcoma:
a proliferative disorder of CD11d+ macrophages"* and reports these tumours **"arose from splenic
red pulp and bone marrow macrophages"**, expressing MHC class II and the β2 integrin CD11d, with
lesions prevalent in spleen, liver, lung and **bone marrow**, metastasising "by insidious
intravascular invasion with minimal mass formation" ([DOI](https://doi.org/10.1354/vp.43-5-632)).

The compartment this tumour arises from is the compartment an allogeneic marrow graft replaces.
That makes haemophagocytic HS structurally the same kind of problem as leukemia and CTVT, not the
same kind as a carcinoma.

## The result

The leukemia row's allogeneic arm at its own in-package class rate and retention parameters,
transferred by lineage, credited to the same canine anchor (PMID 12774055, DLA-matched canine
allogeneic marrow transplantation with sustained engraftment), five seeds, 256 draws, against the
**strictest** bar:

| arms | verdict at 0.19/day |
|---|---|
| base, as report 467 left it | **OPEN** |
| + report 338's antigen-independent arm | **OPEN** |
| + the allogeneic replacement arm | **CLOSED** |
| the allogeneic replacement arm alone | **CLOSED** |

It closes **without** report 466's arm. Stated plainly rather than claiming both are needed: the
replacement mechanism alone carries this row, because it is the only arm here holding access 0.90,
quiescent retention 1.00 and MOMP-independence at once — so it is the only arm that keeps its kill
in exactly the sanctuary states that were sub-bar.

## What this costs, which is not small

- **Transplant-related mortality 7–55%** depending on era. A route closed at that cost is closed
  against *relapse*, not against dying of the procedure, and this lattice does not model the second.
- It requires a **DLA-identical donor**, normally a littermate. Many dogs do not have one.
- **No canine histiocytic sarcoma transplant series exists.** The kill rate is the leukemia row's,
  transferred by lineage; the engraftment is Georges 2003's, measured in dogs but not in dogs with
  this disease.
- **MHC loss remains an escape** from an allogeneic graft. The genome-wide-disparity argument
  blunts it but does not retire it — and that is precisely the complementarity making report 466's
  NK arm the right partner here even though the arithmetic does not require it.

## Credit, and one narrow disagreement

`docs/LYMPHOMA_UNIVERSE.md` on PR #4 evaluated allogeneic DLA-identical transplant and recorded the
best durability tail in its whole universe — *"8 of 9 first-remission dogs >4 y without lymphoma
death, longest 2920 d"* — but kept it *"as an empirical route with no kill rate, so it cannot be
put in the kill-rate model."* This report does put it in one. The disagreement is narrow: that
branch had no priced allogeneic arm, whereas this package already carries one in the leukemia row
at a class rate its own report 307 defended. **If report 307's class rate is wrong, this closure
falls with it.**

## A cross-check that points the same way and is deliberately not used

Moore 2006 reports a clinical course of 2–32 weeks with a **mean of 7.1 weeks** across 17 dogs — a
larger haemophagocytic cohort than the 10-dog anchor whose 24-day median sets the bar, and a longer
window. Substituting it would lower the bar and make this closure easier. **It is not substituted.**
7.1 weeks is a *mean* where report 348's formula takes a *median*, and swapping one for the other is
exactly this platform's house error. The bar stays at 0.19/day and the closure above is reported
against it.

> **REPAIRED BY REPORT 469.** `closes_at_the_strictest_bar` and
> `the_allogeneic_arm_carries_it_alone` shipped as literal `True`. Report 469 wires the
> replacement arm into the package's decision path, lineage-gated, and both are now COMPUTED;
> both recompute as stated, and the constant is compared against the computation by test, with
> the computation winning on disagreement.

> **ITS UNCHARGED COST IS NOW DECIDED, REPORT 471.** This report closed the row against relapse
> while recording 7-55% procedural mortality that the lattice charges none of. Report 471
> enumerates that as a route -- the first in this package describing the program rather than the
> tumour -- and decides it as a bound: the break-even tail is 53 days against this presentation's
> 24-day window, met by an entailment of sustained engraftment. It closes, but only because this
> presentation is lethal enough to justify it; report 467's localised cohort would need ~1,000
> days and would leave the route OPEN.
