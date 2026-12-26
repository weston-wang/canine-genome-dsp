# Report 046 — Construct valency closes the last corner, unconditionally

**Status:** computationally_predicted. The founder arithmetic is a rigorous model; the construct
it requires does not exist. **Not** a clinical recommendation.

Report 045 left one surviving corner: presenting burden above ~1.5e11 cells **and** radiation
delivering under ~1.06 logs of added depth. Reports 044 and 045 both tried to close it with more
**potency** or more **depth**. This report closes it a third way, which is neither — by making
the escape require more independent events.

## 1. The arithmetic

Report 042's two-step Luria–Delbrück count generalises:

`founders(k) = N · Πμᵢ · ln(N)^k / k!`

Each added specificity multiplies the pool by about `μ·ln(N)/k` — **2.8e-5** at μ=1e-6, N=1e12.
That is not incremental. Verified against report 042 exactly at k=2 (381.737 both ways) and
against the single-locus mean at k=1.

| valency | founders at 1e12 burden | pivot burden | founders at 3e13 ceiling | status |
|---|---|---|---|---|
| 1 | 2.76e6 | 7.4e5 | 9.31e7 | OPEN |
| 2 (tandem CD19/CD20) | **38.17** | 3.4e10 | 1444 | OPEN |
| **3 (trivalent)** | **3.52e-4** | **1.41e15** | **0.0149** | **CLOSED** |
| 4 | 2.43e-9 | 5.61e19 | 1.16e-7 | CLOSED |

## 2. Why this is a closure and not another pivot

Every previous closure was contingent — it held above a kill rate or above a depth, and the
measured evidence straddled the threshold. **This pivot lies outside the physically achievable
range.** A trivalent construct's founder pool does not reach one cell until the burden exceeds
**1.41e15 cells**, and a 30 kg dog holds on the order of **3e13** nucleated cells in total: a
1e15-cell tumour would outweigh the animal. At the physical ceiling itself the pool is
**0.0149 cells**.

So the condition is met at every burden a dog can present with, not merely at the ones inside
some confidence interval. The contrast with the bivalent case is the whole point: *its* pivot
(3.4e10 cells) sits **below** the clinically observed presenting range of 1e10–1e12.

Monte Carlo over the antigen-loss rate, decided at the **physical ceiling** by unanimity:

- valency 2 → **ROBUSTLY_OPEN, 0/2002**
- valency 3 → **ROBUSTLY_CLOSED, 2002/2002**

Stress bound: valency 3 tolerates μ up to **4.06e-6**, four times the top of the established
range.

## 3. The link to report 043's gate

Report 043 concluded that the entire conjunction closes iff the dual-antigen-negative
chemo-resistant founder pool is empty, with a gating pivot at μ = 2.955e-7. A trivalent
construct is equivalent to a bivalent rate of **μ_eq = 3.035e-9** — **97× below that gate.**
The reparameterisation is exact by construction and tested as such.

## 4. The simulation, at 1024 draws

All runs take the **conservative, sub-bar (0.0255/day)** oncolytic reading — the pessimistic one.

| program | duration | result |
|---|---|---|
| trivalent + oncolytic + radiotherapy | 365 d | **ERADICATED_IN_ALL, 1024/1024 × 4 seeds** (worst 0.199) |
| trivalent + oncolytic, **no radiotherapy** | 420 d | **ERADICATED_IN_ALL, 1024/1024 × 3 seeds** |
| trivalent + oncolytic, no radiotherapy | 450 d | ERADICATED_IN_ALL, 1024/1024 × 3 seeds |
| trivalent + oncolytic, no radiotherapy | 365 d | PARAMETER_SENSITIVE (worst residual 1.677 cells) |

Radiation benefit is sampled across its full published 95% CI envelope, including draws of
near-zero benefit. The per-route readout at 450 d returns **CLOSED-BY-SIMULATION on all ten
routes** — under the sub-bar oncolytic reading, with no radiotherapy.

The 365 d no-radiation row is kept deliberately: its worst residual is **1.677 cells**, i.e. the
closure is genuinely marginal there, and reporting only the 420 d row would hide how close the
threshold is.

## 5. Two ledgers, kept apart

The **obtainable-program ledger is unchanged and remains governing: 2 CLOSED / 8 PARTIAL /
0 OPEN, NOT DURABLE.** Its grades describe therapy a dog can receive today, and a regression test
now pins all three tuples so nothing in reports 044–046 can promote an obtainable route.

`designed_program_route_basis()` states the grounds for each of the ten routes under the designed
trivalent program. It is deliberately **not** a `ClosureLedger`: presenting it as one would
conflate two different claims, which is the error reports 043 and 044 each declined to make.

What separates this from an open route is the *nature* of the gap. `evidence.py` is explicit that
"not demonstrated in dogs" is not itself a gap. The missing item is an **engineering step** — a
third specificity on an existing construct platform — not a missing measurement and not an unknown
mechanism. Caninized anti-CD20 is established (PMID:38662527) and the CD19/CD20 tandem is the
construct reports 041–045 priced. **No trivalent canine construct has been reported.**

## 6. The load-bearing assumption, named

The whole closure rests on **independence across the targeted loci**, and each failure mode has a
different remedy:

| failure mode | effect | remedy |
|---|---|---|
| shared regulator silencing several surface genes | collapses k-step → one-step | target genes under distinct regulatory control |
| deletion spanning two targeted loci | two events become one — **not hypothetical**: canine CD20 loss is observed as absent exons 4–5 (PMID:32002286) | target different chromosomes |
| non-genetic lineage plasticity | no founder count applies at all | **not fixed by valency**; this is why L10 is tracked separately |

If independence fails completely, the construct behaves as monovalent and the closure reverts to
the rate and depth arguments of reports 044–045. **Valency is additive insurance, never a
replacement for the orthogonal arms.**

## 7. Falsification

Sequence the antigen loci in dogs relapsing after a **bivalent** construct. Independent per-locus
losses support the k-step count; a shared regulator or a spanning deletion collapses it toward
monovalent. This is a sequencing question on samples a bivalent trial would generate anyway — no
separate study is needed.

## Limits carried forward

- **No trivalent canine construct exists.** Everything here is conditional on building one.
- The 3e13 physical ceiling is a **derived order-of-magnitude bound** (~1e9 nucleated cells/g over
  ~3e4 g), not a measurement; it is used only as a ceiling.
- Independence across loci is assumed and is the single load-bearing assumption.
- Valency closes the **antigen axis only**. It says nothing about chemo-resistance, and the
  dual-trait state still needs the orthogonal arms of reports 044–045 to have non-zero kill.
- Every limit of reports 044 and 045 stands: glioma-to-lymphoma disease transfer for the
  oncolytic, 2/7 responder denominator, retrospective non-randomised radiotherapy evidence, and
  no toxicity model anywhere in the simulation.
