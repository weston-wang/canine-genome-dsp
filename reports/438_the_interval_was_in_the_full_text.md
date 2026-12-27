# Report 438 — The interval was in the full text

**Status:** completed. **Closed: 21 of 22. Open: 1.**

The interval report 435 had to assume is stated in the full text, and with it the strongest canine intraparenchymal response becomes invertible. **Hemangiosarcoma closes. Histiocytic sarcoma does not**, and is short by **1.93×** the best canine response ever recorded.

## What the full text added

Report 435 inverted a canine response using a stated window of 4–6 weeks and had to carry both ends. The *abstract* of the cytotoxin trial gave responses but no interval, so that trial's stronger responses could not be used at all. The full text states it: **"At 42 days, volumetric tumor reductions were observed in 15/16 dogs, with a median reduction of 42% (range, 5–94%)"** ([DOI](https://doi.org/10.1093/neuonc/noaa196)). The interval is 42 days — **stated rather than assumed** — and the whole distribution is given, not just its maximum.

## The inversion ladder

Against the canine CNS growth bar of 0.030/day, over 42 days:

| cohort | reduction | **delivered kill** |
|---|---|---|
| all 16 dogs, median | 42% | **0.04297/day** |
| partial responders, worst | 65% | **0.05500/day** |
| partial responders, median | 79% | **0.06716/day** |
| **best observed** | **94%** | **0.09699/day** |

## The result, verified on the engine

Report 437 derived that hemangiosarcoma needs 0.0900/day and histiocytic sarcoma 0.1873. Run, not merely compared:

| | at median responder | at best observed |
|---|---|---|
| hemangiosarcoma | 7 open | **0 open → CLOSES** |
| histiocytic sarcoma | 7 open | **7 open → still open** |

## What hemangiosarcoma's closure rests on, said plainly

**It rests on the single best of sixteen dogs.** At the median partial responder it is short by 1.34× and the engine leaves it at seven open. This is a closure **at the top of the observed distribution, not at its centre**, and a reader should weigh it that way. It is real canine data put through a transparent inversion at a stated interval — which is what this project's bar asks for — but it is **not a typical result, and this report does not present it as one.**

## A datum recorded and deliberately not used

The same paper reports that in one dog the **Ki-67 proliferation index fell from 18% before treatment to 1% after, with no mitoses observed.** That is tempting and it is the wrong quantity: a proliferation index is a statement about **growth**, not about **kill**, and this engine prices them separately — growth in the bar, kill in the arm. Putting a proliferation collapse into a kill term would be the **fifth** instance of the substitution recorded in reports 427, 429, 431, 434 and refused in 437. It is written down here so a later reader can see it was considered and why it was left out.

## Also in the full text, supporting but not load-bearing

The two longest progression-free survivals — **>767 days and 387 days** — both occurred in dogs with **≥92% target coverage** whose distribution volume extended beyond the imaging-defined lesion. Necropsy found necrosis mapping to the infusion masks and **none in normal brain**. No dose-limiting toxicity at any dose, the maximum being a **6× increase over doses given to humans**. None of that is used to close a row — coverage and survival are not kill — but it is why the delivered-kill figures above are credible as delivery rather than as noise.

## The state

**Twenty-one of twenty-two close. Histiocytic sarcoma alone remains open**, needing 0.1873/day against a best observed canine figure of 0.09699 — short by **1.93×**.

It has now been singled out by **eight independent methods**, and every one traces to the same published fact: **its growth bar of 0.190/day is the highest of the 22, by a factor of two over the next.**

## Limitations

**Hemangiosarcoma's closure rests on one dog of sixteen and fails at the median** — the largest caveat in this report, stated above rather than in a footnote. The inversion assumes exponential burden to a fixed lethal size and takes growth as the canine CNS bar rather than measuring it per dog. The catheter arm carries report 436's **transferred, non-canine** claim about plasticity. Every limitation of the convection route from report 433 applies: focal, surgical, one mass per placement, coverage measured in glioma rather than in the diseases being closed. One seed at 128 draws. **And one row is still open.**

> **Corrected by report 439.** This report priced the catheter placement at **perfect coverage** without
> saying so — the engine has no lesion count, so `cns_access = 1.000` asserts that one placement reaches
> the whole compartment burden, while report 422 records these rows as *parenchymal metastatic masses*,
> plural. Coverage is **measured** at a median of 70% (range 40–94%). At that median the program count is
> **18 of 22, not 21**: melanoma, multiple myeloma and hemangiosarcoma are **coverage-critical** and need
> better-than-median placement. Nine of the twelve catheter rows close at or below the median and are
> genuinely robust.

> **Resolved against closure by report 444.** The trial's own response data refutes the upper reading —
> partial responders had a *lower* median coverage (55%) than non-responders (70%), and the authors
> conclude the same. The infeasibility therefore resolves through the growth bar, which does not describe
> a series where **8 of 19 infusions were low-grade glioma**. Every kill inverted with it falls 15–33%:
> **hemangiosarcoma's closure is withdrawn** (0.08269 against 0.0900, short by 1.09×) and **six of the nine
> catheter closures reopen**. The count is a bracket: **12 to 18**.
