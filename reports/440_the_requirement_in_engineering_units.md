# Report 440 — The requirement in engineering units

**Status:** completed. **Closes nothing. Converts three open requirements into the units an engineering programme reports.**

The three coverage-critical rows have their requirement refined by bisection and then expressed as **how often a real placement met it**: two, three and eight of nineteen canine infusions. That is not a closure. It is the requirement stated so a device programme can be aimed at it — and the precedent for moving it is **measured**.

## The refined requirement

| row | coverage needed |
|---|---|
| hemangiosarcoma | **0.9278** |
| melanoma | **0.8922** |
| multiple myeloma | **0.7312** |

## Crossed against the measured per-infusion distribution

The canine trial publishes target coverage for **each of nineteen infusions**, not merely a summary ([DOI](https://doi.org/10.1093/neuonc/noaa196)):

| row | needs | **met in** |
|---|---|---|
| hemangiosarcoma | 0.9278 | **2 of 19 (11%)** |
| melanoma | 0.8922 | **3 of 19 (16%)** |
| multiple myeloma | 0.7312 | **8 of 19 (42%)** |
| *the six rows at bar 0.030* | 0.60 | *11 of 19 (58%)* |
| *hepatocellular* | 0.50 | *16 of 19 (84%)* |
| *insulinoma · nasal* | 0.40 | ***19 of 19 — every infusion ever performed*** |

## A discrepancy, flagged rather than smoothed

The per-infusion column **reproduces the paper's stated median of 70% and its stated range of 40–94% exactly** — the check that the transcription is faithful. It does **not** reproduce one stated count: the paper says **17 of 19** infusions reached ≥52%, and the column gives **16**. The difference sits exactly at that boundary and cannot be resolved without the underlying figure. It affects only the hepatocellular row, by one count. **Recorded here rather than rounded away.**

## The forward path, named, with a measured precedent

Coverage is an **engineering** variable, and here is the evidence rather than the assertion:

> **A prior canine series quantified CED coverage at a median of 28%. This trial reached 70%.** A **forty-two-point shift in the same species**, attributable to stated technique — real-time intraoperative imaging, reflux-preventing catheters, inverse shape-fitting planning — and the single strongest reason to treat the remaining gap as addressable rather than as a biological ceiling.

Three further specifics, all from the same paper, all buildable rather than speculative:

1. **The named next device.** *"The use of multiport catheters that allow for infusion of large volume through a single portal represents one solution for more complete tumor targeting"*, and the authors state they are developing *"our own arborizing, multiport CED catheter"*. A device under development by the group that measured the shortfall is a forward path, not a wish — though **a device under development is not a device that exists.**
2. **Throughput is not the constraint.** The last six dogs were infused at up to **20 µL/min per catheter** with coverage comparable to the slower infusions and **without reflux**, so raising coverage does not require longer procedures.
3. **Where the coverage has to go.** The two longest progression-free survivals occurred in the dogs whose distribution volume extended **beyond** the imaging-defined lesion, and the authors conclude catheters should specifically target non-enhancing tumour. **The infiltrative margin, not the enhancing core, is what the missing coverage represents.**

## What would close the three

A canine series whose coverage distribution has a **median** clearing 0.7312, 0.8922 and 0.9278. Measured against where the technique already is:

| row | points past the current median |
|---|---|
| multiple myeloma | **3.12** |
| melanoma | 19.22 |
| hemangiosarcoma | 22.78 |

**The median has already moved forty-two points once.** Every remaining gap is smaller than the shift the technique already delivered — multiple myeloma's by an order of magnitude. Stated that way it is a device and placement-planning problem with a track record, which is the most useful thing this engine can say about it.

## This is not a closure

Nothing here promotes a row. **The three rows stay open at the measured median, exactly as report 439 left them.** What this adds is that their requirement is now in the same units an engineering programme reports — placements meeting a threshold, out of placements attempted — and that those units have a measured history of improving.

## Limitations

The per-infusion counts come from a transcription of one published table that **disagrees with that paper's own text by one count**, as recorded above. The requirements inherit every limitation of report 439, above all that coverage is modelled as a uniform multiplier when a real placement misses *particular masses* — which makes these **lower bounds**. Nineteen infusions in seventeen dogs is a small distribution to read percentiles from, and **the top of it is three infusions**. Coverage is measured in canine glioma, not in the rows being closed. A device under development is not a device that exists, and the forty-two-point precedent came from **three techniques used together**, not from one.

> **Sharpened by report 441.** Coverage is governed by **target volume** (Spearman −0.448); infusion
> volume, distribution volume and Vd:Vi carry essentially nothing, and the catheter signal is confounded
> — **more catheters were deployed against bigger targets and did not rescue them.** So the device has to
> win **not by adding ports** but by raising coverage per unit volume, with a second route needing no
> device: **treat the lesion when it is smaller.** **No above-median target ever reached the coverage
> melanoma or hemangiosarcoma need** (0 of 8, both). Multiple myeloma's apparent promotion in the
> small-target stratum was **refused**: the margin is 0.88 points and 5 of 11 jackknife medians fall below
> it.

> **Corrected by report 443.** This report prices the uncovered remnant at the growth bar while taking the
> delivered kill from a **whole-tumour** volume inversion. At the trial's own medians those two together
> give an uncovered remnant of 1.0576 against an observed total volume of 0.5800 — **the remnant alone
> exceeds the observed whole tumour by 1.82×**, and no kill value reconciles them. The feasible readings
> form a bracket (effective coverage 0.70 to 0.8355 at the median), and **all four rows left open here
> flip across it**: under the upper reading all four close at every coverage. They are **undetermined,
> not open.** The eighteen closed rows need 0.40–0.60 and survive both ends.
