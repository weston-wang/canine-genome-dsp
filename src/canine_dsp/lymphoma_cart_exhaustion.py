"""How much CAR-T kill survives immune exhaustion: a modelled estimate in place of the 0-to-1 ignorance prior (section M.40).

Section M.39 found this to be the one unknown that decides whether either lymph-node programme closes, and swept it uniformly
over 0 to 1 because nothing placed it. That was a failure of rule 14 (name the measurable proxy and search for THAT), not an
absence of data. The proxy is: SPECIFIC LYSIS OF PD-L1-HIGH TARGET CELLS DIVIDED BY SPECIFIC LYSIS OF PD-L1-LOW TARGET CELLS
BY THE SAME CAR-T PRODUCT, at matched effector:target ratio. That has been measured.

MEASUREMENTS (all human unless marked; PubMed):
  M1  Rupp 2017, Sci Rep 7:737, doi 10.1038/s41598-017-00462-8 (PMID 28389661). Anti-CD19 4-1BBzeta CAR-T (the same
      costimulatory design as the catalogue's constructs) against CD19+ K562 with and without transduced PD-L1, 18-hour
      killing assay: PD-L1+ targets showed a 10-40% REDUCTION in specific lysis across donors and E:T ratios. So an
      UNARMOURED CAR keeps 0.60-0.90 of its kill against PD-L1-high cells. Degranulation (CD107a) fell ~15%, i.e. 0.85 kept.
      CRISPR disruption of PD-1 raised killing of the PD-L1+ targets again (p=0.03 at E:T 2:1) and cleared PD-L1+ xenografts
      in 6/6 mice against 1/6 for the unedited product. That in vivo contrast is a MARGIN result, not a kill-fraction result:
      it is what a 10-40% de-rating does to an outcome when the margin is thin, which is exactly the quantity this model
      computes, so it must not be read as "kill kept = 0".
  M2  Cherkassky 2016, J Clin Invest 126:3130, doi 10.1172/JCI83092 (PMID 27454297). PD-1 blockade by antibody, by shRNA and
      by a dominant-negative receptor each RESTORED effector function of CD28 CAR-T; 4-1BB CAR-T held function longer without
      any armour. Direction only, no ratio: it fixes the SIGN of the armour effect (armoured >= unarmoured), not its size.
  M3  Liu 2021, Clin Cancer Res 27:473, doi 10.1158/1078-0432.CCR-20-1457 (PMID 33028589). The armoured construct itself, in
      patients: CD19 CAR-T carrying a PD-1/CD28 chimeric switch receptor, phase Ib, 17 adults, ENROLLED FOR PD-L1-POSITIVE
      disease: ORR 58.8%, CR 41.2%. Plain CD19 CAR-T in UNSELECTED relapsed/refractory large B-cell lymphoma gives ORR 52-83%
      and CR 40-58% (the trials the catalogue's 0.35/day kill is calibrated on). The armoured product in the WORST subgroup
      therefore performs inside the range of the plain product in the whole population, i.e. an outcome-level ratio of about 1.
  M4  DOG. Maekawa 2017, Sci Rep 7:8951, doi 10.1038/s41598-017-09444-2 (PMID 28827658). c4G12, a canine-chimerised anti-PD-L1
      antibody: enhanced cytokine production and proliferation of dog PBMC in vitro, and objective responses in 1/7 oral
      melanoma and 1/2 undifferentiated sarcoma. The PD-1/PD-L1 brake and its release both operate in the dog.
  M5  DOG, the live caveat. Goodman 2026, Mol Ther 34:2276, doi 10.1016/j.ymthe.2025.12.010 (PMID 41376156). First-in-canine
      anti-CD20 CAR-T with CANINE 4-1BB-CD3zeta: CD20-negative outgrowth, no persistence, no B-cell depletion. The same CAR
      with HUMAN 4-1BB-CD3zeta killed better and expanded CD8 cells more, in repeat-kill assays and a canine B-cell leukaemia
      xenograft, through FcepsilonRgammaI / Syk-NF-kB signalling. So the dog-specific risk in the record is PERSISTENCE AND
      SIGNALLING DESIGN, not a bigger PD-L1 brake.

TRANSFER TO THE DOG, stated (rule 15). Transferred property: the RATIO of kill against PD-L1-high to PD-L1-low targets, not any
absolute kill rate and not the other species' binding or dose. What differs: species of the T cell and of PD-L1. What that does
to the ratio: the canine PD-1/PD-L1 pair is functional and blockable (M4), and the canine failure mode on record is persistence
rather than checkpoint drag (M5), so there is no argument that the brake is HARDER in dogs; the honest direction is "no worse
than human, possibly less relevant". The ratio is therefore transferred as a FLOOR, taking the worst human value (0.60).

PRIOR USED (replacing uniform 0 to 1):
  armoured construct   triangular on [0.60, 1.00], mode 0.85. Floor = worst measured retention by an UNARMOURED CAR (M1), which
                       an armour can only improve on (M2). Mode 0.85 = the degranulation figure in M1 and the outcome parity of
                       M3. Ceiling 1.0 by definition.
  unarmoured construct triangular on [0.60, 0.90], mode 0.75: M1 read directly, with no armour credit.
Both are above the closure thresholds of section M.39 across their whole range, so under this prior the armour is no longer
load-bearing for closure; it buys margin, not the verdict.
"""

