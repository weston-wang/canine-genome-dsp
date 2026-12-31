"""Object model for the blood line, in which coverage is DERIVED rather than asserted.

This is a PORT of `core/regimen.py` (the lymph node line's object model), not an import of it.
The reference is number-free but written around one disease: its signalling layers are the
B-cell receptor chain, its axes are that disease's axes, and its one transport lesion is a
boolean. Porting rather than editing keeps the two lines independent, and the inventory below
says what happened to every component so the port cannot be mistaken for the reference or for a
partial copy of it.

    component of core/regimen.py            here
    --------------------------------------  -----------------------------------------------------
    Escape / Agent / Regimen                PORTED, same names and roles
    coverage derived, never typed           PORTED (`Agent.defeated_by`)
    position on a serial axis (Layer)       ADAPTED: the serial chain is receptor kinase -> RAS ->
                                            MEK -> ERK, the one serial pathway with measured
                                            lesions in dogs with this disease
    antigen display (removes_antigen)       ADAPTED: evaluated over a whole ROUTE, so two lesions
                                            that each remove one target of a two-target construct
                                            defeat it together; and against what each lineage
                                            stratum displays at all
    efflux (boolean pair)                   ADAPTED: generalised to defeat tags, because this
                                            disease has many transport and activation lesions with
                                            different drug sets
    generic defeat tags                     PORTED, but a tag is an enum member: an unknown name
                                            fails at import instead of matching nothing
    axis independence (inferred from an     ADAPTED: must be declared. An escape that confers
      escape having no other effect)        nothing raises, where the reference silently read it
                                            as defeating its whole axis
    division gating (requires_division)     PORTED
    effective kill = potency x access       ADAPTED: potency is per lineage stratum, access is per
      x duty                                compartment, and all three are LEDGER KEYS, so a kill
                                            cannot be computed from a number without provenance.
                                            A compartment an agent has no stated access to raises
    obtainable (boolean)                    ADAPTED: three tiers (exists today, near future,
                                            theoretical), repo rule 13
    escape_presence_probability             PORTED to `blood_escapes`, with the rate derived there
    (not in the reference)                  ADDED: delivery route as a field of the agent, so that
                                            delivery is an axis the model can search

No number appears in this file. Every quantity an agent carries is the key of a ledger entry.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum, IntEnum
from typing import Callable, Iterable, Mapping, Optional


class ModelDefect(AssertionError):
    """Raised when an escape or agent is declared in a way the model cannot evaluate."""


class MissingAccess(KeyError):
    """Raised when an agent is asked for its kill in a compartment it has no stated access to."""


class Stratum(Enum):
    B_ALL = "acute lymphoid, B lineage"
    T_ALL = "acute lymphoid, T lineage"
    AML = "acute myeloid"
    AUL = "acute undifferentiated or lineage-ambiguous"


ALL_STRATA = frozenset(Stratum)
LYMPHOID = frozenset({Stratum.B_ALL, Stratum.T_ALL})


class Compartment(Enum):
    SYSTEMIC = "blood, marrow and every organ with no barrier"
    CSF = "spinal fluid and the membranes it bathes"
    CNS_PARENCHYMA = "brain and spinal cord tissue behind the blood-brain barrier"
    EYE_ANTERIOR = "front of the eye: iris, ciliary body, aqueous"
    EYE_POSTERIOR = "back of the eye behind the blood-retinal barrier: retina, vitreous"


class Axis(Enum):
    CYTOTOXIC = "DNA damage and mitotic poisons"
    GLUCOCORTICOID = "steroid-receptor killing of lymphoid cells"
    METABOLIC = "a nutrient the blast cannot make for itself"
    APOPTOSIS = "direct triggering of the cell-death machinery"
    KINASE_SIGNAL = "receptor kinase -> RAS -> MEK -> ERK growth signalling (serial)"
    EPIGENETIC = "DNA-methylation and chromatin drugs"
    IMMUNE_EFFECTOR = "killing by immune cells or antibodies"
    RADIATION = "ionising radiation, external or carried to the cell"
    CELL_STATE = "the state of the cell rather than a pathway in it"
    HOST = "the patient's own handling of the treatment"


#: Axes on which an agent sits at a POSITION and reaches only lesions upstream of itself.
SERIAL_AXES = (Axis.KINASE_SIGNAL,)


class Layer(IntEnum):
    NONE = -1
    RECEPTOR = 0     # FLT3, KIT
    RAS = 1
    MEK = 2
    ERK = 3


class Tag(Enum):
    """A way of defeating an agent. An escape CONFERS tags; an agent is VULNERABLE to tags."""

    EFFLUX_PUMP = "pumped out of the cell by P-glycoprotein"
    NUCLEOSIDE_UPTAKE = "not carried into the cell by the nucleoside transporter"
    NUCLEOSIDE_ACTIVATION = "not converted to its active form by deoxycytidine kinase"
    NUCLEOTIDE_HYDROLYSIS = "active triphosphate broken down inside the cell"
    NUCLEOTIDASE = "monophosphate stripped by a nucleotidase before it can act"
    THIOPURINE_METABOLISM = "thiopurine nucleotides not made or not kept"
    MISMATCH_TOLERANCE = "damage that kills through mismatch repair is no longer read"
    FOLATE_PATHWAY = "antifolate not retained in the cell"
    STEROID_RECEPTOR = "steroid receptor or its co-factor lost"
    ASPARAGINE_SELF_SUPPLY = "cell makes its own asparagine"
    ASPARAGINE_FROM_STROMA = "marrow support cells feed it asparagine"
    ENZYME_NEUTRALISED = "the patient's antibodies neutralise the enzyme"
    ALKYLATOR_DETOXIFICATION = "activated oxazaphosphorine detoxified by aldehyde dehydrogenase"
    TOPOISOMERASE_ALTERED = "topoisomerase II reduced or altered"
    TUBULIN_ALTERED = "tubulin altered"
    P53_BLOCK = "DNA damage no longer triggers cell death"
    BCL2_INDEPENDENCE = "survival no longer depends on BCL2"
    HYPOMETHYLATOR_METABOLISM = "hypomethylating drug not activated"
    STROMAL_ADHESION = "anchored to marrow support cells that block drug-induced death"
    LOW_LET_RESISTANCE = "survives sparsely ionising radiation (low oxygen, efficient repair)"
    NOT_YET_MALIGNANT = "carries the founding lesion but none of the blast's dependencies"
    CLASS_TWO_DOWN = "class II tissue-type molecules switched down"
    CLASS_ONE_LOST = "class I tissue-type molecules lost"
    MISMATCHED_SET_DELETED = "the tissue-type set the donor does not share deleted from the blast"
    T_CELL_INHIBITION = "ligands that switch off T cells"
    NK_INHIBITION = "self tissue type holding natural killer cells off"
    EFFECTOR_NOT_PERSISTING = "the infused cells do not last"
    DONOR_IMMUNITY_LOST = "the graft fails or the host's own marrow returns"
    IMMUNOSUPPRESSED_EFFECTOR = "effector held down by the drugs given to prevent graft disease"
    # ---- the effector side: a killing CELL or the complement system is blunted without the
    # blast losing the antigen the agent binds. Found by auditing the escape list against the
    # list of KILLING MECHANISMS rather than against the drug-resistance literature, which is
    # where the rest of this vocabulary came from.
    COMPLEMENT_BRAKE = "complement regulators turned up"
    ACTIVATING_LIGAND_SHED = "activating ligands shed as soluble decoys"
    DO_NOT_EAT_ME = "the phagocyte's do-not-eat-me signal"


class Taxon(Enum):
    """Independent classes of escape. The enumeration is audited against this list so that no
    class is empty by omission; a class the model implements somewhere else must say where."""

    TRANSPORT = "getting the drug into the cell and keeping it there"
    ACTIVATION = "activating the drug or inactivating it"
    TARGET = "the drug's target is altered"
    DAMAGE_RESPONSE = "damage is repaired, tolerated, or no longer kills"
    SURVIVAL_SIGNALLING = "another pathway carries the survival signal"
    CELL_STATE = "quiescence, stemness, lineage plasticity"
    MICROENVIRONMENT = "protection supplied by the tissue the cell sits in"
    IMMUNE_EVASION = "the cell hides from or disarms immune killing"
    EFFECTOR_FAILURE = "the immune treatment itself fails in the patient"
    HOST_PHARMACOLOGY = "the patient neutralises the drug or cannot take enough of it"
    CLONAL_EVOLUTION = "mutation supply rises, so every other escape arises faster"
    SECOND_DISEASE = "a clone that is not this leukaemia, before or after it"
    SANCTUARY = "a place the treatment does not reach"


class Reach(Enum):
    """HOW MUCH OF THE TUMOUR carries a standing escape -- which is a different question from how
    many DOGS carry it, and the third quantity this line has found sharing a field with another.

    `Presence.CERTAIN` was bundling "every blast in this dog has it" with "some blasts in every dog
    have it". The difference decides whether a mechanism can stop a RESPONSE. A pre-leukaemic clone
    that survives chemotherapy, a quiescent stem cell and a blast sheltering against marrow stroma
    are all present in essentially every dog, and none of them prevents the bulk of the tumour going
    out of sight; they are why the disease comes back. Charging them against a response made the
    model say the four-drug backbone cannot produce a remission in half of dogs, against a measured
    twelve of twenty-one."""
    WHOLE_TUMOUR = "a property of the blasts in this dog"
    SUBPOPULATION = "present in every tumour, but only in part of it"


class PrevalenceSense(Enum):
    """What an escape's prevalence keys MEAN. A key is decoration until this says otherwise, which
    is deliberate: on this line the keys sat unread for the whole of stage one, and two of them say
    the OPPOSITE of the escape (the share of dogs whose blasts still HAVE the transporter) while
    three more are about something else entirely (how many cases cannot be typed). Reading a key
    without declaring its sense is the same defect this line already found twice -- two different
    quantities sharing one field."""
    AS_GIVEN = "the share of dogs whose disease carries this escape"
    COMPLEMENT = "the share of dogs whose disease does NOT carry it, so the escape is one minus it"
    NOT_A_PREVALENCE = "related figures that may not be read as a share of dogs carrying it"


class Effect(Enum):
    """WHAT KIND OF THING AN AGENT'S EFFECT IS, which is not the same question as how big it is.

    FOUR kinds, and conflating them is a defect three other lines have now reported from different
    directions -- one converted a one-off delay into a continuous kill and over-stated an agent
    elevenfold on a ten-year horizon; another set a measured cure fraction to zero because no curve
    would fit nine dogs; a third scored an ARRESTING agent as a kill against a shrinking baseline,
    which came out NEGATIVE, so an agent that removed most of the growth rate was credited with
    nothing at all.

    RATE                a kill per day while the agent is being given. Most drugs.
    ONE_OFF_CLEARANCE   a single event with a MEASURED probability of clearing the compartment it
                        acts on. A tissue-matched graft replacing the marrow is the only agent in
                        this catalogue with a measured result at the ten-year end of the question,
                        and it is not a rate: either the donor marrow takes and holds, or it does
                        not. Forcing it into a per-day kill would either discard the measurement or
                        invent a rate to match it.
    CONDITIONING        no therapeutic kill of its own; it exists to let another agent work.
                        Whole-body irradiation in this disease's own canine series is conditioning
                        for the graft, and crediting it with a per-day kill of its own -- in brain
                        tissue, for ten years, from a single exposure -- is exactly the conversion
                        the other line found. Its ACCESS is still recorded, because a photon has no
                        barrier, and its TOXICITY is still charged wherever the beam lands.
    """
    RATE = "a kill per day while it is given"
    ONE_OFF_CLEARANCE = "one event with a measured probability of clearing the compartment"
    ARREST = ("a multiplier on the growth rate rather than a subtraction from it: the agent slows "
              "division without killing. KILLING SUBTRACTS FROM A RATE, ARREST MULTIPLIES IT, and "
              "the two cannot be carried in one term. Arrest lowers a bar that every route and "
              "every site share, so it helps everywhere at once -- but multiplying a rate can "
              "never drive it below zero, so an arresting agent CANNOT contribute to going below "
              "one cell, however good it looks on a scan. On this line, where the question is "
              "explicitly eradication, that makes it worth nothing towards the verdict and "
              "something towards every margin")
    CONDITIONING = "no kill of its own; it lets another agent work"


class Presence(Enum):
    CERTAIN = "present in every patient, or a state any cell can enter: must be closed outright"
    PER_DIVISION = "arises by mutation: reachable when enough divisions have happened"
    HOST = "a property of the patient: a probability per patient, not per cell"


class RateModel(Enum):
    NONE = "not a mutation"
    ACTIVATING_CHANGE = "one of a few specific single-base changes"
    ONE_COPY_LOSS = "inactivation of one gene copy is enough"
    BOTH_COPIES_LOSS = "both gene copies must go"
    SECOND_COPY_EVENT = "one event that replaces a chromosome arm with its partner"
    HOST_PROBABILITY = "probability per patient, from the ledger"


class DogEvidence(Enum):
    """How close the evidence for an escape comes to a dog with this disease. Ordered."""

    DOG_THIS_DISEASE = "measured in dogs with this disease"
    DOG_THIS_DISEASE_CELLS = "shown in canine cells of this disease in culture"
    DOG_OTHER_DISEASE = "measured in dogs, with another disease or healthy"
    HUMAN_THIS_DISEASE = "measured in people with this disease"
    # Added when an effector-side escape turned out to have human evidence from a NEIGHBOURING
    # disease and nowhere to be graded: the vocabulary could say "human, this disease" or "drug
    # class" and nothing between, so such evidence had to be graded either too high or too low.
    HUMAN_OTHER_DISEASE = "measured in people, with another blood cancer"
    ANIMAL_MODEL = "shown in a rodent model"
    CLASS = "known for the drug class; no paper on it was fetched for this line"


class Tier(Enum):
    EXISTS_TODAY = "licensed, used off-label, or in trials in dogs"
    NEAR_FUTURE = "clinical-stage evidence of the modality, a stated path to the dog"
    THEORETICAL = "no clinical evidence of the mechanism anywhere; never counts"


class Delivery(Enum):
    ORAL = "by mouth"
    INTRAVENOUS = "into a vein"
    SUBCUTANEOUS = "under the skin"
    INFUSION = "continuous intravenous infusion"
    INTRATHECAL = "into the spinal fluid"
    INTRAVENTRICULAR = "into the brain's fluid spaces through a reservoir"
    INTRAVITREAL = "into the eye"
    TOPICAL_OCULAR = "onto or beside the eye"
    EXTERNAL_BEAM = "radiation from outside, to a field"
    WHOLE_BODY_IRRADIATION = "radiation from outside, to the whole body"
    TARGETED_RADIONUCLIDE = "a radioactive atom carried to the cell by an antibody"
    CELL_INFUSION = "living cells given into a vein"
    APHERESIS = "cells removed from the blood by machine"


class Scope(Enum):
    """WHOSE FACT AN ESCAPE IS, which decides whether it may be declined in one compartment and
    not another.

    The route search runs PER COMPARTMENT, so the same dog can be handed a different escape set at
    each site. For a property of the blast clone that is right: a sanctuary clone can genuinely
    carry different genetics from the one in the blood. For a fact about the DOG or about the
    PROGRAMME it is wrong, and it is wrong in the flattering direction -- declining such a fact in
    one compartment makes that compartment look better, and nothing in the per-compartment answer
    shows that the same dog was charged it elsewhere.

    This line already said as much in words (B.6: agent and programme properties are "correctly
    charged to every dog, but NOT dimensions of a dog type") and the code did not implement it.
    """

    CLONE_LOCAL = "a property of the blast clone, which may differ between compartments"
    DOG_WIDE = "a fact about this dog, true of it everywhere"
    PROGRAMME_WIDE = "a fact about the programme being given, true wherever it is given"


@dataclass(frozen=True)
class Escape:
    key: str
    name: str
    taxon: Taxon
    axis: Axis
    presence: Presence
    dog_evidence: DogEvidence
    mechanism: str
    sources: tuple = ()
    rate_model: RateModel = RateModel.NONE
    host_probability_key: str = ""
    reach: "Reach" = Reach.WHOLE_TUMOUR
    prevalence_keys: tuple = ()
    prevalence_sense: "PrevalenceSense" = PrevalenceSense.NOT_A_PREVALENCE
    related_figures: tuple = ()      # figures about this escape that are NOT its prevalence
    layer: Layer = Layer.NONE
    confers: frozenset = frozenset()
    removes_antigens: frozenset = frozenset()
    axis_independence: bool = False
    requires_division: bool = True
    scope: Scope = Scope.CLONE_LOCAL
    scope_reason: str = ""
    strata: frozenset = ALL_STRATA

    def __post_init__(self) -> None:
        def bad(msg: str) -> None:
            raise ModelDefect(f"escape {self.key!r}: {msg}")

        if not all(isinstance(t, Tag) for t in self.confers):
            bad("confers something that is not a Tag")
        serial_lesion = self.axis in SERIAL_AXES and self.layer is not Layer.NONE
        if not (self.confers or self.removes_antigens or self.axis_independence
                or not self.requires_division or serial_lesion):
            bad("confers nothing. An escape must defeat something in a stated way; the reference "
                "model read an empty escape as defeating its whole axis, which this port refuses")
        if not self.strata or not self.strata <= ALL_STRATA:
            bad("needs at least one stratum")
        if self.scope is not Scope.CLONE_LOCAL and not self.scope_reason:
            bad("is not a property of the clone, so it must say in writing whose fact it is. "
                "The default is CLONE_LOCAL precisely because that is the only scope the "
                "per-compartment search may decline, so departing from it is the claim that "
                "needs an argument")
        if (self.presence is Presence.PER_DIVISION) != (self.rate_model in (
                RateModel.ACTIVATING_CHANGE, RateModel.ONE_COPY_LOSS, RateModel.BOTH_COPIES_LOSS,
                RateModel.SECOND_COPY_EVENT)):
            bad("a per-division escape needs a mutation model, and only such an escape has one")
        if (self.presence is Presence.HOST) != (self.rate_model is RateModel.HOST_PROBABILITY):
            bad("a host-side escape needs a host probability, and only such an escape has one")
        if (self.presence is Presence.HOST) != bool(self.host_probability_key):
            bad("a host-side escape names the ledger key of its probability")
        if not self.sources and self.dog_evidence is not DogEvidence.CLASS:
            bad("no source, so its evidence grade can only be CLASS")
        if not self.mechanism.strip():
            bad("no mechanism stated")


@dataclass(frozen=True)
class Agent:
    key: str
    name: str
    axis: Axis
    tier: Tier
    delivery: Delivery
    potency: Mapping            # Stratum -> ledger key: kill per day at full exposure
    access: Mapping             # Compartment -> ledger key: fraction of that exposure arriving
    duty: str                   # ledger key: fraction of the time the kill is on
    layer: Layer = Layer.NONE
    division_gated: bool = True
    antigen_targets: frozenset = frozenset()
    vulnerable_to: frozenset = frozenset()     # tags that defeat it outright
    effect: "Effect" = Effect.RATE
    clearance_key: str = ""     # ONE_OFF_CLEARANCE only: measured share of dogs cleared
    arrest_key: str = ""        # ARREST only: the share of the growth rate it removes
    retains: Mapping = field(default_factory=dict)   # Tag -> ledger key: fraction of kill KEPT
    resists_axis_independence: bool = False
    sources: tuple = ()
    note: str = ""

    def __post_init__(self) -> None:
        def bad(msg: str) -> None:
            raise ModelDefect(f"agent {self.key!r}: {msg}")

        if not all(isinstance(t, Tag) for t in self.vulnerable_to):
            bad("is vulnerable to something that is not a Tag")
        if not all(isinstance(t, Tag) for t in self.retains):
            bad("retains kill under something that is not a Tag")
        if set(self.retains) & set(self.vulnerable_to):
            bad("a tag either defeats it outright or leaves it a stated fraction, not both")
        if not all(isinstance(s, Stratum) for s in self.potency) or not self.potency:
            bad("potency must be keyed by at least one Stratum")
        if not all(isinstance(c, Compartment) for c in self.access) or not self.access:
            bad("access must be keyed by at least one Compartment")
        if (self.axis in SERIAL_AXES) != (self.layer is not Layer.NONE):
            bad("an agent has a layer exactly when it sits on a serial axis")

    def applies_in(self, stratum: Stratum) -> bool:
        return stratum in self.potency

    def defeated_by(self, route: Iterable[Escape], stratum: Stratum,
                    displayed: frozenset) -> Optional[str]:
        """Why this agent contributes nothing against a clone carrying every escape in `route`,
        or None if it still kills that clone. `displayed` is the set of antigens the stratum
        shows at all."""
        if not self.applies_in(stratum):
            return "no kill in this lineage"
        route = tuple(e for e in route if stratum in e.strata)

        if self.antigen_targets:
            removed = frozenset().union(*(e.removes_antigens for e in route)) if route else frozenset()
            if not (self.antigen_targets & displayed) - removed:
                return "every antigen it needs is absent from this lineage or removed by the route"

        hit = frozenset().union(*(e.confers for e in route)) & self.vulnerable_to if route else frozenset()
        if hit:
            return "defeated by: " + "; ".join(sorted(t.value for t in hit))

        if self.division_gated and any(not e.requires_division for e in route):
            return "acts only on dividing cells and the route includes a non-dividing state"

        for e in route:
            if self.axis in SERIAL_AXES:
                if e.axis is not self.axis:
                    return "a pathway drug is credited only against lesions on its own pathway"
                if not self.layer > e.layer:
                    return "the lesion sits at or below the point where it acts"
            elif (e.axis is self.axis and e.axis_independence
                    and not self.resists_axis_independence):
                return "the clone no longer depends on the whole axis it acts on"
        return None

    def kill(self, get: Callable[[str], float], stratum: Stratum, compartment: Compartment) -> float:
        """Per-day kill in one lineage at one site: potency x access x duty, all from the ledger."""
        if not self.applies_in(stratum):
            return 0.0
        if compartment not in self.access:
            raise MissingAccess(
                f"agent {self.key!r} has no stated access to {compartment.name}. An absent figure "
                "is not zero and is not full access; state it, with a source, or state zero with a "
                "reason.")
        if self.effect is not Effect.RATE:
            return 0.0           # a one-off clearance and a conditioning agent have no rate
        return get(self.potency[stratum]) * get(self.access[compartment]) * get(self.duty)

    def kill_against(self, route, get: Callable[[str], float], stratum: Stratum,
                     compartment: Compartment, displayed: frozenset) -> float:
        """Per-day kill against a clone carrying `route`: nothing if the route defeats the agent,
        otherwise its kill times the fraction it keeps under each partial defeat in the route.
        The default for any tag is outright defeat; a kept fraction exists only where the ledger
        holds one, so partial credit cannot be assumed."""
        if self.defeated_by(route, stratum, displayed) is not None:
            return 0.0
        kill = self.kill(get, stratum, compartment)
        # THE DOG'S OWN IMMUNE COMPETENCE, applied here because this is the single chokepoint both
        # the route search and the arithmetic pass through -- applying it in only one of them would
        # have the search pick a worst route against one kill and the arithmetic score it against
        # another. It is a property of the PATIENT, drawn once and shared, not one escape among
        # thirty-odd, and it is charged by WHICH EFFECTOR the agent recruits.
        from ..blood_immune_competence import kept_by
        kill *= kept_by(self.key, get)
        conferred = frozenset().union(*(e.confers for e in route if stratum in e.strata)) \
            if route else frozenset()
        for tag, key in self.retains.items():
            if tag in conferred:
                kill *= get(key)
        return kill


@dataclass(frozen=True)
class Regimen:
    name: str
    agents: tuple = ()
    doses: Mapping = field(default_factory=dict)   # agent key -> fraction of full dose

    def __post_init__(self) -> None:
        known = {a.key for a in self.agents}
        if len(known) != len(self.agents):
            raise ModelDefect(f"regimen {self.name!r}: an agent appears twice")
        stray = set(self.doses) - known
        if stray:
            raise ModelDefect(f"regimen {self.name!r}: dose given for {sorted(stray)}, "
                              "which is not in the regimen")

    def dose(self, agent: Agent) -> float:
        return self.doses.get(agent.key, 1.0)

    def survivors(self, route, stratum, displayed) -> tuple:
        return tuple(a for a in self.agents if a.defeated_by(route, stratum, displayed) is None)

    def kill_against(self, route, stratum, compartment, get, displayed, q: float = 1.0) -> float:
        """Combined per-day kill against a clone carrying `route`. `q` is the additivity exponent:
        kills combine as (sum k^q)^(1/q), so q = 1 is full addition and q = infinity credits only
        the single strongest surviving agent."""
        kills = [a.kill_against(route, get, stratum, compartment, displayed) * self.dose(a)
                 for a in self.agents]
        kills = [k for k in kills if k > 0]
        if not kills:
            return 0.0
        if math.isinf(q):
            return max(kills)
        # Factored so a large q cannot underflow to zero: the naive form returns 0.0 for q=50
        # when every kill is below 1.0, which reads as "no kill at all" where the intended answer
        # is "credit only the strongest". A conservative-looking wrong number is still wrong.
        live = [k for k in kills if k > 0.0]
        if not live:
            return 0.0
        top = max(live)
        return top * sum((k / top) ** q for k in live) ** (1.0 / q)

    def margin_against(self, route, stratum, compartment, growth, get, displayed,
                       q: float = 1.0) -> float:
        return self.kill_against(route, stratum, compartment, get, displayed, q) - growth

    def closes(self, routes, stratum, compartment, growth, get, displayed,
               q: float = 1.0) -> bool:
        return all(self.margin_against(r, stratum, compartment, growth, get, displayed, q) > 0
                   for r in routes)

    def weakest_link(self, routes, stratum, compartment, growth, get, displayed,
                     q: float = 1.0):
        return min(routes, key=lambda r: self.margin_against(r, stratum, compartment, growth,
                                                             get, displayed, q))

    def tier_mix(self) -> dict:
        mix = {t: 0 for t in Tier}
        for a in self.agents:
            mix[a.tier] += 1
        return mix

    @property
    def counts_toward_closure(self) -> bool:
        """Repo rule 13: a theoretical agent never counts."""
        return all(a.tier is not Tier.THEORETICAL for a in self.agents)


WHY_COVERAGE_IS_DERIVED = (
    "Coverage written as prose can be right in one module and wrong in another; coverage computed "
    "from what a lesion confers and what an agent is vulnerable to cannot.",
    "A clone is a ROUTE, a set of lesions in one cell, and an agent either still kills that clone "
    "or names the reason it does not.",
    "Delivery caps all of it: kill is potency x access x duty, per lineage and per compartment, "
    "and every factor is a ledger entry with a population and a source.",
)
