# 079 — Which arm *properties* are necessary, and why no combination substitutes

**Status:** computationally_predicted. Ledger unchanged: 3 CLOSED / 6 PARTIAL / 1 OPEN →
**NOT DURABLE**. This report does not close a route. It states precisely what would, and
reports that nothing in the canine catalogue has it.

---

## 0. Reports 072–078 asked the wrong first question

Every one of them asked *how fast* an added arm must kill. But an arm contributes nothing in
a state that defeats it, however fast it is, and the Bliss-independent sum of defeated arms
is still zero. So the prior question is **which properties** an arm must have — and that is
answerable by enumeration, not by search.

`Arm` carries five properties that decide whether an arm reaches a state at all: independence
of antigen loss, retention against quiescence, retention in the adherent niche, CNS access,
and MOMP dependence. Enumerating all 32 corners of those five, at **one fixed rate**, in an
adverse parameter corner:

> **2 of 32 profiles close.** Both have antigen independence, quiescence retention 1.0,
> adherent retention 1.0 and CNS access 1.0. **MOMP dependence is the only free property.**

Each of those four is individually necessary — no closing profile lacks any of them — and
dropping any one of them from the qualifying arm breaks the closure (pinned by test). Antigen
independence dominates: losing it costs **4.8 × 10¹¹** in residual at a fixed rate.

## 1. The finding

> **Zero of the nine priced arms in this package has all four.**

| arm | rate | antigen-indep. | quiescence | niche | CNS | missing |
|---|---|---|---|---|---|---|
| rabacfosadine | 0.1500 | ✓ | 0.00 | 0.30 | 0.05 | three |
| verdinexor (XPO1) | 0.2700 | ✓ | 0.10 | 0.30 | 0.05 | three |
| nitrosourea | 0.1500 | ✓ | 0.30 | 0.50 | 0.60 | three |
| prednisolone | 0.1000 | ✓ | 0.20 | 0.50 | 0.40 | three |
| caninized anti-CD20 mAb | 0.0990 | ✗ | 1.00 | 0.80 | 0.00 | three |
| tandem CD19/CD20 effector | 0.1410 | ✗ | 1.00 | 0.80 | 1.00 | two |
| L-asparaginase + CB-839 | 0.1200 | ✓ | 0.10 | 0.50 | 0.05 | three |
| oncolytic virus | 0.0255 | ✓ | 0.30 | 0.50 | 1.00 | two |
| **radiation (mitotic share)** | 0.0096 | ✓ | 0.50 | **1.00** | **1.00** | **one** |

The closest arm is radiation, missing only quiescence retention — and it rests on a ceiling
at 0.0096/day, so repairing that one property would not help.

## 2. Why report 072 found 0 of 511 subsets eradicating

In the state that binds — `systemic:chemo_resistant + antigen_negative + quiescent + adherent
+ plastic` — **only two of the nine arms contribute at all**:

| arm | delivered into the binding state |
|---|---|
| oncolytic virus | 0.003825/day |
| radiation (mitotic share) | 0.002402/day |
| **total** | **0.006227/day** |
| bar | 0.090/day |
| **fraction of requirement** | **6.92% — short 14.45×** |

That figure, 0.006227/day, is the same number report 073 derived from the static corner audit
by a different route. Two models, one answer.

**So the shortfall was never a potency gap. It is a profile gap.** Adding arms of the classes
already in the table adds nothing in this state, because those classes are defeated here. The
four properties are a conjunction **on one arm, in the state where it is needed** — not a
union across the table. No combination of the nine substitutes for one arm that has all four.

## 3. What a qualifying arm would need

Swept over the twelve flux quantities and verified at **three independent seeds of 20,000
draws each** (worst residuals 0.353, 0.421, 0.358 cells):

> **0.175/day — 1.944 × the 0.090/day bar.**

A single-seed bisection put the pivot at **0.162500/day** and a second seed refuted it at
19,999/20,000. This is the fourth time in this programme that a resolution check caught a
confident wrong number, and **the first time a second *seed* rather than more *draws* was
what caught it.** Draws bound the failure rate; they do not bound the seed.

## 4. What partial access costs, since no real product has 1.0

Rate needed for 2,000-draw unanimity, by (adherent retention, CNS access):

| adherent \ CNS | 1.00 | 0.50 | 0.20 | 0.05 |
|---|---|---|---|---|
| **1.00** | 0.1630 | 0.2238 | 0.5184 | 1.9446 |
| **0.80** | 0.2034 | 0.2796 | 0.6469 | 2.4237 |
| **0.50** | 0.3239 | 0.4468 | 1.0337 | 3.8584 |
| **0.30** | 0.5369 | 0.7430 | 1.7196 | 6.4067 |

Two readings:

* The requirement scales **exactly as 1/adherent_retention** — all twelve off-row cells agree
  to within 1.2%. That is report 072's delivered-rate invariance, reconfirmed on a grid built
  for a different purpose.
* **CNS access is the expensive property.** Going from full access to 5% costs **11.93×** in
  rate, and no amount of adherent retention compensates.

(These are 2,000-draw pivots, quoted for the *shape* of the trade-off. The headline figure is
the 0.175/day checked at three seeds of 20,000.)

