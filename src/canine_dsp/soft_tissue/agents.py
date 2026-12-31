"""Every treatment element the line may use, what it reaches, what it does and what it costs.

Three rules are made executable here.

1. **Reach is written out per site.** Each element carries one letter for every site in SITE_ORDER,
   so an element cannot silently be assumed to reach a compartment it has never been aimed at.
2. **Every element names the dependencies it has**, drawn from the same vocabulary the routes use
   to say what they defeat. The closure calculation deletes an element when the route being tested
   defeats one of its dependencies; an element with an undeclared dependency raises.
3. **Harm is charged per organ with the kind of event**, from a counted rate in a named source,
   and a death is charged as a death rather than as a severe event.

Tiers follow the project's rule: an element either exists today (licensed, off-label, or already
given to dogs in a trial) or is NEAR-FUTURE (the modality has clinical-stage evidence in dogs or
people, there is a stated path to the dog, and its effect can be transferred or outcome-calibrated).
Nothing purely theoretical is in the catalogue.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import evidence as ev
from .routes import (ANTHRACYCLINE, BED_ONLY, DEPENDENCIES, FIELD_LIMITED, GRADE_GATED, HOLDING,
                     T_CELL_DEPENDENT, INNATE_KILLER_DEPENDENT, MACROPHAGE_DEPENDENT, HOST_PRIMING,
                     FASCIAL_BARRIER, MARGIN_WIDTH, PROTRACTED, RADIATION, SINGLE_TARGET,
                     VASCULAR_SUPPLY)
from .sites import OUT_OF_SCOPE, SITE_OCCUPANCY, SITE_ORDER, Site

# Tiers.
EXISTS_TODAY = "exists today"
NEAR_FUTURE = "near-future: the modality is clinical-stage, with a path to the dog and a derived effect"
TIERS = (EXISTS_TODAY, NEAR_FUTURE)

# What an element acts on, matching the route bases.
LOCAL_COMPARTMENT = "the local compartment"
NODE_COMPARTMENT = "the node and the lymphatics"
DISTANT_COMPARTMENT = "cells seeded through the blood"
COMPARTMENTS = (LOCAL_COMPARTMENT, NODE_COMPARTMENT, DISTANT_COMPARTMENT)

# How an element enters the calculation.
ENDPOINT = "a measured programme endpoint: the share of dogs still holding live tumour"
MULTIPLIER = "a ratio applied to the failure probability of the programme it is added to"
CONVERTER = "it changes which measured endpoint applies, rather than multiplying one"
ENTRY_KINDS = (ENDPOINT, MULTIPLIER, CONVERTER)

REACHES, DOES_NOT_REACH, OUT = "Y", "-", "x"

# Organs and axes a harm is charged to. An element harms the organ it injures, never a pooled axis.
SKIN_AND_WOUND = "skin and wound"
BONE_IN_FIELD = "bone under the field"
EYE_IN_FIELD = "eye in or beside the field"
HEART = "heart"
BLADDER = "bladder"
MARROW = "marrow"
IMMUNE = "immune-mediated"
SYSTEMIC_INFLAMMATION = "systemic inflammation"
LIMB = "limb (loss of the part)"
SECOND_TUMOUR = "a second tumour in the treated field"
ORGANS = (SKIN_AND_WOUND, BONE_IN_FIELD, EYE_IN_FIELD, HEART, BLADDER, MARROW, IMMUNE,
          SYSTEMIC_INFLAMMATION, LIMB, SECOND_TUMOUR)

# Kinds of event, so that a budget cannot pool a wound breakdown with a dead bone.
WOUND_BREAKDOWN = "wound breaks down or becomes infected"
INFLAMMATION = "transient local inflammation"
DEAD_BONE = "bone dies under the field"
EYE_INJURY = "eyelid or corneal injury"
HEART_FAILURE = "clinical heart failure"
HAEMORRHAGIC_CYSTITIS = "haemorrhagic cystitis"
LOW_BLOOD_COUNTS = "low blood counts"
IMMUNE_EVENT = "anaphylaxis, hypotension or tumour haemorrhage"
FEVER = "fever"
AMPUTATION_EVENT = "the limb is gone"
NEW_TUMOUR = "a new tumour in the irradiated field"
EVENT_KINDS = (WOUND_BREAKDOWN, INFLAMMATION, DEAD_BONE, EYE_INJURY, HEART_FAILURE,
               HAEMORRHAGIC_CYSTITIS, LOW_BLOOD_COUNTS, IMMUNE_EVENT, FEVER, AMPUTATION_EVENT,
               NEW_TUMOUR)


class UnknownAgent(KeyError):
    """An element name that is not in the catalogue."""


class ReachNotDeclared(KeyError):
    """An element has no letter for a site, or the letter is unknown."""


class UndeclaredDependency(ValueError):
    """An element names a dependency outside the shared vocabulary."""


class HarmNotCharged(ValueError):
    """A harm names an organ or a kind of event outside the declared vocabulary."""


@dataclass(frozen=True)
class Harm:
    organ: str
    kind: str
    figure: str                 # the counted rate, by figure name
    chronic: bool = False       # True: the rate is per dog-day of dosing, not per course
    dog_days: float = 0.0       # exposure behind a chronic rate
    serious: bool = True        # False: a mild, transient event. Recorded, but not charged to the
                                # budget, which is a budget of SERIOUS events by its own definition
    note: str = ""


@dataclass(frozen=True)
class Agent:
    key: str
    name: str
    mechanism_class: str
    delivery: str
    tier: str
    compartments: tuple[str, ...]
    depends_on: tuple[str, ...]
    entry: str
    effect: str | None          # figure name: an endpoint, a ratio, or None for a converter
    reach: str                  # one letter per site, in SITE_ORDER
    harms: tuple[Harm, ...]
    anaesthetic_episodes: int
    evidence: tuple[str, ...]
    what_is_known: str
    needs_after: tuple[str, ...] = ()     # elements this one must follow, with the reason in the note
    counters: tuple[tuple[str, str], ...] = ()
    # Routes this element directly ADDRESSES, with the measurement that says so. A route deletes an
    # element whose dependency it defeats, which is the worst case; but an element whose whole
    # mechanism is to reverse that route is not deleted by it. Every entry needs a source in this
    # element's own evidence list, and `validate` enforces that, so this cannot become a way to
    # exempt an element from the route it would otherwise fail.
    note: str = ""


# Letters over the 25 site rows. The seven out-of-scope rows are written once.
_X = "xxxxxxx"
# Columns 8 and 9 are the nerve inside the limb and the plexus, root and canal, split apart on
# 2026-12-31 because one label was carrying two barrier classes. Both columns are decided per
# element rather than inherited, since the bundled row had been scored at the canal's argument and
# that hid what IS reachable in the limb:
#   inside the limb      an operation, a radiation field, heat, electrodes, beads and light can all
#                        be put around a limb nerve, and taking the limb takes the nerve with it
#   root and canal       radiation reaches it and nothing else here does: taking the limb leaves
#                        the root behind (measured in 30 dogs, Stokes 2023), a bed cannot be exposed
#                        there, and a blood-delivered agent meets the body's own barrier
#   both                 tablets and the anthracycline are blood-delivered and read "-" at each
# Local primary and bed rows, in order:  1 trunk/upper superficial, 2 trunk/upper deep, 3 lower limb,
# 4 perineum, 5 head and neck, 6 scar and field, 7 overlying skin, 8 in-transit, 9 nerve toward canal,
# 10 body cavity, 11 bone beneath, 12 node, 13 lung, 14 distant skin, 15 abdominal organs,
# 16 skeleton, 17 brain, 18 eye.

_CATALOGUE: list[Agent] = [
    Agent("planned_wide_excision", "an operation planned on a diagnosis, with a wide margin",
          "surgery", "operation", EXISTS_TODAY, (LOCAL_COMPARTMENT,), (MARGIN_WIDTH,),
          ENDPOINT, "residual_planned_wide_or_complete",
          "YYYYY-YY--Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "operative_major_complication_large_tumour",
                note="major complications of large tumours needing a second operation"),),
          1, ("milovancev2020", "mcsporran2009", "davis2023"),
          "30 mm of lateral margin and one fascial plane: 0 of 19 recurred at two years, and 0 of 30 "
          "after a complete excision; the narrowest margin on the slide was still under 1 mm in 7 of 19",
          note="at the lower limb and the perineum the margin is anatomically unavailable, so this "
               "element is declared as reaching those rows only through limb removal"),
    Agent("marginal_excision", "the operation most dogs actually get, taken without a diagnosis",
          "surgery", "operation", EXISTS_TODAY, (LOCAL_COMPARTMENT,), (),
          ENDPOINT, "recurrence_marginal_grade2",
          "YYYYYYYY--Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "operative_major_complication_large_tumour",
                note="the major-complication rate of LARGE tumours operated with a fascial plane is "
                     "charged here, which is an upper bound for a smaller marginal excision"),),
          1, ("mcsporran2009", "bray2014"),
          "three first operations in four; 7%, 34% and 75% recur by grade",
          note="the per-grade endpoint is selected in closure.py; the figure named here is grade II"),
    Agent("scar_reexcision", "re-excision of the whole scar and tract",
          "surgery", "operation", EXISTS_TODAY, (LOCAL_COMPARTMENT,), (MARGIN_WIDTH, BED_ONLY),
          ENDPOINT, "residual_after_scar_reexcision_programme",
          "YYYYYYYY--Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "operative_major_complication_large_tumour"),),
          1, ("bacon2007",),
          "tumour was still in 9 of 41 scars; after re-excision 6 of 39 recurred",
          note="the element for the dog who arrives with a scar"),
    Agent("limb_removal", "removal of the limb",
          "surgery", "operation", EXISTS_TODAY, (LOCAL_COMPARTMENT,), (MARGIN_WIDTH,),
          CONVERTER, None,
          "--YY--YYY-Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "amputation_wound_infection"),
           Harm(LIMB, AMPUTATION_EVENT, "amputation_major_complication",
                note="the loss of the part is charged here as an event of its own, not as a complication")),
          1, ("raske2015", "vail1994", "stokes2023"),
          "it makes a wide margin available where there is no room for one, so the planned-wide "
          "endpoint applies instead of the marginal one; wound infection in 5 of 39 dogs and one "
          "major complication in 67 animals",
          note="no amputation series exists for this group, so what it BUYS is computed, not read: "
               "the two arms are scored side by side"),
    Agent("compartmental_excision",
          "taking the whole muscle belly inside its own fascia, with the limb kept",
          "surgery", "one operation", EXISTS_TODAY,
          (LOCAL_COMPARTMENT,), (FASCIAL_BARRIER,),
          ENDPOINT, "residual_after_compartmental_resection",
          "Y-YY----Y----------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "compartmental_resection_serious_complication",
                note="a transient lameness from the tenotomy needed to reach the far insertion, "
                     "charged as a serious event although all three resolved"),),
          1, ("vanstee2017", "olimpo2023", "kawaguchi2004", "bray2017", "matsumoto2004"),
          "16 dogs had the compartment taken with the LIMB KEPT: margins non-infiltrated in the "
          "majority, median survival 1303 days, 2227 with a clean margin against 487 without, and "
          "good to excellent limb function in 14 of 16. Three more had one muscle belly taken whole "
          "with both tendons: margins free and the fascial plane intact on the slide in all three, "
          "full function inside a month. The mechanism is Kawaguchi\'s, measured over 901 human "
          "operations: a fascia, a vessel sheath or an epineurium is a THIN BARRIER worth about 2 cm "
          "of normal tissue, and a joint capsule or cartilage a THICK one worth 3 to 5 cm, so taking "
          "an intact barrier IS taking a margin",
          note="THIS ELEMENT IS CAPPED AT LOW AND INTERMEDIATE GRADE, by the same 901 operations "
               "that justify it: with no effective treatment before the operation a high-grade "
               "tumour needs more than 3 cm, and a barrier is accepted in place of width only at low "
               "grade. Olimpo 2023 give the mechanism, perforating vessels that cross the fascia in "
               "high-grade and infiltrative tumours. It is also NOT offered at the scar row, because "
               "the same system calls for a curative procedure after a recurrence whatever the "
               "grade, nor at the in-transit row, which is the deposit outside the compartment that "
               "a barrier by definition cannot hold. The grade cap is applied in closure.py and the "
               "test suite fails if it stops being applied"),
    Agent("root_resection_with_laminectomy",
          "taking the limb or the hemipelvis and opening the vertebral canal to reach the root",
          "operation", "one operation", EXISTS_TODAY,
          (LOCAL_COMPARTMENT,), (MARGIN_WIDTH,),
          ENDPOINT, "residual_after_root_resection",
          "--------YY---------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "root_resection_serious_complication"),
           Harm(LIMB, AMPUTATION_EVENT, "amputation_major_complication",
                note="the limb or the hemipelvis goes with the nerve it grew along"),),
          1, ("stokes2023", "kraft2007"),
          "30 dogs with this tumour at the plexus or the root: recurrence 13 of 28, median "
          "disease-free interval 511 days, survival at one year 82 per cent and at two years 22 per "
          "cent. It is the only element in this catalogue that removes tissue AT the root, and the "
          "canal was opened in 13 of the 30. The negative in the same series is kept: no variable "
          "was associated with recurrence, the extent of the approach included",
          counters=(("MARGIN_RESIDUAL",
                     "the route is INSIDE this element's measurement rather than outside it: the "
                     "46 per cent is measured across all margin statuses, clean in 40 per cent, "
                     "microscopically dirty in 40 and grossly dirty in 17 (Stokes 2023), so dogs "
                     "with residual at the margin are already counted in the endpoint. Deleting it "
                     "here would charge the same failure twice. Contrast the planned wide excision, "
                     "whose 0 of 49 is measured only in dogs whose margin came out clean, so that "
                     "route does delete it"),),
          note="it earns its place by REACH, not by strength: 46 per cent recurrence is nowhere "
               "near the threshold, and its value is that the root row otherwise has only radiation "
               "and a holding drug, so any route that defeats radiation leaves it bare"),
    Agent("intra_operative_bed_reading", "reading the wound bed during the operation and taking more",
          "imaging-guided surgery", "injected dye read under near-infrared light", EXISTS_TODAY,
          (LOCAL_COMPARTMENT,), (BED_ONLY,),
          CONVERTER, "residual_after_a_clear_bed_reading",
          "YYYYYYYYY-Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN,
                "bed_reading_extended_resection_complication",
                note="more tissue taken in the dog whose bed reads positive; it costs no separate "
                     "anaesthetic because it happens inside the operation already being charged"),),
          0, ("holt2015", "ye2021", "cabon2016"),
          "residual was classified in 14 of 15 dogs; of the 10 with no signal none recurred beyond a "
          "year, and of the 5 with a signal 4 had tumour confirmed in the bed",
          counters=(("MARGIN_RESIDUAL",
                     "it reads the bed for residual during the operation: residual was classified "
                     "in 14 of 15 dogs, and the 10 whose bed read clear did not recur (Holt 2015)"),
                    ("SURGICAL_FIELD_SEEDING",
                     "the same reading in Holt 2015 is OF the wound bed itself, which is where this "
                     "route lives: tumour was confirmed in the bed of 4 of the 5 dogs it flagged")),
          note="it does not kill anything: it moves a dog from the cut-through endpoint to the clear "
               "one when the bed reads clear, and prompts more tissue when it does not"),
    Agent("definitive_radiation", "full-course radiation after the operation",
          "radiation", "external beam, 16 to 21 fractions", EXISTS_TODAY, (LOCAL_COMPARTMENT,),
          (RADIATION, FIELD_LIMITED, PROTRACTED),
          ENDPOINT, "residual_after_operation_and_definitive_radiation",
          "YYYYYYYYYYYY-------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "radiation_serious_local_complication"),
           Harm(BONE_IN_FIELD, DEAD_BONE, "radiation_serious_local_complication",
                note="the same three events; dead bone under the field is one of them"),
           Harm(EYE_IN_FIELD, EYE_INJURY, "radiation_eye_complication_near_the_eye",
                note="charged only when the field is at the head or neck"),
           Harm(SECOND_TUMOUR, NEW_TUMOUR, "radiation_second_tumour_in_the_field")),
          18, ("hildebrandt2025", "mcknight2000", "kung2016", "demetriou2012", "crownshaw2020",
               "fujita2012", "forrest2000"),
          "pooled over six series, 90 of 429 dogs still progressed locally; grade makes almost no "
          "difference to that figure (26.7%, 20.7%, 27.3% across 272 dogs at nine centres)",
          note="18 anaesthetic episodes is the middle of the 16-21 fraction courses; each is charged"),
    Agent("hypofractionated_radiation", "radiation in four or five large fractions",
          "radiation", "external beam, 4 to 5 fractions", EXISTS_TODAY, (LOCAL_COMPARTMENT,),
          (RADIATION, FIELD_LIMITED),
          ENDPOINT, "residual_after_operation_and_definitive_radiation",
          "YYYYYYYYYYYY-------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "radiation_serious_local_complication"),
           Harm(BONE_IN_FIELD, DEAD_BONE, "radiation_serious_local_complication"),
           Harm(EYE_IN_FIELD, EYE_INJURY, "radiation_eye_complication_near_the_eye"),
           Harm(SECOND_TUMOUR, NEW_TUMOUR, "radiation_second_tumour_in_the_field")),
          5, ("demetriou2012", "kung2016", "fujita2012"),
          "10 of 56 and 1 of 14 recurred; it shares the pooled endpoint because both schedules are "
          "inside the pool, and it costs a quarter of the anaesthetic episodes",
          note="radiation injury of some degree in 12 of 14 dogs in the Japanese-language series, "
               "none of it severe"),
    Agent("heat_with_radiation", "the tumour bed warmed while it is irradiated",
          "radiation sensitiser", "local hyperthermia with each fraction", EXISTS_TODAY,
          (LOCAL_COMPARTMENT,), (RADIATION, FIELD_LIMITED),
          MULTIPLIER, None,
          "YYYYYYYYY-YY-------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "radiation_serious_local_complication",
                note="late complications were no different between the arms of the randomised trial"),),
          0, ("thrall2005", "gillette1992", "vujaskovic2000"),
          "randomised in dogs in THIS group, 122 of them: a higher thermal dose with radiation gave "
          "one-year local control of 0.74 against 0.57, and dogs in the low-dose arm were 2.3 times "
          "as likely to fail locally once volume, grade and heating time were accounted for. BOTH "
          "arms were heated, and the unadjusted comparison of local-control duration was NOT "
          "significant (1.9 against 1.2 years, p = 0.28); the 2.3 comes from the multivariable "
          "model, p = 0.023. So the element is carried as the difference between a near-trivial "
          "thermal dose and a full one, which is a FLOOR for what heat adds to radiation alone, and "
          "the earlier 64-dog randomised trial in the same group supports the direction",
          counters=(("RADIORESISTANT_SURVIVORS",
                     "the hypoxic fraction is MEASURED in these tumours with an oxygen electrode and "
                     "it falls 24 hours after heating when the median temperature stays under 44 C "
                     "(Vujaskovic 2000), which is the mechanism this route describes"),
                    ("LOW_OXYGEN_METABOLISM",
                     "the same oxygen-electrode measurement in Vujaskovic 2000: heat acts ON the "
                     "poorly oxygenated fraction rather than needing the blood supply to carry a "
                     "drug into it, so this route does not take it away")),
          note="charged no extra anaesthetic episode because it is given during the radiation "
               "fractions that are already charged. TEMPERATURE CONDITION, measured in this group "
               "with an oxygen electrode in 13 dogs: below a median 44 C the hypoxic fraction FALLS "
               "by 24 hours, above it the heat damages the vessels and the hypoxic fraction RISES. "
               "So the counter against the two oxygen routes holds only under 44 C, and above it "
               "this element makes those routes worse rather than better"),
    Agent("electrochemotherapy", "a drug put into the bed and driven into cells by electric pulses",
          "local cytotoxic", "infiltrated into the bed with pulses, two sessions", EXISTS_TODAY,
          (LOCAL_COMPARTMENT,), (BED_ONLY, FIELD_LIMITED),
          MULTIPLIER, None,
          "YYYYYYYYY-Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "electrochemotherapy_dehiscence"),
           Harm(SKIN_AND_WOUND, INFLAMMATION, "electrochemotherapy_local_inflammation",
                serious=False)),
          2, ("ramos2026", "spugnini2019", "spugnini2007", "torrigiani2019"),
          "the only controlled canine comparison of an adjuvant in this group: 7 of 21 against 15 of "
          "22 with surgery alone, in cut-through margins (p = 0.044)",
          note="its ratio is derived in closure.py from those two arms, not asserted"),
    Agent("platinum_beads", "slow-release platinum beads left in the wound",
          "local cytotoxic", "implanted at the operation", EXISTS_TODAY, (LOCAL_COMPARTMENT,),
          (BED_ONLY,),
          ENDPOINT, "residual_after_platinum_beads",
          "YYYYYYYYY-Y--------" + _X,
          (Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "platinum_bead_local_toxicosis",
                note="local toxicosis in 24 of 51 dogs, mild in 12 and moderate in 10"),),
          0, ("bergman2016",),
          "15 of 51 recurred after a marginal excision; no control arm",
          note="charged no extra anaesthetic because the beads go in at the operation"),
    Agent("light_heat_and_local_drug", "dye and light with heat and a drug into the bed, repeated",
          "local cytotoxic", "repeated sessions at the wound, 3 to 21 of them", EXISTS_TODAY,
          (LOCAL_COMPARTMENT,), (BED_ONLY, FIELD_LIMITED),
          ENDPOINT, "residual_after_light_heat_and_local_drug",
          "YYYYYYYYY----------" + _X,
          (Harm(SKIN_AND_WOUND, INFLAMMATION, "electrochemotherapy_local_inflammation",
                serious=False,
                note="the inflammation rate of the comparable local method is carried in its place"),
           Harm(SKIN_AND_WOUND, WOUND_BREAKDOWN, "light_heat_severe_wound_event",
                note="no severe burn, necrosis or dehiscence was reported in the series, which the "
                     "model read as a zero until 2026-12-31. The transfer was being made on the "
                     "MILD axis and not on the SEVERE one, in the direction that favoured the "
                     "element; it is now charged the Jeffreys rate of its own 0 of 10"),),
          6, ("onoyama2014", "maruo2021"),
          "after an insufficient margin, 7 of 10 dogs had no recurrence over 238 to 1901 days; "
          "uncontrolled, from Japanese-language work",
          note="the deeper rows are not reachable because the method needs the wound open to light"),
    Agent("metronomic_oral_chemotherapy", "a low dose of an oral alkylator every day with an anti-inflammatory",
          "cytotoxic, continuous low dose", "tablets at home", EXISTS_TODAY,
          (LOCAL_COMPARTMENT, DISTANT_COMPARTMENT), (HOLDING, VASCULAR_SUPPLY),
          MULTIPLIER, "time_ratio_metronomic_on_local_failure",
          "YYYYYYYYYYYYYYYYYYY" + _X,
          (Harm(BLADDER, HAEMORRHAGIC_CYSTITIS, "metronomic_grade4_cystitis", chronic=True,
                dog_days=5400.0,
                note="one grade 4 cystitis in 30 dogs; 180 days of dosing per dog is the assumption "
                     "behind the dog-day denominator, and it is an assumption"),
           Harm(MARROW, LOW_BLOOD_COUNTS, "metronomic_mild_event", chronic=True, dog_days=5400.0,
                serious=False, note="12 of 30 dogs had grade 1-2 events, none of them serious")),
          0, ("elmslie2008", "burton2011", "kraft2007", "cancedda2016"),
          "time to local recurrence was prolonged against 55 matched controls, every one of whom "
          "recurred (p < .0001); at 28 days it measurably lowered regulatory T cells and the density "
          "of tumour vessels in 11 dogs of this group",
          counters=(("ANGIOGENIC_DRIVE",
                     "measured in this group: at 28 days it lowered the density of tumour blood "
                     "vessels, and the number and the percentage of regulatory T cells, in 11 dogs "
                     "(Burton 2011)"),),
          note="it holds rather than sterilises, so a route that defeats a holding agent deletes it. "
               "REACH AT THE NERVE ROOT AND THE CANAL, measured in the compartment itself rather "
               "than inferred into it: in 18 dogs with a confirmed nerve-sheath tumour of the "
               "plexus, 9 of them reaching into the vertebral canal, EVERY tumour took up "
               "gadolinium, which is a small water-soluble molecule that does not cross an intact "
               "blood-nerve or blood-spinal-cord barrier, so the barrier at the lesion is open "
               "(Kraft 2007). DIRECTION: 8 of the 18 enhanced only minimally to mildly, so the leak "
               "is weak in nearly half, and this is carried as access for a SMALL molecule only. It "
               "does not carry to the checkpoint antibody, which is some 300 times the mass of the "
               "contrast agent; that element still reads no reach at the canal"),
    Agent("anthracycline", "the standard anthracycline after the operation",
          "cytotoxic", "intravenous, 4 to 5 doses", EXISTS_TODAY, (DISTANT_COMPARTMENT,),
          (ANTHRACYCLINE, VASCULAR_SUPPLY),
          MULTIPLIER, None,
          "-------Y----YYYYYYY" + _X,
          (Harm(HEART, HEART_FAILURE, "anthracycline_clinical_heart_failure"),
           Harm(MARROW, LOW_BLOOD_COUNTS, "charged_at_the_class_anchor",
                note="no counted canine marrow-event rate for this group, and the low-dose oral "
                     "figure this slot used to name understates a full-dose anthracycline, which is "
                     "why toxicity.py already overrode it with the class anchor. It now names the "
                     "anchor instead of another element's figure")),
          0, ("selting2005", "crownshaw2020", "borgatti2020", "hallman2019"),
          "NO measured gain in this group: not in 39 grade III dogs, not in 16 of 41 high-grade dogs "
          "given it with radiation, and a review of advanced disease calls the benefit minimal",
          note="kept in the catalogue because its ratio is measured at about 1, which is a result"),
    Agent("checkpoint_antibody", "an antibody that releases the brake on T cells",
          "checkpoint immunotherapy", "intravenous, every two to four weeks", EXISTS_TODAY,
          (LOCAL_COMPARTMENT, NODE_COMPARTMENT, DISTANT_COMPARTMENT), (T_CELL_DEPENDENT,),
          MULTIPLIER, "checkpoint_disease_free_hazard_ratio_human",
          "YYYYYYYYY-YYYYYYY-Y" + _X,
          (Harm(IMMUNE, IMMUNE_EVENT, "checkpoint_serious_event"),),
          0, ("mowery2024", "chon2026", "maekawa2017", "igase2020", "stevenson2023"),
          "randomised in PEOPLE in this exact histology and stage: disease-free hazard ratio 0.61, "
          "two-year disease-free survival 52% to 67%. A caninised antibody is licensed and its "
          "serious-event rate is 3 of 51 dogs; the one canine reading in this group is 1 response in "
          "2 dogs of the undifferentiated type",
          counters=(("T_CELL_SUPPRESSION",
                     "this is the mechanism of the element itself, and the randomised human trial "
                     "measured its benefit in exactly this histology and stage, in tumours with "
                     "this immune environment (Mowery 2024). An element whose purpose is to "
                     "reverse the route is not deleted by that route"),),
          note="the human ratio is transferred with its direction stated: these tumours are described "
               "as immune deserts in the dog, so the canine effect is taken as no stronger"),
    Agent("macrophage_activator", "a liposomal drug that switches on the dog's own macrophages",
          "innate immune activation", "intravenous, twice weekly for 8 weeks", NEAR_FUTURE,
          (DISTANT_COMPARTMENT,), (MACROPHAGE_DEPENDENT,),
          MULTIPLIER, None,
          "-------Y----YYYYY-Y" + _X,
          (Harm(SYSTEMIC_INFLAMMATION, FEVER, "charged_at_the_class_anchor",
                note="no adverse-event count is published for the canine trials beyond mild fever of "
                     "1-2 C for 2-6 hours; the event count here is a placeholder that the toxicity "
                     "module replaces with the class assumption, and says so"),),
          0, ("macewen1989", "kurzman1995"),
          "given intravenously, so it costs no anaesthetic episode. Randomised twice in dogs, in "
          "the adjuvant micrometastatic setting of another tumour: "
          "metastasis in 8 of 11 against 13 of 14, and median survival 14.4 against 9.8 months, when "
          "given AFTER the chemotherapy; given at the same time as it, no gain at all",
          needs_after=("anthracycline",),
          note="the schedule condition is measured, not assumed: the concurrent arm of trial 2 "
               "showed nothing"),
    Agent("tumour_vessel_vaccine", "a vaccine against a protein on the tumour's own blood vessels",
          "active immunotherapy", "subcutaneous, four doses then maintenance", NEAR_FUTURE,
          (DISTANT_COMPARTMENT,), (HOST_PRIMING, VASCULAR_SUPPLY, SINGLE_TARGET),
          MULTIPLIER, None,
          "-------Y----YYYYY-Y" + _X,
          (Harm(SYSTEMIC_INFLAMMATION, FEVER, "charged_at_the_class_anchor",
                note="no systemic vaccine-related toxicity was reported in 23 dogs; the same "
                     "placeholder applies and the class assumption replaces it"),),
          0, ("engbersen2025", "bray2023", "mason2025"),
          "in 23 dogs with another tumour it raised one-year survival from 14% to 44% beside the "
          "anthracycline, with no systemic toxicity; its target is the vessel rather than the tumour "
          "type, and high vessel-growth signalling is measured in this group and goes with recurrence",
          note="the one-arm bacterial-vector vaccine in 118 dogs with a third tumour showed NO gain, "
               "which is why this element is carried with a wide, two-sided spread"),
    Agent("killer_cell_transfer", "the dog's own or a donor's killer cells, given after focal radiation",
          "cell therapy", "into the tumour or intravenous, after lymphodepletion", NEAR_FUTURE,
          (DISTANT_COMPARTMENT,), (INNATE_KILLER_DEPENDENT,),
          MULTIPLIER, None,
          "-------Y----YYYYY-Y" + _X,
          (Harm(IMMUNE, IMMUNE_EVENT, "checkpoint_serious_event",
                note="the canine series report no serious event in 13 dogs between them; the "
                     "checkpoint rate is carried in its place as the nearest counted immune rate"),),
          3, ("canter2017", "weisnicht2026", "lopezmontano2023"),
          "5 of 10 dogs with another tumour were free of metastasis at six months after focal "
          "radiation with cells into the tumour, against the roughly nine in ten that fail in that "
          "disease; a donor product has been infused safely in dogs after lymphodepletion",
          counters=(("ANTIGEN_PRESENTATION_LOSS",
                     "missing self: the killer cell's inhibitory receptor reads class I, so a cell "
                     "that stops showing it becomes MORE visible to this arm, not less. The "
                     "activating side of the same synapse was measured on canine tumour cells in "
                     "Lopez-Montano 2023, which is why the shedding of that ligand is carried as a "
                     "separate route against this element"),),
          note="single-arm, so the effect enters as an outcome calibration with a wide two-sided "
               "spread rather than as a ratio. This element and the checkpoint antibody cover each "
               "other's escape: antigen-presentation loss defeats the T-cell arm and exposes the "
               "tumour to this one, and ligand shedding does the reverse"),
]

AGENTS: dict[str, Agent] = {a.key: a for a in _CATALOGUE}
assert len(AGENTS) == len(_CATALOGUE), "an element key is duplicated"
AGENT_ORDER: tuple[str, ...] = tuple(AGENTS)


# Classes that were searched and are NOT in the catalogue, each with a scientific reason.
# "No canine data" is not a reason and does not appear here.
EXCLUDED_WITH_A_REASON = {
    "inhaled cytokine for the lung": (
        "CONTRADICTED. The modality produced responses in visible lung deposits (1 complete, 1 "
        "partial, 5 stable of 18 dogs), and was then randomised in the adjuvant micrometastatic "
        "setting against a validated control: disease-free and overall survival were statistically "
        "INFERIOR and the trial was halted for futility. The negative is in the setting this line "
        "would use it in.", ("rebhun2025", "rebhun2022")),
    "blocking the do-not-eat-me signal (CD47 and its receptor)": (
        "EVALUATED AND NOT PLACED IN THE PROGRAMME, for a stated reason that is NOT absent canine "
        "data. The dog's own CD47 axis is conserved in structure and in function, high-affinity "
        "receptor variants antagonise canine CD47 and make macrophages eat canine tumour cells, "
        "and in mice carrying canine tumour cells the agent worked alone and CURED 100 per cent "
        "when paired with an antibody against a surface marker of that tumour. Two things stop it "
        "being an element here, and neither is a missing dog trial. First, the cures needed that "
        "partner antibody, and this group has no shared surface marker for one to aim at, which is "
        "the same route (GROWTH_SIGNAL_HETEROGENEITY) that rules out single-signal drugs. Second, "
        "there is no outcome in any species in the ADJUVANT microscopic setting to calibrate an "
        "effect against, so an effect size here would be invented, and a new agent's assumed rate "
        "stays out of the catalogue. WHAT MAKES IT WORTH KEEPING ON THE RECORD: the macrophage arm "
        "of this programme is currently priced out by the budget, on systemic inflammation, and "
        "this agent's known limiting organ is the RED CELL, because red cells carry CD47 too. A "
        "second macrophage agent charging a different organ is exactly what that arm needs, so "
        "this is the most useful unworked candidate on this line rather than a rejected one.",
        ("weiskopf2016",)),
    "oncolytic virus": (
        "NO EFFECT SIZE IS DERIVABLE IN ANY SPECIES for this setting. Ten dogs of this group "
        "received it into the tumour or after the operation with no detrimental effect and no "
        "efficacy endpoint at all, and the only regression data are in mice carrying a canine cell "
        "line of this group. An outcome calibration needs an outcome; there is none to calibrate "
        "against, in the dog or in people.", ("macneill2018", "gentschev2012")),
    "a drug aimed at one growth signal": (
        "DEFEATED BY A NAMED ESCAPE. Route GROWTH_SIGNAL_HETEROGENEITY: different signals are "
        "reported in different series and tissue types of this group and none in all of them, so an "
        "agent aimed at one cannot carry a closure that has to hold across the group.",
        ("hayburn2025", "nururrozi2024", "beebe2023")),
    "cytokines injected into the tumour": (
        "IN THE CATALOGUE IN SPIRIT BUT NOT AS A CLOSER: both canine studies in this group are "
        "dose-finding with no efficacy endpoint, and their own authors expect the effect to be "
        "transient because counter-regulatory genes rose in parallel. Carried as evidence for the "
        "immune route, not as an element.", ("stinson2023", "proksch2022")),
}

# Procedures, charged exactly as a drug is. An anaesthetic episode is counted per fraction.
PER_EPISODE_MORTALITY = "anaesthetic_death_healthy_dog"


def agent(key: str) -> Agent:
    try:
        return AGENTS[key]
    except KeyError:
        raise UnknownAgent(key) from None


def reaches(a: Agent, s: Site) -> str:
    if not isinstance(s, Site):
        raise ReachNotDeclared(repr(s))
    idx = SITE_ORDER.index(s)
    if idx >= len(a.reach):
        raise ReachNotDeclared(f"{a.key} has no reach letter for {s.name}")
    return a.reach[idx]


def anaesthetic_episodes(keys) -> int:
    return sum(agent(k).anaesthetic_episodes for k in keys)


def validate() -> dict[str, object]:
    """Every element: a known tier, declared dependencies, one reach letter per site, live citations."""
    letters = {REACHES: 0, DOES_NOT_REACH: 0, OUT: 0}
    for key, a in AGENTS.items():
        if a.tier not in TIERS or a.entry not in ENTRY_KINDS:
            raise ValueError(f"{key}: tier or entry kind outside the vocabulary")
        for c in a.compartments:
            if c not in COMPARTMENTS:
                raise ValueError(f"{key}: unknown compartment {c!r}")
        for d in a.depends_on:
            if d not in DEPENDENCIES:
                raise UndeclaredDependency(f"{key} depends on {d!r}, which no route can defeat")
        if len(a.reach) != len(SITE_ORDER):
            raise ReachNotDeclared(f"{key}: {len(a.reach)} reach letters for {len(SITE_ORDER)} sites")
        for s, letter in zip(SITE_ORDER, a.reach):
            if letter not in letters:
                raise ReachNotDeclared(f"{key} x {s.name}: unknown letter {letter!r}")
            out = SITE_OCCUPANCY[s].status == OUT_OF_SCOPE
            if out != (letter == OUT):
                raise ValueError(f"{key} x {s.name}: reach and the site table disagree on scope")
            letters[letter] += 1
        for k in a.evidence:
            if k not in ev.SOURCES:
                raise ev.UnknownSource(f"{key} cites {k}")
        if a.effect is not None:
            ev.figure(a.effect)
        for h in a.harms:
            if h.organ not in ORGANS or h.kind not in EVENT_KINDS:
                raise HarmNotCharged(f"{key}: harm to {h.organ!r} of kind {h.kind!r}")
            ev.figure(h.figure)
            if h.chronic and h.dog_days <= 0:
                raise HarmNotCharged(f"{key}: a chronic harm needs its dog-day exposure")
        for route_name, why in a.counters:
            from .routes import Route as _R
            if route_name not in _R.__members__:
                raise ValueError(f"{key} claims to counter {route_name!r}, which is not a route")
            if not why.strip():
                raise ValueError(f"{key}: a counter needs the measurement behind it")
            if not any(ev.SOURCES[k].key.split("2")[0] in why.lower() or
                       ev.SOURCES[k].key[:5].lower() in why.lower() for k in a.evidence):
                raise ValueError(
                    f"{key} counters {route_name} without naming one of its own sources in the reason")
        for need in a.needs_after:
            if need not in AGENTS:
                raise UnknownAgent(f"{key} must follow {need}, which is not in the catalogue")
        if a.anaesthetic_episodes < 0:
            raise ValueError(f"{key}: negative anaesthetic episodes")
    for name, (reason, keys) in EXCLUDED_WITH_A_REASON.items():
        if not reason.strip():
            raise ValueError(f"{name}: excluded with no reason")
        for k in keys:
            if k not in ev.SOURCES:
                raise ev.UnknownSource(f"exclusion of {name} cites {k}")
    ev.figure(PER_EPISODE_MORTALITY)
    return {
        "elements": len(AGENTS),
        "by_tier": {t: sum(1 for a in AGENTS.values() if a.tier == t) for t in TIERS},
        "reach_letters": letters,
        "classes_excluded_with_a_reason": len(EXCLUDED_WITH_A_REASON),
        "harms_charged": sum(len(a.harms) for a in AGENTS.values()),
        "anaesthetic_episodes_in_the_catalogue": sum(
            a.anaesthetic_episodes for a in AGENTS.values()),
    }


# ---------------------------------------------------------------------------------------------
# The effector audit. The escape ledger was built from this disease's literature, which is how a
# sibling line came to have no route at all against one killing mechanism: it had been built from
# the literature of another. So the killing mechanisms are listed here in their own right and
# checked against the ledger, rather than trusted to have been covered.
# ---------------------------------------------------------------------------------------------
# Run the audit in REVERSE as well: a route that takes no killing mechanism away is either a
# description of the disease's state (how much tumour there is, where it already sits) or an escape
# that was filed and never set against any way of killing. Each one is declared here, and
# `effector_audit` raises on one that is not.
ROUTES_THAT_DESCRIBE_A_STATE = {
    "ANGIOGENIC_DRIVE":
        "it describes how fast the tumour builds its own blood supply, measured against recurrence "
        "and survival in 100 tumours. It takes no element away; what it does is raise the baseline "
        "every element then has to work against, and two elements counter it directly",
    "BLOOD_BORNE_BEFORE_TREATMENT":
        "it describes where the disease already is on the day it is found, which is what the "
        "spread compartment's starting figure IS. Nothing can be defeated by it because it is the "
        "state the programme starts from, not a response to the programme",
    # These three act through WHICH BASELINE a cell is scored against, not by deleting an element.
    # That is a real mechanism and not an omission, but it has to be declared, because a route whose
    # defeats list is empty and whose baseline effect nobody wrote down would be an escape filed
    # against nothing at all.
    "MARGIN_RESIDUAL":
        "it acts through the STATE rather than through deletion: a dog with no room for a margin is "
        "scored against the measured cut-through endpoint, 15 of 22, instead of the planned-wide "
        "one, 0 of 49. That is the whole of this route's effect, and it is the largest single "
        "difference any input makes to the local compartment",
    "LYMPHATIC_SPREAD":
        "it acts by moving the cell to the NODE baseline, half the measured node-or-lung rate of "
        "the tissue type that spreads that way and half the blood-borne figure. No element is "
        "deleted because the elements that reach a node are the same ones that reach the "
        "compartment it drains",
    "SEEDED_FROM_RECURRENCE":
        "it acts by COMPOUNDING: the cell is scored as the local failure multiplied by the measured "
        "chance of spread once a tumour has come back, so it inherits whatever the local "
        "compartment has reached rather than deleting anything. It is the route that makes local "
        "control worth more than its own compartment",
}

# The stratum check, the other half of the reverse audit. Grade is a STRATUM on this line, and an
# escape filed as a change of stratum can end up set against no way of killing at all.
# GRADE_UNDERESTIMATED is not one of those: it deletes every element the grade-conditioned
# programme added, so it is set against real elements, and the uniform programme is reported beside
# the conditioned one so that a dog whose grade was read wrong is covered either way.
STRATUM_ROUTES = {"GRADE_UNDERESTIMATED": ("GRADE_GATED",)}

EFFECTORS = {
    "removing the tissue": ("planned_wide_excision", "marginal_excision", "scar_reexcision",
                            "limb_removal", "root_resection_with_laminectomy",
                            "compartmental_excision"),
    "ionising radiation": ("definitive_radiation", "hypofractionated_radiation"),
    "heat as a radiation sensitiser": ("heat_with_radiation",),
    "local cytotoxic chemistry driven into the bed": ("electrochemotherapy", "platinum_beads",
                                                      "light_heat_and_local_drug"),
    "systemic cytotoxic chemistry": ("anthracycline", "metronomic_oral_chemotherapy"),
    "starving the tumour's blood supply": ("metronomic_oral_chemotherapy", "tumour_vessel_vaccine"),
    "T cells released from the brake": ("checkpoint_antibody",),
    "macrophages switched on": ("macrophage_activator",),
    "natural killer cells": ("killer_cell_transfer",),
    "a response raised by vaccination": ("tumour_vessel_vaccine",),
    "finding the residual during the operation": ("intra_operative_bed_reading",),
}


CHANGES_NO_NUMBER = {
    "heat_with_radiation": (
        "Its randomised canine trial, 122 dogs of this group, compares a HIGH thermal dose against "
        "a LOW one and every dog in both arms was heated, so nothing in it measures heat against no "
        "heat; its primary endpoint missed at p=0.28 and the 2.3-fold comes from the multivariable "
        "model. Converting a dose-response among heated dogs into what heat adds to radiation alone "
        "needs an assumed shape for that response, which is an assumption and not a measurement, so "
        "this element carries NO CREDIT. It is kept in the catalogue because the trial is real and "
        "its reading matters, and it is barred from every programme and from the search space, "
        "because an element credited nothing and charged toxicity makes any programme holding it "
        "strictly worse. Until 2026-12-31 it was in the recommended programme, where it cost 0.044 "
        "on the organ that binds the budget and bought nothing."),
}


def counters_audit() -> dict[str, object]:
    """No element may be exempted from EVERY route that defeats its mechanism.

    The fault this guards against: a route closed by an agent whose mechanism the escape itself
    disables. `counters` exists because an element whose whole mechanism REVERSES a route should not
    be deleted by it, and the danger is that the same field quietly exempts an element from the one
    thing that really does switch it off. The distinction that makes each exemption here legitimate
    is that the route attacks the element's LIMITATION rather than its mechanism, or attacks one half
    of a two-part dependency whose other half has a route of its own. That is prose; what is checked
    is the consequence of it, which is mechanical: after every exemption, at least one route must
    still be able to delete the element.
    """
    from . import routes as _rt
    report: dict[str, object] = {}
    for key, agent in AGENTS.items():
        if not agent.counters:
            continue
        against = [r.name for r in _rt.ROUTE_ORDER
                   if any(d in agent.depends_on for d in _rt.ROUTES[r].defeats)]
        exempt = [name for name, _ in agent.counters]
        remaining = [r for r in against if r not in exempt]
        clashing = [name for name in exempt if name in against]
        if clashing and not remaining:
            raise ValueError(
                f"{key} is exempted from every route that defeats its mechanism ({exempt}); an "
                "escape that removes what the agent acts through cannot be countered by that agent")
        report[key] = {
            "exempted_from": exempt,
            "routes_that_defeat_its_mechanism": against,
            "exemptions_that_touch_its_own_dependency": clashing,
            "routes_that_can_still_delete_it": remaining,
        }
    return {"by_element": report,
            "reading": ("an exemption that touches the element's own dependency is allowed only "
                        "while another route can still delete it. Where the two coincide the "
                        "element would be closing a route defined by the loss of the very thing it "
                        "acts through, which is sound on citation, number and toxicity and wrong "
                        "only in the pairing")}


def effector_audit() -> dict[str, object]:
    """For each killing mechanism: which routes defeat it, and which elements carry it.

    A mechanism with NO route against it is a hole in the escape ledger, not a strength of the
    programme: it means nothing in the enumeration can take that mechanism away, which is almost
    never true of a real tumour.
    """
    from .routes import ROUTES
    rows = {}
    for mechanism, keys in EFFECTORS.items():
        deps: set[str] = set()
        for k in keys:
            deps |= set(AGENTS[k].depends_on)
        against = sorted(r.name for r, rec in ROUTES.items()
                         if any(d in rec.defeats for d in deps))
        rows[mechanism] = {"elements": list(keys), "dependencies": sorted(deps),
                           "routes_that_defeat_it": against,
                           "has_a_route_against_it": bool(against)}
    from .routes import ROUTES as _R
    defeat_nothing = sorted(r.name for r, rec in _R.items() if not rec.defeats)
    undeclared = [n for n in defeat_nothing if n not in ROUTES_THAT_DESCRIBE_A_STATE]
    if undeclared:
        raise ValueError(
            "these routes take no killing mechanism away and are not declared as describing a "
            f"state of the disease: {undeclared}. A route filed against nothing is an escape that "
            "was never set against any way of killing")
    for name, must_defeat in STRATUM_ROUTES.items():
        rec = _R[_R.__class__ and next(r for r in _R if r.name == name)]
        if not rec.defeats:
            raise ValueError(f"{name} is a stratum route set against no way of killing")
    missing = [m for m, r in rows.items() if not r["has_a_route_against_it"]]
    if missing:
        # THIS ARM DID NOT RAISE until 2026-12-31. It computed the fault, named it in the returned
        # dict and in a "reading" that said it "is reported as a hole in the enumeration", and let
        # the caller carry on. Both arms of this guard describe the same defect from opposite ends,
        # and only the reverse arm refused anything. Empty on this catalogue, so nothing in the
        # answer moves; the guard simply would not have caught it.
        raise ValueError(
            f"these killing mechanisms have no route against them: {missing}. Nothing in the "
            "enumeration can take that way of killing away from the programme, which is almost "
            "never true of a real tumour, so the ledger is incomplete rather than the programme "
            "strong")
    uncovered = [k for k in AGENTS if not any(k in v for v in EFFECTORS.values())]
    if uncovered:
        raise ValueError(
            f"these elements carry no declared killing mechanism: {uncovered}. An element outside "
            "EFFECTORS is scored for its kill and exempt from the audit that checks a route exists "
            "against the way it kills")
    thin = sorted(m for m, r in rows.items() if len(r["routes_that_defeat_it"]) == 1)
    return {"mechanisms": rows, "mechanisms_with_no_route_against_them": missing,
            "mechanisms_with_only_one_route_against_them": thin,
            "thin_reading": (
                "reported, not refused. Two mechanisms have a single route against them, the "
                "macrophage and natural-killer arms, and that is a consequence of splitting the "
                "immune tag into four: before the split one tag stood for three mechanisms and "
                "every immune element looked well covered. A single route is the thinnest part of "
                "this ledger and the place a missing escape would hide"),
            "routes_that_defeat_no_element": defeat_nothing,
            "and_are_declared_as_describing_a_state": {
                n: ROUTES_THAT_DESCRIBE_A_STATE[n] for n in defeat_nothing},
            "elements_not_assigned_to_a_mechanism": uncovered,
            "reading": (
                "a mechanism with no route against it means the ledger cannot take that way of "
                "killing away from the programme, and an element outside EFFECTORS is exempt from "
                "that check. Both now RAISE. Each is empty on this catalogue")}
