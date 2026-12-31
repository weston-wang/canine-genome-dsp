"""The treatments this line may use, what each one kills, where it reaches, and what it costs.

THREE RULES FROM THE OTHER LINES, APPLIED:

1. AN AGENT IS TIERED. exists today (licensed for dogs, or a human drug with published canine dosing), near future
   (clinical-stage evidence of the modality with a stated path to the dog and a derived or transferred dose), or
   theoretical (no clinical evidence of the mechanism anywhere). A theoretical agent NEVER counts toward a closure,
   and a programme is reported with its tier mix.
2. A NEW AGENT'S ASSUMED KILL RATE STAYS OUT OF THE CATALOGUE. The histiocyte line watched one assumed rate become
   the best answer to ten of eleven routes at a stroke, displacing every measured rate. Any agent here without a
   measured response in this disease carries `kill_is_assumed=True`, is excluded from the catalogue a closure is
   searched over, and is reported separately.
3. REACH IS DECLARED PER COMPARTMENT AND AN UNDECLARED SITE RAISES. Silence about a site is not reach.

HOW A LOG-KILL IS DERIVED FROM A PUBLISHED RESPONSE RATE. A trial reports the share of dogs whose tumour
disappeared, shrank, or held. Each of those is a depth of kill, with its own prior in `facts.py` derived from the
geometry of what the examination can see. The agent's log-kill is the share-weighted sum. That is a DERIVATION with
stated inputs, not an assertion, and it is deliberately shallow: a complete response is at most three logs here,
because the bed-recurrence figures say a tumour that disappeared is not a tumour that is gone.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .escapes import CLASSES, ESCAPES, generic_escapes_by_class
from .evidence import fact, value
from .sites import SITES, SiteNotDeclared
from .universe import TIERS

#: Every compartment the site table computes in. An agent must say what it reaches in each.
COMPARTMENTS = ("primary", "bed", "in_transit", "node", "basin", "blood_borne", "spinal_bed", "barrier")
# "spinal_bed" was split out of "blood_borne" on 2026-12-31. The extradural spinal space sat in the
# blood-borne compartment, which is the one with seventeen sites in it, so `spinal_radiation` -- a beam over
# ONE VERTEBRA -- had to declare `blood_borne` to reach its own indication, and thereby bought full reach to
# spleen, liver, marrow, lung, heart, bone, prostate, blood and distant nodes. Reach MULTIPLIES the kill, so
# that is a local beam credited systemically: the cross-line rule is that a local route is not a free dose
# increase. It was not live (the agent is not in the reported programme) but any search over the catalogue
# could have picked it up against the one compartment that is open. Same defect class as a bundled site row.

#: Classes a barrier does not pass, each for a stated physical reason rather than for want of a figure.
ANTIBODY_CLASSES = ("checkpoint", "kit_antibody")       # 150 kDa proteins do not cross an intact barrier
LOCAL_CLASSES = ("surgery", "node_surgery", "injected", "electro", "cytokine_local", "virus")
#: A beam reaches a compartment by geometry, so a barrier that stops a molecule does not stop it. What limits it
#: is where the field can be placed, which is handled by each field being its own agent with its own reach.
BEAM_CLASSES = ("radiation",)


class ReachNotDeclared(KeyError):
    """Raised when an agent is asked about a compartment it never declared."""


@dataclass(frozen=True)
class Agent:
    key: str
    name: str
    treatment_class: str
    tier: str
    reaches: tuple                      # compartments
    complete_response_fact: str = ""
    partial_or_overall_fact: str = ""
    stable_fact: str = ""
    cycles: float = 1.0
    days: float = 0.0
    harm_agent: str = ""                # the agent string in harm.LEDGER, where it has one
    kill_is_assumed: bool = False
    note: str = ""

    def outcome_derived_log_kill(self) -> float:
        """Depth read from freedom-from-disease rather than from a response, for the one agent that has it.

        One cell left regrows, so the share of dogs still free of disease is the share holding no founder. Taking
        the treated and the comparator share and reading both as Poisson, the logs the treatment adds are
        log10(-ln(comparator) / -ln(treated)). Nothing here passes through the response-to-logs priors.
        """
        treated = value("metastasis_free_six_months_radiation_and_natural_killer_cells")
        comparator = value("metastasis_free_six_months_on_radiation_alone")
        import math as _m
        return _m.log10(-_m.log(comparator) / -_m.log(treated))

    def log_kill(self, cr_logs=None, pr_logs=None, sd_logs=None) -> float:
        """Share-weighted depth of kill, from this agent's own published response shares."""
        cr_logs = value("logs_of_kill_for_a_complete_response") if cr_logs is None else cr_logs
        pr_logs = value("logs_of_kill_for_a_partial_response") if pr_logs is None else pr_logs
        sd_logs = value("logs_of_kill_for_stable_disease") if sd_logs is None else sd_logs
        cr = fact(self.complete_response_fact).value if self.complete_response_fact else 0.0
        overall = fact(self.partial_or_overall_fact).value if self.partial_or_overall_fact else 0.0
        sd = fact(self.stable_fact).value if self.stable_fact else 0.0
        partial = max(overall - cr, 0.0)
        return cr * cr_logs + partial * pr_logs + sd * sd_logs

    def reach_fraction(self, compartment: str) -> float:
        """What share of its systemic exposure this agent achieves in a compartment.

        One compartment in this line is not simply reached or not. Behind the blood-aqueous barrier a small
        unbound molecule arrives at roughly its free fraction, measured in the dog, and an antibody does not
        arrive at all. Kill is linear in dose in this model, so the reach multiplies the log-kill; that is
        conservative and it is stated rather than assumed.
        """
        if not self.reaches_compartment(compartment):
            return 0.0
        if compartment == "barrier":
            if self.treatment_class in BEAM_CLASSES:
                return 1.0          # a beam crosses a barrier; its limit is where the field can be placed
            if self.treatment_class in ANTIBODY_CLASSES:
                return 0.0          # a 150 kDa protein does not cross an intact barrier
            if self.treatment_class in LOCAL_CLASSES:
                return 0.0
            return value("aqueous_humour_to_plasma_fraction")
        return 1.0

    def reaches_compartment(self, compartment: str) -> bool:
        if compartment not in COMPARTMENTS:
            raise ReachNotDeclared("no compartment named %r" % compartment)
        return compartment in self.reaches

    def reaches_site(self, site_key: str) -> bool:
        if site_key not in SITES:
            raise SiteNotDeclared("no site named %r" % site_key)
        c = SITES[site_key].compartment
        return bool(c) and self.reaches_compartment(c)

    def defeated_by(self) -> tuple:
        """Every route in the escape table that defeats this agent's class."""
        return tuple(e.key for e in ESCAPES.values() if self.treatment_class in e.defeats)

    def whole_tumour_routes_against_it(self) -> tuple:
        return tuple(generic_escapes_by_class()[self.treatment_class])


