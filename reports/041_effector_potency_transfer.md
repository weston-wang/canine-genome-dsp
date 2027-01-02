# 041 — The three remaining open lymphoma routes are one number, not three

**Claim level:** computationally_predicted. **Answer: L4, L7 and L9 all move OPEN → PARTIAL on a
single transferred quantity, so no route in canine lymphoma is left OPEN — and the conjunction
still fails, because PARTIAL is not CLOSED.**

## The observation that collapses three routes into one

After report 040 the designed lymphoma program stood at 2 CLOSED / 5 PARTIAL / 3 OPEN, and each
of the three open routes carried its own requirement as though it needed its own experiment. It
does not. All three are decided by **the per-day kill an antigen-directed cellular effector
delivers in a dog**:

- **L4 by irrelevance.** An anti-apoptotic buffer blocks the *intrinsic* pathway at MOMP.
  Granzyme B cleaves caspase-3 and BID directly, and complement MAC is frankly lytic — neither
  requires the mitochondrial permeabilisation a BCL2-high cell resists. A BCL2-high clone is
  therefore **not shielded from this arm** the way it is from a BH3-mimetic. This is the same
  pattern the program already uses for L1 and L2: the escape mechanism is simply not in the
  arm's causal path.
- **L7 by mechanism independence.** The measured canine cross-resistance (187 dogs, PMID
  38961691) is cross-resistance to **chemotherapy** rescue — CCNU, L-asparaginase/prednisone,
  rabacfosadine. An antigen-directed effector shares no resistance mechanism with alkylators,
  enzyme depletion or antimetabolites. Applying that study to an effector arm would be
  transferring a **measured negative outside the mechanism it was measured in**, which is the
  mirror image of the error invariant 2 forbids.
- **L9 by raising the ceiling.** Report 036 asked for checkpoint relief of 0.818; report 035
  showed why that is hopeless (at 1.10× the bar the persistence needed for 3 logs is 11,344
  days, because the requirement scales as `(x−1)⁻²`). The tractable target was never the
  checkpoint — it is the ceiling.

## The transfer, and why it is admissible here but was refused in report 040

No canine CAR-T potency exists, so this transfer **fills a void**. It does not contradict the
one measured canine effector figure (caninized anti-CD20 mAb, 0.099/day, PMID 38662527), because
that is a different modality with a different mechanism — Fc-mediated ADCC/CDC versus
synapse-forming cytolysis — and `evidence.py` is explicit that *"a transfer bounds a quantity
(floor or ceiling), it never contradicts the native number for another compound."* The canine
CAR-T pilot is **consistent** with a potent effector (8/11 nodal responses, PMID 42969556), not
contrary to one.

Compare report 040's refusal: transferring nanomolar human venetoclax potency onto a **measured**
canine 288 µM B-cell mean would overwrite a contrary native number. *Extrapolate where there is
no data* and *overwrite data you dislike* remain different operations, and the boundary between
them is where this platform does its work.

Kill is read off depth and time, exactly as `delivery_calibration` does for CHOP:

```
k_gross = g + (CR depth in logs) · ln(10) / (time to CR in days)
```

| input | range | basis |
|---|---|---|
| CR depth | 2–4 logs | never measured in dogs; the same unknown report 037 named; swept |
| time to CR | 30–90 d | 90 d is where a 260-patient real-world CD19 CAR-T cohort reports assessment (day-90 CR 44% axi-cel / 35% tisa-cel, PMID 35850429); **30 d is an assumed restaging interval, not a cited figure** |

```
transferred kill  =  0.1412 – 0.3970 /day   =  1.57× – 4.41× the bar
measured canine effector (anti-CD20 mAb)    =  1.10× the bar
```

Human response **rates** are not transferred at all (ZUMA-1's ORR 83% / CR 58% of 108 patients,
PMID 31585984, is a statement about rate, not timing). Only the depth-over-time arithmetic moves.

## The thresholds, and the verdicts

| route | threshold | where the threshold comes from | construct quality needed (optimistic → pessimistic corner) | verdict |
|---|---|---|---|---|
| **L4** | **≥ 0.1980/day** | bar + 10% margin guard, divided by the **worst** transferred MOMP retention (0.50) | 0.499 → 1.403 | **PARTIAL** |
| **L9** | **≥ 0.1800/day** | read out of `immune_dynamics`: relief hits zero at `kmax = g + bar` | 0.453 → 1.275 | **PARTIAL** |
| **L7** | antigen retention in the tail | report 035 result C: `t_return = ln(1/f_neg)/g`, which contains **neither potency nor persistence** | not a potency condition | **PARTIAL** |

