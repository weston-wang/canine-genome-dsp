# Report 157 — The required penetration was already on the books, and measurement straddles it

**Status:** computationally_predicted. **Route:** lymphoma L6 (sanctuary).
**Route verdict: PARTIAL. Programme verdict: NOT DURABLE.** No rate assigned.
**Module:** `canine_onc.escape.l6_penetration_threshold` (19 exports, 7 tests).

## 1. An identity three reports missed

Report 146 priced a *required receptor efficiency at the pessimistic corner* of **0.299637**.
Report 151 reported an *implied blocked fraction* of **0.29964**. Report 156 rederived the same
figure from a free-concentration coefficient `c/(1+c)`. All three are one quantity, and it is
plainer than any of its three names:

```
required penetration = GUARDED_BAR_PER_DAY / pessimistic resident phagocytic rate
                     = 0.099 / 0.3304
                     = 0.299637
```

Report 147 then **retired** report 146's figure "as misconceived", and was right to: an efficiency
ratio priced an opsonin-to-CAR substitution against a reference rate measured with no opsonin, and a
genetically brake-released effector operates under the mechanism the bracket measures rather than an
analogue of it. That retires the *interpretation*, not the arithmetic — the same quotient is the
penetration fraction a **delivered** agent must achieve, which is a different arm. Both statements
are current and they do not conflict.

A fourth module, `l6_brake_not_signal`, kept the figure as a hard-coded literal in a returned dict
until this report replaced it with the computation. So the count is four namings, one retirement,
and no recognition of what the quotient is. This matters beyond bookkeeping.
A requirement stated as *a receptor efficiency* looks like it needs a new measurement on a new
footing — which is exactly what report 146 concluded, writing that "no receptor-directed phagocytic
rate has been measured on this platform's footing … in any species". The same requirement stated as
*a penetration fraction* is met by a modification whose effect **is** measured. The route looked
blocked partly because the requirement was written in the units of the thing that was missing.

`the_three_names_are_one_number()` proves the identity by computation. The comparison is made at six
decimals, the precision report 146 publishes; a tighter tolerance would report that module's
rounding as a disagreement.

The value is deliberately **not written as a literal anywhere in the new module** — not in prose, not
as a constant. Writing it down would have made a fifth copy of a figure two existing constants
determine, which is the defect the report is about. The platform's own dependent-quantity detector
caught the first draft doing exactly that, in three docstrings, and the prose was rewritten rather
than the pin loosened.

## 2. The blocker I called binary was neither binary nor unresolved

Reports 155 and 156 both closed on "whether a polyamine-modified anti-CD47 Fc fusion still binds
canine CD47", and I treated it as an unanswerable yes/no. That was my error, twice.

According to PubMed, PMID 11833458 states that cationization "causes the conversion of **superficial
carboxyl groups** on a protein into extended primary amino groups". Abolishing binding therefore
requires modifying a carboxylate *inside the contact interface* — a stoichiometric question about
which surface residues are hit, not a coin flip.

More decisively, the question has a measured answer in the affirmative. According to PubMed, PMID
10537059 cationized anti-tetanus Fab'2 fragments and reports that "**cationization does not alter
Fab'2 affinity for tetanus toxin**", and that the fragments crossed a blood-brain-barrier model
"**without any modification of affinity**".

The same literature records the other direction: PMID 11833458 notes cationization "can cause damage
to an antibody molecule and, thus, can compromise its binding affinity". Both are in
`CATIONIZATION_AFFINITY_EVIDENCE`, because both are reported. The honest reading is that retention is
**demonstrated and achievable, not guaranteed** — a yield question with an existence proof. That is a
different kind of object from the blocker two reports claimed, and saying so is not the same as
closing it.

## 3. Measurement straddles the requirement

