# Milestone 004 — Escape-closure: durability as a decidable conjunction

Status: **completed** (method layer) · Date: 2026-12-15

This milestone imports the escape-closure rigour from the repository's
durable-response branches (`canine-hs-analysis-graft`, the method reference;
`duplicate-codex-prefix-branch-lt1qh6`, the lymphoma enumeration) into the
`canine_onc` combination-discovery platform, combined with the platform mission.
It makes the durability question **decidable** — a boolean conjunction over a
complete, externally-audited escape universe — rather than a probability.

## 1. What was built (`canine_onc.escape`)

| Module | Role |
|---|---|
| `evidence.py` | Evidence grading against the bar *real data OR a rigorous model*: `Grade` (MEASURED/TRANSFERRED/DERIVED/ASSUMED/CONTRADICTED), `Provenance` (source required; transfers must state direction), `Claim`. |
| `routes.py` | `EscapeRoute`, `RouteClosure` (CLOSED is impossible on sub-bar evidence — it raises), `ClosureLedger` (`is_closed()` = AND over routes; `conjunction()` emits the verdict), `forbid_odds()` guard. |
| `audit.py` | Independent audit: rebuilds the universe from an EXTERNAL taxonomy (Hanahan-2022 hallmarks + Holohan-2013/Vasan-2019 resistance axes) and diffs by axis → ALREADY_IN_LIST / SUBSUMED / NEW_GAP. |
| `standard_audit.py` | Grades claims; separates genuine gaps (bare ASSUMED/CONTRADICTED) from "not demonstrated in dogs". |
| `methodological.py` | The platform audits its OWN spurious-success hatches (leakage, circularity, baseline, synthetic-as-biology, metric-gaming, multiplicity, selection, overstatement, provenance) as a conjunction, each closed by an executable control or recorded OPEN. |
| `lymphoma_escapes.py` | The worked canine B-cell multicentric lymphoma universe (10 routes, one per taxonomy axis), graded for CHOP and a candidate anchored program. |
| `margin.py` | Derived kill-vs-bar margins: `GrowthBar` (provenance-carrying), Emax/Hill `KillModel`, and `margin_closure()` that decides CLOSED/PARTIAL/OPEN by the arithmetic and **refuses CLOSED on a non-positive margin** — closure decided by a number, not asserted. |
| `mct_escapes.py`, `urothelial_escapes.py`, `registry.py` | Two more worked cancers and a dispatch registry so any enumerated cancer is decided uniformly (others return an explicit "not enumerated", never silent/fabricated). |

## 2. Result — canine B-cell multicentric lymphoma

Run: `PYTHONPATH=src python -m canine_onc.cli escape --verbose`.

**CHOP** (cyclophosphamide, doxorubicin, vincristine, prednisolone): **OPEN**,
1/10 routes closed. Open: efflux (L1), NF-κB (L3), persister (L5), CNS (L6),
microenvironment (L8), immune (L9), metabolic (L10). Partial: TP53 (L4),
heterogeneity (L7).

**Candidate** (doxorubicin + caninized anti-CD20 + verdinexor): **OPEN**,
1/10 closed, but strictly fewer open routes than CHOP. Closes NF-κB (L3) via
XPO1 nuclear retention of IκB. Partials efflux (L1), TP53 (L4), heterogeneity
(L7), immune (L9, antibody Fc effector engagement). **Still open: CD20 antigen
loss (L2), persister (L5), CNS sanctuary (L6), microenvironment (L8), metabolic
(L10).**

**Honest headline (the negative result is the finding):** neither program closes
the conjunction. With obtainable agents the **CNS sanctuary is open at every
evidence grade** and the **drug-tolerant persister is not closed**, so a
decade-durable response is **not established** for an obtainable canine program.
The candidate is an improvement on CHOP, not a cure. This matches the lymphoma
branch's settled finding exactly; nothing was promoted.

## 2b. Generalisation — full catalogue scope (22/22, registry dispatch)

The method generalises across the **entire catalogue (22/22 cancers)**.
`canine_onc.escape.registry` decides every cancer in `CANCER_CATALOG`; a cancer
outside it returns an explicit "not enumerated" (never silent/fabricated). Ten are
worked in dedicated modules — lymphoma, mast cell tumour, urothelial carcinoma,
osteosarcoma, oral melanoma, hemangiosarcoma, mammary carcinoma, soft-tissue
sarcoma, histiocytic sarcoma and CTVT (the positive control) — and are detailed
below; the remaining twelve uncommon cancers are enumerated in
`uncommon_escapes.py` (summarised at the end of this section). Run e.g. `canine-onc
escape --cancer osteosarcoma --verbose` or `--cancer all`. Every non-CTVT verdict
is OPEN and PMID-grounded (or labelled consensus); every universe is complete
against the named external taxonomy.

