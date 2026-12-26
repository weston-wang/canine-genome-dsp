# Report 163 — The persistence report 162 asked for is bounded, not unmeasured

**Status:** computationally_predicted. Route L6 remains PARTIAL; the programme remains NOT DURABLE.
**Scope:** canine multicentric / CNS lymphoma, route L6 (sanctuary), the chemotherapy-priming +
CD47-blockade arm, MGMT-proficient stratum.
**Credit:** report 162 (requirement surface, activation model), report 161 (duty cycle, interval),
report 160 (index magnitudes), report 159 (regional minimum), report 133 (resident phagocytic
bracket), report 126 (compartment anatomy), report 120 (least-accessible-sub-population rule),
report 150 (uninformative-bracket rule).

## What report 162 left

Report 162 priced whether the priming effect accumulates across dosing cycles. It found the two
candidates asymmetric: accumulation by **recruitment** is refused by measurement (F4/80+ myeloid
numbers unchanged), while accumulation by **activation** is supported in direction (Iba1+ activated
cells rose). Since calreticulin is on the target and the target is the thing being eaten, the
quantity that can carry memory between cycles sits on the effector. Report 162 reduced the route's
residue to a single number — the decay half-life of that activated state — computed the threshold
(6.72 d at a quarter-day induction half-time, rising to 22.16 d at three days), and declared the
number unmeasured.

It is not unmeasured. It is bounded, from both sides, by published measurements on this cell type.

## The ceiling the cells themselves impose

No state outlasts its carrier. PMID 28076784 (Askew et al., *Cell Rep* 18:391–405, 2017) measured
mouse microglial dynamics by repeated two-photon imaging of identified cells and by Iba1/BrdU
staining. Resident (not recently divided) microglia die at **1.23% per day**; microglia divide at
**0.79% per day**; the whole population renews about every **96 days**; the human proliferation index
averages about **2%**. Each of those is a way an activated state could be erased by cell biology
alone, and each converts to a half-life.

| channel | species | rate / day | implied half-life | clears 22.16 d? | headroom |
|---|---|---|---|---|---|
| resident cell death | mouse | 0.0123 | 56.35 d | yes | 2.54× |
| division, if the state resets | mouse | 0.0079 | 87.74 d | yes | 3.96× |
| division, if the state resets | human | 0.0200 | 34.66 d | yes | **1.56×** |

The binding ceiling is the human proliferation index at **34.66 days**, against report 162's
worst-case requirement of **22.16 days**. **No cellular channel refuses the requirement.** The
smallest headroom is 1.56×, and that is at the pessimistic corner of both axes simultaneously —
fastest division channel, slowest induction.

## The floor the observations impose

Four published observations bracket the state itself. None fits a decay constant; each reports the
state still present at a time.

| compartment | species | still present at | readout | PMID |
|---|---|---|---|---|
| brain parenchyma, resident macrophages (microglia) | mouse | **≥180 d** | epigenetic reprogramming + inflammatory phenotype, in vivo | 29643512 |
| multiple organs, tissue monocytes/macrophages, post-injury | mouse + human | 90 d | pro-inflammatory single-cell state, transplantable to naive mice | 39043180 |
| peripheral blood, circulating monocytes | human | 90 d | TNF-α / IL-1β to heterologous stimuli | 24192057 |
| peripheral blood, circulating mononuclear cells | bovine (calf) | 90 d | TLR-induced cytokines, metabolism | 30794653 |

`residual_fraction_that_would_refuse` inverts these. For a state still detectable at 180 days to be
compatible with *failing* the requirement, its residual would have to be below **0.36%** of the
initial increment; at 90 days, below **5.99%**. A paper reporting a statistically significant
elevation at those times has not fallen that far. Read conservatively at a 10% residual, the four
observations imply half-lives of 54.2, 27.1, 27.1 and 27.1 days — all above the worst-case
requirement.

## Why the pool that cannot grow is the pool that can remember

Report 162 read the unchanged F4/80+ count as bad news: no extra effectors. It is also what removes
the dilution term.

A pool fed by influx from a naive source loses any state it holds at the influx rate. A pool held at
constant number by *local* coupled proliferation and apoptosis — which is precisely what PMID
28076784 demonstrates, including the spatial coupling of a death to a nearby division — replaces a
dying cell by dividing a neighbour drawn from the same pool. The expected change in the activated
fraction is `−d·A + d·A = 0`. Dilution requires influx, and influx is what report 162's measurement
refuses. **The same measurement does both jobs.** This is a mean-field argument and the module labels
it as one: it holds in expectation over the pool, and it assumes the dividing neighbour carries the
pool's average activated fraction.

It also resolves an apparent tension. A state persisting ≥180 days in a population renewing in ~96
days is not a contradiction once replacement is state-preserving; it does not require mitotic
inheritance, only that replacement draws from inside the pool.

## Robustness

`sweep_state_half_life` samples the half-life log-uniformly from 1 day to 365 days — a range chosen
so it *can* refuse: at the floor the state is gone between cycles and the governing stratum fails, at
the ceiling it is effectively permanent and the stratum clears. Verdict **PARAMETER_SENSITIVE** at
closed fraction **0.6254** over 2002 samples.

`persistence_monte_carlo` draws the induction half-time uniformly over report 162's grid range and
the state half-life log-uniformly from 1 day to the longest observed persistence (180 d). The floor
is deliberately *below* the requirement: report 150's rule forbids reporting a draw whose floor
already clears, because that measures the choice of range. Over 20 000 samples, **50.42%** meet the
governing stratum and **89.66%** the permissive one; median mean activation 0.5052, minimum 0.0408.

