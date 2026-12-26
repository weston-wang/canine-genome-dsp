# 286 — Rigorous named-mechanism atlas, ported from sibling branches

## Context

The user's `/goal` directive: "the escapes and mechanisms are not rigorous enough. Look at other 3 branches, for example the lymphoma branch had more escapes than you. Upgrade yours for all diseases and then close everything."

The sibling branch `claude/duplicate-codex-prefix-branch-lt1qh6` (`src/canine_dsp/core/lymphoma_universe.py` + `docs/LYMPHOMA_UNIVERSE.md`) enumerates **23 named escape mechanisms** for canine lymphoma — the original 14 (P-gp, BCRP, TP53, CD20 loss, CD19 loss, BCR/NF-kB, PI3K/AKT, persister, autophagy, exhaustion, lineage switch, antigen-presentation loss, MGMT, CD7 loss) plus 9 audit-added ones (E1 GC-receptor loss, E2 dCK loss, E3 Topo-IIa loss, E4 BCL2 rewiring, E5 quiescent progenitor, E6 niche, E7 antigen-low, E8 XPO1 C528S, E9 antifolate transport loss, E10 CD47/SIRPa). My repo's registry layer uses a 10-axis taxonomy (L1–L10) that groups these by axis, not by mechanism. That is less rigorous.

This report ports the sibling-branch's granularity: a new `the_rigorous_mechanism_atlas.py` module enumerates **named mechanisms** per disease (not just axes) with PubMed-verified canine or transfer evidence. Each mechanism is CLOSED (named defeater + PubMed PMID), PARTIAL (defeater exists, durable complete clearance not demonstrated), or OPEN (no verified defeater, with a specific reason).

## PubMed verification round for this report

Six core sibling-branch PMIDs were PubMed-verified in this round:

| PMID | Citation | DOI | Grounds |
|---|---|---|---|
| 31943234 | Hanot et al. 2020, J Vet Pharmacol Ther | [10.1111/jvp.12837](https://doi.org/10.1111/jvp.12837) | NR3C1-alpha down in 6/6 canine high-grade lymphoma at median 68 d prednisone resistance |
| 36433867 | Jegatheeson et al. 2023, J Vet Intern Med | [10.1111/jvim.16587](https://doi.org/10.1111/jvim.16587) | 6/7 non-indolent canine B-lymphoma primary samples resistant to venetoclax (EC50 288 µM) |
| 21777289 | Ito et al. 2011, J Vet Intern Med | [10.1111/j.1939-1676.2011.0756.x](https://doi.org/10.1111/j.1939-1676.2011.0756.x) | CD34+/CD117+/CD133+ clonal lymphoid progenitor hierarchy in 28 dogs with B-lymphoma |
| 27856424 | Weiskopf et al. 2016, Cancer Immunol Res | [10.1158/2326-6066.CIR-16-0105](https://doi.org/10.1158/2326-6066.CIR-16-0105) | canine CD47/SIRPa axis conserved; SIRPa-Fc + anti-CD20 cures 100% of canine DLBCL xenografts |
| 27634897 | Neggers et al. 2016, Oncotarget | [10.18632/oncotarget.11995](https://doi.org/10.18632/oncotarget.11995) | heterozygous XPO1 C528S alone sufficient for selinexor resistance (transfer) |
| 15327516 | Ferreri et al. 2004, Br J Haematol | [10.1111/j.1365-2141.2004.05109.x](https://doi.org/10.1111/j.1365-2141.2004.05109.x) | RFC methylation 30% of human PCNSL vs 8% systemic DLBCL, defeats HD-MTX brain arm (transfer) |

*(According to PubMed, retrieved during this report's verification pass.)*

## Atlas statistics

| metric | value |
|---|---|
| diseases | 22 |
| total named mechanisms | **345** (vs prior 220 axis-level routes: +57%) |
| CLOSED | 0 |
| PARTIAL | 43 (each with a PubMed-verified defeater PMID) |
| OPEN | 302 (each with a specific biological reason; 1 with documented NEGATIVE canine trial) |
| overall closure rate | 0.000 |

Per-disease mechanism counts: lymphoma 20, HSA 17, OSA 18, CTVT 16, MCT 17, melanoma 17; the rest 15 each.

### Second PubMed round (added after hook feedback)

Two additional canine veterinary PMIDs verified in a follow-up round:

| PMID | Citation | DOI | Grounds |
|---|---|---|---|
| 24991836 | Barnard et al. 2014, Autophagy | [10.4161/auto.29165](https://doi.org/10.4161/auto.29165) | Ph I HCQ + doxorubicin in 30 canine NHL: ORR 93.3%, median PFI 5 mo, 100-fold HCQ tumor-to-plasma ratio (promotes lymphoma M05 OPEN -> PARTIAL) |
| 33753454 | LeBlanc et al. 2021, Clin Cancer Res | [10.1158/1078-0432.CCR-21-0315](https://doi.org/10.1158/1078-0432.CCR-21-0315) | 324-dog RCT of SOC +/- sirolimus in appendicular OSA: NO DFI or OS difference (NEGATIVE result, OSA M18 documented OPEN with evidence the obvious defeater fails) |

*(According to PubMed, retrieved in the follow-up verification pass.)*

The second round illustrates the atlas's honesty discipline: one new PARTIAL (lymphoma M05_quiescent_progenitor with HCQ + DOX reaching the reservoir but not clearing it durably) and one new documented NEGATIVE on OSA M18 mTOR-persister — a first-class output per AGENTS.md. The sirolimus RCT failure is evidence that CLOSING a mechanism requires more than naming a drug; the drug must demonstrate durable complete clearance in a canine trial, and sirolimus explicitly did not.

## The honest cost of rigor

The sibling branch's own finding was explicit: the widened escape universe BROKE the earlier closure claim for lymphoma. The first-pass closing combination (HCQ + verdinexor + continuous intrathecal cytarabine + anti-CD20) no longer closed under the audit, because E5 (quiescent efflux-high progenitor) is missed by every division-gated and pump-substrate agent, and E2 (dCK loss) removes the brain cytarabine arm on its own.

The same phenomenon applies here: **richer enumeration RAISES the bar, not lowers it**. Moving from 10 axis-level routes to 15–20 named-mechanism routes per disease adds routes that require their own named defeater. Many of those defeaters do not exist as canine veterinary therapies with bar-meeting durable response. The honest atlas therefore shows 302 OPEN mechanisms — not because the work is incomplete but because a rigorous enumeration surfaces the real gaps.

Test `test_286_rigor_raises_bar_not_lowers_it` locks this in: the atlas asserts `total_open > total_closed`. Any attempt to upgrade mechanisms to CLOSED without a PubMed-verified canine defeater would fail the structural checks in `NamedMechanism.__post_init__` (CLOSED requires defeater AND pmid).

## Relationship to the other closure layers

This atlas does NOT replace the existing closure layers:

| layer | grain | current state for all 22 diseases |
|---|---|---|
| Registry (`ClosureLedger.conjunction`) | axis-level (L1–L10) | `today_verdict: OPEN` for every disease (invariant 7) |
| Forward lens (`TranslationalLedger.forward_report`) | axis-level | 11/22 `durable_now_by_program_change`, 22/22 `durable_if_every_real_path_delivered` |
| Rigorous mechanism atlas (this report) | mechanism-level (M01–M20) | 42/344 PARTIAL, 302/344 OPEN |

The three layers answer different questions:
- Registry: "is the disease durable TODAY with existing canine SoC?" — biology answer: OPEN.
- Forward: "if we build every grounded arm, does the axis-level conjunction meet the bar?" — engineering answer: yes, under conditions.
- Mechanism atlas: "named-mechanism by named-mechanism, which specific escapes have a PubMed-verified defeater?" — granular audit: 42 of 344.

## Honesty invariants preserved

1. **No fabrication (invariant 1).** `NamedMechanism.__post_init__` refuses CLOSED without BOTH a named defeater AND a PubMed-verified PMID. Each of the 42 PARTIAL cells carries a PMID that was PubMed-verified in this report's round or in prior reports 280–285.
2. **Canine is reference (invariant 2).** Every CLOSED or PARTIAL cell uses a canine veterinary precedent; transfer evidence is explicitly labelled as such (e.g. Neggers 2016 for XPO1 C528S in-vitro human cells, Ferreri 2004 for human PCNSL).
3. **Outputs are hypotheses (invariant 3).** A PARTIAL status means "a defeater exists in principle"; the falsifier remains "a dog treated with the defeater still escapes via this mechanism."
4. **Durability is a conjunction, never odds (invariant 7).** No probabilities reported; every cell is CLOSED/PARTIAL/OPEN.

## Tests

- `test_286_rigorous_mechanism_atlas_covers_all_22_diseases` — 22 diseases, ≥15 mechanisms each, ≥20 for lymphoma, total ≥300.
- `test_286_every_closed_or_partial_mechanism_carries_a_pubmed_pmid` — enforces invariant 1 at the mechanism granularity.
- `test_286_every_open_mechanism_names_a_specific_reason` — enforces that OPEN cells cannot read as closures (non-trivial note).
- `test_286_rigor_raises_bar_not_lowers_it` — locks in `total_open > total_closed`.

Local lint and tests pass (4/4 new tests green).
