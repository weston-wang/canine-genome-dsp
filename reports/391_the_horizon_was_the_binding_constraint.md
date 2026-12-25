# Report 391 — the last route closes on duration alone, and duration is what cannot be delivered

Reports 387, 388, 389 and 390 worked the histiocytic sarcoma row from four directions: whether the entity
could be split from archived tissue, whether the verdict depended on the growth bar, what an arm would have
to cover, and whether the named ferroptosis combination covers it. **Every one of them ran at the package
default of 720 days, and none asked whether that number was the binding constraint.** It was.

## The horizon sweep

Arm set and bar **unchanged**; only the treated duration varies:

| duration | residual |
|---|---|
| 360 d (1.0 y) | 1453 cells — open |
| 720 d (2.0 y) | 10.58 cells — open |
| **900 d (2.5 y)** | **0 — eradicated** |
| 1095 d (3.0 y) | 0 — eradicated |

**The programme's last open route closes between 720 and 900 days of continuous therapy, with no new agent,
no flag change and no bar change.**

## The state was never escaping

That follows from something the earlier reports never checked. Against this state the delivered kill
**exceeds** the growth bar at every sampled value of the apoptotic-retention parameter:

| retention | net |
|---|---|
| 0.50 | **−0.0102/day** |
| 0.75 | −0.0668/day |
| 1.00 | −0.1234/day |

**The population decays in every draw.** It is not an escaping clone therapy fails to reach; it is a
**slow-decay residual** therapy reaches everywhere and clears too slowly. At the least favourable draw the
net is barely negative, so two years removes only ~3 logs — and 3 logs does not clear the founder population
seeded into the compartment.

So report 389's framing — that the row needs an agent reaching four trait-states — **described the right
arithmetic for the wrong reason. The arms already reach the state. They are not given long enough.** Four
consecutive reports searched for a missing mechanism while the missing quantity was **on the time axis**.

## Why the row still does not close

A model result conditional on 900 days of delivered therapy is not evidence that 900 days *can* be delivered
— and this programme already holds canine evidence that it cannot.

According to PubMed, **PMID 21689156** (Skorupski 2011, *J Vet Intern Med*,
[DOI](https://doi.org/10.1111/j.1939-1676.2011.0743.x)) is a **prospective randomized clinical trial** whose
eligible dogs were those "with lymphoma, mast cell tumor, **or histiocytic sarcoma** that were prescribed
CCNU." It reports that liver-enzyme increases occur in **up to 86%** of dogs receiving CCNU and "can result in
treatment delay or early discontinuation of treatment"; that increased liver enzyme activity occurred in
**84% of dogs receiving CCNU alone**; and that those dogs "were **significantly more likely to have treatment
delayed or discontinued** because of increased ALT activity."

CCNU is this programme's **second-fastest histiocytic arm at 0.170/day**. A canine prospective randomised
trial, in a cohort that included this very disease, says a full prescribed **course** is frequently not
completed. **Two and a half years of continuous delivery is not a longer course — it is a different kind of
claim, and nothing supports it.**

So the route **stays OPEN**, and its reason changes: no longer *"no agent reaches this state"* but **"every
agent reaches it and none can be given long enough."**

## Where that puts the forward path

This is a **better problem** than the one report 390 left. A five-agent metabolic combination has no canine
tolerability basis at all; **duration and tolerability are addressable** — and the same trial shows one route
working. Concurrent Denamarin lowered incidence from **84% to 68%**, produced significantly smaller rises in
ALT, AST, ALP and bilirubin, and — the operative endpoint here — "increases the likelihood of dogs completing
a prescribed CCNU course."

**The forward path is scheduling and hepatoprotection, not a new cytotoxic:**

- maintenance or intermittent dosing that holds net negative for longer;
- organ protection that prevents the discontinuation;
- substitution of the hepatotoxic arm by one of equal rate.

Each is a **measurable canine question** rather than a chemistry proposal.

## Limitations

The sweep varies duration with **every other sampled parameter held to the same seed and ranges**, so it
isolates the horizon but does not model treatment-induced resistance accumulating over 900 days — a longer
course is modelled as more of the same kill, which is optimistic. The 900-day figure is the **shortest probed
duration that eradicates**, not a threshold: the true boundary lies between 720 and 900 days and was not
bisected. Net values are computed at the surviving state's trait profile in the CNS compartment; other states
decay faster. **No bar was changed, no flag changed, no arm added, and no route closed.**

> **Refuted in part at report 392.** The deliverability argument here is aimed at the wrong arm: lomustine is
> `defeated_by_chemo_resistance` and the surviving state is chemo-resistant, so it contributes EXACTLY ZERO to
> this state -- deleting it changes the kill, the net, the residual and the eradicating duration not at all.
> Hepatoprotection is a real clinical finding but NOT a forward path for this row. Worse, the licensed tier
> delivers only 0.0617/day against a 0.190 bar, so in the deliverable tier the state GROWS; the slow-decay
> residual described here exists only in the forward tier, which supplies 69.2% of the killing.
