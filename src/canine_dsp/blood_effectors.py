"""Audit the escape list against the list of KILLING MECHANISMS, not against the literature.

WHY THIS MODULE EXISTS

`blood_escapes.py` was enumerated from the literature on how this disease resists treatment. That
literature is overwhelmingly the DRUG-RESISTANCE literature, so the enumeration covered every drug
axis thoroughly and covered the killing CELLS only where a blast loses the antigen an agent binds.
An agent can fail with its antigen fully displayed, because the thing doing the killing is held off
by a separate mechanism. Checking classes against each other does not find that; checking them
against the list of mechanisms that actually end a blast's life does.

Run against the ledger as first built, `mechanisms_without_an_escape()` returned three:
complement-mediated killing, natural-killer activation, and phagocytosis. Those are now escapes
B41, B42 and B43. The function is kept and tested, so the next effector added to the catalogue
cannot arrive without a route against it -- which is the point.

The audit runs BOTH WAYS, and the reverse direction found one too. `escapes_against_no_mechanism()`
returned the lineage switch, which had been modelled as a change of stratum -- the blast stops being
the cell the catalogue was pointed at -- and so had never been listed against a way of killing. It
defeats every antigen-dependent mechanism at once, because it removes the whole antigen SET rather
than one antigen, and it is now listed against all four of them. An escape that blunts nothing is
either idle or evidence of a missing mechanism; this one was neither, it was mis-filed. Two other lines on this project
found the same shape of hole independently, so this follows from how an escape ledger gets built
and not from anything about this disease.

WHAT COUNTS AS A MECHANISM HERE: the proximate cause of the blast's death, not the agent. Two
agents that kill the same way share a mechanism and share its escapes; one agent that kills two
ways appears twice. An escape belongs against a mechanism when it blunts THAT WAY OF DYING -- the
antigen-loss escapes are listed against the mechanisms that need a binding site, not against every
immune mechanism, because losing CD20 does nothing to a natural killer cell that was never
targeted at CD20.
"""

from __future__ import annotations

from dataclasses import dataclass

from .blood_escapes import BY_KEY
from .core.blood_regimen import Axis, Tag


@dataclass(frozen=True)
class Mechanism:
    key: str
    name: str
    how_the_blast_dies: str
    axes: frozenset          # which catalogue axes kill this way
    escapes: tuple           # escape keys that blunt it
    needs_a_binding_site: bool = False


