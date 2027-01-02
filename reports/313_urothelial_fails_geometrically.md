# Report 313 — urothelial fails geometrically: a third distinct mode

Disease 4 of 22. Three diseases are now wired to the dynamics, and they fail for three
mechanistically different reasons. That is the test of whether the arm specifications are doing
work: if they were decoration, every disease would fail the same way.

## Three modes

| disease | trait coverage | fails at full potency? | failure mode |
|---|---|---|---|
| osteosarcoma | complete (0 untouched) | **no** | **potency** — the measured IL-2 decay |
| melanoma | **hole** (16 untouched) | **yes** | **coverage** — potency cannot fill a hole |
| urothelial | complete (0 untouched) | yes | **geometric** — the arm that beats every trait is local |

## Why urothelial is geometric

Radiation is the strongest arm in this programme on every trait axis. A double-strand break is
not an efflux substrate, engages no surface antigen, is not blunted by stromal contact (CAM-DR is
a drug-penetration and survival-signalling mechanism), and kills by mitotic catastrophe rather
than through MOMP — so L4's anti-apoptotic buffer does not block it.

And it reaches only the field. Its access to the distant compartment is **0.0**, which is not a
parameter estimate but what "local therapy" means; sweeping it would be sweeping over whether the
beam is pointed somewhere else.

Over 200 ensemble draws:

| | surviving states |
|---|---:|
| systemic compartment | **0** |
| distant compartment | **2,234** |
| antigen-negative (either) | **0** |

**The program clears everything it can reach and nothing it cannot.** The dominant survivor is
`chemo_resistant + adherent` in the distant compartment, at ~10²¹ cells.

## A causal claim of mine that the probe refuted

I first explained the L2/L9 (antigen-loss) closure as structural: *no arm is antigen-directed, so
losing the antigen gains nothing.* To test it I made piroxicam antigen-dependent and re-ran —
**L2/L9 stayed closed.** The explanation as stated was wrong.

The real reason is quantitative. An antigen-negative cell faces **0.32/day** systemically
(0.245/day if also chemo-resistant) because no arm keys on an antigen; my probe removed only
piroxicam's 0.09/day from that total, nowhere near enough to drop it below the growth bar. So the
closure is robust rather than knife-edge — a stronger result than the one I claimed — but the
mechanism is a margin, not a switch, and I should have checked the margin rather than the flag.

Recorded because the lesson generalises: a binary mechanistic story is a hypothesis about a
quantitative model, and the model can refute it.

## The forward prescriptions, each derived and each different

- **osteosarcoma** — sustain the immune effector past day 30. The target is the measured decay
  itself (Khanna 1997: BAL lytic activity no longer above pretreatment by day 30, anti-IL-2
  antibodies in all dogs).
- **melanoma** — add an antigen-independent, non-chemotherapeutic effector. Osteosarcoma already
  has two, licensed today.
- **urothelial** — give a *systemic* arm radiation's trait-indifference. This is the hardest of
  the three asks: nothing in the current canine armamentarium is simultaneously
  trait-indifferent and systemically distributed, and the gap is not closed by dose or by
  schedule.

## Limits

Kill rates are class-priced **modelled per-day requirements**, not measurements. Henry 2003
([PMID 12576466](https://doi.org/10.1158/1078-0432.CCR-02-0530)) establishes a 35% ORR for
mitoxantrone **plus** piroxicam; attributing a share to piroxicam alone bounds the single-agent
canine value from above, so that arm carries `rests_on_a_ceiling`.
