# Oral line — status

**Read the current position first.** Everything below it is a dated record, oldest last. An
append-only record whose latest entry is at the end reads as its oldest entry, which is a mistake
another line of this project made and corrected.

Branch `project/oral`. **No pull request exists, on purpose:** the line branches stay independent of
`main`, which is the standing decision behind PRs 3, 4 and 5 being closed unmerged. Do not open one.

---

## CURRENT POSITION (2026-12-31)

**The case under analysis** is primary oral and mucosal malignant melanoma of the dog, staged I–IV,
in a patient assumed to be found early. Site, escape and agent tables are all scoped to it.

**The goal, in the only form that is reachable.** Ten years is a *conservative test for cure*, not a
prediction of ten more years of life. The reachable statement is **no recurrence for the rest of the
dog's life**. This matters more here than on most lines, because the disease arrives in a dog's
eleventh year, so a ten-year horizon measured from diagnosis asks for more life than the dog has
whatever the tumour does.

**The verdict is a conjunction, never a probability.** `oral_closure.conjunction(state)` returns
every site row's mark, the open-cell count, and a finite list of conditions each with a computed
status and the function that computes it. No probability of reaching any horizon is computed on this
line at all. Shares that appear beside a condition are *robustness* of that condition — statements
about the inputs, never about a dog.

**One comparison decides this line.** Everything else is downstream of it:

| quantity | value |
|---|---|
| growth bar, stage II | **0.0417 / day** |
| continuous kill the whole exists-today programme supplies | **0.0210 / day** |
| the deficit | **0.0206 / day** — almost exactly half the bar |

**Holding and clearing are different verdicts and only one of them is available.** Nothing holds:
no programme out-kills the tumour's growth as a rate, at any site. So the question is whether the
cells run out inside the roughly two years the agents are actually given — a log-kill subtraction,
not a rate comparison. At the primary, stage II:

| programme | net per day | logs needed | logs delivered | clears |
|---|---|---|---|---|
| wide excision + radiation | −0.0421 | 8.22 | −4.32 | **0.001** |
| + CSPG4 electrovaccination | −0.0207 | 8.23 | +2.44 | **0.019** |
| + microwave hyperthermia | −0.0206 | 8.22 | +2.72 | **0.029** |

The programme delivers about **nine logs of kill and loses about six and a half to regrowth**,
because its continuous kill is half the bar. That is the whole of the problem, stated as one number.

**What closing the deficit is worth** (`oral_search.what_the_deficit_buys`, a sensitivity):

| extra continuous kill | clears |
|---|---|
| none | 0.030 |
| 0.005 / day | 0.135 |
| 0.010 / day | 0.289 |
| 0.015 / day | 0.448 |
| **0.021 / day (the deficit)** | **0.578** |
| 0.030 / day | 0.730 |

Smooth and steep rather than a cliff, so a partial answer is worth having. Note that closing the
deficit **does not clear every dog**: the requirement was computed at the median of two quantities
that both vary between dogs, so the dogs whose growth is fast *and* whose burden is large still lose.

**The first thing to try costs nothing and needs nothing built.** Drop carboplatin. It already fails
this line's marrow budget at full dose (load 2.047, passing only at the trial's own 0.67), its
contribution is a pulse rather than a rate, and it is the only marrow-spending agent in the
programme. Dropping it converts the whole marrow budget into room for something continuous, which is
what the deficit is made of. The organs the programme has already spent are computed, not listed:
**JAW 0.751, CIRCULATION 0.576, MUCOSA 0.549** — the marrow is free.

**What is genuinely open** — run `oral_audit.failing()`; this list is exactly what it returns:

1. Ten near-future agents carry a kill and are charged **no harm at all**. The gate
   `no_reported_programme_rests_on_an_unpriced_agent` refuses any verdict resting on one, so the debt
   is visible and cannot be spent — but it is a debt.
2. Eleven agents' harm is charged under **another agent's entry**, so the two cannot be priced
   independently. Two borrow in the flattering direction.
3. `ANTIGEN_PRESENT` has **no supplier and can have none**, because expressing an antigen is a
   property of the tumour. An agent that *induces* expression would fill it; hypomethylating and
   histone-deacetylase agents are documented to, and are unassessed here.
4. **NKG2D ligand shedding** can never be seen to bind, because every natural-killer agent in the
   catalogue also acts through T cells. A catalogue gap, not a disease finding.
5. **Naked antibody and sanctuary delivery** are absent from the model with no reason recorded.
   Neither is excluded; both are unscreened.
6. Four inputs have **no basis in any species**, declared and swept. The attenuation factor is the
   load-bearing one.

