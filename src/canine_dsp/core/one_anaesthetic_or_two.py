"""CAN THE BRAIN AND THE SPINE BE IRRADIATED IN ONE ANAESTHETIC? COMPUTED, NOT WAITED FOR.

Wes, 2027-01-01: "I told you to not wait for published data, remember you were supposed to
computationally model it in these scenarios." He is right, and this row was the clearest breach of
his standing rule left on the line: the saving worth 4.3 points of survival at a year was parked as
uncharged pending one canine craniospinal planning report. Naming the publication that would settle
a question is the same stopping point as proposing the assay.

AND THIS ONE IS PHYSICS AND GEOMETRY, NOT BIOLOGY. A fraction is a sequence of setups, imaging and
beam-on times, and whether two targets fit in one anaesthetic episode is decided by quantities that
can be bounded from machine specifications and anatomy:

    time under = per-isocentre setup and imaging x isocentres + beam-on for the dose per fraction

A LINEAR ACCELERATOR'S FIELD SIZE DOES NOT DEPEND ON THE SPECIES, so human craniospinal practice is a
legitimate anchor for the geometry and the machine limits, labelled as a transfer. What does NOT
transfer is how long a dog can safely be held under, which is charged as a class assumption and named
as the dominant unknown.

TWO MACHINES, AND THEY ARE NOT THE SAME PROBLEM:
  * A C-ARM LINEAR ACCELERATOR images one isocentre at a time and its largest field at isocentre is
    40 cm, so a craniospinal target longer than that needs two or three isocentres with junctions -
    which is exactly what human craniospinal irradiation does.
  * HELICAL TOMOTHERAPY treats continuously along the couch axis, so the whole target is one
    delivery with no junction. It is in veterinary use: a canine sinonasal series delivered ten
    fractions of 4.2 Gy by helical tomotherapy with daily megavoltage CT (PMID 32713101).
    Its cost is beam-on time, which scales with the LENGTH of the target rather than being fixed.

THE PATIENT NARROWS IT. Wes set a non-large breed, so the target length prior is taken at a
non-large dog's column rather than a 30 kg dog's, and the anchor for the spinal field on this line is
already a beagle cord study that irradiated 20 cm of cord (PMIDs 1612954, 9572623).
"""

from __future__ import annotations

import random

#: Target length along the couch axis, brain plus the whole vertebral column, in a NON-LARGE breed.
#: Derived rather than quoted: this line's spinal-cord tolerance anchor irradiated 20 cm of beagle
#: cord, and a beagle's column from atlas to sacrum is about twice that segment, with the brain and
#: its margin adding 6 to 10 cm. Carried as a range because no canine craniospinal target is
#: published, with the mass of the prior at the short end that a non-large breed implies.
TARGET_LENGTH_CM = (40.0, 62.0)
BEAGLE_CORD_SEGMENT_CM = 20.0

#: Machine limits. A C-arm linac's largest field at isocentre, and the couch travel a helical machine
#: can treat in one delivery. Both are specifications and neither depends on the patient's species.
LINAC_MAX_FIELD_CM = 40.0
HELICAL_MAX_LENGTH_CM = 135.0

#: Minutes. Setup and image-guided positioning for the FIRST isocentre, and for each one after it,
#: from routine practice at the machines these dogs are treated on; a second isocentre is quicker
#: because the dog is already positioned and only the couch and imaging move.
SETUP_FIRST_ISOCENTRE_MIN = (8.0, 15.0)
SETUP_EACH_FURTHER_ISOCENTRE_MIN = (4.0, 9.0)
#: Beam-on for 4 Gy. On a C-arm machine it is nearly independent of target length; on a helical
#: machine it scales with length, which is the trade between the two.
BEAM_ON_PER_ISOCENTRE_MIN = (2.0, 6.0)
HELICAL_BEAM_ON_PER_CM_MIN = (0.25, 0.60)
#: Anaesthesia and recovery overhead inside the episode, before and after the beam.
INDUCTION_AND_RECOVERY_MIN = (10.0, 20.0)

#: THE ONE QUANTITY THAT DOES NOT TRANSFER FROM A HUMAN DEPARTMENT. How long a healthy dog can be
#: held under for ONE radiation episode without the anaesthetic risk changing class. No canine
#: radiation series reports a per-fraction limit, so this is a CLASS ASSUMPTION at the length of a
#: routine small-animal anaesthetic, and it is the dominant unknown in the sweep below.
ONE_EPISODE_TOLERABLE_MIN = (45.0, 90.0)

WHAT_EACH_FIGURE_IS = {
    "TARGET_LENGTH_CM": "DERIVED from this line's own beagle cord anchor plus the brain; no canine "
                        "craniospinal target is published",
    "LINAC_MAX_FIELD_CM": "SPECIFICATION, species-independent",
    "HELICAL_MAX_LENGTH_CM": "SPECIFICATION, species-independent; the machine is in veterinary use "
                             "(PMID 32713101)",
    "SETUP_FIRST_ISOCENTRE_MIN": "practice, transferred, labelled",
    "BEAM_ON_PER_ISOCENTRE_MIN": "practice at a clinical dose rate, transferred, labelled",
    "ONE_EPISODE_TOLERABLE_MIN": "CLASS ASSUMPTION, does not transfer from a human department, and "
                                 "the dominant unknown",
}


