"""The agents, each tiered, each wired to the escapes that take its kill away.

WHAT A POTENCY IN HERE IS, AND WHAT IT IS NOT

Nobody has measured a per-drug kill per day in a dog with this disease. What HAS been measured is
which regimens clear it and in what share of dogs, and those three numbers are in the ledger as the
calibration target (`cr_rate_chop_lymphoid`, `cr_rate_vincristine_prednisone`,
`cr_rate_dox_cytarabine_aml`). So potency here is a MULTIPLE OF THE GROWTH BAR drawn from a swept
prior, and it is deliberately the SAME prior for most agents. That is not laziness: it is the
honest state of the evidence, and it puts the discriminating information where the evidence
actually is --

  * which strata an agent works in (only one agent in this catalogue is split by canine data),
  * which compartments it reaches (an absent access figure RAISES rather than defaulting),
  * which escapes take its kill away,
  * and whether its own trial in this disease showed it clearing or failing to clear.

Three agents carry a different potency key, and each difference is a measurement:
  * the glucocorticoid and the alkylator get `kill_multiple_below_the_bar`, because each was given
    ALONE to dogs with this disease and produced no complete remission -- a measured negative,
  * BCL2 blockade gets `bcl2_blockade_multiple_t_lineage` and has NO ENTRY AT ALL for the
    B-lineage stratum, because canine cells of this disease split that way in culture.

TIERS (repository rule 13). EXISTS_TODAY is licensed, off-label or in dog trials. NEAR_FUTURE needs
clinical-stage evidence of the modality in humans or dogs, a stated path to the dog, and a derived
or transferred dose. THEORETICAL never counts towards closure. A class is excluded only for a
stated scientific reason and never for the absence of canine data -- `EXCLUDED` records each one.
"""

from __future__ import annotations

from .blood_escapes import B_LINEAGE_ANTIGENS, MYELOID_ANTIGENS, T_LINEAGE_ANTIGENS
from .core.blood_regimen import (
    Agent, Axis, Compartment, Delivery, Effect, Layer, ModelDefect, Stratum,
                                 Tag, Tier)

B, T, M, U = Stratum.B_ALL, Stratum.T_ALL, Stratum.AML, Stratum.AUL
ALL_FOUR = (B, T, M, U)
LYMPHOID = (B, T, U)
SYS, CSF = Compartment.SYSTEMIC, Compartment.CSF
BRAIN, EYE_A, EYE_P = (Compartment.CNS_PARENCHYMA, Compartment.EYE_ANTERIOR,
                       Compartment.EYE_POSTERIOR)

BAR = "kill_multiple_of_the_bar"
BELOW = "kill_multiple_below_the_bar"
FULL_TIME = "duty_continuous"


def _p(key, strata=ALL_FOUR):
    return {s: key for s in strata}


