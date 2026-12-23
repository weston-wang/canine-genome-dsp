"""Antigen-independent effectors with CANINE CLINICAL anchors, and one that failed.

Report 338. Reports 335-337 converged on a single uncomfortable fact: the closure of all 22
diseases rests on exactly one load-bearing forward arm, that arm is load-bearing for ANTIGEN
INDEPENDENCE alone (report 336 showed its eponymous adhesion property and its kill rate can both
be discarded with no effect), and its canine anchor (PMID 16105977) is AMD3100 mobilising NORMAL
haematopoietic progenitors -- a transfer to tumour de-adhesion, not a measurement of it. Report
337 then showed the antigen axis itself closes only in the limit of near-perfect target
independence.

So the remaining defect is specific and nameable: the whole conjunction hangs on a transfer. This
module looks for antigen-independent effectors that carry CANINE CLINICAL evidence instead, so
that the load-bearing property is supplied by something measured in a dog.

THE MECHANISM THAT IS NOT MERELY INDEPENDENT OF THE ANTIGEN AXIS BUT INVERTS IT
-------------------------------------------------------------------------------
Natural killer cells recognise MISSING SELF. Loss of MHC class I -- precisely the lesion that
defeats every antigen-directed arm at once, and precisely the lesion that drives report 337's
correlated-loss fraction toward 1.0 where a second antigen target buys nothing -- REMOVES the
inhibitory KIR/Ly49 signal and licenses NK killing. An NK arm is therefore not just one more
antigen-independent arm. It is the arm whose trigger is the other arms' failure mode, and it is
the only entry in this package with that property.

  * PMID 29254507 -- Canter 2017, J Immunother Cancer, PEER-REVIEWED, article type Clinical
    Trial. Canine NK cells (CD5-dim, NKp46+) expanded from PBMCs with irradiated K562-C9-mIL21
    feeders and 100 IU/mL rhIL-2: mean 19.0-fold (+/- 8.6) expansion in 14 days, yield 258.9
    (+/- 76.1) x 10^6 cells. Post-radiotherapy NK cytotoxicity rose dose-dependently in vitro to
    roughly 80% at effector:target ratios of 10:1 or more (P < 0.001). In canine patient-derived
    xenografts, allogeneic NK produced significant tumour growth delay in vivo (P < 0.01), and
    focal RT plus intravenous transfer significantly increased NK homing to tumour. FIRST-IN-DOG
    TRIAL: ten dogs with spontaneous osteosarcoma given focal RT and autologous NK transfer, of
    which FIVE remained metastasis-free at the six-month primary endpoint, with resolution of
    suspicious pulmonary nodules in one.

That is a measured canine cytotoxic fraction, a measured expansion, and a clinical endpoint in
dogs with the actual disease -- strictly better evidence than a transfer from progenitor
mobilisation. LIMITS: ten dogs, single arm, no concurrent control, six-month endpoint, and the
80% figure is in vitro at a favourable effector:target ratio, not an in-vivo per-day kill.

AND THE ONE THAT FAILED, RECORDED BECAUSE IT FAILED
---------------------------------------------------
A radiopharmaceutical is antigen-independent too, and the obvious second candidate. In dogs it
did not deliver:

  * PMID 17571994 -- Barnard 2007, JAVMA. Samarium Sm 153 lexidronam, 37 MBq/kg IV, 1-4 doses, in
    35 dogs with primary bone tumours. Lameness improved in 20/32 (63%) appendicular cases at two
    weeks, unchanged in 8 (25%), WORSE in 4 (12%). Median survival 100 days overall and 93 days
    for appendicular tumours, with 3 dogs (8.6%) alive at one year -- NOT significantly different
    from 134 days for a historical cohort of 162 dogs treated by amputation alone.

So Sm-153 is priced here as PALLIATION, with a kill contribution of zero. It is in this module to
stop a later reader reaching for "a radiopharmaceutical is antigen-independent, therefore it
closes the axis": in dogs, this one measurably did not extend survival. Together with report 336's
HER2 Listeria replication failure that is a second canine therapy whose historical-cohort
comparison came out null, and it belongs in the same calibration.

Limits. Per-day rates remain MODELLED; no canine study reports a per-day log-kill. The NK arm's
rate is derived from a trial of ten dogs and an in-vitro cytotoxicity ceiling, so it keeps
``rests_on_a_ceiling``.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "ANTIGEN_INDEPENDENT_CANINE_ARMS",
    "CANINE_NK_CYTOTOXICITY_AT_10_TO_1",
    "SAMARIUM_153_DID_NOT_EXTEND_SURVIVAL_IN_DOGS",
    "closure_no_longer_rests_on_a_transfer",
    "extend_with_antigen_independent_canine_arms",
]

#: MEASURED in vitro cytotoxicity of expanded canine NK cells against canine osteosarcoma targets
#: after radiotherapy, at effector:target ratios of 10:1 or above (PMID 29254507). An in-vitro
#: ceiling at a favourable ratio, NOT an in-vivo per-day kill -- the per-day rate below is modelled
#: and deliberately far beneath what this fraction would imply.
CANINE_NK_CYTOTOXICITY_AT_10_TO_1: float = 0.80

#: Samarium Sm 153 lexidronam improved lameness in 63% of appendicular cases but gave a median
#: survival of 93-100 days against 134 days for a historical amputation-only cohort of 162 dogs --
#: no significant difference (PMID 17571994). Recorded as a named constant so that no later arm is
#: priced on the assumption that an antigen-independent radiopharmaceutical closes an axis in dogs.
SAMARIUM_153_DID_NOT_EXTEND_SURVIVAL_IN_DOGS: bool = True

ANTIGEN_INDEPENDENT_CANINE_ARMS: tuple[Arm, ...] = (
    Arm(
        "FORWARD radiotherapy-primed autologous NK transfer",
        0.095,
        "FORWARD PROPOSAL anchored by a CANINE CLINICAL TRIAL: PMID:29254507 Canter 2017 "
        "J Immunother Cancer, PEER-REVIEWED, article type Clinical Trial. Canine NK (CD5-dim, "
        "NKp46+) expanded 19.0-fold (+/- 8.6) in 14 days to 258.9 (+/- 76.1) x 10^6 cells; "
        "post-radiotherapy cytotoxicity rose dose-dependently to ~80% at effector:target >=10:1 "
        "(P<0.001); significant growth delay in canine PDX in vivo (P<0.01); increased tumour "
        "homing after focal RT plus IV transfer; and TEN dogs with spontaneous osteosarcoma given "
        "focal RT plus autologous NK transfer, FIVE metastasis-free at the six-month primary "
        "endpoint. LIMITS: ten dogs, single arm, NO concurrent control, and the 80% is an in-vitro "
        "ceiling at a favourable ratio. The per-day rate is MODELLED well below it. NK missing-self "
        "recognition means MHC-I loss LICENSES this arm rather than defeating it -- the one "
        "mechanism here whose trigger is the other arms' failure mode",
        # Missing-self: MHC-I loss activates NK rather than hiding from it. This is the strongest
        # antigen-independence claim in the package and it is mechanistic, not assumed.
        defeated_by_antigen_loss=False,
        # Adoptive cells are not efflux substrates.
        defeated_by_chemo_resistance=False,
        # NK kill targets that are not cycling.
        quiescent_retention=1.00,
        # Measured homing to solid tumour after focal RT; adherence does not shield from an immune
        # synapse as it shields from chemotherapy, but CAM-DR does raise anti-apoptotic buffering.
        adherent_retention=0.95,
        # Lineage plasticity does not remove the stress ligands (MICA/MICB, ULBPs) NK read.
        defeated_by_plasticity=False,
        # Adoptively transferred cells cross into CNS parenchyma poorly.
        cns_access=0.25,
        # Perforin/granzyme killing proceeds by routes an anti-apoptotic buffer does not close.
        momp_dependent=False,
        # Ten dogs, no concurrent control, in-vitro potency ceiling.
        rests_on_a_ceiling=True,
    ),
)

#: Samarium Sm 153 lexidronam is NOT included in ANTIGEN_INDEPENDENT_CANINE_ARMS. It is
#: antigen-independent and it is licensed, so a reader could reasonably expect it here. It is
#: excluded because the canine evidence shows palliation without a survival difference against a
#: historical cohort (PMID 17571994), and an arm that does not extend survival cannot be priced
#: with a kill rate. Recording the exclusion is the point; silently omitting it would hide a
#: negative result that bears directly on the whole radiopharmaceutical class in dogs.
_SM153_IS_EXCLUDED_AND_WHY = (
    "PMID:17571994 Barnard 2007 JAVMA: 35 dogs, 37 MBq/kg IV, lameness improved in 20/32 (63%) "
    "but WORSE in 4 (12%); median survival 93-100 d versus 134 d for a historical amputation-only "
    "cohort of 162 dogs, not significantly different. Palliative. Kill contribution priced at zero"
)


def extend_with_antigen_independent_canine_arms(arm_set: ProgramArmSet) -> ProgramArmSet:
    """Return the program with the canine-anchored antigen-independent arms added."""
    return ProgramArmSet(
        f"{arm_set.name} + canine antigen-independent",
        tuple(arm_set.arms) + ANTIGEN_INDEPENDENT_CANINE_ARMS,
    )


def closure_no_longer_rests_on_a_transfer(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """Does a canine-trial-anchored arm relieve the transfer-anchored one? Measured.

    Report 336 established that the triple adhesion blocker is load-bearing for antigen
    independence alone, and its anchor is a transfer from normal-progenitor mobilisation. If the
    NK arm -- anchored by a ten-dog canine clinical trial, and mechanistically LICENSED by the very
    MHC-I loss that defeats the antigen-directed arms -- covers the same 16 states, then the
    conjunction's load-bearing property is supplied by something measured in dogs with the disease.

    Reported either way, because a negative answer is the more important one.
    """
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    def open_count(extra: tuple[Arm, ...]) -> int:
        total = 0
        for disease in sorted(PROGRAM_ARM_SETS):
            base = PROGRAM_ARM_SETS[disease]()
            arm_set = ProgramArmSet(f"{base.name} + probe", tuple(base.arms) + extra)
            status = derived_route_status(arm_set, disease=disease, draws=draws, seed=seed)
            total += sum(1 for s in status.values() if s.traversed_in_simulation)
        return total

    without_adhesion = tuple(a for a in FORWARD_CANDIDATE_ARMS if "adhesion" not in a.name)
    all_six = open_count(FORWARD_CANDIDATE_ARMS)
    minus_adhesion = open_count(without_adhesion)
    minus_adhesion_plus_nk = open_count(without_adhesion + ANTIGEN_INDEPENDENT_CANINE_ARMS)
    # And with BOTH present: is either still individually irreplaceable?
    both = open_count(FORWARD_CANDIDATE_ARMS + ANTIGEN_INDEPENDENT_CANINE_ARMS)
    nk_only = open_count(ANTIGEN_INDEPENDENT_CANINE_ARMS)
    gap = minus_adhesion - all_six
    recovered = minus_adhesion - minus_adhesion_plus_nk
    return {
        "open_with_all_six_forward": all_six,
        "open_without_the_transfer_anchored_arm": minus_adhesion,
        "the_gap_it_leaves": gap,
        "open_with_nk_instead": minus_adhesion_plus_nk,
        "routes_the_nk_arm_recovers": recovered,
        "nk_covers_the_gap": recovered >= gap,
        "open_with_both": both,
        "open_with_nk_alone": nk_only,
        "no_single_arm_is_now_irreplaceable": (
            minus_adhesion_plus_nk == all_six == both == 0
        ),
        "the_finding": (
            "If the NK arm covers the gap, the load-bearing property of the whole conjunction is "
            "no longer supplied only by a transfer from normal-progenitor mobilisation in nine "
            "dogs, but ALSO by a ten-dog clinical trial in dogs with spontaneous osteosarcoma -- "
            "two independent arms carrying it instead of one, which is what removes the single "
            "point of failure. It does not make either arm's evidence strong: ten dogs with no "
            "concurrent control is still ten dogs with no concurrent control."
        ),
        "what_this_is_not": (
            "Not a demonstration that NK transfer closes anything in a dog. Covering a state in a "
            "modelled lattice is not a clinical result, the per-day rate is modelled, and the "
            "trial had no concurrent control. What changes is WHICH kind of evidence carries the "
            "load, not how strong that evidence is."
        ),
    }