_LOCAL = ("primary", "bed")
_LOCOREGIONAL = ("primary", "bed", "in_transit", "node", "basin")
_SYSTEMIC = ("primary", "bed", "in_transit", "node", "basin", "blood_borne", "spinal_bed")
_SYSTEMIC_SMALL_MOLECULE = _SYSTEMIC + ("barrier",)
_EVERYWHERE = _SYSTEMIC + ("barrier",)

_A = (
    # ---- operations -----------------------------------------------------------------------------------------------
    Agent("excision", "Removing the primary with a margin", "surgery", "exists today", _LOCAL,
          complete_response_fact="", partial_or_overall_fact="", cycles=1.0, days=1.0, harm_agent="removing the primary",
          note="Kill is not derived from a response rate here: an operation removes the mass outright. Its depth is "
               "set by what is LEFT, which is the residual-burden prior, so the closing code reads it from there."),
    Agent("node_removal", "Removing the mapped draining node", "node_surgery", "exists today", ("node",),
          cycles=1.0, days=1.0, harm_agent="removing the draining node",
          note="Reaches the sentinel node only. The rest of the basin is a separate row and a separate decision."),

    # ---- radiation --------------------------------------------------------------------------------------------------
    Agent("bed_radiation", "A full course of radiation to the wound bed", "radiation", "exists today", _LOCAL,
          cycles=1.0, days=21.0, harm_agent="radiation",
          note="Kill read from the bed-recurrence rates rather than a response rate, since it is given to a bed with "
               "no measurable mass: 20 of 302 irradiated beds regrew, against 7 of 30 left alone."),
    Agent("node_radiation", "Preventive irradiation of the draining nodes", "radiation", "exists today",
          ("node", "basin"), cycles=1.0, days=21.0, harm_agent="radiation",
          note="Six high-grade dogs given it went past 2,381 days free of progression against 197 in fourteen that "
               "were not. Six dogs, so the figure is a direction, not a rate."),
    Agent("coarse_radiation", "A few large fractions to measurable tumour", "radiation", "exists today", _LOCAL,
          complete_response_fact="coarse_radiation_toceranib_prednisone_complete_response",
          partial_or_overall_fact="coarse_radiation_toceranib_prednisone_response",
          cycles=1.0, days=21.0, harm_agent="radiation",
          note="The response is measured WITH the kinase inhibitor and the steroid, so it is the trio's and is not "
               "attributed to radiation alone."),

    # ---- local agents ------------------------------------------------------------------------------------------------
    Agent("injected_agent", "Tigilanol tiglate injected into the tumour", "injected", "exists today", ("primary",),
          complete_response_fact="injected_agent_complete_response_one_dose",
          partial_or_overall_fact="injected_agent_complete_response_one_dose",
          cycles=1.0, days=28.0, harm_agent="the injected local agent",
          note="Reaches the injected mass and nothing else, not even the bed around it."),
    Agent("electrochemotherapy", "Chemotherapy driven in by electric pulses", "electro", "exists today", _LOCAL,
          complete_response_fact="electrochemotherapy_complete_response_low_grade",
          partial_or_overall_fact="electrochemotherapy_complete_response_low_grade",
          cycles=1.0, days=28.0, harm_agent="electric-pulse chemotherapy",
          note="Its low-grade and high-grade figures differ by more than any other agent's (27 of 27 against about 5 "
               "of 12), so the stratum decides this one."),

    # ---- systemic drugs -----------------------------------------------------------------------------------------------
    Agent("vinblastine", "Vinblastine with prednisolone", "vinca", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          complete_response_fact="vinblastine_prednisone_complete_response_gross",
          partial_or_overall_fact="vinblastine_prednisone_response_gross",
          cycles=4.0, days=84.0, harm_agent="vinblastine"),
    Agent("lomustine", "Lomustine", "nitrosourea", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          partial_or_overall_fact="lomustine_observed_response_randomised",
          cycles=4.0, days=84.0, harm_agent="lomustine",
          note="The BLINDED figure is used, not the fourfold higher single-arm one. Its liver harm is a death in the "
               "ledger, which no dose reduction undoes."),
    Agent("chlorambucil", "Chlorambucil with prednisolone", "oral_alkylator", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          partial_or_overall_fact="chlorambucil_prednisolone_response", cycles=6.0, days=180.0,
          harm_agent="chlorambucil",
          note="No toxicity was detected in 21 dogs, which is a count of zero and not a rate of zero."),
    Agent("prednisolone", "Prednisolone", "steroid", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          partial_or_overall_fact="prednisolone_response_before_surgery", cycles=1.0, days=14.0,
          harm_agent="prednisolone",
          note="It also antagonises the immune treatments, which is a programme conflict, not an escape."),
    Agent("toceranib", "Toceranib at four fifths of the label dose", "kit_inhibitor", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          complete_response_fact="toceranib_complete_response_all_treated",
          partial_or_overall_fact="toceranib_response_blinded",
          cycles=6.0, days=180.0, harm_agent="toceranib at four fifths of the dose",
          note="The BLINDED response is used (32 of 86), not the open 62 of 145, because tumours of this kind shrank "
               "in 5 of 63 placebo dogs. The reduced dose is chosen because response was flat between the two doses "
               "while dose changes fell from 70 of 145 to 8 of 40."),
    Agent("masitinib", "Masitinib", "kit_inhibitor", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          complete_response_fact="masitinib_complete_response_measurable",
          partial_or_overall_fact="masitinib_response_measurable",
          cycles=6.0, days=180.0, harm_agent="masitinib",
          note="Its 32 of 39 is the highest response in the catalogue and comes from a retrospective series; the "
               "randomised trials of the same drug measured a time-to-progression gain, not that response rate."),
    Agent("imatinib", "Imatinib", "kit_inhibitor", "exists today", _SYSTEMIC_SMALL_MOLECULE,
          partial_or_overall_fact="imatinib_response", cycles=2.0, days=63.0,
          harm_agent="imatinib",
          note="A human drug with published canine dosing. No harm figures are registered for it in this disease, so "
               "it cannot enter a programme until the class assumption is charged for it."),

    # ---- antibodies -----------------------------------------------------------------------------------------------
    Agent("checkpoint_antibody", "The caninised anti-PD-1 antibody", "checkpoint", "exists today", _SYSTEMIC,
          partial_or_overall_fact="checkpoint_antibody_response_sponsor_trial",
          cycles=6.0, days=168.0, harm_agent="the checkpoint antibody",
          note="Two trials disagree: 12 of 26 responses for the sponsor, and 13 of 18 progressing at 116 days "
               "independently. The sponsor figure is carried as the response and the independent one as the "
               "durability, because that is what each measured."),
    Agent("kit_antibody", "An anti-KIT antibody", "kit_antibody", "near future", _SYSTEMIC,
          partial_or_overall_fact="kit_antibody_partial_response", cycles=1.0, days=28.0,
          harm_agent="the anti-KIT antibody",
          note="Phase one in dogs with this disease. ONE DOSE, not a course: the antibody is humanised, anti-drug "
               "antibodies appeared in 11 of 12 dogs within three weeks, serum fell below detection after a second "
               "infusion, and the dose-limiting toxicity of the two-dose arms was acute hypersensitivity, so the "
               "maximum tolerated dose is 10 mg/kg given once. The catalogue carried it at six cycles over 168 days, "
               "which its own source rules out. 3 partial responses in the 6 dogs given that dose; the primary was "
               "clear afterwards in 2 of 11 and a known node deposit in 3 of 4. It also lowers normal mast cells."),

    # ---- immunotherapy ------------------------------------------------------------------------------------------------
    Agent("virus", "Sendai virus injected into the tumour", "virus", "near future", ("primary", "bed"),
          complete_response_fact="sendai_virus_complete_response",
          partial_or_overall_fact="sendai_virus_complete_response", cycles=4.0, days=56.0,
          harm_agent="the injected virus",
          note="Five of six dogs cleared and stayed clear two to three years, uncontrolled and in six dogs. The "
               "strongest-looking number in the catalogue and the weakest-supported."),
    Agent("cytokine_local", "Interleukin-12 gene transfer at the tumour", "cytokine_local", "near future", ("primary",),
          partial_or_overall_fact="electrochemotherapy_interleukin12_cells_drastically_reduced",
          cycles=1.0, days=56.0, harm_agent="electric-pulse chemotherapy",
          note="Given with electric-pulse chemotherapy, so the effect is the pair's. Regulatory T cells rose at four "
               "weeks, which is its own escape route."),
    Agent("chaperone_inhibitor", "An HSP90 inhibitor", "chaperone", "near future", _SYSTEMIC,
          cycles=4.0, days=84.0, kill_is_assumed=True,
          note="Responses in dogs with this disease in a phase one trial of mixed tumours, and the target is present "
               "in 27 of 27 tumours, but the trial publishes no denominator for this disease. KILL IS ASSUMED, so it "
               "is OUT of the catalogue a closure is searched over and is reported separately."),

    # ---- two radiation fields placed AT a barrier site. A beam's reach is geometric, not pharmacological: it
    # ---- does not care what a barrier passes, which is why these are the only agents that reach the barrier
    # ---- compartment in full. Each is charged for its own late injury, in its own organ.
    Agent("spinal_radiation", "A radiation field over the affected vertebra", "radiation", "exists today",
          ("barrier", "spinal_bed"), complete_response_fact="coarse_radiation_toceranib_prednisone_complete_response",
          partial_or_overall_fact="coarse_radiation_toceranib_prednisone_response",
          cycles=1.0, days=21.0, harm_agent="radiation to the spine",
          note="The route for an intradural lesion, which no drug in this catalogue reaches at better than a third "
               "of its plasma level. Its cost is late injury to the cord, carried as a floor."),
    Agent("ocular_radiation", "A radiation field over the eye", "radiation", "exists today",
          ("barrier",), complete_response_fact="coarse_radiation_toceranib_prednisone_complete_response",
          partial_or_overall_fact="coarse_radiation_toceranib_prednisone_response",
          cycles=1.0, days=21.0, harm_agent="radiation to the eye",
          note="Arithmetically it closes the front of the eye. It is reported separately because of what it costs: "
               "severe eye injury in 17 of 29 dogs whose globe sat in the beam. Wes ruled out removing the eye, so "
               "eyesight is something this programme has to keep, and the eye has a budget of its own."),

    # ---- the missing axis. Its depth does NOT come from a response rate, which is why it is priced apart.
    Agent("natural_killer_cells", "Natural killer cells grown from the dog and given with radiation",
          "innate_cells", "near future", _LOCOREGIONAL + ("blood_borne", "spinal_bed"),
          cycles=1.0, days=42.0, harm_agent="the transferred innate cells",
          note="Ten dogs with spontaneous osteosarcoma, focal radiation and the dog's own natural killer cells into "
               "the tumour: five free of metastasis at six months, one alive at 17.9 months. The readout is freedom "
               "from METASTASIS, not a response, so this agent's depth is derived from an outcome and is the only "
               "one in the catalogue that does not pass through the response-to-logs priors. Near future: the "
               "modality is in dogs with spontaneous tumours, the expansion is published (19-fold in 14 days, "
               "granzyme B and NKp46 near 100%), and the path to this disease is the same procedure. Indirect, "
               "because the disease is osteosarcoma. No harm figures are registered in this disease, so it cannot "
               "enter a scored programme until its load is charged."),

    # ---- two candidates aimed at the two routes that bind, both with their kill ASSUMED and therefore OUT of the
    # ---- catalogue a closure is searched over. They are on the record because a class is excluded only for a
    # ---- stated scientific reason, never for having no canine number -- and the reason here is that neither has
    # ---- a depth anybody can derive yet, not that the mechanism is wrong.
    Agent("phagocyte_checkpoint_blocker", "A canine SIRP-alpha fusion that blocks the do-not-eat-me signal",
          "phagocyte_checkpoint", "near future", _SYSTEMIC, cycles=6.0, days=168.0, kill_is_assumed=True,
          note="Aimed squarely at the innate route the body's answer turns on. The canine axis is conserved, the "
               "canine-specific molecule has been made, it drives phagocytosis of canine cancer cells, it works "
               "alone in a mouse carrying canine lymphoma, and with a tumour-specific antibody it cured every such "
               "mouse. What it has no figure for is a depth of kill in a dog, so it contributes nothing to any "
               "closure here and is reported separately. Its natural partner in this catalogue is the anti-KIT "
               "antibody, which is the tumour-specific antibody this disease already has."),
    Agent("bcl2_blocker", "A pan-Bcl-2 blocker", "bh3_mimetic", "near future", _SYSTEMIC_SMALL_MOLECULE,
          cycles=6.0, days=168.0, kill_is_assumed=True,
          note="Aimed at the other route that binds, raised survival proteins. Neoplastic mast cells express "
               "Mcl-1, Bcl-2 and Bcl-xL, and a pan-blocker halved growth of the canine mastocytoma line C2 at 0.74 "
               "micromolar with apoptosis confirmed and on-target resistance when the proteins were forced back "
               "up. Growth inhibition in a line is not a kill per day in a dog, so the depth stays assumed. Note "
               "the pan requirement: a selective Bcl-2 blocker leaves Mcl-1, and Mcl-1 is the one these cells "
               "lean on."),
)