CATALOGUE = (
    # ---- the four-drug backbone: the regimen whose 12 of 21 is this line's calibration ---------
    Agent("vincristine", "vincristine", Axis.CYTOTOXIC, Tier.EXISTS_TODAY, Delivery.INTRAVENOUS,
          _p(BAR), {SYS: "access_systemic"}, FULL_TIME,
          vulnerable_to=frozenset({Tag.TUBULIN_ALTERED}),
          sources=("PMID 6579048", "PMID 27402031", "PMID 12322708"),
          retains={  # a pump lowers the concentration inside the cell; tubulin is still there to bind
                   Tag.EFFLUX_PUMP: "efflux_kill_kept_dogs"},
          note="Credited with clearing because the pair that cleared 4 of 21 dogs was this drug "
               "with the glucocorticoid, and the glucocorticoid alone cleared none. NO ACCESS KEY "
               "FOR THE BRAIN, and that is a canine measurement rather than an omission: a collie "
               "lacking the efflux pump developed central neurotoxicity resembling injection "
               "straight into the fluid, which says the pump is what keeps this drug out of a "
               "normal dog's brain (PMID 22122243)."),
    Agent("prednisolone", "prednisolone", Axis.GLUCOCORTICOID, Tier.EXISTS_TODAY, Delivery.ORAL,
          _p(BELOW), {SYS: "access_systemic"}, FULL_TIME,
          vulnerable_to=frozenset({Tag.STEROID_RECEPTOR}),
          retains={Tag.STROMAL_ADHESION: "kill_fraction_kept_against_a_partial_escape"},
          sources=("PMID 6579048", "PMID 38767567"),
          note="Measured not to clear this disease alone: no complete remission in 3 dogs given it "
               "by itself. It is still in every protocol that works, and in the palliative arm of "
               "a high-grade T-cell cohort containing this disease's lymphoblastic subtype it was "
               "independently associated with about a threefold lower risk of death."),
    Agent("cyclophosphamide", "cyclophosphamide", Axis.CYTOTOXIC, Tier.EXISTS_TODAY, Delivery.ORAL,
          _p(BELOW), {SYS: "access_systemic"}, FULL_TIME,
          retains={
                   # detoxification competes with adduct formation; DNA is still the target
                   Tag.ALKYLATOR_DETOXIFICATION: "kill_fraction_kept_against_a_partial_escape",
Tag.P53_BLOCK: "p53_kill_kept_dogs",
                   Tag.MISMATCH_TOLERANCE: "kill_fraction_kept_against_a_partial_escape"},
          sources=("PMID 6579048", "PMID 27402031"),
          note="Also measured not to clear alone: no complete remission in 3 dogs. Cross-links "
               "DNA, so a cell that cannot read damage as a death sentence still suffers the "
               "damage -- hence a retained fraction rather than outright defeat under a lost p53."),
    Agent("doxorubicin", "doxorubicin", Axis.CYTOTOXIC, Tier.EXISTS_TODAY, Delivery.INTRAVENOUS,
          _p(BAR), {SYS: "access_systemic"}, FULL_TIME,
          retains={
                   # the escape is the enzyme REDUCED, by its own name, not absent
                   Tag.TOPOISOMERASE_ALTERED: "kill_fraction_kept_against_a_partial_escape",

                   # a pump lowers the concentration inside the cell; the enzyme is still there
                   Tag.EFFLUX_PUMP: "efflux_kill_kept_dogs",
Tag.P53_BLOCK: "p53_kill_kept_dogs"},
          sources=("PMID 27402031", "PMID 36153810", "PMID 30697816"),
          note="Carries the measured increment with the alkylator: adding the two to vincristine "
               "and the glucocorticoid took complete remission from 4 of 21 to 12 of 21 in this "
               "disease. In the myeloid lineage it is half of the only combination with a canine "
               "result, which cleared 3 of the 5 acute cases."),
    Agent("cytarabine_infusion", "cytarabine by continuous infusion", Axis.CYTOTOXIC,
          Tier.EXISTS_TODAY, Delivery.INFUSION, _p(BAR),
          {SYS: "access_systemic", CSF: "access_csf_cytarabine_infusion",
           EYE_A: "access_aqueous_cytarabine_infusion"}, FULL_TIME,
          vulnerable_to=frozenset({Tag.NUCLEOSIDE_ACTIVATION}),
          retains={
                   # at infusion concentrations the drug also enters by diffusion, which is why high-dose schedules exist for transporter-poor disease
                   Tag.NUCLEOSIDE_UPTAKE: "kill_fraction_kept_against_a_partial_escape",
Tag.NUCLEOTIDE_HYDROLYSIS: "kill_fraction_kept_against_a_partial_escape",
                   Tag.NUCLEOTIDASE: "kill_fraction_kept_against_a_partial_escape"},
          sources=("PMID 1742843", "PMID 36153810", "PMID 20023232", "PMID 31769013"),
          note="THE ONLY AGENT IN THIS CATALOGUE WITH A BARRIER ACCESS FIGURE MEASURED IN A DOG: "
               "0.62 of the plasma concentration in spinal fluid on a twelve-hour infusion. "
               "Defeated outright where the transporter or the activating kinase is gone, because "
               "then no drug reaches the fork at all; blunted rather than defeated where the "
               "triphosphate is broken down faster, because dose still competes with breakdown."),
    Agent("cytarabine_intrathecal", "cytarabine injected into the spinal fluid", Axis.CYTOTOXIC,
          Tier.EXISTS_TODAY, Delivery.INTRATHECAL, _p(BAR),
          {CSF: "access_by_injection_into_the_compartment"}, FULL_TIME,
          vulnerable_to=frozenset({Tag.NUCLEOSIDE_ACTIVATION}),
          retains={
                   # same: concentration in the fluid substitutes for the transporter
                   Tag.NUCLEOSIDE_UPTAKE: "kill_fraction_kept_against_a_partial_escape",
Tag.NUCLEOTIDE_HYDROLYSIS: "kill_fraction_kept_against_a_partial_escape",
                   Tag.NUCLEOTIDASE: "kill_fraction_kept_against_a_partial_escape"},
          sources=("PMID 25041580", "PMID 37732143", "PMID 6547126"),
          note="NO SYSTEMIC ACCESS KEY, deliberately: the dose injected into the fluid is a "
               "fraction of a systemic dose and treating it as though it also covered the body "
               "would credit one injection twice. It is the same molecule as the infusion and "
               "carries the same escapes, which is the point -- a different ROUTE does not buy a "
               "different resistance profile, only a different compartment. Given to 112 dogs and "
               "8 cats with one seizure as the only event, and in a canine case with marrow "
               "involvement it cleared neurological signs within a day, which is a pharmacodynamic "
               "reading in the compartment rather than an inference into it. What it does NOT do "
               "is reach the tissue beyond the fluid: the parenchyma is a separate compartment and "
               "this agent has no key for it."),
    Agent("asparaginase_peg", "pegylated asparagine-depleting enzyme", Axis.METABOLIC,
          Tier.EXISTS_TODAY, Delivery.INTRAVENOUS, _p(BAR), {SYS: "access_systemic"},
          "duty_asparagine_depletion", division_gated=False,
          retains={
                   # the blast's own synthetase raises the enzyme level needed; it does not stop depletion
                   Tag.ASPARAGINE_SELF_SUPPLY: "kill_fraction_kept_against_a_partial_escape",
Tag.ASPARAGINE_FROM_STROMA: "kill_fraction_kept_against_a_partial_escape",
                   # The antibodies bind the PEGYLATED enzyme LESS (PMID 23253146), so against this
                   # formulation they reduce the kill rather than abolish it. The model refuses to
                   # let one tag both defeat an agent outright and leave it a fraction, correctly,
                   # so the tag moves out of `vulnerable_to` -- which is the substantive claim.
                   Tag.ENZYME_NEUTRALISED: "enzyme_kill_kept_against_antibodies_pegylated"},
          sources=("PMID 35781075", "PMID 23253146", "PMID 27402031"),
          note="The one agent here that NEVER HAS TO ARRIVE ANYWHERE: it removes an amino acid "
               "from the blood rather than entering a cell, so it is not division-gated and no "
               "compartment argument applies to the fraction of the blood it depletes. Its limit "
               "is time, not reach -- hence a duty cycle, read at the floor of the beagle cohort. "
               "19 of the 21 dogs in the calibration cohort received it."),
    # ---- the lineage-agnostic route, and the only canine data at the ten-year end --------------
    Agent("allogeneic_graft", "graft from a tissue-matched donor", Axis.IMMUNE_EFFECTOR,
          Tier.EXISTS_TODAY, Delivery.CELL_INFUSION, _p(BAR),
          {SYS: "access_marrow_donor_occupancy"}, FULL_TIME, division_gated=False,
          effect=Effect.ONE_OFF_CLEARANCE,
          clearance_key="graft_clears_the_marrow_in_first_remission",
          # NOT vulnerable to the unshared tissue-type set being deleted. That escape is a fact
          # about a HALF-MATCHED graft, where the donor's T cells are aimed mainly at the set the
          # donor does not share, and the blasts delete exactly that set. A graft from a
          # tissue-matched LITTERMATE has no unshared set to delete, so the escape cannot operate
          # against this agent -- it is the reason not to use a half-matched donor, which is a
          # finding about a class of agent rather than a defeat of this one. It was being charged
          # here because the tag was wired by name rather than by procedure.
          vulnerable_to=frozenset({Tag.DONOR_IMMUNITY_LOST}),
          retains={Tag.CLASS_TWO_DOWN: "kill_fraction_kept_against_a_partial_escape",
                   Tag.CLASS_ONE_LOST: "kill_fraction_kept_against_a_partial_escape",
                   # The eight-of-nine result was measured WITH these drugs running, so they cannot
                   # be abolishing the effect that figure records. A measured outcome bounds the
                   # escapes that were operating when it was measured.
                   Tag.IMMUNOSUPPRESSED_EFFECTOR:
                       "graft_effect_kept_under_its_protective_drugs"},
          sources=("PMID 35789057", "PMID 25875671"),
          note="The only agent in the whole catalogue with a measured canine result at the "
               "ten-year end of the question: of nine dogs grafted in first remission and "
               "followed, one died of its disease and eight lived past four years. It is also the "
               "only one whose ACCESS figure is a replacement rather than a concentration, and "
               "that figure is read at 0.30 -- under the gentle conditioning this line would "
               "prefer, donor contribution settled at 30 to 70 per cent, so most of the marrow "
               "stays the dog's own. Class I loss leaves a retained fraction rather than defeating "
               "it, because the natural-killer arm of a graft needs no presentation; class II down "
               "likewise. NO BRAIN KEY: replacement is not access, and the brain's resident "
               "scavenger cell is self-renewing rather than marrow-derived."),
    Agent("tbi_conditioning", "whole-body irradiation as conditioning", Axis.RADIATION,
          Tier.EXISTS_TODAY, Delivery.WHOLE_BODY_IRRADIATION, _p(BAR),
          {SYS: "access_systemic", CSF: "access_radiation_no_barrier",
           BRAIN: "access_radiation_no_barrier", EYE_A: "access_radiation_no_barrier",
           EYE_P: "access_radiation_no_barrier"}, FULL_TIME, division_gated=False,
          effect=Effect.CONDITIONING,
          retains={
                   # radioresistance shifts the dose-response curve; it does not flatten it
                   Tag.LOW_LET_RESISTANCE: "kill_fraction_kept_against_a_partial_escape",
Tag.P53_BLOCK: "p53_kill_kept_dogs"},
          sources=("PMID 35789057", "PMID 22882500"),
          note="REACHES EVERY COMPARTMENT ON THE SAME TERMS AS THE BLOOD, which no drug here does: "
               "a photon has no barrier to cross. It is the only agent in this catalogue entitled "
               "to that, and the consequence is sharp -- it is THE ONLY AGENT WITH ANY ACCESS AT "
               "ALL TO THE BRAIN PARENCHYMA. Everything else is either stopped at a barrier or has "
               "no measured figure, and an absent figure raises rather than defaulting. So the "
               "parenchyma in this model closes with radiation or it does not close, and radiation "
               "is a one-time whole-body exposure rather than something that can be repeated for "
               "ten years. That is a structural finding about this disease, not a gap in the "
               "catalogue."),
    # ---- near-future, each with clinical-stage evidence of the modality and a path to the dog --
    Agent("anti_cd45_radioantibody", "radiation carried on an anti-CD45 antibody", Axis.RADIATION,
          Tier.NEAR_FUTURE, Delivery.TARGETED_RADIONUCLIDE, _p(BAR),
          {SYS: "access_systemic"}, FULL_TIME, division_gated=False,
          antigen_targets=frozenset({"CD45"}),
          resists_axis_independence=True,
          retains={Tag.P53_BLOCK: "p53_kill_kept_dogs"},
          sources=("PMID 12070043", "PMID 15316362", "PMID 22134165"),
          note="THE STRONGEST DOG DATA ON THIS LINE, and a measured dose-response with a "
               "threshold: stable engraftment in every evaluable dog at 1.4 to 2.1 mCi/kg of the "
               "alpha-emitter, and every dog below 1.3 mCi/kg rejected its graft. A dense "
               "alpha track breaks both strands at once, which is why resistance to sparse "
               "ionisation does not carry over -- it is not vulnerable to that tag, and it resists "
               "axis independence for the same physical reason. It still needs its antigen, and "
               "CD45 is absent on a minority of blasts in both lineages, which the route "
               "enumeration charges."),
    Agent("car_t_b_lineage", "engineered T cells against two B-lineage antigens",
          Axis.IMMUNE_EFFECTOR, Tier.NEAR_FUTURE, Delivery.CELL_INFUSION, _p(BAR, (B,)),
          {SYS: "access_systemic"}, FULL_TIME, division_gated=False,
          retains={  # an inhibited T cell kills less, not none; measured as a retained fraction against ligand-high targets
                   Tag.T_CELL_INHIBITION: "kill_fraction_kept_against_a_partial_escape"},
          antigen_targets=frozenset({"CD19", "CD20"}),
          vulnerable_to=frozenset({Tag.EFFECTOR_NOT_PERSISTING}),
          sources=("PMID 32002286", "PMID 41376156", "PMID 32081102", "PMID 39314237"),
          note="Two antigens rather than one, because the first cells given to a dog selected "
               "disease that had lost the single antigen they were aimed at AND failed to "
               "persist. The persistence failure is charged as a vulnerability rather than "
               "assumed away: it is what actually happened in the dog."),
    Agent("car_t_t_lineage", "engineered T cells against two T-lineage antigens",
          Axis.IMMUNE_EFFECTOR, Tier.NEAR_FUTURE, Delivery.CELL_INFUSION, _p(BAR, (T,)),
          {SYS: "access_systemic"}, FULL_TIME, division_gated=False,
          retains={  # an inhibited T cell kills less, not none
                   Tag.T_CELL_INHIBITION: "kill_fraction_kept_against_a_partial_escape"},
          antigen_targets=frozenset({"CD5", "CD7"}),
          vulnerable_to=frozenset({Tag.EFFECTOR_NOT_PERSISTING}),
          sources=("PMID 37928520",),
          note="A MEASURED NEGATIVE SITS ON THIS ROW. Cells directed at this disease's T-lineage "
               "form controlled the burden and lengthened survival and FAILED TO CURE, and the "
               "cells that came back had proliferation, survival and stemness genes up and "
               "behaved as disease-initiating cells. A response is not a cleared site, and that "
               "is why this agent is division-independent but still charged against the quiescent "
               "stem-cell escape through the route enumeration."),
    Agent("bcl2_blockade", "BCL2 blockade", Axis.APOPTOSIS, Tier.NEAR_FUTURE, Delivery.ORAL,
          {s: "bcl2_blockade_multiple_t_lineage" for s in (T, U)},
          {SYS: "access_systemic"}, FULL_TIME,
          vulnerable_to=frozenset({Tag.BCL2_INDEPENDENCE}),
          retains={Tag.P53_BLOCK: "p53_kill_kept_dogs"},
          sources=("PMID 36433867",),
          note="THE ONE AGENT THE CANINE DATA THEMSELVES SPLIT BY STRATUM. Canine neoplastic T "
               "cells of this disease were sensitive at 0.023 micromolar and canine B cells "
               "essentially insensitive, so there is no B-lineage entry here at all -- not a low "
               "number, no number. Asking it for a B-lineage kill returns zero and the route "
               "table reads 'no kill in this lineage', which is what the measurement says."),
    Agent("anti_cd20_antibody", "caninised antibody against CD20", Axis.IMMUNE_EFFECTOR,
          Tier.NEAR_FUTURE, Delivery.INTRAVENOUS, _p(BAR, (B,)), {SYS: "access_systemic"},
          FULL_TIME, division_gated=False, antigen_targets=frozenset({"CD20"}),
          sources=("PMID 38662527", "PMID 27856424"),
          retains={
                   # removes the phagocytic arm and leaves complement and cell-mediated lysis
                   Tag.DO_NOT_EAT_ME: "kill_fraction_kept_against_a_partial_escape",
  # the antibody also kills by cell-mediated lysis and by phagocytosis; the brake removes one arm of three
                   Tag.COMPLEMENT_BRAKE: "kill_fraction_kept_against_a_partial_escape"},
          note="Charged against BOTH effector-side escapes found by auditing the killing "
               "mechanisms: a naked antibody kills by fixing complement and by handing the cell to "
               "a macrophage, and either arm can be shut off with CD20 still fully displayed. "
               "Before that audit this agent was vulnerable only to losing its antigen, which "
               "made it look stronger than the evidence supports."),
    Agent("cd47_blockade", "blocking the do-not-eat-me signal", Axis.IMMUNE_EFFECTOR,
          Tier.NEAR_FUTURE, Delivery.INTRAVENOUS, _p(BAR), {SYS: "access_systemic"}, FULL_TIME,
          division_gated=False,
          sources=("PMID 27856424",),
          retains={  # class I is a second eat-me brake, not the one this agent releases
                   Tag.CLASS_ONE_LOST: "kill_fraction_kept_against_a_partial_escape"},
          note="CAME OUT OF THE EFFECTOR AUDIT, not out of the drug literature. The canine "
               "CD47/SIRP-alpha axis is conserved biochemically and functionally; canine "
               "SIRP-alpha variants built as Fc fusions stimulated phagocytosis of canine cancer "
               "cells, had activity alone in a mouse carrying canine lymphoma, and cured all of "
               "the mice when combined with a canine anti-CD20 antibody. It needs no antigen of "
               "its own, which is why it has no antigen_targets: it releases a brake rather than "
               "pointing at a target. Charged against class I loss because the macrophage arm "
               "leans partly on antibody and partly on the same ligands a killer cell reads."),
    Agent("intravitreal_antifolate", "antifolate injected into the vitreous", Axis.CYTOTOXIC,
          Tier.NEAR_FUTURE, Delivery.INTRAVITREAL, _p(BAR),
          {EYE_P: "access_eye_by_injection"}, "duty_intravitreal_weekly",
          vulnerable_to=frozenset({Tag.FOLATE_PATHWAY}),
          retains={  # An antifolate IS handled by efflux transporters.
                   Tag.EFFLUX_PUMP: "efflux_kill_kept_dogs"},
          sources=("PMID 20464643", "PMID 34211136", "PMID 32397978", "PMID 36963600"),
          note="THE EYE HAS TO CLOSE BY THERAPY: removing the eye is off the table on every line in "
               "this project, so either a treatment reaches it or the site stays open. This is the "
               "only agent here with an access figure for an eye compartment, and the figure is the "
               "best kind available anywhere on this line -- an ABSOLUTE CONCENTRATION MEASURED IN "
               "THE COMPARTMENT AT ISSUE, 69.94 to 82.89 micromolar still present 24 hours after "
               "injection, so no partition ratio and no total-against-unbound question arises. Its "
               "duty cycle is DERIVED from that concentration, the measured vitreous half-life and "
               "a class-assumed killing threshold, and is insensitive to the assumption because "
               "the measured concentration is hundreds to thousands of times it. The local route "
               "costs nothing against the systemic budget -- serum was unchanged by adding it -- "
               "but it is NOT free: corneal damage ran at 86.4% on the intensive schedule against "
               "25.0% when injections were cut back after remission, with no ocular recurrence in "
               "the reduced group, while a different series found twice-weekly induction cleared "
               "36 of 36 eyes against 16 of 22 on weekly or less. Both ends of that trade are "
               "measured, which is rare here, and the schedule is the optimiser's to choose. ONLY "
               "THE BACK of the eye: the front is a different barrier and an injection into the "
               "vitreous says nothing about it."),
    Agent("nk_cells", "infused natural killer cells", Axis.IMMUNE_EFFECTOR, Tier.EXISTS_TODAY,
          Delivery.CELL_INFUSION, _p(BAR), {SYS: "access_systemic"}, FULL_TIME,
          division_gated=False,
          vulnerable_to=frozenset({Tag.EFFECTOR_NOT_PERSISTING}),
          sources=("PMID 38631708", "PMID 42461253"),
          retains={
                   # decoys compete for the receptor; engagement falls, it does not stop
                   Tag.ACTIVATING_LIGAND_SHED: "kill_fraction_kept_against_a_partial_escape",
  # inhibitory receptors raise the activation threshold rather than removing the effector
                   Tag.NK_INHIBITION: "kill_fraction_kept_against_a_partial_escape"},
          note="Needs the brake off AND the accelerator on, and this catalogue now charges it for "
               "both. The second of those, the activating ligand shed as a soluble decoy, was "
               "missing from the escape list until it was audited against the ways of killing."),
    Agent("checkpoint_pdl1", "antibody against PD-L1", Axis.IMMUNE_EFFECTOR, Tier.EXISTS_TODAY,
          Delivery.INTRAVENOUS, _p(BAR), {SYS: "access_systemic"}, FULL_TIME,
          division_gated=False,
          vulnerable_to=frozenset({Tag.CLASS_ONE_LOST, Tag.EFFECTOR_NOT_PERSISTING}),
          sources=("PMID 30911134",),
          note="Releases the dog's own T cells rather than killing anything itself, so it is "
               "defeated wherever presentation is gone. The ligands it blocks are re-set on blasts "
               "relapsing after a graft, which is the one place in this disease where a canine "
               "measurement points at it."),
    Agent("kinase_inhibitor_receptor", "inhibitor of the duplicated receptor kinase",
          Axis.KINASE_SIGNAL, Tier.EXISTS_TODAY, Delivery.ORAL, _p(BAR),
          {SYS: "access_systemic"}, FULL_TIME, layer=Layer.RECEPTOR,
          vulnerable_to=frozenset(),
          sources=("PMID 21272320", "PMID 18977066", "PMID 31977135", "PMID 39330809"),
          effect=Effect.ARREST,
          arrest_key="arrest_share_of_growth_kinase_inhibitor",
          note="RECLASSIFIED FROM A KILL TO AN ARREST, which costs it everything it was "
               "contributing to closure and is the honest reading. The canine record for this "
               "drug class is dominated by STABLE DISEASE rather than response -- partial "
               "response 20.7% against stable disease 48.3% in 36 dogs, stable disease "
               "outnumbering response in every tumour type of an 85-dog series, and in "
               "inflammatory mammary carcinoma NO responses at all with 60% of dogs stable. An "
               "agent that holds tumours still while shrinking none is cytostatic. Arrest "
               "multiplies the growth rate where a kill subtracts from it, so it lowers a bar "
               "every route and site share and improves every margin at once, and it can never "
               "take a rate below zero -- so on a line asking whether the disease goes below one "
               "cell it contributes NOTHING to the verdict. It also still sits on a serial axis, "
               "so what it reaches is only lesions ABOVE the point where it acts; its target "
               "lesion is present in a minority of dogs and that prevalence is in the ledger, "
               "with nothing gated on testing for it."),
    Agent("azacitidine", "hypomethylating agent", Axis.EPIGENETIC, Tier.EXISTS_TODAY,
          Delivery.SUBCUTANEOUS, _p(BAR), {SYS: "access_systemic"}, FULL_TIME,
          vulnerable_to=frozenset({Tag.HYPOMETHYLATOR_METABOLISM}),
          sources=("PMID 22099988", "PMID 24033105"),
          note="Dose-finding exists in 19 dogs, maximum tolerated 0.20 mg/kg/day. IT CARRIES A "
               "MEASURED CANINE ANTAGONISM and the catalogue is not allowed to forget it: in "
               "canine lymphoid cells it INCREASED resistance to the asparagine-depleting enzyme. "
               "See ANTAGONISM below -- a combination containing both is rejected rather than "
               "discounted."),
)