**What may not be reported as open again** — run `oral_audit.wrongly_reported_as_gaps()`. Seven items,
each graded with its reason: the growth rate (DERIVED), immune access to bone (TRANSFERRED), the
vaccine's contested benefit (a finding, not a gap), hyperthermia's radiosensitisation (TRANSFERRED,
and worth a quarter of a log), the vaccine's toxicity (DERIVED from zero events in 94 dogs), the four
levers never having been trialled together (a re-grade against demonstration), and the absence of a
clearance-depth measurement. If one of these looks open, the move is to say **which code path would
have to change**, not to re-list it.

**Why no published outcome in this disease can test clearance depth.** Of four measured anchors, two
are circular by construction, the third named a term that turned out to be worth 0.25 log, and the
fourth asks the survival module's question. Every endpoint in this literature is read off an
examination or an image, and the smallest findable lesion holds about ten million cells, so
"disease-free" means *too small to find*. Adding depth until the anchors move would be tuning an
input to force a closure. Recorded at
`oral_closure.EVERY_MEASURED_OUTCOME_IN_THIS_DISEASE_IS_DETECTION_LIMITED`.

**Scale.** 47 site rows (36 occupied), 39 escape routes, 957 route-by-site cells, 29 agents across 23
modality classes, 191 sources, 213 tests.

---

## Record

### 2026-12-31 — the line was opened, and what was removed from it

Branched from `project/spleen`, which carried that line's whole analysis and, because that branch had
been merged with the histiocyte work, a second line's. **154 files of two other diseases were removed
before any modelling landed on top.** Kept only what imports no disease module and holds no disease
constant. An AST import fence on every `oral_*` module enforces it and a planted import proves the
fence fires.

The useful half of that: the gates, the optimiser and the site machinery **could not be kept as
files**, because each is fused to its disease's drug table, cohorts and organ axes. "Inherit the
machinery, never the numbers" is a re-implementation instruction, not a file-copy one.

### 2026-12-31 — enumeration

47 site rows and 39 escape routes, built independently rather than from the literature the immune side
had been written from. That audit is what found the ledger had **no route against the natural killer
cell** at all, and added the macrophage burden limit and the response-versus-clearance gap.

### 2026-12-31 — the dosing window

Of 29 agents exactly **one** is still being given at ten years, and it carries no kill. Converting a
published time ratio into a continuous kill assumes the agent never stops; read as a postponement it
is eleven times smaller for the vaccine at ten years. Neither reading is uniformly conservative — they
cross at H = T × t_observed — so the minimum is taken draw by draw. This is why the question became
extinction inside a two-year window rather than depth.

### 2026-12-31 — net survival

Scored against **standard care** (594 days after curative-intent excision), not the untreated floor
(93 days), because a programme scored against no treatment passes on a sixth of the benefit. Weibull
shape fitted at 4.21 from the only two-point anchor in this disease; swept to 1.0 as a named
divergence. The constraint that fell out: **25 electroporation anaesthetics are 1.4% treatment
mortality in a physical-status 1–2 dog and 28.5% in a compromised one** — the same schedule, twenty
times apart. So the vaccine supplying most of the continuous kill is inadmissible in exactly the
late-stage dogs who need it most, and a non-anaesthetised route for the same antigen is a search
question rather than a reason to drop the class.

### 2026-12-31 — the closure engine, and the three faults it found in the ledger

A closure may not rest on a mechanism its own escape removes. The check is computed independently of
the filter it checks, and it found: presentation loss scored against the **T-cell effector** rather
than the **MHC class I link**, which deleted the engager and the CAR — the two agents whose purpose is
MHC-independent recognition; two antigen routes breaking the **generic** antigen link, which this
disease's own data deny and which deleted every polyclonal agent; and interferon dependence, which
belongs to **PD-1 blockade alone** and not to T cells generally, so not to CTLA-4, the vaccines or the
engager. The general form: **a route must name the narrowest thing it removes.** Named too broadly it
denies closures the biology permits; too narrowly it credits closures the biology forbids. Both halves
were live in one ledger.

### 2026-12-31 — the agent that carried a kill and was charged nothing

A check that every kill-carrying agent also carries a sourced harm entry found the **CSPG4 vaccine**
charged nothing — the one agent producing a clearing result. **Its safety figures were in the same two
papers as its benefit**, and in the 80-dog trial safety was the *primary* objective. Charged as a
Jeffreys posterior on zero events in 94 dogs, per course. **The headline survived the check**, which
is a different statement from never having made it.

### 2026-12-31 — the paired growth draw, which cut clearing sixfold

Clearing fell from 0.186 to 0.029 on two corrections. One growth rate for every dog predicts that no
dog is ever free of disease, because a share of dogs clearing can only come from dogs differing. And a
kill derived as k = g(1 − 1/T) is subtracted from a bar that *is* g, so drawn independently a fast
tumour's drug was scored against a slow tumour's growth and part of the space had tumours shrinking
when they cannot. One growth draw now feeds both. A test asserts the net can never be positive, and
another asserts that unpaired draws *do* make some tumours shrink, so the fix cannot be quietly
reverted.