MECHANISMS = (
    Mechanism(
        "nucleoside_damage", "a false nucleotide stops the replication fork",
        "The analogue has to be taken up, phosphorylated, and survive breakdown before it reaches "
        "the fork, so the escapes are a chain and any link cuts it.",
        frozenset({Axis.CYTOTOXIC}),
        ("B01", "B02", "B03", "B04", "B05", "B06", "B07", "B20")),
    Mechanism(
        "alkylation", "the strands are cross-linked and cannot be pulled apart",
        "Needs activation in the liver and survives detoxification by aldehyde dehydrogenase; the "
        "cell dies only if the damage is read as a death sentence.",
        frozenset({Axis.CYTOTOXIC}), ("B01", "B13", "B20", "B21")),
    Mechanism(
        "topoisomerase_poisoning", "the enzyme is trapped mid-cut and the break is permanent",
        "Fewer enzyme molecules means fewer trapped complexes, so less damage at the same dose.",
        frozenset({Axis.CYTOTOXIC}), ("B01", "B14", "B20")),
    Mechanism(
        "spindle_poisoning", "the cell cannot build a spindle and dies in mitosis",
        "Only kills a dividing cell, and an altered tubulin binds the drug less.",
        frozenset({Axis.CYTOTOXIC}), ("B01", "B15", "B23")),
    Mechanism(
        "antifolate", "one-carbon units run out and nucleotides cannot be made",
        "Depends on the drug being retained inside the cell as a polyglutamate.",
        frozenset({Axis.CYTOTOXIC}), ("B01", "B08")),
    Mechanism(
        "steroid_programme", "the receptor switches on a death programme the lymphoid cell keeps",
        "A lymphoid-specific mechanism: the receptor or its co-factor has to be there to read the "
        "drug at all.", frozenset({Axis.GLUCOCORTICOID}), ("B09", "B20", "B26")),
    Mechanism(
        "amino_acid_starvation", "a building block the blast cannot make runs out",
        "The treatment never has to arrive anywhere: it removes something from the blood. It fails "
        "if the blast makes its own, if a neighbour supplies it, or if the enzyme is neutralised.",
        frozenset({Axis.METABOLIC}), ("B10", "B11", "B12")),
    Mechanism(
        "apoptosis_release", "the brake on the cell's own death machinery is let off",
        "Fails where survival has been handed to a different brake, or where the machinery "
        "downstream is gone.", frozenset({Axis.APOPTOSIS}), ("B18", "B20")),
    Mechanism(
        "signal_withdrawal", "the growth signal the blast depends on is cut",
        "Serial: the pathway can be switched on again below the point where the drug acts.",
        frozenset({Axis.KINASE_SIGNAL}), ("B16", "B17")),
    Mechanism(
        "epigenetic_reprogramming", "silenced genes are switched back on",
        "Needs activation to a nucleotide before it is incorporated, like the analogues.",
        frozenset({Axis.EPIGENETIC}), ("B19",)),
    Mechanism(
        "ionising_damage_low_let", "sparse ionisation breaks one strand at a time",
        "Repairable by the cell's own machinery, which is why resistance to it is a real escape; "
        "needs oxygen and does not need the cell to divide at once.",
        frozenset({Axis.RADIATION}), ("B20", "B22")),
    Mechanism(
        "ionising_damage_high_let", "a dense track breaks both strands at once",
        "An alpha particle's track is not repairable the same way, which is why resistance to "
        "sparse ionisation does not carry over. Delivered on an antibody, so it also needs the "
        "antigen to be there.", frozenset({Axis.RADIATION}), ("B30", "B20", "B25"),
        needs_a_binding_site=True),
    Mechanism(
        "complement_lysis", "the membrane attack complex punches the cell open",
        "An antibody's complement arm. Needs the antigen AND needs the regulators to be low.",
        frozenset({Axis.IMMUNE_EFFECTOR}), ("B27", "B28", "B29", "B30", "B41", "B25"),
        needs_a_binding_site=True),
    Mechanism(
        "phagocytosis", "a macrophage eats the cell",
        "The arm a naked antibody and a radio-antibody both lean on. Needs the antigen AND needs "
        "the do-not-eat-me signal to be off.",
        frozenset({Axis.IMMUNE_EFFECTOR}), ("B27", "B28", "B29", "B30", "B43", "B25"),
        needs_a_binding_site=True),
    Mechanism(
        "redirected_t_cell_killing", "a T cell pointed at the blast releases its granules",
        "Engineered or engaged: the targeting is synthetic, so class I is not needed, but the "
        "antigen is, and the T cell can be switched off or fail to last.",
        frozenset({Axis.IMMUNE_EFFECTOR}),
        ("B27", "B28", "B29", "B30", "B31", "B32", "B34", "B36", "B38", "B25"),
        needs_a_binding_site=True),
    Mechanism(
        "natural_t_cell_killing", "a T cell recognises the blast as foreign and kills it",
        "The graft-versus-leukaemia arm. Needs the blast to present, so losing the presenting "
        "molecules defeats it where losing a lineage antigen does not.",
        frozenset({Axis.IMMUNE_EFFECTOR}),
        ("B33", "B34", "B36", "B37", "B38", "B39", "B42")),
    Mechanism(
        "natural_killer_killing", "a killer cell finds no self signal and no brake, and kills",
        "Two separate requirements, and this line carries an escape against each: the brake has to "
        "be off (self tissue type held it on) AND the accelerator has to be on (stress ligands "
        "displayed rather than shed as decoys). An escape list built from drug resistance covers "
        "neither.", frozenset({Axis.IMMUNE_EFFECTOR}), ("B35", "B40", "B42", "B36")),
    Mechanism(
        "physical_removal", "the cell is taken out of the blood",
        "Kills nothing: it moves cells. Everything in the marrow and every solid site is "
        "untouched, which is the escape.",
        frozenset({Axis.CELL_STATE}), ("B23", "B26")),
    Mechanism(
        "niche_eviction", "the blast is pushed out of the place that protects it",
        "Does not kill either; it makes another mechanism work. Its failure mode is that the cell "
        "stays put or sits out of cycle where nothing division-gated reaches it.",
        frozenset({Axis.CELL_STATE}), ("B23", "B26")),
    Mechanism(
        "host_support", "nothing: the dog is kept alive while something else kills",
        "Charged as a mechanism so that its failure modes are enumerated with the rest. It has no "
        "escape in the blast, by construction; the things that defeat it are host events and a "
        "second disease.", frozenset({Axis.HOST}), ("B24", "B37")),
)