BY_KEY = {a.key: a for a in CATALOGUE}

#: Pairs that may not appear in one programme, with the measurement that forbids it. A combination
#: search that can put two antagonists together will, because the model only sees two kills adding.
ANTAGONISM = {
    ("azacitidine", "asparaginase_peg"):
        "Measured in canine lymphoid cells: the hypomethylating agent INCREASED resistance to the "
        "asparagine-depleting enzyme (PMID 24033105). Same species, neighbouring disease, cells in "
        "culture. Rejected rather than discounted, because the direction is known and the size is "
        "not, and a programme that needs both is a programme built on an interaction nobody has "
        "measured the sign of in a dog with this disease.",
}

#: Classes in `docs/BLOOD_UNIVERSE.md` that are NOT in the catalogue, each with a scientific reason
#: rather than the absence of canine data (repository rule 13).
EXCLUDED = {
    "menin inhibition":
        "The target lesion is a particular gene rearrangement that has not been reported in this "
        "disease in the dog. The objection is that there is nothing to point it at, not that it "
        "has not been tried.",
    "antibody-drug conjugate":
        "Its kill is the payload's and its reach is the antibody's, so in this model it is an "
        "antibody carrying a cytotoxic rather than a class of its own. It is excluded as a "
        "DUPLICATE of agents already here, and listing it separately would credit one kill twice.",
    "complement-regulator blockade":
        "No canine reagent exists and the mechanism has not reached a clinical trial in any "
        "species, so under this line's tiering it is THEORETICAL and may not count towards "
        "closure. It is the named counter to the complement-brake escape and is recorded as such.",
    "glutaminase inhibition":
        "Growth suppression in a cell line is not a kill per day, and entering one as though it "
        "were is a mistake this project has already made: on another line an assumed rate instantly "
        "became the best answer to ten of eleven routes. It is SWEPT in the unknowns rather than "
        "catalogued, so it can show what it would take without being credited.",
    "leukapheresis":
        "It removes cells rather than killing them, so it has no kill per day and does not belong "
        "in a catalogue of kills. The measured 54% fall in white cells in a dog with this disease "
        "is a BURDEN reduction and is handled where burden is, not here.",
    "donor lymphocytes after a graft":
        "Not separable from the graft in this model: it is the same effector population given "
        "again, defeated by the same escapes, and crediting it as a second agent would double-count "
        "the graft's kill.",
    "oncolytic virus":
        "The mechanism needs a solid mass to spread through. This disease's compartments are the "
        "blood and the marrow.",
}