**Mast cell tumour (MCT)** — best obtainable program (toceranib + vinblastine +
prednisolone): **OPEN**, 0/10 closed. The KIT route (L2) is a **MEASURED PARTIAL**
closure — toceranib (ORR ~37–43%, median duration ~12 wk; London 2009, *Clin
Cancer Res*, PMID 19470739) and masitinib (TTP 75→118 d, mutant-and-WT KIT; Hahn
2008, *JVIM*, PMID 18823406) are *canine-registered* yet partial and transient.
Downstream MAPK/PI3K bypass (L3), apoptosis (L4) and KIT-status heterogeneity (L7)
are PARTIAL; efflux, persister, visceral sanctuary, microenvironment, immune and
metabolic stay OPEN. **The point:** even the flagship canine targeted therapy does
not close the conjunction.

**Urothelial carcinoma (UC)** — established standard (piroxicam + vinblastine):
**OPEN**, 0/10 closed. The signature **BRAF V595E driver (L2) is OPEN** — present
in ~59% of UC (Aeschlimann 2024, *Vet Comp Oncol*, PMID 38659202) but with no
obtainable, canine-corroborated inhibitor (human BRAF inhibitors are not a
corroborated transfer, so the route is not promoted on human efficacy). Only the
COX-2 microenvironment (L8, piroxicam) and apoptosis (L4, vinblastine) are
PARTIAL. **The point:** the escape method surfaces that UC's defining, "druggable"
lesion is pharmacologically open *in dogs* — a decision-relevant comparative
hypothesis, not a reassurance.

**Osteosarcoma (OSA)** — amputation + adjuvant carboplatin: **OPEN**, 0/10 closed.
Carboplatin is a **MEASURED PARTIAL** (apoptosis) — MST ~279 d, 2-yr survival
11.3% (McMahon 2011, *JVIM*, PMID 21488959) — but the **pulmonary micrometastatic
reservoir (L6) is OPEN** (present at diagnosis, never cleared), and the
bone-microenvironment attempt (pamidronate) added no benefit (Kozicki 2015,
*Vet Comp Oncol*, PMID 23663234), so L8 is OPEN too.

**Oral melanoma** — surgery/RT + Oncept vaccine: **OPEN**, 0/10 closed. The immune
route (L9) is **PARTIAL and explicitly contested** — Oncept is USDA-licensed and
engages anti-tyrosinase immunity, but its survival benefit is mixed (Pellin 2022,
*Vet Sci*, PMID 36356074); the method refuses to promote a registered-but-contested
product to CLOSED. BRAF is rare in canine melanoma, so the target route (L2) is
OPEN for want of a recurrent druggable driver.

**Hemangiosarcoma (HSA)** — splenectomy + doxorubicin: **OPEN**, 0/10 closed.
Doxorubicin is a modest MEASURED PARTIAL; early haematogenous metastasis (L6) is
OPEN. Enumeration credits the HSA analysis on
`origin/claude/codex-branch-audit-clfeiz` (cited, not reproduced).

**Mammary carcinoma & soft-tissue sarcoma** — the two remaining *common* cancers,
both surgical-local-control diseases: **OPEN**, 0/10 closed. Each carries a single
consensus-sourced `DERIVED` PARTIAL for durable **local** control (STS L6, wide
excision ± radiotherapy of the tumour bed; mammary L8, ovariohysterectomy/early
excision on the hormonal axis), while every systemic route and the high-grade
distant-metastatic route stay OPEN. The thinness is the honest finding: these
diseases offer little for pharmacological escape-closure to close.

**Histiocytic sarcoma (HS)** — the escape-method-reference cancer (the method was
first worked here; ported from `origin/claude/canine-hs-analysis-graft`, cited not
reproduced): **OPEN**, 0/10 closed. Lomustine is the one MEASURED PARTIAL (ORR
~46%, MST ~106 d; Skorupski 2007, *JVIM*, PMID 17338159); every other route is OPEN.

**CTVT — the positive control.** Vincristine monotherapy achieves complete
remission in ~100% of immunocompetent dogs (Scarpelli 2010, *Vet J*,
PMID 19109042; extragenital/ocular Komnenou 2015, *Vet Rec*, PMID 25888603). The
method therefore **CLOSES 7/10 routes on MEASURED remission data** (two further
closures are `DERIVED` from that cure) and leaves 3 genuine PARTIALs — rare
P-gp vincristine resistance (L1), rare/immunocompromised-host metastasis (L6), and
MHC-low immune evasion in immunosuppressed hosts (L9). The verdict is still
honestly **OPEN** (durability is a conjunction; three routes are not closed), but
the closure fraction — **7/10 against 0–1/10** for the aggressive cancers — is the
decisive demonstration: the method is **not rigged to always return OPEN**. It
closes routes exactly when the biology, measured, supports closure, and the
residual PARTIALs are the literature's real rare-failure modes, graded not
fabricated.

