# Milestone 003 — Canine cancer registry: common and uncommon

Status: **completed** (breadth layer) · Date: 2026-12-15

This milestone delivers the mission's comprehensive epidemiological/molecular
review (§2, §12) as a machine-readable, validated **registry** covering common
*and* uncommon naturally-occurring canine cancers — not prose alone. It is the
*breadth* layer; the *depth* (network-backed combination modelling) exists for
lymphoma (Milestone 002) and is the template other cancers are promoted to.

## 1. Coverage (22 cancers)

Loaded and validated from `CANCER_CATALOG.json` via `canine_onc.cancers`
(`canine-onc cancers`).

**Common (8):** multicentric lymphoma; cutaneous mast cell tumour;
hemangiosarcoma; appendicular osteosarcoma; mammary carcinoma; oral/mucosal
melanoma; soft-tissue sarcoma; urothelial (transitional cell) carcinoma.

**Uncommon (14):** histiocytic sarcoma; multiple myeloma/plasmacytoma;
leukemia (lymphoid & myeloid); apocrine-gland anal-sac adenocarcinoma;
insulinoma; thyroid carcinoma; transmissible venereal tumour (CTVT); nasal
carcinoma; primary pulmonary carcinoma; hepatocellular carcinoma;
gastric/intestinal carcinoma; pheochromocytoma; CNS glioma & meningioma;
oral squamous cell carcinoma.

Each profile carries: subtypes (histology/grade/behaviour), recurrent
alterations with **per-fact provenance + evidence level**, driver pathways, a
standard-of-care record (agents + modalities), candidate targeted therapies, and
references.

## 2. Molecular distinctiveness captured (not homogenised)

The mission forbids treating a diagnostic category as biologically uniform. The
registry encodes canine-specific drivers, several of which differ sharply from
human homologues:

- **Urothelial carcinoma — BRAF V595E (~70–85%)**, the homolog of human V600E
  (PMID 34502061): a hallmark canine driver and liquid-biopsy marker.
- **Histiocytic sarcoma — recurrent PTPN11 → MAPK** (PMID 28929581), on a strong
  Bernese/Flat-coated genetic background; CDKN2A loss.
- **CTVT — LINE-1 insertion upstream of MYC** (PMID 24458646): a *transmissible
  clonal allograft*, biologically unlike a per-dog neoplasm; vincristine-curable.
- **Oral melanoma — BRAF rarely mutated** (contrast to human cutaneous), so human
  BRAF-inhibitor translation is explicitly *not* assumed; NRAS/PTEN/MDM2 instead.
- **Lymphoma — TRAF3/POT1/TP53/MYC (CFA13 trisomy)** (PMID 26377837).

Evidence levels are honest: `experimental` claims (lymphoma, urothelial,
histiocytic, CTVT) cite PMIDs (enforced by a test); the rest are tagged
`consensus`; the pheochromocytoma SDH-axis driver is tagged `inferred` from human
orthology and the validator requires it to say so.

## 3. Therapy-coverage audit (PASS)

`canine-onc cancers` cross-checks every drug named in each cancer's standard-of-
care and candidate-targeted list against `THERAPY_CATALOG.json`:
**64/64 named drug slots resolve.** The therapy catalog was extended from 11 to
**19 agents** with real ChEMBL IDs (masitinib CHEMBL1908391, imatinib CHEMBL941,
carboplatin CHEMBL1351, cisplatin CHEMBL11359, piroxicam CHEMBL527, vinblastine
CHEMBL159, melphalan CHEMBL852, hydroxyurea CHEMBL467), each with mechanism,
molecular targets, species-evidence tier, and toxicity classes.

## 4. How this wires into the platform

- The combination engine (`canine_onc.combination`) is cancer-agnostic: given a
  cancer's drug set + an interaction network + pathway membership it produces a
  Pareto ranking. Lymphoma already has the network (`druggable_network`); other
  cancers currently carry curated knowledge + a resolved drug set, and are
  promoted to full engine runs as their networks/datasets are built.
- The registry's `driver_pathways` and `candidate_targeted_therapies` are the
  seeds for those per-cancer networks.

## 5. Acceptance criteria

- [x] Common cancers (all 8 mission-named) present and validated.
- [x] Uncommon cancers (≥10; 14 delivered) present and validated.
- [x] Every recurrent alteration has provenance; experimental claims cite PMIDs.
- [x] Standard of care recorded for every cancer.
- [x] 100% therapy-coverage audit against THERAPY_CATALOG.
- [ ] Per-cancer interaction networks + dataset ingestion (promotes each cancer
      from breadth to depth) — tracked in ROADMAP Phase 7.

## 6. Honest limitations

Most non-lymphoma drivers are `consensus`-level, not canine-cohort statistics;
frequencies are order-of-magnitude. The registry is curated knowledge, not a
substitute for per-cancer molecular datasets. No combination hypothesis for any
cancer here is biologically validated (VALIDATION.md).

## 7. References

PMID 26377837 (lymphoma), 23783577 (DLBCL NF-κB), 34502061 (urothelial BRAF),
28929581 (histiocytic sarcoma PTPN11), 24458646 (CTVT genome); veterinary
oncology consensus (ACVIM/AAHA) for standard-of-care and subtype structure.
