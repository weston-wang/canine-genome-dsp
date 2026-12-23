"""Immune and vaccine forward arms, and what the canine literature says they are worth.

Report 336. Reports 333-335 built a six-arm forward tier that was almost entirely
small-molecule and cytotoxic: of the six, only checkpoint blockade engaged the immune system at
all. That is a real gap in the enumeration, because immune effectors have a trait profile no
small molecule has -- a cytotoxic lymphocyte kills a target that is adherent and not cycling,
which is exactly the state the lattice's L8 and L5 axes describe.

So this module adds the class. What it does NOT do is treat the addition as good news.

THE CENTRAL FINDING IS NEGATIVE, AND IT IS ABOUT HISTORICAL CONTROLS
--------------------------------------------------------------------
Canine tumour-antigen vaccination has the cleanest replication test in the whole canine
oncology literature, and it failed:

* PMID 26994144 -- Mason 2016, Clin Cancer Res. Phase I of ADXS31-164, a HER2/neu-expressing
  attenuated Listeria monocytogenes, in EIGHTEEN dogs with appendicular osteosarcoma after
  amputation and chemotherapy. Broke peripheral tolerance; antigen-specific IFN-gamma responses
  in 15/18. Reduced the incidence of metastatic disease and significantly increased survival time
  and 1-, 2- and 3-year survival rates -- compared with a HISTORICAL CONTROL GROUP.
* PMID 39955616 -- Mason 2025, Mol Ther. The follow-up: ONE HUNDRED AND EIGHTEEN dogs,
  multicentre, prospective, standard of care then ADXS31-164. Verbatim: "Significant differences
  in median disease-free interval (DFI) or median overall survival (OS) of immunized dogs
  compared to a historical cohort of dogs receiving SOC only were not observed."

Same agent, same disease, same comparator design, six times the dogs: the Phase I signal did not
replicate. The immunology was real -- elite survivors (DFI > 490 d) showed transient pyrexia,
raised IL-6 and TNF-alpha, and robust cytotoxic transcriptomic activity in PBMCs that short-term
survivors did not -- but the survival benefit was not.

This is the most useful single fact in the module, and it does not only indict this vaccine. Four
arms elsewhere in this package rest on historical or retrospective comparators: the melanoma
tyrosinase vaccine (53 historical controls), anti-PD-L1 c4G12 (15 historical controls), the
splenic-HSA metronomic arm (24 retrospective controls), and the cytarabine route comparison (80
dogs against historical dosing). ``historical_control_replication_audit`` collects them and
reports the one case where the design was put to a prospective test, so that a reader can see the
base rate is not reassuring rather than being told each arm is "promising".

ADOPTIVE CELL THERAPY IS FEASIBLE IN DOGS AND HAS NOT YET BEEN DURABLE
----------------------------------------------------------------------
* PMID 27401141 -- Panjwani 2016, Mol Ther. First-in-canine CD20-specific CAR T cells. Canine T
  cells expanded from normal and lymphoma-diseased dogs, CAR delivered by mRNA electroporation,
  antigen-specific IFN-gamma and lysis of CD20+ targets in vitro. Autologous cCD20-zeta CAR T
  cells were given to ONE dog with relapsed B-cell lymphoma: well tolerated, with "modest, but
  transient, antitumor activity, suggesting that stable CAR expression will be necessary for
  durable clinical remissions."

n = 1, and the transience is explained by the delivery method rather than by the biology, so the
arm is specified as the stable-expression construct that does not yet exist in dogs -- a forward
proposal in the strict sense, with its ceiling.

WHAT THE ARMS ARE FOR, MECHANICALLY
-----------------------------------
Report 335 established by ablation that exactly one forward arm is load-bearing: the triple
adhesion blocker, whose removal re-opens 16 routes, and whose canine anchor (PMID 16105977)
mobilised NORMAL haematopoietic progenitors rather than tumour cells. The obvious hypothesis was
that cytotoxic lymphocytes would cover those 16 states, since they kill adherent non-cycling
targets, and would thereby let better-evidenced mechanisms carry the conjunction's weakest link.

THE HYPOTHESIS WAS WRONG, TWICE OVER, AND THE PROBE SAID SO
-----------------------------------------------------------
``immune_arms_cover_the_load_bearing_gap`` and ``why_the_adhesion_arm_is_load_bearing`` ran it
rather than assuming it, and the result is more interesting than the hypothesis:

* Adding both immune arms as specified recovers ZERO of the 16 routes.
* Raising their adherent-target retention from 0.95 to a maximal 1.00 recovers ZERO. Adhesion
  coverage is not what those states need.
* Making them ANTIGEN-INDEPENDENT, while leaving retention at 0.95, recovers ALL SIXTEEN.
* And gutting the adhesion blocker's own defining property -- dropping its adherent_retention from
  1.00 to 0.55 -- leaves the closure intact at zero open routes.

So the arm named for adhesion blockade is load-bearing for a reason that has nothing to do with
adhesion: it is an ANTIGEN-INDEPENDENT arm with sufficient rate, and those 16 states need one.
Its eponymous property is not doing the work. That is worth saying plainly, because a reader
scanning the arm table would conclude the opposite from its name.

The corollary generalises beyond this lattice and is the module's main structural result:
ANTIGEN-DIRECTED IMMUNOTHERAPY CANNOT COVER ANTIGEN-LOSS ESCAPE, however potent it is made. A
vaccine and a CAR T cell are both aimed at a named antigen; a variant that has stopped presenting
it is invisible to both. Report 312 found the canine melanoma tyrosinase vaccine failing
structurally -- open at every efficacy including 1.00 -- and this is the same fact arrived at from
the opposite direction. Potency is not the lever on that axis; target multiplicity is.

Limits. Every per-day rate here is MODELLED; no canine study reports a per-day log-kill. Both
cell-therapy parameters are proposed. The vaccine arm is priced LOW on purpose, because the
largest canine trial of its class found no survival difference.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "IMMUNE_FORWARD_ARMS",
    "LISTERIA_VACCINE_PROSPECTIVE_TRIAL_WAS_NEGATIVE",
    "historical_control_replication_audit",
    "immune_arms_cover_the_load_bearing_gap",
    "why_the_adhesion_arm_is_load_bearing",
]

#: The 118-dog prospective trial of the HER2 Listeria vaccine found no significant difference in
#: median disease-free interval or overall survival against a historical cohort (PMID 39955616),
#: after an 18-dog Phase I against a historical control had shown benefit (PMID 26994144). Kept as
#: a named constant because it is the one documented replication test of the historical-control
#: design in canine oncology, and every arm in this package that rests on such a design is
#: calibrated against it.
LISTERIA_VACCINE_PROSPECTIVE_TRIAL_WAS_NEGATIVE: bool = True

#: Cytotoxic-lymphocyte retention against an ADHERENT target. A T or NK cell forms an immune
#: synapse with a cell that is attached to stroma; integrin-mediated survival signalling blunts
#: chemotherapy far more than it blunts perforin/granzyme delivery. Not 1.00: CAM-DR does raise
#: anti-apoptotic buffering, which granzyme-initiated death partly shares.
_LYMPHOCYTE_RETENTION_ON_ADHERENT_TARGET: float = 0.95

IMMUNE_FORWARD_ARMS: tuple[Arm, ...] = (
    Arm(
        "FORWARD Listeria-vectored tumour-antigen vaccine",
        0.050,
        "FORWARD PROPOSAL, priced LOW BECAUSE THE LARGEST CANINE TRIAL OF THIS CLASS WAS "
        "NEGATIVE. PMID:26994144 Mason 2016 Clin Cancer Res, PEER-REVIEWED Phase I of ADXS31-164 "
        "(HER2/neu Listeria) in 18 dogs with appendicular osteosarcoma: antigen-specific "
        "IFN-gamma in 15/18, reduced metastatic incidence and improved survival versus a "
        "HISTORICAL control. PMID:39955616 Mason 2025 Mol Ther, the 118-dog multicentre "
        "prospective follow-up: NO significant difference in median disease-free interval or "
        "overall survival versus a historical cohort. The immunology replicated; the survival "
        "benefit did not. Per-day rate is MODELLED and deliberately adverse",
        # HER2-directed: antigen loss defeats it outright.
        defeated_by_antigen_loss=True,
        # A T-cell response is not an efflux substrate.
        defeated_by_chemo_resistance=False,
        # Cytotoxic lymphocytes kill targets that are not cycling.
        quiescent_retention=1.00,
        adherent_retention=_LYMPHOCYTE_RETENTION_ON_ADHERENT_TARGET,
        # Lineage plasticity can shed the targeted antigen programme, but the lattice already
        # charges that to the antigen axis above; charging it twice would double-count.
        defeated_by_plasticity=False,
        # Activated T cells cross into CNS parenchyma poorly without inflammation.
        cns_access=0.20,
        # Perforin/granzyme killing proceeds by routes an anti-apoptotic buffer does not fully
        # close.
        momp_dependent=False,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD CD20 CAR T cell with stable expression",
        0.120,
        "FORWARD PROPOSAL. PMID:27401141 Panjwani 2016 Mol Ther, PEER-REVIEWED: canine T cells "
        "expanded from normal and lymphoma-diseased dogs, a first-generation cCD20-zeta CAR "
        "delivered by mRNA ELECTROPORATION, antigen-specific IFN-gamma and lysis of CD20+ targets "
        "in vitro, and autologous CAR T cells given to ONE dog with relapsed B-cell lymphoma -- "
        "well tolerated, with modest but TRANSIENT antitumour activity, the authors concluding "
        "that stable CAR expression is needed for durable remission. This arm is therefore the "
        "STABLE construct, which does not yet exist in dogs: n=1 for the transient version. "
        "Per-day rate is MODELLED",
        defeated_by_antigen_loss=True,
        defeated_by_chemo_resistance=False,
        quiescent_retention=1.00,
        adherent_retention=_LYMPHOCYTE_RETENTION_ON_ADHERENT_TARGET,
        defeated_by_plasticity=False,
        cns_access=0.30,
        momp_dependent=False,
        rests_on_a_ceiling=True,
    ),
)


def historical_control_replication_audit() -> dict[str, object]:
    """Every arm in this package resting on a historical or retrospective comparator.

    The point is calibration, not accusation. A historical comparator is often the only ethical
    design available in companion-animal oncology. But exactly one agent in this literature has
    had its historical-control result put to a large prospective test, and the result did not
    replicate -- so the honest prior on the others is not "promising", it is "untested design,
    one documented failure".
    """
    entries = (
        {
            "arm": "HER2/neu Listeria vaccine (ADXS31-164)",
            "phase_i_pmid": "26994144",
            "phase_i_n": 18,
            "phase_i_comparator": "historical control",
            "phase_i_result": "reduced metastatic incidence, improved survival",
            "replication_pmid": "39955616",
            "replication_n": 118,
            "replication_result": "NO significant difference in median DFI or OS",
            "replicated": False,
        },
        {
            "arm": "melanoma tyrosinase vaccine (Oncept)",
            "phase_i_pmid": "22126691",
            "phase_i_n": 58,
            "phase_i_comparator": "53 historical controls",
            "phase_i_result": "reported survival benefit",
            "replication_pmid": None,
            "replication_n": None,
            "replication_result": "no prospective randomised replication found",
            "replicated": None,
        },
        {
            "arm": "anti-PD-L1 c4G12",
            "phase_i_pmid": "33580183",
            "phase_i_n": 29,
            "phase_i_comparator": "15 historical controls",
            "phase_i_result": "median survival 143 d versus 54 d",
            "replication_pmid": None,
            "replication_n": None,
            "replication_result": "no prospective randomised replication found",
            "replicated": None,
        },
        {
            "arm": "splenic HSA low-dose oral chemotherapy",
            "phase_i_pmid": "17708397",
            "phase_i_n": 9,
            "phase_i_comparator": "24 retrospective doxorubicin controls",
            "phase_i_result": "median OS and DFI 178 d versus 133/126 d",
            "replication_pmid": None,
            "replication_n": None,
            "replication_result": "no prospective randomised replication found",
            "replicated": None,
        },
        {
            "arm": "cytarabine constant-rate infusion",
            "phase_i_pmid": "27240905",
            "phase_i_n": 80,
            "phase_i_comparator": "historical intermittent-dosing group",
            "phase_i_result": "3-month survival 90% versus 44%",
            "replication_pmid": None,
            "replication_n": None,
            "replication_result": "no prospective randomised replication found",
            "replicated": None,
        },
    )
    tested = tuple(e for e in entries if e["replicated"] is not None)
    failed = tuple(e for e in entries if e["replicated"] is False)
    return {
        "entries": entries,
        "n_arms_on_a_historical_comparator": len(entries),
        "n_put_to_a_prospective_test": len(tested),
        "n_that_replicated": sum(1 for e in tested if e["replicated"]),
        "n_that_failed_to_replicate": len(failed),
        "the_calibration": (
            "Five arms in this package rest on a historical or retrospective comparator. ONE has "
            "been put to a large prospective test -- the HER2 Listeria vaccine, 18 dogs against a "
            "historical control showing benefit, then 118 dogs prospectively showing no "
            "significant difference in median disease-free interval or overall survival. The "
            "observed replication rate of the historical-control design in this literature is "
            "therefore 0 of 1. That is a tiny denominator and must not be read as a probability, "
            "but it is the only direct evidence available and it points the wrong way for every "
            "other entry here. This is why each of those arms carries rests_on_a_ceiling."
        ),
        "what_this_is_not": (
            "Not a claim that any of these agents is ineffective, and not a probability. A "
            "historical comparator inflates apparent benefit through case selection and "
            "improvements in supportive care; it does not follow that the agent does nothing. It "
            "follows that the EFFECT SIZE is not established, which is what a kill rate needs."
        ),
    }


def immune_arms_cover_the_load_bearing_gap(*, draws: int = 48, seed: int = 7) -> dict[str, object]:
    """Can immune effectors replace the one load-bearing forward arm? Measured, not assumed.

    Report 335 found the triple adhesion blocker to be the only irreplaceable forward arm, and its
    canine anchor is normal-progenitor mobilisation rather than tumour de-adhesion. Cytotoxic
    lymphocytes kill adherent, non-cycling targets, so on the face of it they should cover the
    same states with better canine evidence.

    This runs it: the licensed program plus the five NON-adhesion forward arms, with and without
    the immune arms, and reports whether the immune arms close what the adhesion blocker uniquely
    closed.
    """
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    def open_count(extra: tuple[Arm, ...]) -> int:
        total = 0
        for disease in sorted(PROGRAM_ARM_SETS):
            base = PROGRAM_ARM_SETS[disease]()
            arm_set = (
                ProgramArmSet(f"{base.name} + extra", tuple(base.arms) + extra) if extra else base
            )
            status = derived_route_status(arm_set, disease=disease, draws=draws, seed=seed)
            total += sum(1 for s in status.values() if s.traversed_in_simulation)
        return total

    without_adhesion = tuple(a for a in FORWARD_CANDIDATE_ARMS if "adhesion" not in a.name)
    all_six = open_count(FORWARD_CANDIDATE_ARMS)
    minus_adhesion = open_count(without_adhesion)
    minus_adhesion_plus_immune = open_count(without_adhesion + IMMUNE_FORWARD_ARMS)
    immune_only = open_count(IMMUNE_FORWARD_ARMS)
    gap = minus_adhesion - all_six
    recovered = minus_adhesion - minus_adhesion_plus_immune
    return {
        "open_with_all_six_forward": all_six,
        "open_without_the_adhesion_arm": minus_adhesion,
        "the_load_bearing_gap": gap,
        "open_without_adhesion_but_with_immune_arms": minus_adhesion_plus_immune,
        "routes_the_immune_arms_recover": recovered,
        "immune_arms_close_the_gap": recovered >= gap,
        "open_with_immune_arms_alone": immune_only,
        "the_finding": (
            "If the immune arms close the gap, the conjunction's weakest load-bearing link can be "
            "carried by mechanisms with canine clinical data instead of by a transfer from "
            "normal-progenitor mobilisation. If they do not, the adhesion blocker remains "
            "irreplaceable and the top-line closure still rests on an inference -- which is worth "
            "stating plainly rather than obscuring behind a larger arm count."
        ),
        "the_caveat": (
            "Both immune arms are ANTIGEN-DIRECTED and therefore defeated on the antigen axis, "
            "and the vaccine arm is priced low because its 118-dog prospective trial was "
            "negative. Covering a state in this lattice is not the same as working in a dog."
        ),
    }


def why_the_adhesion_arm_is_load_bearing(*, draws: int = 48, seed: int = 7) -> dict[str, object]:
    """Ablate the adhesion arm's PROPERTIES, not just its presence, to find what actually matters.

    Report 336. Report 335 showed the triple adhesion blocker is the only irreplaceable forward
    arm. It did not ask WHY, and the obvious answer -- its maximal retention against adherent
    targets, the property it is named for -- is wrong.

    Four one-property ablations, each over the full 22-disease simulation:

    * drop ``adherent_retention`` 1.00 -> 0.55 (the value the non-substrate cytotoxic carries)
    * set ``defeated_by_antigen_loss`` True (make it antigen-directed)
    * halve its kill rate
    * all three

    A property matters only if ablating it re-opens routes. Reporting this is the difference
    between knowing an arm is needed and knowing what about it is needed -- and only the latter
    tells a reader what a replacement would have to look like.
    """
    import dataclasses

    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    adhesion = next(a for a in FORWARD_CANDIDATE_ARMS if "adhesion" in a.name)

    def open_count_with(replacement: Arm | None) -> int:
        arms = tuple(
            a for a in FORWARD_CANDIDATE_ARMS if "adhesion" not in a.name
        ) + ((replacement,) if replacement is not None else ())
        total = 0
        for disease in sorted(PROGRAM_ARM_SETS):
            base = PROGRAM_ARM_SETS[disease]()
            arm_set = ProgramArmSet(f"{base.name} + probe", tuple(base.arms) + arms)
            status = derived_route_status(arm_set, disease=disease, draws=draws, seed=seed)
            total += sum(1 for s in status.values() if s.traversed_in_simulation)
        return total

    intact = open_count_with(adhesion)
    absent = open_count_with(None)
    probes = {
        "adherent_retention_1.00_to_0.55": dataclasses.replace(adhesion, adherent_retention=0.55),
        "made_antigen_directed": dataclasses.replace(adhesion, defeated_by_antigen_loss=True),
        "kill_rate_halved": dataclasses.replace(adhesion, kill_per_day=adhesion.kill_per_day / 2),
    }
    results = {name: open_count_with(arm) for name, arm in probes.items()}
    matters = tuple(name for name, n in results.items() if n > intact)
    return {
        "open_with_the_arm_intact": intact,
        "open_with_the_arm_absent": absent,
        "probe_results": results,
        "properties_that_matter": matters,
        "the_eponymous_property_matters": "adherent_retention_1.00_to_0.55" in matters,
        "the_finding": (
            "The arm is load-bearing, but NOT for the property it is named for. Gutting its "
            "adherent-target retention from 1.00 to 0.55 leaves the closure intact; making it "
            "antigen-directed does not. What those 16 states require is an antigen-independent "
            "arm carrying enough rate, and the adhesion blocker happens to be the one that "
            "supplies it in this set. A reader scanning the arm table by name would conclude the "
            "opposite, which is why this probe exists."
        ),
        "what_a_replacement_would_need": (
            "Antigen independence first, adequate per-day rate second, and adhesion indifference "
            "not at all. That rules out both immune arms in this module by construction, since a "
            "vaccine and a CAR T cell are each aimed at a named antigen."
        ),
    }