All ten universes are **complete against the named external taxonomy**.

**Full catalogue scope — the remaining 12 uncommon cancers** are now enumerated
too (`canine_onc.escape.uncommon_escapes`), giving **22/22 `CANCER_CATALOG`
coverage**. Each is built from the same external-taxonomy axis skeleton (one route
per axis → complete by construction) and is honestly OPEN. Closures are grounded
two ways, never fabricated: (i) **PMID-verified MEASURED** — multiple myeloma
(melphalan/prednisolone, MST 540 d; Matus 1986, PMID 3721983), nasal carcinoma (RT
standard-of-care with high local recurrence, COX-2/firocoxib QoL-only; Cancedda
2015, PMID 25703137), and **hepatocellular carcinoma**, where curative-intent
liver lobectomy **CLOSES** the local tumour-bed route on measured data (no local
recurrence, MST >1460 d vs 270 d non-surgical; Liptak 2004, PMID 15521445) while
the verdict stays OPEN on the ~5 % metastatic minority; and (ii) **qualitative
veterinary-oncology consensus** local-control/medical closures for the rest, graded
`DERIVED` with a named `consensus:…` source and **no invented ORR/MST numbers**.
The HCC surgical near-cure and the chemoresponsive myeloma close more routes than
the uniformly-OPEN chemo-refractory carcinomas — the method grades the gradient
rather than flattening it, just as the CTVT positive control does.

## 3. Independent audit

The lymphoma universe is **complete against the named taxonomy** (all ten
Hallmarks/resistance axes covered) — stated with the explicit caveat that
completeness is only against *that* taxonomy, inviting a different one. A
deliberately incomplete single-axis ledger is tested to confirm the audit raises
the missing axes as NEW_GAPs, i.e. the audit can actually bite.

## 4. Methodological self-audit

The platform is itself **OPEN**: leakage (M1) and multiplicity (M6) controls are
named but unmet (no ML model and no emitted hypothesis tests in `canine_onc`
yet); baseline (M3) and selection (M7) are PARTIAL. Five hatches are closed by
passing in-repo controls (circularity, synthetic-naming, metric-gaming,
overstatement, provenance). The software does not claim to be clean.

## 5. Verification

- `tests/test_onc_escape.py`: 37 tests (incl. the uncommon-tier PMID-anchored closures, the full-catalogue coverage check, the kill-vs-bar margin decision,
  the "positive single-axis margin ≠ closed conjunction" check, the registry/
  aliases, taxonomy completeness across every worked cancer, the OPEN-but-
  grounded verdicts for the aggressive and surgical cancers, the HS reference, and
  the CTVT positive control — ≥7/10 CLOSED on bar-meeting evidence with ≥5 on
  MEASURED remission, verdict still OPEN). Full suite **153 passed, 2 skipped**.
  CI-scoped `ruff check src/canine_onc tests/test_onc_*.py`: clean.
- No fabrication: every grounded number is ported from the credited branches
  with its PMID; see `docs/CANINE_ONC_ESCAPE_STATUS.md` for the per-rule
  inventory and the lymphoma-route→source mapping.

## 6. Limitations / next

- The derived kill-vs-bar margin is now ported (`margin.py`): verdinexor's margin
  is recomputed here (+0.180/day vs the 0.090/day bar), not cited. Still partial —
  only kill rates the branch actually derived are ported (others would be ASSUMED
  without grounded IC50/exposure, so they are omitted, not invented); the full
  population-PK/IC50 catalogue is not reproduced.
- L8 (microenvironment) is honestly thin — OPEN, backed only by a
  "no-canine-data" note.
- Six cancers are worked (the systemically-aggressive common cancers: lymphoma,
  MCT, urothelial, osteosarcoma, oral melanoma, hemangiosarcoma); the other 16
  catalogued cancers (incl. the two predominantly-surgical common cancers, mammary
  and soft-tissue sarcoma) need their own grounded escape universes before any
  durability claim can be decided for them (data-gated drop-in via
  `canine_onc.escape.registry`).
- Drug-universe-vs-ATC-L01 audit (M7) and the leakage/multiplicity controls
  (M1/M6) are the open methodological requirements.