AGENTS: dict = {a.key: a for a in _A}


def agent(key: str) -> Agent:
    try:
        return AGENTS[key]
    except KeyError:
        raise KeyError("no agent named %r in the Mast cell catalogue" % key) from None


def catalogue(include_assumed: bool = False, include_theoretical: bool = False) -> tuple:
    """The agents a closure may be searched over. Assumed kill rates and theoretical agents are out by default."""
    return tuple(a for a in _A
                 if (include_assumed or not a.kill_is_assumed)
                 and (include_theoretical or a.tier != "theoretical"))


def agents_reaching(site_key: str, **kw) -> tuple:
    return tuple(a for a in catalogue(**kw) if a.reaches_site(site_key))


def check() -> dict:
    keys = [a.key for a in _A]
    if len(keys) != len(set(keys)):
        raise AssertionError("an agent key appears twice")
    from . import harm as harm_module
    for a in _A:
        if a.treatment_class not in CLASSES:
            raise KeyError("agent %s names unknown treatment class %r" % (a.key, a.treatment_class))
        if a.tier not in TIERS:
            raise ValueError("agent %s has unknown tier %r" % (a.key, a.tier))
        for c in a.reaches:
            if c not in COMPARTMENTS:
                raise ReachNotDeclared("agent %s claims to reach unknown compartment %r" % (a.key, c))
        for f in (a.complete_response_fact, a.partial_or_overall_fact, a.stable_fact):
            if f:
                fact(f)
        if a.harm_agent and not harm_module.harms_of(a.harm_agent):
            raise KeyError("agent %s points at harm agent %r, which the ledger does not hold" % (a.key, a.harm_agent))
    unpriced = [a.key for a in _A if not a.harm_agent]
    return {"agents": len(_A),
            "in_the_catalogue": len(catalogue()),
            "by_tier": {t: sum(1 for a in _A if a.tier == t) for t in TIERS},
            "kill_assumed_and_excluded": [a.key for a in _A if a.kill_is_assumed],
            "no_harm_figures_registered": unpriced,
            "classes_with_no_agent": sorted(c for c in CLASSES if not any(a.treatment_class == c for a in _A))}