Raising the stored penetration coefficient by the measured polyamine multiplier bracket (111–349×,
PMID 8627316, [DOI](https://doi.org/10.1046/j.1471-4159.1996.66041599.x)) delivers penetration of
**0.2220–0.6980**. The requirement 0.299637 lies **strictly inside** that range, crossing at
**149.82×**.

`sweep_delivered_penetration()` returns **PARAMETER_SENSITIVE at 0.7512** — informative by
construction, and guarded so it cannot go vacuous: the module raises if the threshold ever leaves the
bracket, rather than reporting a sweep that could not have refused (report 150's rule).

Over the two measured brackets jointly — permeability and report 133's resident phagocytic rate:

| multiplier | resident rate | φ delivered | compartment kill | clears guarded bar |
|---|---|---|---|---|
| 111× | 0.3304/day | 0.2220 | 0.0733/day | ✗ |
| 111× | 1.0477/day | 0.2220 | 0.2326/day | ✓ |
| 349× | 0.3304/day | 0.6980 | 0.2306/day | ✓ |
| 349× | 1.0477/day | 0.6980 | 0.7313/day | ✓ |

**Three of four corners close**; joint log-uniform closing fraction **0.9656**.

## 4. The combination, and the corner that survives it

Adding the nitrosourea arm the route is *already graded against* — measured penetration
0.2239–0.9896, backbone kill 0.09–0.27/day — gives sixteen corners over four measured brackets.
**Fifteen clear.** Joint closing fraction **0.99995**.

The surviving corner is the finding:

| | |
|---|---|
| permeability multiplier | 111× (measured floor) |
| resident phagocytic rate | 0.3304/day (measured floor) |
| nitrosourea penetration | 0.2239 (measured floor) |
| backbone kill | 0.09/day (sweep floor) |
| **compartment kill** | **0.093502/day** |
| ratio to the **bare** bar (0.090) | **1.0389×** — clears |
| ratio to the **guarded** bar (0.099) | **0.9445×** — fails |

All four measured brackets at their simultaneous pessimistic ends **clear the bar this programme
would grade against if the bar were certain, and fail the 10% margin that exists because it is not.**
`MARGIN_GUARD` was introduced precisely to refuse a closure resting on a margin this thin. It
refuses this one, by the same rule, with no exception made for the route it inconveniences. A
backbone rate of 0.11455/day would close the corner; the sweep floor is 0.09.

## 5. Why the route does not move

`decide_penetration_threshold()` returns `rate_assigned: None`, `route_moved: False`,
`route_verdict: "PARTIAL"`, `programme_verdict: "NOT DURABLE"`, `surviving_corners: 1`.

A closing fraction of 0.99995 is **PARAMETER_SENSITIVE**. `RobustVerdict` is ROBUSTLY_CLOSED only at
unanimity, invariant 7 admits no sub-bar closure, and `ClosureLedger` refuses it structurally. 0.9656
and 0.99995 are fractions of a swept box under a log-uniform prior, **not probabilities of
durability**; durability is a conjunction and one corner of the box refuses.

What this report does change is the shape of the residue. L6's remaining gap is no longer "an
undeliverable molecule" (reports 111–126), nor "an unanswerable binary about binding" (reports
155–156). It is **one corner of a four-dimensional box of measured brackets, missing a 10% margin by
5.5%**, with two named exits that both lie inside measured ranges: permeability ≥ 149.82× or a
backbone ≥ 0.11455/day.

## 6. What this does not show

`what_this_does_not_show()` lists five limits in the module. The load-bearing one: **that the two
arms' rates add.** Independent additivity of a phagocytic rate and a nitrosourea kill on the same
cells in the same compartment is an assumption, not a measurement. If the arms compete — if a
nitrosourea-damaged cell is a worse phagocytic target — the combination overstates the kill and the
surviving corner widens. The others are transfers, each named: rat IgG → canine Fc fusion for the
multiplier; anti-tetanus Fab'2 → anti-CD47 for affinity retention; the resident PNS macrophage pool →
the endoneurium of a nerve trunk for the phagocytic bracket, which report 146 had already flagged.

## 7. Falsification

- A cationized anti-canine-CD47 construct that fails to bind canine erythrocytes or lymphocytes
  refutes the delivered arm outright, not merely this report.
- A measured permeability multiplier below 149.82× for an Fc fusion (as opposed to IgG) leaves the
  pessimistic corner open even on the phagocytic arm alone.
- A measured phagocytic rate in the endoneurium below 0.3304/day widens the surviving corner.
- Evidence that nitrosourea exposure *reduces* phagocytic susceptibility would refute the additivity
  assumption and withdraw the sixteen-corner result, leaving the four-corner one.