The sub-range above the cellular ceiling is unanimous — **100%** of the 6 364 samples there meet the
governing stratum — and the module publishes that figure explicitly labelled as a *restatement* of
`no_cellular_channel_refuses`, since the ceiling exceeds the requirement by construction. It is not
independent support and is not counted as such.

## A check that came out clean

Microglial turnover does not move report 133's `RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY` of
(0.3304, 1.0477) per day. Turnover at 0.0123/day is 3.7% of the slowest kill rate in that bracket,
and PMID 28076784 shows the pool's *number* is steady from late postnatal stages until ageing. The
bracket is a per-effector rate on a pool of constant size; turnover neither raises nor lowers it.

## The counter-finding, carried open

PMID 30794653 vaccinated calves by aerosol BCG and found circulating mononuclear cells trained for at
least three months while **alveolar macrophages — the resident pool at the exposed mucosal site —
were not trained**. That is the only large-animal study here that separated a resident pool from a
circulating one, and it separated them in the direction that hurts this argument.

It is carried as an **OPEN counter-finding**, not resolved. What can be said on the other side,
without claiming it is decisive: aerosol BCG trains the blood compartment via bone-marrow
progenitors, i.e. by a route remote from the alveolar cell, whereas report 162's stimulus is a drug
acting on tumour cells inside the same compartment as the effector. Remote induction failing at a
resident pool does not establish that local induction fails there. That distinction is an argument,
not a measurement, and the module says so.

## What moves, and what does not

**What moves:** report 161's schedule refusal of the governing stratum no longer binds. Report 161
refused MGMT-proficient because a 14.3% duty cycle at the measured 21-day interval fell 3.5-fold
short. Report 162 showed a memory term could cover that gap. This report shows the memory term is
bounded above the requirement by every cellular channel and by four persistence observations. One of
three standing objections to the priming arm is lifted.

**What does not move:** the route. Three things stand in the way, and the first is now the governing
one:

1. **Report 159's regional minimum in space.** At the worst region's 111× permeability the arm's net
   rate is −0.01665/day and burden grows. Report 162 item 7 declined to combine the spatial minimum
   with the temporal average, noting that time-averaging does not commute with taking a minimum over
   space. That combination is now the next piece of work.
2. **The readout mismatch.** What persists for six months in PMID 29643512 is epigenetic
   reprogramming and an inflammatory transcriptional phenotype. What report 162's `A` must be is the
   fraction at which a measured *phagocytic index* increase against an opsonised target is realised.
   Different assays on the same cells; no published work ties their decay constants.
3. **Site transfer inside the resident myeloid compartment**, refused once by PMID 30794653.

Route L6: **PARTIAL**. Programme: 9 closed / L6 partial / 0 open → **NOT DURABLE**.

## Falsification

- A canine or large-animal measurement of resident myeloid turnover faster than ~0.031/day (half-life
  below 22.16 d) would break the cellular ceiling and refuse the argument outright.
- A measurement showing the *phagocytic* index increment decays with a half-life below the
  requirement, while the inflammatory phenotype persists, would confirm the readout mismatch is
  fatal rather than merely unaddressed.
- A measurement of the induction half-time above ~3 days would push the requirement past the human
  proliferation ceiling and reverse the headroom sign.
- Demonstrating that a locally-induced resident state in meninges, perivascular space or endoneurium
  behaves like the bovine alveolar macrophage rather than mouse parenchymal microglia would refuse
  the site transfer.

## Attribution

According to PubMed, the figures above come from: Askew et al., *Cell Reports* 18(2):391–405 (2017),
[10.1016/j.celrep.2016.12.041](https://doi.org/10.1016/j.celrep.2016.12.041); Wendeln et al.,
*Nature* 556(7701):332–338 (2018), [10.1038/s41586-018-0023-4](https://doi.org/10.1038/s41586-018-0023-4);
Simats et al., *Cell* 187(17):4637–4655 (2024), [10.1016/j.cell.2024.06.028](https://doi.org/10.1016/j.cell.2024.06.028);
Kleinnijenhuis et al., *Journal of Innate Immunity* 6(2):152–158 (2014),
[10.1159/000355628](https://doi.org/10.1159/000355628); Guerra-Maupome et al., *PLoS ONE*
14(2):e0212751 (2019), [10.1371/journal.pone.0212751](https://doi.org/10.1371/journal.pone.0212751);
and, carried forward from report 162, von Roemeling et al., *Nature Communications* 11:1508 (2020),
[10.1038/s41467-020-15129-8](https://doi.org/10.1038/s41467-020-15129-8).

## Code

`src/canine_onc/escape/l6_effector_persistence_ceiling.py` — 24 exports, 6 tests in
`tests/test_onc_escape.py`.

---

## Addendum — amended by report 164

This report listed report 159's regional minimum in space as the first and governing remaining
objection to the priming arm. **Report 164 withdraws that listing.**

Report 157's surviving corner takes every measured bracket at its simultaneous pessimistic end, and
the polyamine-IgG permeability multiplier is one of them, so the corner's multiplier is already
111× — the same worst region report 159 identified. The spatial minimum was never standing outside
this chain; it has been its base case since report 157, two reports before report 159 named it.
`corner_pessimism_audit` in `canine_onc.escape.l6_space_time_composition` now checks that
mechanically, against the brackets rather than against prose.

Everything else in this report stands. The objections that remain are the readout mismatch — now the
binding one — and site transfer inside the resident myeloid compartment. See report 164 for the
composition itself and for the induction-half-time threshold it produces.
