# 009 — Drawing-board pass on the sanctuary / distant-reservoir route (L6): two-compartment model

**Status:** completed (model upgrade + research check; the route stays OPEN, now quantified).
**Scope:** L6 "distant metastatic reservoir / sanctuary" — pulmonary micrometastasis in OSA,
haematogenous spread in HSA, the CNS behind the blood-brain barrier in lymphoma/glioma.
**Directive:** for each open route — different combination, higher-fidelity model, new research,
everything possible, at the bar.

## 1. Research check

The L6 metastasis literature was already swept per disease (reports 006/007 and the ledgers):
OSA has eVim vaccine, oncolytic VSV-IFNβ-NIS, inhaled IL-15 (adjuvant inferior / macroscopic 1 CR
of 10), and losartan+toceranib; HSA has eBAT (non-replicated), NK missing-self, eVim; the CNS
sanctuary has the lymphoma branch's trafficking-effector argument. This pass added targeted 2024–26
canine queries (PubMed) for **trafficking cellular effectors against metastasis** (NK, CAR-T,
adoptive transfer): the only new canine hit is the inhaled-IL-15 macroscopic-lung study already in
the OSA ledger (Luker 2025, PMID 41041167); **no canine CAR-T or adoptive-transfer solid-tumour
outcome study** was found. So the "different combination" for L6 remains a trafficking effector that
reaches the compartment regardless of drug penetration — and in dogs that effector is not yet
established at the bar. L6 stays OPEN; the upgrade is to make *why* quantitative.

## 2. Model upgrade: single-compartment margin → two-compartment sanctuary model

`src/canine_onc/escape/sanctuary.py` ports the two branches' sanctuary arithmetic (the HS branch's
`access_shortfall` 9.35×/2.89× brain-site numbers; the lymphoma branch's two-compartment CNS model)
into a reusable, tested primitive. An effector reaches the sanctuary at a fraction `phi ∈ (0,1]` of
its systemic kill:

- a **penetration-limited** small molecule: `delivered = phi · systemic`, `phi < 1`;
- a **trafficking** immune effector that homes to the compartment: `phi = 1` *by construction* —
  the one thing dose escalation structurally cannot buy (the lymphoma branch's CNS mechanism).

Closure needs `delivered > bar`. `access_shortfall = bar / delivered` is the fold-short (`>1` ⇒ OPEN).
This is the same decision discipline as `margin.py`, lifted to two compartments so the deciding
quantity (the shortfall) is explicit rather than hidden inside a one-compartment kill.

## 3. Honesty guards (tested) and verdict

`sanctuary_closure(...)` returns OPEN — never CLOSED — when (a) the reach `phi` is not measured in
dogs (both branches labelled their penetration sweeps *illustrative, not measured*, so an illustrative
`phi` cannot license closure), (b) there is no bar-meeting sanctuary kill, or (c) the delivered kill
is short of the bar (it names the fold-short). CLOSED requires a measured reach — e.g. a trafficking
effector shown to reach and be retained in the compartment at bar — with bar-meeting kill. Two tests
lock this, including the arithmetic that a 10%-penetration agent is 1.8× short while a measured
trafficking `phi=1` clears it (`test_access_shortfall_*`, `test_sanctuary_closure_*`).

**Verdict:** L6 stays **OPEN** across diseases. No obtainable canine systemic agent delivers a
bar-meeting kill to the pulmonary/haematogenous/CNS compartment, and the trafficking effectors that
would close it *by construction* (CAR-T/NK) have no canine reach-at-bar measurement. The model makes
the openness rigorous and reproduces the branches' own numbers — **agreement in method**, while the
grade stays OPEN exactly where the branches' penetration inputs were labelled illustrative (the
documented discrepancy in report 007 §7: this platform will not close on an illustrative reach).

## 4. Reproduce

`PYTHONPATH=src pytest tests/test_onc_escape.py -q` (46 passed). Canine metastasis PMIDs are in the
per-disease ledgers and reports 006/007; the trafficking-effector search added no new canine closure.
