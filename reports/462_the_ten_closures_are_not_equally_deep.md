# Report 462 — The ten closures are not equally deep

**Status:** completed. Report 459 confirmed the ten closures are seed-stable but recorded, as undone work, that it had never asked **how far from flipping** they are. Report 461 concluded that reporting exactly that is the rule this program should have followed from the start. This report follows it, and the ten stratify sharply. **Four survive a 70% cut in every kill in the catalogue. Four would flip on a 10–25% error. One has no margin at all.**

## The measure

Degrade every kill in a row's catalogue by a uniform factor and ask where the row stops closing at all five seeds. A row still closing at 30% of its catalogued potency is deep inside the closed region; one that opens at 90% is sitting on its edge.

| holds down to | rows |
|---|---|
| **20%** | pulmonary carcinoma |
| **30%** | cns tumour, phaeochromocytoma, thyroid carcinoma |
| 40% | CTVT |
| 50% | leukemia |
| **90%** | lymphoma, multiple myeloma, urothelial |
| **only 100%** | **osteosarcoma** |

**Four deep, two in the middle, four thin.** Osteosarcoma closes only at exactly the catalogued values — a 10% reduction in its kills opens it.

## What the margin tracks, and what it does not

It does **not** track arm count: the deep rows carry three or four arms and the thin ones three to seven. It does **not** track the mere presence of an arm meeting report 455's two-independence requirement — **every one of these eight rows has at least one.**

It tracks, loosely, **the potency of the best such arm against the row's growth bar.** The four deep rows each hold a trait-independent arm at **0.200–0.210/day against bars of 0.020–0.030** — seven to ten times the bar — and all four are **surgery or radiation**, which no resistance trait in this lattice defeats.

Osteosarcoma is the opposite extreme and the explanation of its zero margin: **its best trait-independent arm delivers 0.010/day against a bar of 0.030 — three times too weak on its own.** Its closure therefore rests entirely on trait-**dependent** arms and collapses the moment they are degraded at all.

**The ratio does not explain the middle, and this report does not pretend it does.** Multiple myeloma and urothelial carcinoma each carry a 0.200/day trait-independent arm against bars of 0.040 and 0.030 — ratios of five and seven, as good as the deep rows — yet hold only to 90%. Something other than this ratio decides them, and it is not identified here.

## What it costs the headline

**Nothing is retracted:** all ten close at the catalogued values, at every seed, at every draw count tried. But **the ten are not equally trustworthy**, and reporting them as a single number hides that. The honest form is: **ten close, of which four hold at 30% of catalogued potency or less and four would flip on a 10–25% error in the kill axis.**

And that connects this arc's loose thread. **Report 453 found the kill axis carries nineteen distinct pharmacological values and refused to grade them — twice**, once against an unfair comparison and once against a fair one it judged glioma-specific. A 10% error in that ungraded axis is entirely plausible. This report says what such an error would cost: **four of the ten closures.** The axis report 453 declined to grade is **load-bearing**, and that is a sharper reason to grade it than any report in this arc has given.

## Limitations

The margin is itself located by a **coarse grid**, so it is reported in grid steps and not to a decimal. The sweep ran at **256 draws rather than 1024** to keep ten rows and five seeds affordable; report 459 showed 256 already separates stable rows from unstable ones, but a row near a grid step could sit one step off. **Uniform scaling of every kill is a crude perturbation** — it is not how error actually enters a catalogue, where one arm's figure is wrong and the rest are not — and a per-arm sensitivity would be the better instrument. And **a deep margin says a verdict is robust to this perturbation, not that the verdict is right.**

> **The per-arm instrument this report asked for is built in report 463.** Seven arms carry the four thin rows
> — one each for lymphoma and multiple myeloma, **five for osteosarcoma**, and **none for urothelial**, whose
> margin is distributed. **Not one of the seven potencies is measured in a dog**: six say MODELLED in their own
> source string and the seventh is a transfer at a bracket end. Three of osteosarcoma's five are agents that do
> not exist.