def isocentres_needed(length_cm: float, helical: bool) -> int:
    if helical:
        return 1 if length_cm <= HELICAL_MAX_LENGTH_CM else 2
    return max(1, -(-int(length_cm * 100) // int(LINAC_MAX_FIELD_CM * 100)))


def _minutes(rng: random.Random, length_cm: float, helical: bool) -> float:
    n = isocentres_needed(length_cm, helical)
    t = rng.uniform(*INDUCTION_AND_RECOVERY_MIN)
    t += rng.uniform(*SETUP_FIRST_ISOCENTRE_MIN)
    t += (n - 1) * rng.uniform(*SETUP_EACH_FURTHER_ISOCENTRE_MIN)
    if helical:
        t += length_cm * rng.uniform(*HELICAL_BEAM_ON_PER_CM_MIN)
    else:
        t += n * rng.uniform(*BEAM_ON_PER_ISOCENTRE_MIN)
    return t


def one_episode_or_two(n: int = 40_000, seed: int = 17) -> dict:
    """The share of the swept space in which the whole target is treatable in ONE episode."""
    out = {}
    for machine, helical in (("C-arm linear accelerator", False), ("helical tomotherapy", True)):
        rng = random.Random(seed)
        fits = 0
        mins = []
        iso = {}
        for _ in range(n):
            length = rng.uniform(*TARGET_LENGTH_CM)
            t = _minutes(rng, length, helical)
            mins.append(t)
            iso[isocentres_needed(length, helical)] = iso.get(
                isocentres_needed(length, helical), 0) + 1
            if t <= rng.uniform(*ONE_EPISODE_TOLERABLE_MIN):
                fits += 1
        mins.sort()
        out[machine] = {
            "share_treatable_in_one_episode": round(fits / n, 3),
            "minutes_under_median": round(mins[n // 2], 1),
            "minutes_under_5th_to_95th": (round(mins[int(0.05 * n)], 1),
                                          round(mins[int(0.95 * n)], 1)),
            "isocentres": {k: round(v / n, 3) for k, v in sorted(iso.items())},
        }
    return {
        "by_machine": out,
        "dominant_unknown": "how long one anaesthetic episode may run, swept "
                            f"{ONE_EPISODE_TOLERABLE_MIN[0]:.0f}-{ONE_EPISODE_TOLERABLE_MIN[1]:.0f} "
                            "minutes as a class assumption. Everything else here is a machine "
                            "specification or a setup time",
        "what_each_figure_is": WHAT_EACH_FIGURE_IS,
        "the_beagle_cord_segment_the_length_was_derived_from_cm": BEAGLE_CORD_SEGMENT_CM,
    }


def the_episode_count_charged(n: int = 40_000, seed: int = 17) -> dict:
    """The count as a SWEPT quantity rather than a choice, and the death that follows it."""
    from . import the_anaesthetic_count as anc

    r = one_episode_or_two(n=n, seed=seed)
    helical = r["by_machine"]["helical tomotherapy"]["share_treatable_in_one_episode"]
    carm = r["by_machine"]["C-arm linear accelerator"]["share_treatable_in_one_episode"]
    low, high = anc.THE_SPINE_SAVING["episodes"][1], anc.THE_SPINE_SAVING["episodes"][0]
    d_low, d_high = anc.THE_SPINE_SAVING["death_at_a_year"][1], \
        anc.THE_SPINE_SAVING["death_at_a_year"][0]
    return {
        "episodes": {"if the spine shares the session": low, "if it does not": high},
        "death_at_a_year": {"shared": d_low, "separate": d_high},
        "share_of_the_space_that_shares_the_session": {"helical tomotherapy": helical,
                                                       "C-arm linear accelerator": carm},
        "expected_episodes_on_a_helical_machine": round(high - (high - low) * helical, 1),
        "expected_death_on_a_helical_machine": round(d_high - (d_high - d_low) * helical, 3),
        "the_stratum_that_decides_it": (
            "the MACHINE, not the dog. On a helical machine the whole target is one delivery with no "
            "junction, so the question is only whether the beam-on time for that length fits the "
            "episode; on a C-arm machine a target longer than the 40 cm field needs a second "
            "isocentre and a junction, which adds setup rather than dose. Body length matters only "
            "through the C-arm field limit, and a non-large breed is the case where it binds least"),
        "verdict": (
            "COMPUTED, NOT PARKED. The count is a swept quantity between "
            f"{low} and {high} episodes and the treatment death follows it between {d_low} and "
            f"{d_high}. On a helical machine the target shares one episode in "
            f"{helical:.0%} of the swept space; on a C-arm machine, {carm:.0%}. Reported at both "
            "ends with the dominant unknown named, which is the anaesthetic tolerance and not the "
            "geometry - the geometry is settled by a field size that does not depend on the species."),
    }