from __future__ import annotations

ARMOURED = (0.60, 0.85, 1.00)
UNARMOURED = (0.60, 0.75, 0.90)
#: Lowest value any measurement supports; used as the pessimistic point estimate.
FLOOR = 0.60

FORWARD_PATHS = {
    "human 4-1BB-CD3zeta signalling domain in the canine CAR": {
        "tier": "NEAR-FUTURE (built and tested in dogs and in a canine xenograft)",
        "evidence": "Goodman 2026, doi 10.1016/j.ymthe.2025.12.010: hBBzeta canine CAR-T out-killed cBBzeta in repeat-kill "
                    "assays and in a canine B-cell leukaemia xenograft, via FcepsilonRgammaI/Syk-NF-kB.",
        "what it changes": "Raises kill and persistence of the canine construct. Addresses the failure actually observed in "
                           "the first-in-dog trial, which was persistence, not the PD-L1 brake.",
    },
    "canine anti-PD-L1 antibody (c4G12) given with the CAR-T": {
        "tier": "EXISTS TODAY in dogs (pilot clinical study, not licensed)",
        "evidence": "Maekawa 2017, doi 10.1038/s41598-017-09444-2: canine-chimerised anti-PD-L1; dog PBMC activation in "
                    "vitro; objective responses 1/7 oral melanoma, 1/2 sarcoma.",
        "what it changes": "Removes the PD-1/PD-L1 component of the brake from OUTSIDE the CAR, so it does not depend on the "
                           "construct's armour. Partial: the exhaustion escape also covers regulatory cells and TGF-beta, "
                           "which this does not touch, and the dog response rate (2/9) is modest.",
    },
    "CRISPR disruption of PD-1 in the CAR-T product": {
        "tier": "NEAR-FUTURE (human cells, in vitro and xenograft; canine editing not shown)",
        "evidence": "Rupp 2017, doi 10.1038/s41598-017-00462-8: Cas9 RNP editing with lentiviral transduction; restored "
                    "killing of PD-L1+ targets and cleared PD-L1+ xenografts 6/6 against 1/6.",
        "what it changes": "Same effect as the switch receptor by a different route, so it is a SECOND way to reach the "
                           "armoured prior if the switch receptor cannot be built for the dog.",
    },
}


def triangular_mean(p=ARMOURED) -> float:
    return round(sum(p) / 3.0, 4)