Two details worth flagging. First, L9's threshold is **derived from the model, not asserted**:
report 035's prose put the no-relief ceiling at "0.30/day", and the model puts it at
**0.180/day**. 0.30 is merely comfortably past it. Tying the threshold to the model rather than
to a sentence about the model is the difference between a number and a recollection.

Second, **L4's threshold is higher than L9's** — 0.198 vs 0.180 — because L4 is charged the
worst-case MOMP discount *and* the margin guard. Apoptosis resistance is the harder of the two,
which inverts how these routes were ranked before this report.

**Persistence**, from report 035's decaying-effector model: **28–449 days** to deliver 3 logs,
against **11,344 days** for the measured 1.10× effector. That is the entire value of raising the
ceiling — it converts an impossible persistence demand into a measurable one.

## Why nothing here closes, and why that is enforced in code

Human CD19 CAR-T products carry a decade of construct and manufacturing optimisation canine
constructs do not. The transferred potency therefore bounds a canine construct **from above**,
not below — so even a unanimous sweep would establish only *"this route closes if a canine
construct matches an optimised human product"*, which is a conditional, not a closure.

`EffectorTransfer.__post_init__` **raises** on a `CLOSED` status, and `_status_capped_at_partial`
maps `ROBUSTLY_CLOSED` to `PARTIAL`. The guard is in the type, not in a reviewer's attention —
the same lesson report 040 encoded in `_status_from_sweep` after the first run of that module
reproduced report 032's error.

## The program, before and after

```
designed program                2 CLOSED / 5 PARTIAL / 3 OPEN   NOT DURABLE   (open: L4, L7, L9)
+ cellular effector arm         2 CLOSED / 8 PARTIAL / 0 OPEN   NOT DURABLE   (open: none)
```

Reported as a **separate program**, not by editing the designed one. It is a separate program:
adding a cellular effector is a new arm, and keeping both on the record is the only way to see
what the arm buys.

**No route in canine lymphoma is left OPEN.** The conjunction still fails, and this is not a
technicality: a PARTIAL route is one where the bar is met under some conditions and not others,
and **a dog is not treated under "some conditions."**

What the three transfers cost is stated as plainly as what they bought: the program's remaining
openness has been **converted from "unmeasured" into "one measurement"**, not eliminated.

## The one measurement

A single canine dose-finding study of a tandem CD19/CD20 cellular effector, with a **log-burden**
readout rather than a palpation-based response category, reports all of it:

1. the delivered per-day kill, against **0.198/day** (L4) and **0.180/day** (L9);
2. the persistence, against **28–449 days**;
3. the antigen-negative fraction in the resistant tail, which sets L7's takeover time
   (`f_neg` 0.1 → 25.6 d, 0.01 → 51.2 d, 10⁻⁴ → 102.3 d).

The tandem CD19/CD20 design is the one that addresses (3) by construction — it kills canine
DLBCL expressing either antigen in vitro (PMID 42480604) — and bendamustine lymphodepletion is
the enabling step, tolerable in an 11-dog pilot (PMID 42969556). Both are canine; both are
pre-efficacy.

## Limitations

- **The potency transfer is a ceiling.** A canine construct may perform anywhere below the
  bracket floor, so 0.1412/day is **not** a floor on canine performance. Every verdict resting
  on it is capped at PARTIAL by construction.
- **The 30-day end of the time bracket is assumed**, not cited. Only the 90-day end is anchored.
- **CR depth in logs has never been measured in dogs** and is swept 2–4; this is the same unmet
  measurement report 037 identified, and it is now load-bearing for three routes instead of one.
- **The MOMP-retention range (0.50–1.00) is a class-level transfer** with no canine number. The
  sweeps use its pessimistic end, so it cannot be what carries a verdict — but it is an
  assumption.
- **Construct quality is not swept into the verdicts**, deliberately: it is reported as the
  dominant unknown with its pivots, so the thresholds stay thresholds on a measurable canine
  quantity rather than on a product of three assumptions.
- The chain is **two transfers deep** for L4 (potency × MOMP retention). Depth is the reason the
  status is capped, not a footnote to it.
- Nothing here is a clinical recommendation, and no dog has received this combination.

## What would falsify this

- A canine cellular-effector study reporting delivered kill **below 0.180/day** returns L4, L7
  and L9 to OPEN and refutes the whole of this report.
- A canine construct whose persistence is below **28 days** fails the 3-log requirement at every
  potency in the bracket.
- An antigen-negative fraction above ~10% in the resistant tail makes L7's takeover time shorter
  than any plausible treatment interval, and **no potency rescues it** — the takeover expression
  contains no potency term.
