# 038 — Consolidated: where every lymphoma escape route now stands

The goal was to close every open lymphoma route, building the simulation where no canine
measurement exists. This is the result of reports 035–037 taken together, with the honest
accounting of what closed, what did not, and exactly what would close the rest.

## Where the ten routes stand

| Route | Status | Basis |
|---|---|---|
| L1 efflux | **CLOSED** | irrelevance — PMEG-DP is trapped and charged; no substrate in the program |
| L2 CD20 loss | **CLOSED** | irrelevance — antigen loss confers no advantage on an antigen-independent backbone, at any magnitude |
| L8 niche | **CLOSED** | calibrated margin — delivered kill clears the shielding threshold at every admissible η |
| L3 NF-κB | PARTIAL | XPO1 IκB retention; needs suppression 0.50 (unit gain) – 0.92 (10× gain) |
| L6 CNS | PARTIAL | BBB-penetrant nitrosourea + prednisolone, censored canine survival at n=2; **closes iff CHOP reaches ≥4 logs of depth** |
| L7 subclone | PARTIAL | calibrated; never robustly closed at any η |
| L10 metabolic | PARTIAL | dual dependency; model and clinical record disagree on the exact pairing |
| L4 TP53-null | OPEN | candidate named: MOMP-level agents below the p53 programme |
| L5 persister | OPEN | candidate named: the cell-cycle-nonspecific nitrosourea arm |
| L9 immune | OPEN | candidate named: raise the ceiling, not the relief |

**Starting point: CHOP closed 1 of 10 and left 7 open.** The designed, calibrated program
closes 3, holds 4 conditionally, and leaves 3 open — **with a named mechanism and a number on
every single one**.

## The three closures, and what they do not mean

L1 and L2 close **by irrelevance**: those escapes are unavailable against a non-effluxable,
antigen-independent backbone at any magnitude. L8 closes **by calibrated margin**, and on a
better basis than report 036 gave it — there it rested on an unmeasured adherent fraction;
after calibration the delivered kill clears the threshold regardless of that fraction.

None of the three says the program controls disease. The conjunction does not hold, and a
boolean conjunction is the only answer this platform gives to a durability question.

## The four measurements that would settle the rest

Ranked by how many routes each settles:

1. **CHOP's remission depth in logs** — settles L6. Report 037 showed
   `depth = g·(PFS − T)/ln10`, which contains **no agent potency**, and MRD by ASO-PCR/NGS can
   read it directly (PMID 42847792). One number, already within reach of existing assays.
2. **The 18 per-dog venetoclax EC₅₀ values** — settles L4. They were collected and published
   only as a mean (~288 µM) and SD (~700 µM) (PMID 36433867). The mean is unreachable; the
   distribution admits a sensitive subset of 0–85.5% and nobody can tell which. This needs a
   supplementary table, not a trial.
3. **A nitrosourea's persister kill in dogs** — settles L5. The requirement is only
   **0.0284/day**, about a third of the growth bar.
4. **The adherent/stroma-contacted fraction of canine nodal lymphoma** — would have settled L8
   before calibration made it unnecessary; still the right measurement for other diseases.

## What could not be closed, and why that is the answer

**L7 is the binding route.** It requires a backbone delivering 0.300/day. An additive argument
across arms was the last remaining way to reach it, and report 037 calibrated that argument
against CHOP's own measured durability: in-vitro-derived rates overstate delivered kill
~4.4×, verdinexor delivers 0.062/day rather than 0.27/day, and **no combination of currently
priced canine agents reaches 0.300/day**. The calibration was built to settle the question
either way and it went against closure.

The remaining candidate for L7 is a reframing rather than a potency: MRD detects molecular
relapse 42–168 d before clinical disease, the clonal-coverage model is linear in burden, so a
tail caught 2–3 logs smaller needs correspondingly fewer logs of kill. That is the only framing
under which the measured cross-resistance (PMID 38961691, 187 dogs) is not immediately fatal —
because that study measured rescue at *clinical* relapse, the regime this candidate avoids. No
canine study has treated at molecular relapse, so the catchable fraction is unmeasured.

## The methodological record of this push

Three guards were added **because this work's own first runs failed them**:

- `MARGIN_GUARD` — caught L10 closing on a 0.6% margin from an unmeasured fraction.
- Closure-sweep/status agreement — caught a recurrence of report 032's PARTIAL-on-ROBUSTLY_OPEN
  error, in the very module written to avoid it.
- `candidate_mechanism` separated from `mechanism` — because "none" was conflating *no
  hypothesis* with *an identified mechanism of unmeasured magnitude*. The first is not yet a
  hypothesis; the second is a designed experiment. L5's ledgers said "none" for a route whose
  candidate was sitting in the same program.

## The bottom line

Four of ten routes are not closed, and no model I can build from current canine data closes
them without inventing a number. Each names its mechanism and its figure. That is a different
object from where this started: CHOP's ledger reported seven routes open with no requirement
attached to any of them.

Nothing here has been given to a dog. Nothing here is a clinical recommendation.