def agents_for(stratum: Stratum) -> tuple:
    return tuple(a for a in CATALOGUE if a.applies_in(stratum))


def by_tier(tier: Tier) -> tuple:
    return tuple(a for a in CATALOGUE if a.tier is tier)


def reaches(compartment: Compartment) -> tuple:
    """Agents with a STATED access figure for a compartment. An agent missing from this list is not
    credited there, and asking it for a kill there raises rather than returning zero."""
    return tuple(a for a in CATALOGUE if compartment in a.access)


def compartments_with_no_agent() -> tuple:
    return tuple(sorted(c.name for c in Compartment if not reaches(c)))


def antigen_dependent() -> tuple:
    return tuple(a.key for a in CATALOGUE if a.antigen_targets)


def displayed_antigens(stratum: Stratum) -> frozenset:
    """Which antigens a stratum shows at all, before any escape removes one."""
    if stratum is B:
        return B_LINEAGE_ANTIGENS | frozenset({"CD45"})
    if stratum is T:
        return T_LINEAGE_ANTIGENS | frozenset({"CD45"})
    if stratum is M:
        return MYELOID_ANTIGENS | frozenset({"CD45"})
    return frozenset({"CD45"})          # the undifferentiated stratum shows no lineage antigen


def strata_with_no_antigen_dependent_agent() -> tuple:
    out = []
    for s in ALL_FOUR:
        usable = [a for a in agents_for(s)
                  if a.antigen_targets and (a.antigen_targets & displayed_antigens(s))]
        if not usable:
            out.append(s.name)
    return tuple(out)


def check_antagonism(keys) -> tuple:
    """Reasons a set of agents may not be given together."""
    ks = set(keys)
    return tuple(reason for pair, reason in ANTAGONISM.items() if set(pair) <= ks)


def census() -> dict:
    from collections import Counter
    return {
        "agents": len(CATALOGUE),
        "by tier": {t.name: len(by_tier(t)) for t in Tier},
        "by axis": dict(Counter(a.axis.name for a in CATALOGUE)),
        "agents per stratum": {s.name: len(agents_for(s)) for s in ALL_FOUR},
        "compartments with no agent": compartments_with_no_agent(),
        "antigen-dependent agents": antigen_dependent(),
        "strata with no antigen-dependent agent": strata_with_no_antigen_dependent_agent(),
        "classes excluded with a reason": len(EXCLUDED),
        "antagonistic pairs": len(ANTAGONISM),
    }
