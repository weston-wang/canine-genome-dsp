# Report 439 — The count is a function of coverage

**Status:** completed. **Corrects reports 436 and 438. Headline count: 18 of 22, not 21.**

Reports 436 and 438 priced the catheter placement at **perfect coverage without saying so.** The engine has no lesion count, so a catheter arm at `cns_access = 1.000` silently asserts that one placement reaches the whole compartment burden. **Coverage is a measured distribution, not a constant**, and pricing it at its measured centre moves the count from 21 of 22 to **18**.

This corrects my own last two reports. It is the **fourth** time a layer of optimism has had to be peeled back, and it is the same shape each time: **a quantity taken at its ceiling instead of its centre.**

## What the engine cannot see

`Arm.cns_access` is documented as *"fraction of systemic kill delivered in the CNS compartment"* — **one scalar, with no lesion count anywhere in the lattice.** Report 422 recorded that these rows carry **"parenchymal metastatic masses"**, plural, and report 433's own limitation says **one mass per placement**. So setting a catheter arm to 1.000 asserts that one placement covers a multi-mass set. The engine cannot represent the difference, which is why the assumption went unremarked through two reports.

The honest representation was available in the same field all along: if a placement reaches a fraction of the burden, the arm delivers that fraction of its kill there. **Sweeping it costs nothing and should have been done when the catheter arm was introduced.**

## What coverage actually is

It is **measured**: median target coverage **70%, range 40–94%**, with 17 of 19 infusions reaching ≥52% ([DOI](https://doi.org/10.1093/neuonc/noaa196)). That is a distribution with a centre and two tails, and **reports 436 and 438 used a value above its maximum.**

## The placement requirement, per row

| row | growth bar | **coverage needed** |
|---|---|---|
| hemangiosarcoma | 0.090 | **0.92** |
| melanoma | 0.050 | **0.90** |
| multiple myeloma | 0.040 | **0.80** |
| urothelial · osteosarcoma · oral SCC · mammary · gastric/intestinal · anal sac | 0.030 | **0.60** |
| hepatocellular | 0.020 | **0.50** |
| insulinoma · nasal | 0.020 | **0.40** |

**The requirement is monotone in the growth bar**, which is mechanistically what it should be: a faster row needs more of its burden reached before the placement out-paces regrowth in the part that was missed. The six rows sharing 0.60 share it **because they share a growth bar of 0.030** — saturation of a coarse grid against identical inputs, not a template. **Within the 0.020 group the requirements differ** (0.50, 0.40, 0.40), so the requirement is *not* the growth bar alone; the arm sets still matter.

## The count as a function of coverage

| coverage | catheter rows closing | **program** |
|---|---|---|
| worst observed, 0.40 | 2 of 12 | **11 of 22** |
| **median observed, 0.70** | **9 of 12** | **18 of 22** |
| best observed, 0.94 | 12 of 12 | **21 of 22** |

**The headline belongs at the median.** Reports 436 and 438 reported twenty-one, which is what the top of the measured distribution buys — a coverage reached in **one of nineteen infusions**. At the centre of the same distribution the count is **eighteen**, and melanoma, multiple myeloma and hemangiosarcoma join histiocytic sarcoma as open.

## What this does and does not change

**It is not a retraction like 435's.** The arithmetic in 436 and 438 was right for the coverage it assumed, and **nine of the twelve rows close at or below the measured median** — two of them (insulinoma, nasal carcinoma) down at **0.40, the worst coverage ever recorded.** Those nine are genuinely **robust to placement quality.** What changes is the headline count and the status of three rows, which are **coverage-critical**: they need better-than-median placement. Saying so is the difference between a result and an advertisement.

**Hemangiosarcoma is now contingent twice over** — on the single best response of sixteen dogs (report 438) **and** on coverage at 0.92, near the best of nineteen infusions. Both contingencies are stated here together because neither is visible from the other report alone.

## Limitations

The requirements are bisected on a coarse grid at 96 draws and one seed; treat the second digit as indicative. **Coverage is modelled as a single multiplier on delivered kill, which is itself a simplification:** a real placement misses *particular masses* rather than a uniform share of every mass, and a missed mass regrows from its own founder population rather than from a diluted pool. **That simplification is optimistic, so the requirements here are lower bounds** on what a real placement needs. The coverage figures are measured in canine glioma, not in the diseases being closed. **And the count at the measured median is eighteen, not twenty-one.**

> **Extended by report 440.** The three coverage-critical requirements are refined by bisection to
> **0.9278 / 0.8922 / 0.7312** and crossed against the trial's **per-infusion** coverage column: met in
> **2, 3 and 8 of 19** placements. The forward path is named and has a measured precedent — a prior
> canine series reported a median coverage of **28%** against this trial's **70%**, a forty-two-point
> shift from stated technique, and **every remaining gap is smaller than that shift**. Multiple myeloma's
> is **3.12 points**.

> **Corrected by report 443.** This report prices the uncovered remnant at the growth bar while taking the
> delivered kill from a **whole-tumour** volume inversion. At the trial's own medians those two together
> give an uncovered remnant of 1.0576 against an observed total volume of 0.5800 — **the remnant alone
> exceeds the observed whole tumour by 1.82×**, and no kill value reconciles them. The feasible readings
> form a bracket (effective coverage 0.70 to 0.8355 at the median), and **all four rows left open here
> flip across it**: under the upper reading all four close at every coverage. They are **undetermined,
> not open.** The eighteen closed rows need 0.40–0.60 and survive both ends.

> **Resolved against closure by report 444.** The trial's own response data refutes the upper reading —
> partial responders had a *lower* median coverage (55%) than non-responders (70%), and the authors
> conclude the same. The infeasibility therefore resolves through the growth bar, which does not describe
> a series where **8 of 19 infusions were low-grade glioma**. Every kill inverted with it falls 15–33%:
> **hemangiosarcoma's closure is withdrawn** (0.08269 against 0.0900, short by 1.09×) and **six of the nine
> catheter closures reopen**. The count is a bracket: **12 to 18**.

> **Scope corrected by report 446.** The counts here come from the **generic** grounded probe, which forces
> every systemic arm to one ported small-molecule parenchymal access (0.021). That figure **understates a
> measured canine quantity by 43×** — cytarabine's CSF:serum in dogs is 0.54–1.2, and the arm set's 0.900
> already sat inside it. On the per-disease arm sets, **lymphoma, leukemia and hemangiosarcoma all close**.
> **Twenty-one of twenty-two close; histiocytic sarcoma alone remains open**, and its open routes persist at
> full access, so they are not a delivery problem.
