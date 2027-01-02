# Report 058 — 99% of the feasible set closes L4, and the conjunction still fails

**Status:** **negative result**, and the sharpest characterisation of L4 so far. Route stays OPEN.
**Module:** `canine_onc.escape.l4_joint_feasible_set`

---

## 1. What every prior analysis of L4 got wrong

Five reports swept **one arm at a time**: 047 the BH3-mimetic buffer, 050 the complement share,
052 the mitotic-catastrophe fraction, 053 the glucocorticoid axis, 054 the venetoclax sensitive
fraction. A one-parameter sweep asks whether a single arm reaches the bar **alone**. That is not
the requirement. The requirement is that the arms the escaping cell cannot evade, **together**,
reach 0.090/day.

So the right object is the joint set, and it is finite: every eligible arm is bounded on both
sides by something the repository already holds.

## 2. Two structural rules, and they are what make the answer non-obvious

**Eligibility is a conjunction of two filters.** An arm counts only if it is (a) not defeated by
TP53 loss and (b) **antigen-independent** — report 051 showed the TP53-null cell evades an
antigen-directed arm by also dropping CD20, a coupled state populated at every swept corner.
Complement-dependent cytotoxicity passes (a), fails (b), and is excluded for that reason alone.

**Arms sharing an execution bottleneck do not add.** A glucocorticoid acting through NR3C1→BIM
and a BH3-mimetic acting by BH3 mimicry both converge on the mitochondrial pore; two keys to one
door do not open it twice. Within a bottleneck the contribution is the **maximum**, the
conservative reading. Whether mitotic catastrophe shares that pore is genuinely open — in
BAX/BAK-intact cells it largely executes through MOMP, and a TP53-null cell *is* BAX/BAK-intact —
so **both groupings are computed**, not one chosen.

| arm | bracket (/day) | bottleneck | bound type |
|---|---|---|---|
| glucocorticoid (NR3C1→BIM) | [0, 0.090) | MOMP | **upper, measured** (PMID 34125606) |
| BH3-mimetic at MOMP | [0, 0.225] | MOMP | upper, inferred |
| oncolytic adenoviral lysis | **[0.0255, 0.0255]** | lytic | **a measured point** |
| radiation mitotic catastrophe | [0, 0.8805] | mitotic | upper, magnitude range |
| ~~complement-dependent cytotoxicity~~ | — | lytic | **excluded: antigen-dependent** |

A note on the first row: report 053's `clears_the_bar: false` is a statement about prednisolone
**alone**, and a refuted monotherapy is not a zero contribution to a sum. Its measurement bounds
it from above; it enters the set as the interval that licenses. Inverting 50 days into a point
value would need an untreated canine baseline this repository does not hold, so it is not done.

## 3. The result

20,000 draws per cell, three priors × two groupings, **both corners included**:

| prior | catastrophe shares MOMP | catastrophe independent |
|---|---|---|
| pessimistic Beta(1,3) | 0.8740 | 0.9400 |
| uniform | 0.9854 | 0.9946 |
| optimistic Beta(3,1) | 0.9999 | 0.9999 |

**Between 87% and 99.99% of the feasible set clears the bar — and the conjunction fails in every
cell.** The set's floor is 0.0255/day, **28% of the bar**, identical under all six cells, because
every arm but the oncolytic is bounded from above only.

### A method error I had to fix first

My first sampler omitted the corners and the optimistic prior returned **exactly 1.000** — a
finite-sample artifact, not a property of the set, whose infimum is the floor corner under every
prior. `robustness.sweep` includes its endpoints for precisely this reason. Corners are now
sampled, and no cell reaches 1.0. **Unanimity over a finite sample is not emptiness of the
failing region**, and a tilted prior is exactly how that confusion enters.

## 4. The asymmetry that explains five reports of no progress

Three of the four eligible arms have **ceilings that alone exceed** the 0.0645/day deficit.
Exactly **one** has a non-zero lower bound.

A boolean conjunction is decided by its worst corner, so **ceilings are the wrong statistic**.
Adding a fifth high-ceilinged arm with no floor leaves the joint minimum exactly where it was.
That is why 047, 050, 052, 053 and 054 each found a plausible arm and none moved the verdict —
and it predicts that a sixth such report would not either.

**The obstacle is the floor, not the ceiling.** What closes L4 is a *lower* bound at or above
0.0645/day on any single eligible arm, which lifts the joint floor over the bar and makes every
draw close regardless of the others.

## 5. Why this is not PARTIAL

PARTIAL means the bar is **met somewhere on bar-meeting evidence**, with the open sites named.
Every closing point in this set sits at *unmeasured* parameter values. A large share of a feasible
set is a statement about **the set**, not about the evidence; grading it PARTIAL would repeat
report 032's error of reading a magnitude sweep as a closure test. **L4 stays OPEN**, and the
module refuses the promotion in code and in test.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
