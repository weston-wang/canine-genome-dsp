"""The candidate universe for the Mammary line, and the agents in it.

WHY THIS COMES BEFORE ANY VERDICT (rule 9). A closure is only as complete as the list of things
that were considered, so every modality class that could plausibly matter is listed here with one
of three verdicts, and the verdict carries its reason. A class may be excluded only because its
kill is contradicted, because a named escape defeats it, or because its cost cannot be afforded --
NEVER because nobody has tried it in a dog (rule 13). Where canine data are absent the line
derives a transfer and lets the gates decide, which is what happened to the transplant class on
this branch: the first pass would have dropped it for having no mammary data, and it is in fact
the class with a documented recurrence effect in the counterpart human disease and a measured
procedural death rate in dogs.

TIERS (rule 13). EXISTS_TODAY: licensed, available off-label, or already given to dogs in a
published trial. NEAR_FUTURE: the modality has clinical-stage evidence in dogs or in people, there
is a stated path to this patient, and its dose or kill can be derived or transferred. THEORETICAL:
no clinical evidence of the mechanism anywhere -- never counts toward a closure, and this
catalogue holds none.

Nothing here carries a number. Every kill and every harm is a key into the ledger, so that an
agent cannot acquire a rate by being written down confidently.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from canine_dsp import mammary_escapes as es
from canine_dsp import mammary_inputs as _inputs      # registers every number in the ledger
from canine_dsp import mammary_sites as st
from canine_dsp.mammary_evidence import LEDGER, METASTATIC as _METASTATIC, UnknownName

assert _inputs.STAGES, "the ledger must be populated before the catalogue reads it"

# ------------------------------------------------------------------------------------- the tiers
EXISTS_TODAY = "exists today"
NEAR_FUTURE = "near future"
THEORETICAL = "theoretical"
TIERS = (EXISTS_TODAY, NEAR_FUTURE, THEORETICAL)

# --------------------------------------------------------------------- what a class's verdict is
IN_MODEL = "IN THE MODEL"
EXCLUDED = "EXCLUDED"
NOT_ASSESSED = "NOT YET ASSESSED"
VERDICTS = (IN_MODEL, EXCLUDED, NOT_ASSESSED)

# A reason that may never be used, checked for in validate(). The line has been told twice that
# absence of canine data is not a scientific reason, so the words are refused in code.
FORBIDDEN_REASONS = ("no canine data", "not been tried in dogs", "no dog data",
                     "never been measured in dogs", "cannot be modelled")

# ------------------------------------------------------------------- organs that carry a budget
# A controlled vocabulary. An unrecognised organ name must raise rather than silently match
# nothing: on another line a budget keyed by one name while the model stored another passed every
# test by matching nothing at all.
MARROW = "marrow"
GUT = "gut"
KIDNEY = "kidney"
LIVER = "liver"
HEART = "heart"
SKIN = "skin and the wound"
LUNG = "lung"
IMMUNE = "immune system"
WHOLE_DOG = "the dog (death)"
ORGANS = (MARROW, GUT, KIDNEY, LIVER, HEART, SKIN, LUNG, IMMUNE, WHOLE_DOG)

# --------------------------------------------------------------------------- how a kill is read
KAPPA = "kappa: kill rate as a multiple of the growth rate"
HAZARD_RATIO = "hazard ratio for recurrence"
CONCENTRATION_VS_POTENCY = "measured concentration in the compartment against a measured potency"
ONE_OFF = "a single log-kill paid once"
NO_KILL_TERM = "carries no kill in the computed model"
KILL_KINDS = (KAPPA, HAZARD_RATIO, CONCENTRATION_VS_POTENCY, ONE_OFF, NO_KILL_TERM)


@dataclass(frozen=True)
class Agent:
    key: str
    name: str
    cls: str
    tier: str
    modality: str                       # small molecule / antibody / procedure / biological
    kill_kind: str
    kill_key: str = ""                  # ledger key; empty only for NO_KILL_TERM
    # (organ, ledger key) or (organ, ledger key, the stratum the figure is about). The third
    # element is REQUIRED when the figure is not about the covered case, so that a harm rate
    # borrowed from sicker dogs is visible here and not only in the ledger.
    harms: tuple[tuple[str, ...], ...] = ()
    days: int = 0                       # days of the course it runs for
    # General anaesthetics this agent needs. A radiation COURSE is not one episode: a dog is
    # anaesthetised for every fraction. An agent given during another agent's operation declares 0
    # and says so, so that the same anaesthetic is never charged twice either.
    anaesthetic_episodes: int = 0
    episodes_key: str = ""              # a ledger key where the count is itself an input
    # A ONE-OFF KILL MEASURED IN RESPONDERS IS NOT A KILL EVERY DOG GETS. The depth figure for a
    # one-off agent is read off the dogs whose tumours actually fell; the dogs whose tumours were
    # stable or grew sit in the same cohort and contribute no shrinkage at all. Charging the
    # responder's depth to every dog is the per-dog-state-as-a-rate fault in its GENEROUS
    # direction. This names the ledger key holding that cohort's response rate; the model draws a
    # per-dog Bernoulli from it and charges a NON-RESPONDER ZERO rather than charging every dog a
    # share. Empty means no measured response rate exists, which is NOT the same as every dog
    # responding -- an agent whose cohort was universal says so with a rate of n-of-n.
    responds_in: str = ""
    only_at_sites: tuple[str, ...] = ()          # a local agent acts only where it is put
    only_in_stages: tuple[str, ...] = ()
    # (route key, why it is exempt) or (route key, why, sites the exemption is limited to).
    #
    # THE SITE SCOPE IS NOT OPTIONAL DECORATION. An exemption justified by a measurement in one
    # compartment must not speak for a neighbouring compartment that shares an anatomical name --
    # a concentration in brain parenchyma says nothing about the coverings or the fluid, which are
    # a different barrier with different physics. An exemption whose reason names a measurement
    # must therefore name the sites that measurement was made in.
    #
    # NOTHING CONSUMES THIS AT SCORING TIME, and that is deliberate and conservative: not
    # crediting an exemption can only make a cell's verdict worse, never better. The code path
    # that would consume it is mammary_model.margin(), which takes a `defeated` tuple; the record
    # states that it is inert rather than implying it binds. See `exemptions_are_inert()`.
    not_defeated_by: tuple[tuple[str, ...], ...] = ()
    what_it_is: str = ""
    note: str = ""

    def validate(self) -> None:
        if self.cls not in es.CLASSES:
            raise UnknownName(f"{self.key}: class {self.cls!r}")
        if self.tier not in TIERS:
            raise UnknownName(f"{self.key}: tier {self.tier!r}")
        if self.tier == THEORETICAL:
            raise ValueError(f"{self.key}: a theoretical agent may not be in the catalogue")
        if self.kill_kind not in KILL_KINDS:
            raise UnknownName(f"{self.key}: kill kind {self.kill_kind!r}")
        if (self.kill_kind == NO_KILL_TERM) != (not self.kill_key):
            raise ValueError(f"{self.key}: a kill kind and a kill key must agree")
        if self.kill_key:
            LEDGER.get(self.kill_key, consumer=f"catalogue:{self.key}")
        if not self.harms:
            raise ValueError(f"{self.key}: an agent with no harm row cannot be charged; if it "
                             f"truly costs nothing, say so with an explicit zero-event row")
        for row in self.harms:
            organ, key, *rest = row
            if organ not in ORGANS:
                raise UnknownName(f"{self.key}: organ {organ!r} is not one of {ORGANS}")
            if rest:
                LEDGER.get(key, consumer=f"catalogue:{self.key}", about=rest[0])
            else:
                LEDGER.get(key, consumer=f"catalogue:{self.key}")
        for site in self.only_at_sites:
            st.site(site)
        for row in self.not_defeated_by:
            if len(row) not in (2, 3):
                raise ValueError(f"{self.key}: an exemption is (route, why) or (route, why, sites)")
            route_key, why = row[0], row[1]
            es.route(route_key)
            if not why:
                raise ValueError(f"{self.key}: exemption from {route_key} with no reason")
            if len(row) == 3:
                if not row[2]:
                    raise ValueError(f"{self.key}: exemption from {route_key} declares a site "
                                     f"scope and then names no site")
                for site in row[2]:
                    st.site(site)
            elif "measured" in why or "concentration" in why:
                raise ValueError(
                    f"{self.key}: the exemption from {route_key} rests on a MEASUREMENT and names "
                    f"no sites, so it speaks for every compartment including ones that "
                    f"measurement was not made in; give it a site scope")
        if not self.what_it_is:
            raise ValueError(f"{self.key}: say in a line what the agent actually is")


@dataclass(frozen=True)
class ClassVerdict:
    cls: str
    verdict: str
    because: str
    agents: tuple[str, ...] = ()
    what_would_change_it: str = ""

    def validate(self) -> None:
        if self.cls not in es.CLASSES:
            raise UnknownName(f"class {self.cls!r}")
        if self.verdict not in VERDICTS:
            raise UnknownName(f"{self.cls}: verdict {self.verdict!r}")
        low = self.because.lower()
        for bad in FORBIDDEN_REASONS:
            if bad in low and self.verdict == EXCLUDED:
                raise ValueError(
                    f"{self.cls}: excluded with the reason {bad!r}, which this line may not use. "
                    f"Derive a transfer and let the gates decide.")
        if self.verdict == IN_MODEL and not self.agents:
            raise ValueError(f"{self.cls}: in the model with no agent")
        if self.verdict != IN_MODEL and self.agents:
            raise ValueError(f"{self.cls}: not in the model but carries agents")
        if self.verdict != IN_MODEL and not self.what_would_change_it:
            raise ValueError(f"{self.cls}: say what would bring it in")


AGENTS: tuple[Agent, ...] = (
    # ------------------------------------------------------------------------------ the operation
    Agent("mastectomy", "removal of the affected gland and its chain", es.SURGERY, EXISTS_TODAY,
          "procedure", ONE_OFF, "surgery.log_kill_complete_margin",
          harms=((WHOLE_DOG, "harm.operative_death"), (WHOLE_DOG,
                 "harm.anaesthetic_death_per_episode"), (SKIN, "harm.wound_complication")),
          days=1, anaesthetic_episodes=1,
          only_at_sites=("operated field", "remaining glands, same side",
                         "glands of the other side", "skin lymph vessels over the chain",
                         "superficial inguinal node", "axillary node", "sternal node"),
          what_it_is="The standard of care and the comparator. Every arm including doing nothing "
                     "contains it, so the net-survival gate nets it out of both sides.",
          note="The margin is the largest measured lever in this disease: 872 days against 70 "
               "with an incomplete margin (Tran 2016). How much of that is the operation and how "
               "much is the disease that a dirty margin marks is in the ledger's derivation."),
    # ---------------------------------------------------------------------------------- radiation
    Agent("chest_wall_radiation", "radiation to the chest wall and the draining nodes",
          es.RADIATION, EXISTS_TODAY, "procedure", HAZARD_RATIO, "kill.radiation_node_positive",
          harms=((SKIN, "harm.radiation_field_serious"), (LUNG, "harm.radiation_field_serious"),
                 (WHOLE_DOG, "harm.anaesthetic_death_per_episode")),
          days=21, episodes_key="procedure.radiation_fractions", only_in_stages=("stage IIIA", "stage IIIB"),
          only_at_sites=("operated field", "remaining glands, same side",
                         "skin lymph vessels over the chain", "superficial inguinal node",
                         "axillary node", "sternal node"),
          what_it_is="Hypofractionated external-beam radiation of the operated field and the "
                     "chain, as given to the four dogs in Rossi 2018 and to the women in the "
                     "post-mastectomy trials.",
          note="Carried ONLY for the node-positive strata. In node-negative disease the same "
               "trials give 1.06 for recurrence and 1.18 for mortality, so the gate must be "
               "allowed to see an adverse point estimate rather than be spared it."),
    # ------------------------------------------------------------------------------- cytotoxics
    Agent("adjuvant_carboplatin", "carboplatin after surgery", es.CYTOTOXIC, EXISTS_TODAY,
          "small molecule", KAPPA, "kill.cytotoxic_adjuvant",
          harms=((MARROW, "harm.cytotoxic_marrow_per_cycle"),
                 (GUT, "harm.cytotoxic_gut_per_cycle")),
          days=84,
          what_it_is="Four cycles of carboplatin at 300 mg/m2, the protocol the published canine "
                     "mammary trials used.",
          note="In the model so that what it does can be computed rather than assumed. Its "
               "measured kill in this disease is near zero and its marrow charge is real, which "
               "is a result, not an exclusion."),
    Agent("adjuvant_doxorubicin", "doxorubicin after surgery", es.CYTOTOXIC, EXISTS_TODAY,
          "small molecule", KAPPA, "kill.cytotoxic_adjuvant",
          harms=((MARROW, "harm.anthracycline_platinum_hospitalisation"),
                 (HEART, "harm.anthracycline_platinum_hospitalisation"),
                 (GUT, "harm.cytotoxic_gut_per_cycle")),
          days=105,
          what_it_is="Five cycles of doxorubicin, the other protocol in the published trials.",
          note="Charged on the heart as well as the marrow, which carboplatin is not."),
    # ------------------------------------------------------------------------ targeted molecules
    Agent("lapatinib", "lapatinib", es.TARGETED, EXISTS_TODAY, "small molecule",
          CONCENTRATION_VS_POTENCY, "access.lapatinib_in_resected_brain_tumour",
          harms=((LIVER, "harm.lapatinib_serious", _METASTATIC),
                 (GUT, "harm.lapatinib_serious", _METASTATIC)),
          days=365,
          not_defeated_by=(("S1", "the only agent on this line whose concentration has been "
                            "measured inside a brain deposit of this tumour type at all, and the "
                            "figure stands above the concentration that halves proliferation of "
                            "this disease's own cells -- but the deposit was resected, so the "
                            "figure is a CEILING for a micrometastasis behind an unbroken "
                            "barrier, and the row is open either way",
                            # SCOPED, after the exemption was found speaking for a compartment the
                            # measurement was never made in. A resected parenchymal deposit says
                            # nothing about the coverings of the brain and cord or the fluid
                            # around them: the fluid is a secreted plasma ultrafiltrate and the
                            # pia is tight-junctioned endothelium, which is a different barrier
                            # with different physics, not a nearby part of the same one.
                            ("brain substance",)),),
          what_it_is="An oral dual EGFR/HER2 tyrosine kinase inhibitor, given to 15 dogs with "
                     "metastatic mammary carcinoma in the Korean series and active against every "
                     "canine mammary carcinoma culture tested.",
          note="The brain row's agent. Its kill is read as a concentration against a potency, not "
               "as a survival ratio, because the survival series had no control arm. IT IS NOT "
               "HERE ON A HER2 RATIONALE, and the record should not let anyone read it that way: "
               "in the largest cohort of this disease with two-year follow-up, 350 bitches, NOT "
               "ONE tumour scored 3+ for HER2 (Abadie 2018), and 76% were triple-negative. A "
               "HER2-directed argument therefore has almost no target in this disease. What keeps "
               "the drug in the catalogue is the OTHER half of its mechanism and a measurement "
               "that does not depend on receptor status: it halves proliferation of four primary "
               "and two paired metastatic canine mammary carcinoma cultures at 0.1 to 3.0 "
               "micromolar. See inputs 'prevalence.her2_3plus_in_this_disease' for the figure that "
               "forced this note."),
    Agent("toceranib", "toceranib phosphate", es.ANTIANGIOGENIC, EXISTS_TODAY, "small molecule",
          KAPPA, "kill.cytotoxic_adjuvant",
          harms=((GUT, "harm.toceranib_serious"), (MARROW, "harm.toceranib_serious")),
          days=365,
          what_it_is="The licensed canine multi-kinase inhibitor, given with carprofen to 15 dogs "
                     "with the inflammatory form and in the randomised canine adjuvant trial.",
          note="Carried on the cytotoxic kappa because no controlled survival measurement exists "
               "for it in the non-inflammatory form of this disease; in the inflammatory form it "
               "stabilised 60% of dogs without shrinking any. Charged on two organs."),
    # ------------------------------------------------------------------- COX-2 / anti-angiogenic
    Agent("firocoxib", "firocoxib", es.ANTIANGIOGENIC, EXISTS_TODAY, "small molecule", KAPPA,
          "kill.cox2_inhibitor_adjuvant",
          harms=((GUT, "harm.firocoxib_gut_withdrawal"), (KIDNEY, "harm.cox2_kidney_serious")),
          days=180,
          only_in_stages=("stage IIIA", "stage IIIB"),
          what_it_is="A COX-1-sparing COX-2 inhibitor licensed for dogs, given for six months "
                     "after surgery in both canine trials that measured a benefit here.",
          note="NOT piroxicam. The one treatment death in the COX-2 literature in this disease "
               "was on piroxicam, which inhibits COX-1 too, and the ledger refuses to move that "
               "number across. The kidney row is the CLASS at its tolerated dose, for the same "
               "reason: it used to be the bone agent's measured renal rate, which is a different "
               "compound and a different mechanism."),
    # --------------------------------------------------------------------------- bone-directed
    Agent("zoledronate", "zoledronate", es.BONE_AGENT, EXISTS_TODAY, "small molecule",
          HAZARD_RATIO, "kill.bone_agent_bone_recurrence",
          harms=((KIDNEY, "harm.zoledronate_kidney_serious"),),
          days=730, only_at_sites=("bone",),
          what_it_is="An intravenous bisphosphonate given to dogs routinely for bone disease, "
                     "every three to four weeks.",
          note="The one place in this line where the neutered assumption runs FOR the dog: the "
               "human benefit exists only in the low-oestrogen state, which is the state she is "
               "in."),
    # -------------------------------------------------------------- vaccine and local gene transfer
    Agent("bed_gene_transfer", "suicide-gene and interferon-beta lipoplexes into the tumour bed",
          es.LOCAL_DELIVERY, EXISTS_TODAY, "biological", ONE_OFF,
          "surgery.log_kill_local_gene_transfer",
          responds_in="response.bed_gene_transfer",
          harms=((SKIN, "harm.vaccine_in_the_bed_serious"),),
          days=1, only_at_sites=("operated field",),
          only_in_stages=("stage II", "stage IIIA", "stage IIIB"),
          what_it_is="Lipoplexes carrying herpes thymidine kinase and canine interferon-beta "
                     "injected into the bed at about 0.1 mg of DNA per square centimetre of "
                     "margin immediately after the operation, with ganciclovir after it. Given to "
                     "36 dogs with this disease.",
          note="A depot at the margin: the delivery axis worked for the one site where a local "
               "route is mechanically available, and it is the only agent on this line with a "
               "measured shrinkage (1 complete and 3 partial responses in 5 dogs)."),
    # RE-FILED out of `targeted small molecule`, where it inherited every growth-signal bypass and
    # had no escape of its own, into the seventeenth class. It is REWIRING, not a dependency: it
    # exploits nothing the cell cannot make, so it must arrive, and its way out is the reverse flux
    # shift (route C10) rather than an enzyme returning (C8) or the TREM1/CCL2 axis (C9).
    Agent("dichloroacetate", "oral sodium dichloroacetate", es.METABOLIC_REWIRING, EXISTS_TODAY,
          "small molecule", ONE_OFF, "kill.dichloroacetate_shrinkage",
          responds_in="response.dichloroacetate",
          harms=((GUT, "harm.dichloroacetate_serious"),
                 (MARROW, "harm.dichloroacetate_serious"),
                 # THE ROW THAT WAS ORPHANED. Registered in the ledger earlier in this same
                 # session and attached to nothing, so the agent still charged two true zeros and
                 # read as free of harm. A field only the validator reads, for the second time on
                 # this line. Grade 1 anaemia in 5 of 19 over fifteen days, haematocrit 47.8% to
                 # 43.6%, p=0.02, in the same paper as the kill.
                 (MARROW, "harm.dichloroacetate_anaemia_any_grade")),
          days=15, only_in_stages=("stage I", "stage II", "stage IIIA", "stage IIIB"),
          what_it_is="A pyruvate dehydrogenase kinase inhibitor, 10 mg/kg by mouth every 12 hours. "
                     "Given to 19 bitches with this disease for 15 days before mastectomy; nine "
                     "had measured tumour shrinkage, nine were stable, one progressed.",
          note="THE ONLY AGENT HERE WITH MEASURED SHRINKAGE THAT IS ALSO SYSTEMIC. That is what "
               "makes it worth more than the injected virus, whose evidence is of the same kind but "
               "which cannot be given to a deposit nobody can find -- the whole adjuvant problem. A "
               "tablet reaches an invisible deposit by construction. Its cohort is also the only one "
               "here that is NOT advanced disease, so it is the one kill this line can credit in the "
               "strata entry 17 emptied. NOT in stage 0: every dog in the cohort had a measurable "
               "tumour, and an in-situ carcinoma does not. Scored as a ONE-OFF over the measured "
               "fortnight, the conservative of its two readings. CLASS: filed under targeted small "
               "molecule, which is the conservative choice because it then inherits that class's "
               "defeats, but the fit is imperfect -- a pyruvate dehydrogenase kinase inhibitor does "
               "not block a growth signal, it shifts glycolysis back to oxidative phosphorylation, "
               "so the bypass escapes that defeat a growth-signal inhibitor need not defeat it. A "
               "SEVENTEENTH CLASS FOR METABOLIC AGENTS IS OWED, with its own escape enumeration "
               "under rule 9; until that is done this agent is scored as more easily defeated than "
               "its mechanism warrants."),
    Agent("in_situ_cpmv", "empty cowpea mosaic virus injected into the lesion or the bed",
          es.LOCAL_DELIVERY, EXISTS_TODAY, "biological", ONE_OFF,
          "surgery.log_kill_in_situ_cpmv",
          responds_in="response.in_situ_cpmv",
          harms=((SKIN, "harm.in_situ_cpmv_serious"),),
          days=1, only_at_sites=("operated field",),
          only_in_stages=("stage I", "stage II"),
          what_it_is="Empty plant-virus particles carrying no gene and no drug, 0.2 mg in 0.5 mL "
                     "through a 25G needle into three to five sites, two injections about a week "
                     "apart. Given to 11 dogs with this disease and to 9 more alongside an "
                     "anti-canine PD-1 antibody.",
          note="THE ONLY AGENT HERE WHOSE KILL IS NOT CAPPED AT 1.0 BY MECHANISM, and that is the "
               "whole reason it is in the catalogue. See ARREST_CANNOT_SUM_PAST_ONE: a kappa read "
               "off a lengthened survival cannot exceed 1 however much drug is given, and 88% of "
               "this catalogue is of that kind; a measured shrinkage has no such ceiling. SCOPED "
               "TO ONE SITE ON PURPOSE. The measurement is of an injected macroscopic tumour and "
               "the programme is adjuvant, so it is credited only where a bed route exists, which "
               "is the site the gene-transfer depot already reaches. The abscopal half was checked "
               "against the per-lesion table and does not carry -- no effect on contralateral "
               "malignant lesions -- so distant sites get nothing from it."),
    Agent("cytokine_vaccine", "autologous tumour-extract vaccine adjuvanted with interleukin-2 "
          "and GM-CSF genes", es.VACCINE, EXISTS_TODAY, "biological", KAPPA,
          "kill.vaccine_in_the_bed_adjuvant",
          harms=((IMMUNE, "harm.vaccine_in_the_bed_serious"),
                 (SKIN, "harm.vaccine_in_the_bed_serious")),
          days=540,
          only_in_stages=("stage II", "stage IIIA", "stage IIIB"),
          what_it_is="Formalin-fixed autologous tumour extract with cytokine-gene lipoplexes, "
                     "five weekly doses then tapering to every six months; given to 36 dogs with "
                     "this disease, every adverse event grade 1 or less.",
          note="The strongest measured non-surgical lever in this disease and the cheapest in "
               "harm. Its kill is derived against historical controls, not a randomised arm."),
    # ------------------------------------------------------------------------------- checkpoint
    Agent("checkpoint_antibody", "caninised anti-PD-L1 antibody", es.CHECKPOINT, NEAR_FUTURE,
          "antibody", KAPPA, "kill.checkpoint_antibody",
          harms=((IMMUNE, "harm.checkpoint_any_grade"), (LIVER, "harm.checkpoint_any_grade")),
          days=90,
          what_it_is="A caninised monoclonal antibody against PD-L1, given to 29 dogs with "
                     "metastatic melanoma in Japan; PD-L1 is present in canine mammary carcinoma.",
          note="NEAR FUTURE rather than today because the antibody is not licensed and has not "
               "been given for this tumour, not because its effect is unmeasured: it is measured, "
               "in dogs, in another tumour, and transferred downward."),
    Agent("cd47_blockade", "engineered high-affinity SIRP-alpha blocking canine CD47",
          es.INNATE_PHAGOCYTOSIS, NEAR_FUTURE, "engineered Fc fusion protein", NO_KILL_TERM, "",
          harms=((MARROW, "harm.cd47_blockade_anaemia"),), days=90,
          not_defeated_by=(
              # No site scope, and these three need none: each is a statement about which CELL
              # does the killing, true wherever a macrophage can reach, and not a statement about
              # a concentration measured anywhere.
              ("C1", "it needs no T cell, so a tumour that has stopped presenting antigen to T "
                     "cells is still edible"),
              ("C2", "the macrophage is the effector, so T-cell exhaustion does not reach it"),
              ("C4", "losing MHC class I removes the T-cell target and does not remove the "
                     "phagocytic one"),
          ),
          what_it_is="The canine CD47/SIRP-alpha axis was shown to be conserved biochemically and "
                     "functionally; engineered high-affinity SIRP-alpha variants antagonise canine "
                     "CD47 and drive phagocytosis of canine cancer cells in vitro. As Fc fusions "
                     "they were single-agent active in mice carrying canine lymphoma, and curative "
                     "in 100% of those mice when combined with a canine antibody against CD20.",
          note="CARRIES NO KILL TERM, AND THE REASON IS NOT ABSENT CANINE DATA. The 100% figure is "
               "a COMBINATION result and half the combination cannot be supplied here: the partner "
               "is an antibody against a lineage antigen (CD20) that a mammary carcinoma does not "
               "carry, and no antibody against this tumour has a measured antigen prevalence -- "
               "which is the same gap that keeps three classes unassessed, so that gap is now "
               "load-bearing in two places. The mechanism needs an eat-me signal as well as the "
               "removal of a do-not-eat-me signal, so transferring the combination's effect to a "
               "single agent would be transferring the partner's contribution too, which rule 15 "
               "forbids. The single-agent xenograft effect has no rate this line can read. So the "
               "agent is IN the catalogue, its target escape is enumerated as C7, and the closure "
               "reports what it WOULD have to deliver rather than asserting what it does: see "
               "mammary_closure.what_the_innate_arm_would_have_to_deliver(). Its value is "
               "structural and is recorded in not_defeated_by: it is the only agent here whose "
               "effector is innate, so it is the only one not defeated by the three escapes that "
               "turn off the T cell."),
    # -------------------------------------------------------------------------------- transplant
    Agent("high_dose_with_graft", "high-dose chemotherapy with autologous peripheral-blood stem "
          "cell support", es.TRANSPLANT, NEAR_FUTURE, "procedure", HAZARD_RATIO,
          "kill.high_dose_with_stem_cell_support",
          harms=((WHOLE_DOG, "harm.transplant_death"), (MARROW, "harm.transplant_death"),
                 (GUT, "harm.cytotoxic_gut_per_cycle")),
          days=30, anaesthetic_episodes=2,
          what_it_is="Apheresis of CD34+ cells after high-dose cyclophosphamide and G-CSF, then "
                     "myeloablative treatment and reinfusion. Performed in 39 dogs with lymphoma "
                     "at a veterinary teaching hospital, so the procedure exists in this species.",
          note="In the model BECAUSE its cost is measured, not excluded because its benefit is "
               "unproven here. About one dog in ten dies of it, which is why it can only ever be "
               "defensible in a stratum whose cancer kills far more than that."),
)


CANDIDATE_UNIVERSE: tuple[ClassVerdict, ...] = (
    ClassVerdict(es.SURGERY, IN_MODEL,
                 "The comparator and the largest measured lever: a complete margin is worth 872 "
                 "days against 70, and the operation is in every arm including doing nothing.",
                 ("mastectomy",)),
    ClassVerdict(es.RADIATION, IN_MODEL,
                 "Transferred from 8,135 women in 22 randomised post-mastectomy trials, with the "
                 "node-positive and node-negative figures carried separately because they point "
                 "opposite ways.",
                 ("chest_wall_radiation",)),
    ClassVerdict(es.CYTOTOXIC, IN_MODEL,
                 "Five controlled comparisons in this disease in dogs; the kill they support is "
                 "near zero but the class is computed rather than dropped, so that the result is "
                 "the model's and not an opinion.",
                 ("adjuvant_carboplatin", "adjuvant_doxorubicin")),
    ClassVerdict(es.HORMONE, EXCLUDED,
                 "Two measured grounds, neither of them about missing data. The receptor the "
                 "drugs act on is absent in 267 of 350 of these tumours, and the one hormonal "
                 "intervention with a measured survival effect in this disease is removal of the "
                 "ovaries at or near the operation (755 days against 286 intact and 301 spayed "
                 "long before) -- which in this patient was done years ago and is therefore "
                 "already spent. A tumour that arose in a long-spayed dog has also been selected "
                 "for growing without oestrogen.",
                 what_would_change_it="An aromatase inhibitor acting on oestrogen made inside the "
                 "tumour rather than in the ovary is the one sub-option this reasoning does not "
                 "dispose of, because intratumoural oestrogen is reported to stay high in spayed "
                 "dogs. It is recorded as unassessed rather than excluded, and the proxy to "
                 "search is the intratumoural oestradiol concentration in spayed bitches."),
    ClassVerdict(es.TARGETED, IN_MODEL,
                 "Lapatinib inhibited every canine mammary carcinoma culture tested, with "
                 "potency measured in this disease's own cells, and its concentration inside a "
                 "deposit of this tumour type behind an intact barrier has been measured in "
                 "resected human tissue.",
                 ("lapatinib",)),
    ClassVerdict(es.METABOLIC_REWIRING, IN_MODEL,
                 "Oral sodium dichloroacetate, given to 19 bitches with this disease, with volume "
                 "measured per case. Re-filed out of `targeted small molecule`, where it "
                 "inherited every growth-signal bypass and had no escape of its own; its escape "
                 "is the reverse flux shift, route C10. It is NOT in the recorded programme: its "
                 "anaemia takes the robust share from 97.6% to 64.1% for 0.26 natural logs on the "
                 "axis that clears nothing.",
                 ("dichloroacetate",)),
    ClassVerdict(es.METABOLIC_DEPENDENCY, EXCLUDED,
                 "Excluded ON PREVALENCE, not for want of canine data, and the distinction is the "
                 "whole point of rule 13. The class is real and its agent is clinical-stage: ASS1 "
                 "is silenced in many solid tumours, making them arginine auxotrophs, and "
                 "pegylated arginine deiminase kills ASS1-deficient breast cancer cells in "
                 "culture and in xenografts, with the mechanism worked out (asparagine synthetase "
                 "induced, aspartate exhausted, the malate-aspartate shuttle broken). Its "
                 "structural value here is unmatched: THE TREATMENT NEVER HAS TO ARRIVE, since "
                 "depleting a substrate in plasma starves the cell behind any barrier. But ASS1 "
                 "is low or absent in MORE THAN 60% of 149 human breast cancers, and a closure on "
                 "this line must hold in EVERY dog -- the same arithmetic that ruled out IGF1R at "
                 "41%. No canine mammary ASS1 measurement exists at all (searched). It therefore "
                 "enters with NO kill rate, and its two escapes are enumerated as C8 and C9.",
                 (),
                 what_would_change_it="A measured prevalence of ASS1 loss in canine mammary carcinoma "
                                   "high enough to carry a closure, which means essentially every "
                                   "dog rather than 60%. Short of that, the class comes in as a "
                                   "COMPONENT rather than a closure -- it is the only mechanism "
                                   "here that reaches a cell behind any barrier without having to "
                                   "cross it, so it is worth carrying for the sanctuary sites even "
                                   "at a prevalence that cannot close them alone. What it must not "
                                   "do is enter with an assumed kill rate, which would instantly "
                                   "become the best answer to every route it touches."),
    ClassVerdict(es.ANTIBODY, NOT_ASSESSED,
                 "Not excluded. The one antigen with a prevalence measurement in this disease is "
                 "HER2, and at the 3+ threshold it was found in 0 of 350 canine tumours, so an "
                 "antibody-drug conjugate against it could not carry a closure; the other "
                 "candidate antigens of the class have no prevalence measurement in this disease "
                 "at all, so an agent against them would rest on nothing and would be "
                 "theoretical here, which this line does not count.",
                 what_would_change_it="A prevalence measurement for TROP2, Nectin-4 or a similar "
                 "antigen in canine mammary carcinoma, which is an immunohistochemical series "
                 "that may already exist and has not yet been searched for. Until then the class "
                 "is listed as unassessed and its absence from the programme is visible."),
    ClassVerdict(es.ENGAGER, NOT_ASSESSED,
                 "Not excluded. Canine bispecific constructs exist against a haematological "
                 "antigen, so the modality is buildable in this species, but a construct for this "
                 "disease needs a surface antigen with a measured prevalence, which is the same "
                 "gap as the antibody class above.",
                 what_would_change_it="The same antigen-prevalence series. The engager would then "
                 "be a near-future agent with its kill transferred from the construct's own "
                 "canine data and its cytokine-release cost charged on the immune budget."),
    ClassVerdict(es.CELL_THERAPY, NOT_ASSESSED,
                 "Not excluded, and the same gap: a chimeric-receptor T cell has been given to "
                 "dogs, so the modality exists in this species, but the receptor needs a target "
                 "whose prevalence in this disease is measured.",
                 what_would_change_it="The antigen series, plus a persistence figure; the "
                 "neighbouring line found that persistence rather than exhaustion was the real "
                 "canine limit, so that is the quantity to carry."),
    ClassVerdict(es.TRANSPLANT, IN_MODEL,
                 "The class a first pass would have dropped. High-dose chemotherapy with "
                 "autologous stem-cell support has a documented recurrence-free survival benefit "
                 "across 15 randomised trials in the counterpart human disease, most plausible in "
                 "exactly the receptor-negative subgroup that three-quarters of these canine "
                 "tumours fall into, and the procedure itself is performed in dogs with a "
                 "measured in-hospital death rate of 4 in 39. Both halves are therefore numbers, "
                 "and the gates decide it.",
                 ("high_dose_with_graft",)),
    ClassVerdict(es.VACCINE, IN_MODEL,
                 "Two cohorts of dogs with this disease, both showing a survival difference "
                 "against controls, and the only measured shrinkage on this line.",
                 ("cytokine_vaccine",)),
    ClassVerdict(es.INNATE_PHAGOCYTOSIS, IN_MODEL,
                 "In the model, as its own class rather than inside the checkpoint one. The "
                 "separation is not cosmetic: a class is what decides which escapes defeat an "
                 "agent, and this agent's effector is a MACROPHAGE, which does not read the thing "
                 "the T-cell escapes remove. Inside the checkpoint class it was defeated by the "
                 "escapes that stop a T cell, while its own record claimed exemption from exactly "
                 "those -- and the exemption field is inert at scoring, so the code contradicted "
                 "the record. NOTHING NUMERICAL MOVES, because the agent carries no kill term; "
                 "what changes is that the record and the code now say the same thing.",
                 ("cd47_blockade",)),
    ClassVerdict(es.CHECKPOINT, IN_MODEL,
                 "A caninised antibody with a measured survival effect in dogs in another "
                 "tumour, and the target measured present in this one.",
                 ("checkpoint_antibody",)),
    ClassVerdict(es.VIRUS, NOT_ASSESSED,
                 "Not excluded. Oncolytic viruses have been given to dogs with other tumours, so "
                 "the modality exists in this species; nothing has been given for this disease "
                 "and no replication or kill figure for this tumour exists, so an agent would "
                 "have no rate to carry.",
                 what_would_change_it="A canine trial in any solid tumour reporting a response "
                 "rate would make it a near-future agent by outcome calibration, as the "
                 "neighbouring line did with its own virus."),
    ClassVerdict(es.ANTIANGIOGENIC, IN_MODEL,
                 "COX-2 is expressed in 46 of 46 of these carcinomas and a high score halves "
                 "survival; a COX-2 inhibitor is the only drug in this disease with two "
                 "independent canine trials pointing the same way.",
                 ("firocoxib", "toceranib")),
    ClassVerdict(es.BONE_AGENT, IN_MODEL,
                 "The bone route kills by skeletal event in 83% of affected dogs, and the one "
                 "class that acts there has an 18,766-woman measurement whose benefiting "
                 "subgroup is the hormonal state this patient is in.",
                 ("zoledronate",)),
    ClassVerdict(es.LOCAL_DELIVERY, IN_MODEL,
                 "The operated field is the one site where a local route is mechanically "
                 "available, and the depot that fills it has been given to 36 dogs with this "
                 "disease with no event above grade 1.",
                 ("bed_gene_transfer",)),
)


# ------------------------------------------------------------------------------------- accessors
def agent(key: str) -> Agent:
    for a in AGENTS:
        if a.key == key:
            return a
    raise UnknownName(f"no agent {key!r}; the catalogue holds {[a.key for a in AGENTS]}")


def verdict(cls: str) -> ClassVerdict:
    for v in CANDIDATE_UNIVERSE:
        if v.cls == cls:
            return v
    raise UnknownName(f"no verdict for class {cls!r}")


def exemptions_are_inert() -> dict:
    """States plainly that `not_defeated_by` changes no cell's verdict, and what would change that.

    An exemption that is recorded and never consumed is the shape this project calls a caveat that
    changes no number. The difference here is the DIRECTION: an unconsumed exemption makes the
    verdict worse, never better, so leaving it unconsumed is the conservative choice and the thing
    that would be wrong is to imply it binds. This function exists so the record answers "does it
    bind" with a fact instead of a silence.
    """
    rows = []
    for a in AGENTS:
        for row in a.not_defeated_by:
            rows.append({"agent": a.key, "route": row[0],
                         "limited to sites": row[2] if len(row) == 3 else "every site",
                         "rests on a measurement": "measured" in row[1] or "concentration" in row[1]})
    return {
        "exemptions recorded": len(rows),
        "consumed at scoring time": False,
        "which code path would consume them": "mammary_model.margin(), via its `defeated` tuple",
        "direction of leaving them inert": "AGAINST the programme: an escape the agent is exempt "
                                           "from is still counted against it, so every verdict is "
                                           "at least as bad as it would be with them wired in",
        "rows": tuple(rows),
    }


def validate() -> None:
    seen: dict[str, int] = {}
    for v in CANDIDATE_UNIVERSE:
        v.validate()
        seen[v.cls] = seen.get(v.cls, 0) + 1
    for cls in es.CLASSES:
        if seen.get(cls, 0) != 1:
            raise ValueError(f"class {cls!r} has {seen.get(cls, 0)} verdicts; it must have one")
    keys = [a.key for a in AGENTS]
    if len(set(keys)) != len(keys):
        raise ValueError("two agents share a key")
    for a in AGENTS:
        a.validate()
        if verdict(a.cls).verdict != IN_MODEL:
            raise ValueError(f"{a.key} belongs to {a.cls!r}, which is not in the model")
    for v in CANDIDATE_UNIVERSE:
        for k in v.agents:
            if agent(k).cls != v.cls:
                raise ValueError(f"{v.cls}: lists {k}, which is a {agent(k).cls}")


def counts() -> dict:
    return {
        "classes": len(es.CLASSES),
        "in the model": sum(1 for v in CANDIDATE_UNIVERSE if v.verdict == IN_MODEL),
        "excluded with a reason": sum(1 for v in CANDIDATE_UNIVERSE if v.verdict == EXCLUDED),
        "not yet assessed": sum(1 for v in CANDIDATE_UNIVERSE if v.verdict == NOT_ASSESSED),
        "agents": len(AGENTS),
        "exists today": sum(1 for a in AGENTS if a.tier == EXISTS_TODAY),
        "near future": sum(1 for a in AGENTS if a.tier == NEAR_FUTURE),
        "theoretical": sum(1 for a in AGENTS if a.tier == THEORETICAL),
    }


def table() -> str:
    out = ["| class | verdict | agents | because |", "|---|---|---|---|"]
    for v in CANDIDATE_UNIVERSE:
        names = ", ".join(agent(k).name for k in v.agents) or "--"
        because = v.because if v.verdict == IN_MODEL else (
            v.because + " **What would change it:** " + v.what_would_change_it)
        out.append(f"| {v.cls} | {v.verdict} | {names} | {because} |")
    return "\n".join(out)


def agent_table() -> str:
    out = ["| agent | class | tier | what it is | runs for | kill read as |", "|---|---|---|---|---|---|"]
    for a in AGENTS:
        out.append(f"| {a.name} | {a.cls} | {a.tier} | {a.what_it_is} | {a.days} d | "
                   f"{a.kill_kind.split(':')[0]} |")
    return "\n".join(out)


_UNUSED = field  # keeps the import honest if no default factory is needed yet


# --------------------------------------------------------------------------------------------
# AN ORPHANED HARM ROW IS NOW IMPOSSIBLE TO EXPRESS, not merely tested for.
#
# A sibling line pointed out that on its own line the fault cannot arise at all, because a harm
# figure lives INSIDE its agent -- there is no separate registry an agent may or may not point at,
# so a figure attached to nothing has nowhere to be. That is a better answer than the guard written
# for it here, which searched for a syntax and false-positived on two anaesthetic rows that are
# legitimately charged through the mortality ledger.
#
# This line keeps its harm figures in the ledger, because that is where grading, provenance,
# subject-matching and the `bound` machinery live, and moving them into the agents would lose all
# of it. The structural guarantee is obtained the other way instead: EVERY `harm.*` ROW MUST BE
# CLAIMED, by an agent, by a module that reads it, or by an explicit written exemption -- and the
# check runs AT IMPORT, so the package will not load with an orphan. A failing test can be skipped
# or left unrun; a failing import cannot.
#
# This is not hypothetical tidiness. The metabolic tablet left the recorded programme in entry 26
# precisely because its anaemia sat in the ledger attached to nothing, so the agent read as free of
# harm for as long as that row was unclaimed.
def _every_harm_row_is_claimed() -> None:
    import pathlib
    from canine_dsp import mammary_evidence as _ev

    claimed = {h[1] for a in AGENTS for h in a.harms}
    here = pathlib.Path(__file__).parent
    for f in here.glob("mammary_*.py"):
        if f.name in ("mammary_inputs.py", "mammary_catalogue.py"):
            continue
        body = f.read_text()
        claimed |= {k for k in _ev.LEDGER._inputs if f'"{k}"' in body}

    # The exemption list lives in mammary_closure, which imports this module, so it is read as text
    # rather than imported, to keep the dependency one-way.
    exempt_text = (here / "mammary_closure.py").read_text()
    exempt = {k for k in _ev.LEDGER._inputs
              if k.startswith("harm.") and f'"{k}": (' in exempt_text}

    orphans = sorted(k for k in _ev.LEDGER._inputs
                     if k.startswith("harm.") and k not in claimed and k not in exempt)
    if orphans:
        raise UnknownName(
            f"these harm rows are registered in the ledger, charged to no agent, read by no "
            f"module and not exempted, so they cost the programme nothing: {orphans}. Attach each "
            f"to the agent whose paper reported it, or list it in "
            f"mammary_closure.HARM_ROWS_DELIBERATELY_NOT_CHARGED with the reason it is right to "
            f"leave uncharged.")


_every_harm_row_is_claimed()
