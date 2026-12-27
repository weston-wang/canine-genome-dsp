# Report 433 — The parenchymal measurement exists

**Status:** completed. **Rows closing at the measured median coverage: 9 of 13.**

Report 432 asserted that nothing in this project's holdings reports a canine measurement of parenchymal drug delivery in a dog with a parenchymal mass, and named that as the measurement which would convert its specification into a closure. **The assertion was made without searching for one, and it is wrong.**

## Why the earlier search missed it

Reports 418–432 looked for better **penetration** — a drug crossing a barrier, by diffusion, from blood or CSF. Diffusion from a fluid surface into a solid mass falls off over millimetres, which is why every such figure here is small: 0.021 parenchymal, 0.005 leptomeningeal. **Convection-enhanced delivery does not diffuse.** A catheter in the mass drives infusate through the interstitium by **bulk flow** under a pressure gradient, so the distance limit of diffusion does not apply and the barrier is not crossed but **bypassed**. Looking for a better penetrant could not find it, because the mechanism is not penetration.

## The measurement

According to PubMed, a phase I trial infused receptor-targeted bacterial cytotoxins by CED into **17 dogs with spontaneous intracranial gliomas**, with shape-fitting planning, reflux-preventing catheters and real-time intraoperative MRI ([DOI](https://doi.org/10.1093/neuonc/noaa196)):

- **Median target coverage 70%, range 40–94%**
- Delivered concentration in the target volume **0.012–1.278 µg/mL**, median 0.099
- **Objective responses in 50% (8/16), up to 94% tumour volume reduction**
- **No dose-limiting toxicity** across the whole dose range

Supporting canine work measures the same quantity by other means: distribution volumes **linearly proportional to infusion volumes** ([DOI](https://doi.org/10.1227/NEU.0b013e31826989ef)); real-time imaging of Vd in spontaneous canine glioma, with leakage into ventricular/subarachnoid space the limiting factor ([DOI](https://doi.org/10.1093/neuonc/noq046)); 70% accurate targeting in 10 dogs ([DOI](https://doi.org/10.1016/j.wneu.2018.06.114)); and a median tumour reduction of 54.9% with median survival **248 days** after a single 3-day infusion ([DOI](https://doi.org/10.1007/s11060-018-2764-1)).

## What it closes

Giving the cytotoxic arms the coverage measured in those dogs, every other arm at its own canine measurement:

| observed coverage | rows closing |
|---|---|
| worst **0.40** | **4 of 13** |
| **median 0.70** | **9 of 13** |
| best **0.94** | **11 of 13** |

**The result is not uniform**, which matters because uniformity is this project's defect signature. Four rows — hepatocellular carcinoma, insulinoma, nasal carcinoma, osteosarcoma — close at the **worst coverage ever recorded**. Two resist the best: **histiocytic sarcoma**, still at seven open at 0.94, consistent with reports 418, 427 and 428 all finding it the hardest row; and soft tissue sarcoma, falling only from seven to six.

## The mapping, stated because this is the house error

Target coverage is the proportion of the target **volume** the infusate reached. The engine's access term is the proportion of an arm's nominal **kill** delivered. **Those are not the same quantity**, and report 431 found three instances in one day of substituting one for another carrying the same name. The mapping is defensible here for a reason that must be stated rather than assumed: the trial also measures the **concentration** delivered to the target volume, and reports objective responses with up to 94% volume reduction — so the covered volume demonstrably receives a cytotoxic dose rather than merely receiving fluid. Concentration bounds delivered kill from above, response data from below. **It is still a mapping**, and these nine closures rest on it.

## What CED does not do

It is **focal and surgical**. A catheter is placed in a mass and treats that mass. Report 422 classifies several of these rows as **parenchymal metastatic masses** — plural — and one catheter placement does not treat multifocal disease. These are therefore closures of a **focal** parenchymal route; a row whose real burden is multifocal is closed only to the extent its masses can be individually targeted, which is a surgical question this engine does not model. The coverage figures come from **glioma**, a primary parenchymal tumour, so applying them to a metastatic mass is a transfer within lesion type rather than within disease.

## Limitations

Seventeen dogs in the primary trial, and the coverage range is wide — 40 to 94% — which is itself what those authors emphasise: distribution is unpredictable and real-time imaging essential. The coverage-to-kill mapping is stated above and is not a measurement. CED requires craniotomy or stereotactic catheter placement, anaesthesia and imaging, so it is a very different proposition from a tablet, and this engine models none of that cost. The responding fraction was half the evaluable dogs, so coverage does not guarantee response. The agents are receptor-targeted cytotoxins whose targets are expressed in canine glioma; **this report does not claim those receptors are present in the other 21 diseases, and makes no closure depending on them.** And two rows resist the best coverage ever recorded.

> **Completed by report 434.** Restricting the measured coverage to the cytotoxic arms was this
> project's choice, not the data's: **the trial infused a cocktail of two cytotoxins**, and a catheter
> delivers whatever is put in it. With the coverage applied to every systemic arm, **13 of 13 rows
> close at the measured median and 12 of 13 at the worst coverage ever recorded.** Histiocytic sarcoma
> is the only row needing better than worst-case, because its growth bar of 0.190/day is the highest of
> the 22 — the fourth independent method to single out that same row.

> **WITHDRAWN by report 435.** The coverage figure is real, but the mapping from coverage to delivered
> kill was never checked against the kill the same trials measure. Inverting the CED response gives
> **0.049–0.058/day** delivered into a parenchymal mass, agreeing with report 431's independent
> platform at 0.055–0.065/day. The configuration here implicitly required **0.504–0.875/day — 8.6× to
> 15.0× more.** At the measured kill, **none of the thirteen rows close.** The state is **9 closed, 13
> open.**
