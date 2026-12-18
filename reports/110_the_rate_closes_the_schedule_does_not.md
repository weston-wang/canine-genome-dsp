# Report 110 — The rate closes, the schedule does not

**Status:** computationally_predicted. **Route status changed: none.** Lymphoma remains
9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → **NOT DURABLE**.

## What this report does

Report 109 found L6's closure rests entirely on prednisolone's CNS access, priced that access
from a measured P-glycoprotein efflux ratio, and left the route PARTIAL because the measured range
of glucocorticoid P-gp induction straddles the mechanism's tolerance. This report asks the obvious
next question: **the route names a steroid, and the same assay measured seven others.**

## Finding 1 — the congener choice is forced by the measurement

According to PubMed, PMID 22464980 ([DOI](https://doi.org/10.1016/j.taap.2012.03.008)) measured
all eight congeners in one Caco-2 assay. Eliminating on properties of the agent, not of the
verdict:

- **methylprednisolone (5.1)** — worse than prednisolone. PMID 9452971
  ([DOI](https://doi.org/10.1021/js970163u)) attributes the retardation to the 6α-methyl group
  specifically, and the two congeners carrying it are the two highest ratios in the table.
- **hydrocortisone (≤1.5), aldosterone (≤1.5)** — at the assay's non-P-gp floor, but not
  lymphoid-kill agents at tolerable dose; the program prices no kill rate for either.
- **prednisone (1.8)** — a prodrug. The species that circulates after hepatic conversion is
  prednisolone, so the brain sees prednisolone's 4.5 and the prodrug's own ratio is irrelevant to
  access.
- **fluticasone (2.3), beclomethasone (3.3)** — inhaled; no systemic lymphoid-kill indication.
- **dexamethasone (2.1)** — the lowest ratio among high-potency systemic glucocorticoids.

The ordering is a property of a table published before this question was asked of it. Pinned by
`test_report_110_dexamethasone_is_chosen_on_the_measurement`.

## Finding 2 — the substitution buys access at constant kill, and the potency cancels

This is the step that has to be right. Access `φ` is a concentration ratio; kill depends on local
concentration relative to EC₅₀. At equipotent dosing both steroids run at the same plasma-to-EC₅₀
ratio through the same receptor (NR3C1 → BIM), so

```
compartment effect = φ × (plasma / EC₅₀)
```

differs between them **only through φ**. A more potent agent is dosed proportionally lower and its
plasma concentration falls in the same proportion as its EC₅₀. No transferred potency figure
enters, and `k_cns = φ·k` — `ARM_TABLE`'s own model — is exactly the self-consistent form under
equipotency.

Equipotency is the load-bearing stipulation, so it is swept over a sixteen-fold range
(`sweep_equipotency`, 0.025–0.400/day, PARAMETER_SENSITIVE 1363/2002). The worst corner still
closes on rate down to **0.0636/day, 63.6% of the priced prednisolone rate** — 36% of headroom.

| Steroid | access bracket | k_cns (/day) | × bar |
|---|---|---|---|
| prednisolone (ER 4.5) | 0.2222–0.3333 | 0.1122–0.1233 | 1.25–1.37 |
| **dexamethasone (ER 2.1)** | **0.4762–0.7143** | **0.1376–0.1614** | **1.53–1.79** |

The brackets do not overlap.

## Finding 3 — on rate, the compartment arm closes

Report 109's deciding sweep, re-run on the substituted agent at the same horizon, the same range
and the same criterion:

| | prednisolone | dexamethasone |
|---|---|---|
| induction sweep [1.0, 2.0] @ 1218 d | PARAMETER_SENSITIVE 1146/2002 | **ROBUSTLY_CLOSED 2002/2002** |
| induction tolerance, raw efflux edge | 1.488 | **3.190** |
| vs measured induction ceiling 2.0 | below | clear |

The joint bracket — efflux ratio 1.4–2.1 × induction 1.0–2.0 × the declared seeding sweep — closes
at every sampled point at both 1218 and 2583 days. **This is a real change, from substituting an
agent on a measured transport number.**

## Finding 4 — and the schedule is where it fails

Closing on rate says nothing about how long the rate must be held, and here the two come apart.
The reservoir is not the slow part: at `k_sys = 0.250/day` a 10¹¹ systemic burden reaches one cell
in **158 days**. The compartment is, because the nitrosourea arm delivers exactly the bar and the
steroid alone carries the whole decline.

| Mechanism | k_cns | days to <1 cell | × 112 d |
|---|---|---|---|
| nitrosourea + prednisolone, worst corner | 0.1011 | 1635 | 14.6 |
| nitrosourea + prednisolone, best corner | 0.1233 | 550 | 4.9 |
| nitrosourea + dexamethasone, worst corner | 0.1138 | 766 | 6.8 |
| nitrosourea + dexamethasone, best corner | 0.1614 | 261 | 2.3 |
| **+ tandem CD19/CD20 effector, worst steroid corner** | 0.2548 | **111** | **0.99** |
| + tandem CD19/CD20 effector, best steroid corner | 0.3024 | 88 | 0.79 |

So the two-arm mechanism asks for **261–767 days of continuous systemic high-potency
glucocorticoid**. The only measured canine chronic-dexamethasone exposure found (PMID 3343186) ran
0.1% ophthalmic suspension four times daily in healthy adult dogs and reported **marked adrenal
suppression from the second week, intensifying throughout**, with hepatic vacuolation, raised
hepatocytic glycogen and ballooning degeneration at 8–16 weeks — from a *topical* dose, with all
dogs remaining healthy and muscle normal.

**That paper fixes no ceiling and is not read as one here.** Converting its 112 days into a
systemic tolerance limit would be manufacturing a closure criterion the paper does not supply
(`THE_TOXICITY_PAPER_FIXES_NO_CEILING`). What it establishes is the order of magnitude of canine
chronic-dexamethasone experience — weeks to a few months — against a requirement of eight months
to two years.

## Finding 5 — the arm that fixes the schedule is the weakest in the table

The tandem CD19/CD20 effector is the only arm in `ARM_TABLE` with full CNS access
(`cns_access = 1.0`, 0.1410/day), so it is the only one that shortens the schedule materially —
to **88–111 days**, the same order as the measured exposure window rather than 5–15× beyond it.

And it is the arm with the weakest canine evidence. Report 086 recorded that its
`momp_dependent=False` flag carries no justification comment. The construct is **in vitro only** in
dogs (PMID 42480604). The one first-in-canine trial of its antigen class **did not persist, did not
deplete B cells, and induced CD20-negative outgrowth** (PMID 41376156). All three were already
inventoried in `cell_therapy` and `antibody_pharmacodynamics`; nothing new is claimed for the arm,
and nothing is withdrawn from it.

At the declared seeding top the three-arm schedule is **111 days against a 112-day window — a
one-day margin on a canine seeding rate nobody has measured**, which is thinner than the
uncertainty in any input it depends on. That is not a closure; it is a coincidence of two numbers
of different provenance, and it is reported as such.

**L6 stays PARTIAL.**

## Finding 6 — two assays that appear to disagree, reconciled against the favourable reading

PMID 9452971 reports prednisolone *rapidly absorbed* from the whole of the rat small intestine
while methylprednisolone was retarded, and concludes the 6α-methyl group is P-gp's substrate
requirement — which reads as prednisolone not being a P-gp substrate at all, and would **void
report 109's bracket entirely**.

They reconcile, and the reconciliation matters for the brain. Both papers report high passive
permeability for the systemic congeners (>20×10⁻⁶ cm/s in the Caco-2 work). A transporter
competing against fast passive influx moves a small share of the flux, so a 4.5-fold asymmetry
need not visibly slow net intestinal absorption. At the blood-brain barrier the passive term for a
polar steroid is far smaller, so the same transporter has **more** leverage, not less.

Reading PMID 9452971 as evidence that P-gp is irrelevant to brain access imports an intestinal
result into a tissue whose competing term differs — and it is the reading that would *favour*
closure. It is stated and refused rather than quietly adopted.

## Where the blocker has moved

| Report | L6's blocker |
|---|---|
| 068 | the parameter cannot be priced |
| 109 | the priced parameter's drift straddles the tolerance |
| **110** | **the rate closes; the schedule needs one arm whose canine evidence does not support its priced rate** |

## What would decide it

A canine in-vivo persistence and B-cell-depletion readout for the tandem CD19/CD20 construct. If it
persists at the priced rate, the three-arm schedule is 88–111 days and the compartment arm is
deliverable. If it behaves like the anti-CD20 CAR-T of PMID 41376156, the schedule reverts to
261–767 days of glucocorticoid.

## Grading and limitations

Graded **TRANSFERRED**. Equipotency is stipulated, not measured in dogs, and is swept. No canine
dexamethasone CSF-to-plasma ratio was found and none is claimed. Dexamethasone's induction fold is
carried at prednisolone's transferred 1.6–2.0×; PMID 10537053 measured acute P-gp activation at
brain endothelium with dexamethasone specifically, which evidences the direction better for this
congener but supplies no fold. The toxicity comparison is between a topical ophthalmic study and a
hypothetical systemic course and is an order-of-magnitude argument only. The tandem effector's
priced rate and full access are `ARM_TABLE`'s, which report 086 flagged.

Nothing here is a clinical recommendation, and a 261–767 day glucocorticoid course is named as a
modelled requirement, not as a protocol.

## Artifacts

- `src/canine_onc/escape/l6_steroid_substitution.py` — new.
- 14 tests in `tests/test_onc_escape.py`.

---

## Addendum — the NK arm cannot substitute for the effector, and why (negative result)

The obvious alternative to the tandem CD19/CD20 construct is `nk_effector_arm`, which this
package already prices and which has the canine evidence the tandem construct lacks: according to
PubMed, PMID 38631708 ran first-in-dog trials of PBMC-expanded NK cells in melanoma and
osteosarcoma, autologous and allogeneic, **with no serious adverse events**; PMID 41761154
measured 72.00% ± 2.02 killing at 20:1 and 98.00% ± 0.42 at 40:1 against canine lines with 5.01%
± 0.04 against normal cells. Its recognition is missing-self and non-MHC-restricted, so the
CD20-negative outgrowth that defeats the tandem arm (PMID 41376156) cannot evade it.

Arithmetically it also fits. Under nitrosourea plus dexamethasone the compartment is already
declining at 0.0714/day, so by the day the reservoir clears (158 d) only **3.19 logs** remain at
the best steroid corner and 6.29 at the worst. Against an NK peak-kill bracket of 1.273–30.551/day
(14×–339× the bar, from the 72% figure with the assay duration swept 1–24 h), the persistence
half-life needed to deliver 3.19 logs is **0.12–3.68 days** — inside, not beyond, the range the
package already sweeps.

**It is nonetheless refused, on a missing parameter rather than a missing result.**
`nk_effector_arm` prices a *systemic* peak kill from in-vitro cytotoxicity. Nothing in this
package prices NK trafficking into the CNS compartment, and there is no canine measurement of it
here. Using the arm in L6 would mean assigning it a CNS access — and assigning full access to an
effector with no measured trafficking is precisely the defect report 086 flagged on the tandem
construct's `momp_dependent=False`. Substituting NK for the tandem arm therefore trades a
**persistence** unknown for a **trafficking** unknown, with no net gain in evidence.

Recorded as a negative result: the arithmetic works, the parameter does not exist, and the arm is
not used. What would make it usable is one canine readout — NK or cytokine-induced-killer cell
recovery from CSF after systemic transfer, which is a cell count, not a new assay class.