#: Mechanisms this catalogue does NOT use, with the reason. Kept so that an unused mechanism is a
#: recorded decision rather than an omission.
NOT_USED = {
    "oncolytic_infection": "No virus has been given to a dog with this disease, and the mechanism "
                           "needs a solid mass to spread through; this disease's compartment is "
                           "the blood and the marrow.",
    "hyperthermia": "Delivered to a tumour volume. There is no volume here to heat, and heating "
                    "the marrow is heating the budget organ.",
    "differentiation_forcing": "A mechanism in one myeloid subtype driven by a fusion protein "
                               "that has not been reported in the dog; nothing to point it at.",
}


def mechanisms_without_an_escape() -> tuple:
    """The audit. A way of killing with no escape against it means the model cannot lose that way,
    which is never true of a real mechanism -- it means the enumeration missed one."""
    return tuple(m.key for m in MECHANISMS if not m.escapes)


def escapes_against(mechanism_key: str) -> tuple:
    return tuple(BY_KEY[k] for k in next(m for m in MECHANISMS if m.key == mechanism_key).escapes)


def mechanisms_defeated_by(escape_key: str) -> tuple:
    return tuple(m.key for m in MECHANISMS if escape_key in m.escapes)


def escapes_against_no_mechanism() -> tuple:
    """The other direction: an escape that blunts nothing in this list. Either the escape is idle
    or a mechanism is missing, and both are worth knowing."""
    used = {k for m in MECHANISMS for k in m.escapes}
    return tuple(sorted(set(BY_KEY) - used))


def axes_with_no_mechanism() -> tuple:
    """An axis the catalogue can put an agent on, with no stated way of killing behind it."""
    covered = {a for m in MECHANISMS for a in m.axes}
    return tuple(sorted(a.name for a in Axis if a not in covered))


def effector_arms_of(mechanism_key: str) -> dict:
    """For an immune mechanism, which requirements have to hold at once. Reported rather than
    summed, because two requirements with one escape each is not the same risk as one requirement
    with two."""
    m = next(x for x in MECHANISMS if x.key == mechanism_key)
    return {"needs the antigen": m.needs_a_binding_site,
            "escapes": m.escapes,
            "how the blast dies": m.how_the_blast_dies}


def census() -> dict:
    return {"mechanisms": len(MECHANISMS),
            "with no escape against them": mechanisms_without_an_escape(),
            "escapes blunting nothing": escapes_against_no_mechanism(),
            "axes with no mechanism": axes_with_no_mechanism(),
            "mechanisms deliberately not used": tuple(NOT_USED),
            "escapes needing a displayed antigen":
                tuple(m.key for m in MECHANISMS if m.needs_a_binding_site)}
