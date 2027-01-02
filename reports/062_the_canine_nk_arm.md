# Report 062 — The canine NK arm: eligible, obtainable, and still not a closure

**Status:** the hole in report 061's taxonomy **filled with canine evidence**. Route stays OPEN.
**Module:** `canine_onc.escape.nk_effector_arm`

---

## 1. It passes both of L4's filters, and one repo result cannot touch it

NK killing runs through perforin and granzyme B, and **granzyme B cleaves caspase-3 directly** — it
does not route through the mitochondrial pore TP53 loss acts upstream of. Recognition is
**missing-self and non-MHC-restricted**, not aimed at one surface marker, so the CD20-negative
outgrowth that defeated the canine anti-CD20 CAR-T and forced report 051 to reject
complement-dependent cytotoxicity does not evade it.

Concretely: `cell_therapy.antigen_negative_takeover_days` is the result that kills **every** CAR arm
in this repository, and it **cannot be applied to an NK arm at all** — the antigen-negative
compartment it integrates over is not a compartment this effector is blind to.

## 2. The canine evidence

According to PubMed:

- **Razmara et al.**, *J Immunother Cancer* 12(4), 2024
  ([DOI](https://doi.org/10.1136/jitc-2023-007963)) — **first-in-dog clinical trials** of
  PBMC-expanded NK cells in dogs with melanoma and osteosarcoma, autologous and allogeneic, **no
  serious adverse events**. So the arm is *obtainable in dogs* on evidence, not licensure — report
  052's criterion.
- **He et al.**, *BMC Vet Res* 22(1), 2026 ([DOI](https://doi.org/10.1186/s12917-026-05343-9)) —
  expanded canine NK cells with upregulated perforin, granzyme B and NKp46; killing **72.00% ± 2.02
  at 20:1** and **98.00% ± 0.42 at 40:1** against K562, D17 and CMT1211, with 5.01% ± 0.04 against
  normal cells at 40:1.
- **Conti et al.**, *Vet J* 319:106787, 2026 ([DOI](https://doi.org/10.1016/j.tvjl.2026.106787)) —
  canine cytokine-induced killer cells, explicitly **non-MHC-restricted**, killing 61.5% of canine
  melanoma targets at 10:1.

**None reports the assay duration**, without which a percentage is not a rate. So the duration is
swept across the methodological range an assay can occupy — 1 to 24 hours — rather than guessed.

| ratio | 1 h | 4 h | 24 h |
|---|---|---|---|
| NK 40:1 (98%) | 93.9 /day | 23.5 /day | 3.91 /day |
| NK 20:1 (72%) | 30.6 /day | 7.64 /day | **1.27 /day** |
| CIK 10:1 (61.5%) | 22.9 /day | 5.73 /day | 0.96 /day |

**Potency is not the binding constraint and never was** — 14× the bar at the *least* favourable
reading.

## 3. Why it still does not close L4 — and why I refused my own sweep

`cell_therapy` exists because potency never was the question. `logs_delivered` is a log **budget**;
L4 requires a **sustained** rate. A budget buys depth and the tumour then regrows at `g` — report
035's decaying-effector result and report 039's last-cell argument. So the arm counts only under
repeat dosing, and the quantity that matters is the canine NK **persistence half-life**, which none
of the three studies reports.

Swept over `cell_therapy`'s 1–1000 day range at 21-day dosing, the result came back
**ROBUSTLY_CLOSED, 2002/2002**. I am not taking it:

> The requirement is a persistence half-life of **0.695 days — 16.7 hours** — which sits **below**
> the sweep's 1-day floor. Every sample clears it because of the interval's lower bound, not
> because of evidence. That bound is `PERSISTENCE_SWEEP_DAYS`'s convention — "transient infusion to
> lifelong graft" — not a canine measurement. **A sweep cannot test a bound it inherits.**

That is report 058's asymmetry a **third** time: the worst corner decides, and here it lies outside
the swept interval. Reporting the requirement directly says what the sweep cannot — how *little*
persistence the arm needs (0.23 d at weekly dosing, 0.93 d at 28-day).

And the counter-mechanism comes from the source that supplies the potency: **He et al.'s own
metabolomics identifies tryptophan metabolism as a mechanism of canine NK functional inhibition in
tumour interaction.** Repeat dosing recovering the same per-cycle budget is contradicted by that
paper, not merely unaddressed by it.

## 4. Verdict

**L4 stays OPEN.** What changed is the *reason*: no longer "no such arm exists", but "this arm's
persistence is unmeasured, a log budget is not a sustained rate, and its own source reports a
mechanism that would erode repeat dosing."

This is the closest any arm has come. The requirement is now a single modest, cheap, testable
number — **a canine NK persistence half-life ≥ 0.695 days under 21-day dosing** — in an arm already
shown administrable to dogs without serious adverse events.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
