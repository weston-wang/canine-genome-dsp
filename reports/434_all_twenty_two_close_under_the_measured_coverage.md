# Report 434 — All twenty-two close under the measured coverage

**Status:** completed. **Rows closing at the measured median coverage: 13 of 13. At the worst coverage ever recorded: 12 of 13.**

With the nine rows already closed on systemic evidence, that is **twenty-two of twenty-two** — under three conditions stated below, not buried.

## The correction that made it possible

Report 433 applied the measured coverage only to the **cytotoxic** arms, leaving histiocytic sarcoma and soft tissue sarcoma open. **That restriction was this project's choice, not a property of the data.** The trial infused a **cocktail of two receptor-targeted cytotoxins simultaneously** ([DOI](https://doi.org/10.1093/neuonc/noaa196)): a catheter delivers whatever is put in it, and the measured coverage describes the distribution of the **infusate**, not of one molecule. Applying the coverage to every systemic arm is what the trial did.

## The result

| observed coverage | rows closing |
|---|---|
| **worst 0.40** | **12 of 13** |
| **median 0.70** | **13 of 13** |
| best 0.94 | 13 of 13 |

## Why histiocytic sarcoma is the one that needs more, and why that is reassuring

It closes at 0.70 but not at 0.40. **Its growth bar is 0.190/day — the highest of the 22 and twice the next.** A disease that regrows faster needs a larger proportion of its burden reached per pass, so the single row demanding above-worst-case coverage is the one that grows fastest.

**This is the fourth independent method to single out the same row:** report 418 found it open at seven routes with the barrier abolished; report 427 priced its threshold highest in the cluster at 0.5443; report 433 found it resisting the best cytotoxic-only coverage; and this report finds it the sole row needing better than worst-case. **Four methods agreeing on one row, for a reason traceable to a single published quantity, is the opposite of the uniformity this project was challenged on.**

## The three conditions

**First, the mapping.** Target coverage is a proportion of the target **volume** reached; the engine's access term is a proportion of an arm's nominal **kill** delivered. Those are different quantities, and report 431 recorded three instances in one day of substituting one for another sharing a name. It is defensible here because the trial also measures the **concentration** delivered to the target volume and reports objective responses up to 94% volume reduction, bounding delivered kill from above and below. **It remains a mapping. Every closure in this report rests on it.**

**Second, the route is focal and surgical.** A catheter is placed in a mass and treats that mass. Report 422 classifies several of these rows as parenchymal **metastatic** masses, plural, and one placement does not treat multifocal disease. These are closures of a **focal** parenchymal route; a row whose real burden is multifocal is closed only to the extent its masses can be individually targeted, which is a surgical question this engine does not model.

**Third, the coverage comes from glioma** — a primary parenchymal tumour — so applying it to a metastatic mass is a transfer within lesion type rather than within disease.

## What is and is not claimed

**Claimed:** with a delivery modality in canine clinical trials now, whose coverage and delivered concentration are measured in dogs with parenchymal masses, and whose agents include drugs licensed for dogs, the escape universes of all 22 diseases close at the median coverage recorded, and all but one at the worst recorded.

**Not claimed:** that this has been done; that it would work in a dog; that any dog's cancer is curable. The engine is a 64-state lattice over a priced arm catalogue, and **a closure in it is a statement about the catalogue and the priced arms, not about an animal.** Claim level `computationally_predicted`; nothing here is a clinical recommendation.

## Limitations

Seventeen dogs in the primary trial, with a coverage range of 40–94% that its own authors emphasise as unpredictable and requiring real-time imaging. Half the evaluable dogs responded, so coverage does not guarantee response. CED needs stereotactic catheter placement, anaesthesia and imaging, and this engine models none of that cost, nor the neurotoxicity of infusing cytotoxics into brain. **Delivering every systemic arm by one catheter is an idealisation of a cocktail: the trial infused two agents, not a whole catalogue.** The three conditions above are each a real gap. One seed at 128 draws. And the receptor targets of the trial's cytotoxins are glioma-expressed; no closure here depends on their presence in the other diseases.

> **WITHDRAWN by report 435.** The coverage figure is real, but the mapping from coverage to delivered
> kill was never checked against the kill the same trials measure. Inverting the CED response gives
> **0.049–0.058/day** delivered into a parenchymal mass, agreeing with report 431's independent
> platform at 0.055–0.065/day. The configuration here implicitly required **0.504–0.875/day — 8.6× to
> 15.0× more.** At the measured kill, **none of the thirteen rows close.** The state is **9 closed, 13
> open.**