## 5. The two new arm classes, and what they were worth

Every arm priced before this report changes the **diagonal** of the generator — it kills.
Two mechanism classes that do not were built and tested.

**Transition-modifying arms (CXCR4 antagonism).** According to PubMed, AMD3100 mobilises
haematopoietic cells in dogs with measured CD34 yields — median 3.9 × 10⁶/kg autologous,
4.7 × 10⁶/kg allogeneic, with durable engraftment after 920 cGy TBI (PMID 16105977,
[DOI](https://doi.org/10.1182/blood-2005-05-1937)). That is canine, in vivo, on the same
CXCR4/SDF-1 axis that `adherent_retention` stands for — but it mobilised normal CD34⁺
progenitors, not lymphoma, so the transfer is graded and the *magnitude* is swept, never
asserted.

It works on its target and then stops:

| off-rate multiplier | residual | dominant state |
|---|---|---|
| ×1 | 10.076 | `systemic:…+antigen_negative+**adherent**+plastic` |
| ×3 | 3.982 | `systemic:…+antigen_negative+plastic` |
| ×10 | 2.4835 | `systemic:…+antigen_negative+plastic` |
| ×30 | 2.121 | `systemic:…+antigen_negative+plastic` |
| ×100 | 2.0014 | `systemic:…+antigen_negative+plastic` |

The adherent trait leaves the dominant state — mobilisation does exactly what it should — but
the benefit **saturates at 5.03×**, because what it exposes is antigen-negative and the
systemic arms are the ones antigen loss defeats. Mobilisation adds no killing; its ceiling is
set by the arms already present.

**Window-limited CNS arms (intrathecal chemotherapy).** Intrathecal cytarabine plus
methotrexate resolved the clinical signs of meningeal and spinal-cord lymphoma in a dog within
24 hours, with 3.5 weeks asymptomatic before relapse (PMID 37732143, single case,
[DOI](https://doi.org/10.3389/fvets.2023.1209935)); repeat dosing is capped by toxicity —
cytarabine CRI in 26 dogs gave GI toxicity in 65.3%, grade III/IV in 19.2% (PMID 31769013,
[DOI](https://doi.org/10.1111/avj.12895)). Modelled with its own generator and explicit
windows, because report 078 showed that averaging an unopposed window away assumes the answer.

**It is worth 0.13%.** Across a 10-fold rate range and a 5-fold coverage range the residual
moves from 90.982 to 90.865 cells — because in this model the residual is not in the CNS. My
previous summary said the constraint had "moved to the CNS adherent compartment"; that holds
for the burden-coupled model's worst draws, where the *effector's reach* was limiting. Under
adverse flux rates the binding state is the five-trait **systemic** one. Correcting that is
the reason this report tested the CNS arm where CNS actually dominates, and found it does not.

## 6. Where this leaves the program

The question is now a single one, not ten:

> **Can an arm that is independent of antigen loss, fully retained against quiescence, fully
> retained in the adherent niche and able to reach the CNS be sustained at 0.175/day in a dog?**

The only mechanism class with even three of the four is the innate effector (NK/CIK), and
report 078 showed its pricing rests on an undeliverable effector-to-target ratio and on two
unmeasured quantities — dose count and in-vivo persistence. The oncolytic virus has antigen
independence and full CNS access but retains 0.30 against quiescence and is measured at
0.0255/day, **6.9× short** of the requirement even before the profile penalty.

**L4 stays OPEN.** Nothing here promotes a route.

## 7. Limitations

The enumeration fixes the rate and varies the profile, which is the point, but profiles are
binary there while real products are intermediate — hence the trade-off grid, whose cells are
2,000-draw pivots and are quoted for shape, not magnitude. The adverse corner is one draw,
chosen to make the five-trait state dominant. The mobilisation multiplier is swept, not
measured, and the transfer from CD34⁺ progenitors to adherent lymphoma is an inference, graded
and stated rather than silent. The intrathecal arm's *access* is supported by one canine case;
its rate is not, and is swept — a 3.5-week remission bounds durability, not rate. The
time-averaging used for transition modifiers is an approximation, and is not used for kill arms.

---

*According to PubMed.* Burroughs L, Mielcarek M, Little M-T, et al. Durable engraftment of
AMD3100-mobilized autologous and allogeneic peripheral-blood mononuclear cells in a canine
transplantation model. *Blood* 2005;106(12):4002–8. PMID 16105977.
[DOI](https://doi.org/10.1182/blood-2005-05-1937) · Lyseight FLS, Dupont COC, Cherubini GB.
Intrathecal chemotherapy for the management of lymphoblastic lymphoma in a 4-year-old dog: a
case report. *Front Vet Sci* 2023;10:1209935. PMID 37732143.
[DOI](https://doi.org/10.3389/fvets.2023.1209935) · Guillen A, Finotello R, Wynne P, et al.
Toxicity of cytarabine constant rate infusion in dogs with high-grade non-Hodgkin lymphoma
with bone marrow or central nervous system involvement. *Aust Vet J* 2020;98(3):69–78.
PMID 31769013. [DOI](https://doi.org/10.1111/avj.12895)
