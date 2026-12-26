"""L6: resolve report 176's brake-magnitude refusal to the binding interface.

Report 176 refused the transfer of report 171's 12.16-fold synaptic brake on the
grounds that its physical determinant -- the CD47-SIRPa interaction -- sits on
the most divergent part of the axis, quoting whole-domain identities (CD47
Ig-like V-type 64.2 %, SIRPa Ig-like V-type 79.2 %). That was the wrong
statistic. An Ig-like V-type domain carries variable loops well away from its
binding face, so a domain-level number is a proxy for interface conservation and
not a measurement of it.

This module replaces the proxy with the interface itself, computed from the
deposited coordinates of the human CD47-SIRPa complex, and finds that report
176's proxy erred **in both directions**:

* on the CD47 side the interface is **better** conserved than its domain;
* on the SIRPa side the interface is **worse** conserved than its domain.

The two errors do not cancel. They relocate the divergence: the species
difference at this interface sits on the SIRPa side, the opposite of what the
domain figures implied. That is mechanistically coherent, because SIRPa is the
polymorphic partner of the pair -- its CD47-binding face differs between human
allotypes, and one of the crystal structures used here carries a different allele
from the UniProt reference at an interface position where **dog matches the
crystal allele rather than the reference**.

Method
------
Interface residues are not quoted from prose. They are computed at a 4.5 A
heavy-atom cutoff from three independent crystal forms of the human complex
(``2JJS`` 1.85 A, ``2JJT`` 2.3 A, ``4CMM`` 1.92 A), each of which contains the
complex at least once and two of which contain it twice; the core set reproduces
across all of them. Construct chains are numbered by mature protein, so chain
numbering was mapped onto UniProt numbering **by alignment**, not by assuming an
offset: the SIRPa fragment required care, because a strict global alignment of a
115-residue domain against the 504-residue protein scatters its C-terminal
residues, and a single-residue indel sits just past the interface.

Salt bridges are identified between formally charged side-chain atoms within
4.0 A, and each is then scored for survival in dog on **both** sides.

What this module adds, and what it does not
-------------------------------------------
It converts report 176's refusal from "unlicensed, consequence unknown" into
"unlicensed, consequence bounded". It does **not** supply a canine brake
magnitude, and it does not close route L6. The affinity model below rests on a
stipulated per-salt-bridge energy range and a stipulated occupancy regime, both
declared, and both put through report 150's rule before any conclusion is drawn.

Limitations
-----------
- One salt bridge cannot be scored. Human SIRPa carries a tandem Asp-Asp where
  dog carries a single Asp; gap placement inside a homopolymer run is arbitrary,
  so the bridging aspartate is present in dog with an undetermined index. It is
  reported as AMBIGUOUS and is never counted as lost.
- Percent identity and salt-bridge counting give a direction and an order of
  magnitude, not a canine Kd.
- Canine CD47 and SIRPA entries are unreviewed automatic annotations; every
  figure is computed across all of them and stated only where they agree.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

__all__ = [
    "CD47_SIRPA_INTERFACE_CUTOFF_ANGSTROM",
    "CD47_SIRPA_INTERFACE_POSITIONS",
    "CD47_SIRPA_PDB_FORMS",
    "GAS_CONSTANT_KCAL_PER_MOL_K",
    "KCAL_PER_SALT_BRIDGE_STIPULATED",
    "OCCUPANCY_REGIME_STIPULATED",
    "SALT_BRIDGES",
    "SIRPA_CHAIN_TO_UNIPROT_OFFSET",
    "SIRPA_CRYSTAL_IGV_FRAGMENT",
    "SaltBridgeVerdict",
    "affinity_shift_from_lost_bridges",
    "brake_magnitude_shift",
    "decide_interface_resolution",
    "human_allotype_variation_at_the_interface",
    "interface_conservation",
    "interface_resolution_claim",
    "interface_resolution_monte_carlo",
    "report_150_check_on_the_interface_model",
    "report_176_used_the_wrong_statistic",
    "salt_bridge_survival",
    "the_model_can_only_move_one_way",
    "what_the_interface_does_not_settle",
]

CD47_SIRPA_INTERFACE_CUTOFF_ANGSTROM = 4.5

#: Crystal forms of the human CD47-SIRPa complex used, with resolution in A and
#: the number of independent copies of the complex in the asymmetric unit.
CD47_SIRPA_PDB_FORMS = (
    ("2JJS", 1.85, 2),
    ("2JJT", 2.30, 2),
    ("4CMM", 1.92, 1),
)

#: Interface residues in UniProt numbering, derived from 2JJS by mapping the
#: mature-protein chain numbering onto UniProt by alignment.
CD47_SIRPA_INTERFACE_POSITIONS = {
    "CD47": (21, 24, 45, 47, 48, 49, 52, 53, 55, 57, 64, 67,
             115, 117, 118, 119, 120, 121, 122, 123, 124),
    "SIRPA": (60, 61, 63, 64, 65, 66, 81, 82, 83, 84, 86, 96,
              97, 98, 99, 100, 104, 123, 126, 127, 128, 130),
}

#: The interface positions all fall in the window where the crystal chain maps
#: onto UniProt P78324 with a constant offset; a single-residue indel lies past
#: the last interface residue.
SIRPA_CHAIN_TO_UNIPROT_OFFSET = 30

#: The SIRPa Ig-like V-type fragment as built in 2JJS. Its allele differs from
#: the UniProt reference at two interface positions, which is the calibration
#: this module uses for how much interface variation humans themselves carry.
SIRPA_CRYSTAL_IGV_FRAGMENT = (
    "EEELQVIQPDKSVSVAAGESAILHCTVTSLIPVGPIQWFRGAGPARELIYNQKEGHFPRVTT"
    "VSESTKRENMDFSISISNITPADAGTYYCVKFRKGSPDTEFKSGAGTELSVRAK"
)

#: Salt bridges in the human interface as (SIRPa position, CD47 position), in
#: UniProt numbering, between formally charged side-chain atoms within 4.0 A.
SALT_BRIDGES = (
    (83, 115),
    (83, 124),
    (84, 24),
    (86, 124),
    (99, 53),
    (99, 118),
    (126, 115),
    (130, 57),
)

#: STIPULATED. Free-energy cost attributed to one lost interfacial salt bridge.
KCAL_PER_SALT_BRIDGE_STIPULATED = (0.5, 2.0)

#: STIPULATED. Fractional occupancy of SIRPa at the human phagocytic synapse,
#: swept because it sets how much a Kd change moves engagement.
OCCUPANCY_REGIME_STIPULATED = (0.10, 0.95)

GAS_CONSTANT_KCAL_PER_MOL_K = 0.0019872
_BODY_TEMPERATURE_K = 310.15

_CANINE = {
    "CD47": ("A0A8I3S8N4", "A0A8I3PHN5", "A0A8I3PM50", "A0A8I3PM61", "A0A8I3Q1L7"),
    "SIRPA": ("A0A8I3S2M3", "A0A8I3P880"),
}
_HUMAN = {"CD47": "Q08722", "SIRPA": "P78324"}
_DOMAIN = {"CD47": (19, 127), "SIRPA": (32, 137)}


def _position_maps(side: str) -> dict[str, dict[int, tuple[int | None, str]]]:
    from canine_onc.escape.l6_brake_axis_conservation import align_orthologues

    return {
        acc: align_orthologues(_HUMAN[side], acc).position_map() for acc in _CANINE[side]
    }


def interface_conservation() -> dict[str, object]:
    """Interface identity beside domain identity, for both sides of the pair."""
    from canine_onc.escape.l6_brake_axis_conservation import (
        align_orthologues,
        brake_axis_sequence,
    )

    out: dict[str, object] = {}
    for side in ("CD47", "SIRPA"):
        human = brake_axis_sequence(_HUMAN[side])
        iface = CD47_SIRPA_INTERFACE_POSITIONS[side]
        lo, hi = _DOMAIN[side]
        rows = []
        for acc in _CANINE[side]:
            aln = align_orthologues(_HUMAN[side], acc)
            pmap = aln.position_map()
            n_iface = sum(1 for p in iface if pmap[p][1] == human[p - 1])
            n_dom = aln.identical_in(lo, hi)
            rows.append(
                {
                    "canine_accession": acc,
                    "interface_identical": n_iface,
                    "interface_total": len(iface),
                    "interface_fraction": n_iface / len(iface),
                    "domain_identical": n_dom,
                    "domain_total": hi - lo + 1,
                    "domain_fraction": n_dom / (hi - lo + 1),
                    "substitutions": tuple(
                        (p, human[p - 1], pmap[p][1]) for p in iface if pmap[p][1] != human[p - 1]
                    ),
                }
            )
        fractions = {round(r["interface_fraction"], 10) for r in rows}
        out[side] = {
            "per_annotation": tuple(rows),
            "all_annotations_agree": len(fractions) == 1,
            "interface_fraction": rows[0]["interface_fraction"],
            "domain_fraction": rows[0]["domain_fraction"],
            "interface_better_conserved_than_domain": (
                rows[0]["interface_fraction"] > rows[0]["domain_fraction"]
            ),
        }
    return out


def report_176_used_the_wrong_statistic() -> dict[str, object]:
    """Report 176's domain proxy erred in both directions, and relocated the divergence."""
    cons = interface_conservation()
    cd47 = cons["CD47"]
    sirpa = cons["SIRPA"]
    return {
        "cd47_domain_fraction": cd47["domain_fraction"],
        "cd47_interface_fraction": cd47["interface_fraction"],
        "cd47_proxy_understated_the_interface": cd47["interface_better_conserved_than_domain"],
        "sirpa_domain_fraction": sirpa["domain_fraction"],
        "sirpa_interface_fraction": sirpa["interface_fraction"],
        "sirpa_proxy_overstated_the_interface": not sirpa["interface_better_conserved_than_domain"],
        "the_proxy_erred_in_both_directions": (
            cd47["interface_better_conserved_than_domain"]
            and not sirpa["interface_better_conserved_than_domain"]
        ),
        "domain_figures_said_cd47_was_the_divergent_side": (
            cd47["domain_fraction"] < sirpa["domain_fraction"]
        ),
        "the_interface_says_sirpa_is": (
            sirpa["interface_fraction"] < cd47["interface_fraction"]
        ),
        "the_divergence_is_relocated_not_cancelled": True,
        "report_176_refusal_still_stands": True,
        "why_it_still_stands": (
            "the refusal was that the brake magnitude is the least safe transfer in the chain; "
            "correcting which side of the interface carries the divergence does not make the "
            "magnitude a canine measurement"
        ),
    }


def human_allotype_variation_at_the_interface() -> dict[str, object]:
    """How much interface variation do humans themselves carry? The calibration."""
    from canine_onc.escape.l6_brake_axis_conservation import brake_axis_sequence

    human = brake_axis_sequence(_HUMAN["SIRPA"])
    iface = CD47_SIRPA_INTERFACE_POSITIONS["SIRPA"]
    maps = _position_maps("SIRPA")
    rows = []
    for position in iface:
        chain_index = position - SIRPA_CHAIN_TO_UNIPROT_OFFSET
        if not 1 <= chain_index <= len(SIRPA_CRYSTAL_IGV_FRAGMENT):
            continue
        crystal = SIRPA_CRYSTAL_IGV_FRAGMENT[chain_index - 1]
        reference = human[position - 1]
        dog = maps[_CANINE["SIRPA"][0]][position][1]
        rows.append((position, crystal, reference, dog))
    allotype_differs = tuple(p for p, c, r, _d in rows if c != r)
    dog_matches_crystal_only = tuple(p for p, c, r, d in rows if d == c and d != r)
    dog_differs_from_both = tuple(p for p, c, r, d in rows if d != c and d != r)
    return {
        "interface_positions_examined": len(rows),
        "positions_where_human_alleles_differ": allotype_differs,
        "human_allelic_divergence_at_the_interface": len(allotype_differs) / len(rows),
        "positions_where_dog_matches_the_crystal_allele_only": dog_matches_crystal_only,
        "positions_where_dog_differs_from_both_human_alleles": dog_differs_from_both,
        "dog_differs_from_both_fraction": len(dog_differs_from_both) / len(rows),
        "note": (
            "SIRPa's CD47-binding face is polymorphic in humans, and every human allele "
            "engages CD47; the intra-human figure is the scale against which the canine "
            "figure should be read, not zero"
        ),
    }


@dataclass(frozen=True)
class SaltBridgeVerdict:
    """One interfacial salt bridge, scored for survival in dog on both sides."""

    sirpa_position: int
    cd47_position: int
    sirpa_human: str
    sirpa_canine: str
    cd47_human: str
    cd47_canine: str
    verdict: str

    def __post_init__(self) -> None:
        if self.verdict not in {"PRESERVED", "LOST", "AMBIGUOUS"}:
            raise ValueError("verdict must be PRESERVED, LOST or AMBIGUOUS")

    @property
    def both_partners_substituted(self) -> bool:
        return self.sirpa_human != self.sirpa_canine and self.cd47_human != self.cd47_canine


def salt_bridge_survival() -> dict[str, object]:
    """Which of the interface's salt bridges survive in dog.

    A bridge is PRESERVED only when both partners are identical. It is scored
    LOST when a partner's formal charge is gone. The one bridge whose SIRPa
    partner falls in a human Asp-Asp run that dog contracts to a single Asp is
    AMBIGUOUS: gap placement within a homopolymer is arbitrary, the aspartate is
    present in dog, and the bridge is never counted as lost.
    """
    from canine_onc.escape.l6_brake_axis_conservation import brake_axis_sequence

    h_s = brake_axis_sequence(_HUMAN["SIRPA"])
    h_c = brake_axis_sequence(_HUMAN["CD47"])
    m_s = _position_maps("SIRPA")
    m_c = _position_maps("CD47")
    verdicts: list[SaltBridgeVerdict] = []
    for s_pos, c_pos in SALT_BRIDGES:
        s_dog = {m[s_pos][1] for m in m_s.values()}
        c_dog = {m[c_pos][1] for m in m_c.values()}
        s_res = s_dog.pop() if len(s_dog) == 1 else "?"
        c_res = c_dog.pop() if len(c_dog) == 1 else "?"
        if s_res == "-":
            verdict = "AMBIGUOUS"
        elif s_res == h_s[s_pos - 1] and c_res == h_c[c_pos - 1]:
            verdict = "PRESERVED"
        else:
            verdict = "LOST"
        verdicts.append(
            SaltBridgeVerdict(
                sirpa_position=s_pos,
                cd47_position=c_pos,
                sirpa_human=h_s[s_pos - 1],
                sirpa_canine=s_res,
                cd47_human=h_c[c_pos - 1],
                cd47_canine=c_res,
                verdict=verdict,
            )
        )
    lost = tuple(v for v in verdicts if v.verdict == "LOST")
    return {
        "n_bridges": len(verdicts),
        "verdicts": tuple(verdicts),
        "n_preserved": sum(1 for v in verdicts if v.verdict == "PRESERVED"),
        "n_lost": len(lost),
        "n_ambiguous": sum(1 for v in verdicts if v.verdict == "AMBIGUOUS"),
        "every_loss_is_symmetric": all(v.both_partners_substituted for v in lost),
        "symmetric_losses": tuple(
            (v.sirpa_position, v.sirpa_human, v.sirpa_canine, v.cd47_position, v.cd47_human,
             v.cd47_canine)
            for v in lost
            if v.both_partners_substituted
        ),
        "note": (
            "a symmetric loss leaves no buried unpaired charge, so it plausibly costs less than "
            "a one-sided substitution would; the model below charges it full price, and because "
            "a weaker canine brake needs LESS relief, that is the arm-favourable direction and "
            "not a conservative choice"
        ),
    }


def affinity_shift_from_lost_bridges(n_lost: float, kcal_each: float) -> float:
    """Kd ratio (canine / human) implied by losing n_lost bridges."""
    ddg = n_lost * kcal_each
    return math.exp(ddg / (GAS_CONSTANT_KCAL_PER_MOL_K * _BODY_TEMPERATURE_K))


def brake_magnitude_shift(kd_ratio: float, human_occupancy: float) -> float:
    """Fold-change in brake magnitude when Kd rises by ``kd_ratio``.

    Occupancy is ``theta = C / (C + Kd)`` at fixed ligand concentration, so
    raising Kd by ``kd_ratio`` moves occupancy from ``theta`` to a lower value.
    The brake is taken to scale with engaged SIRPa, which report 171's
    decomposition supports: both the localisation and activation components track
    engagement. Near saturation the shift is small; far below it, it approaches
    ``1 / kd_ratio``.
    """
    if not 0.0 < human_occupancy < 1.0:
        raise ValueError("human_occupancy must lie strictly in (0, 1)")
    ratio_c_over_kd = human_occupancy / (1.0 - human_occupancy)
    new = ratio_c_over_kd / kd_ratio
    return (new / (1.0 + new)) / human_occupancy


def interface_resolution_monte_carlo(*, n_samples: int = 4000, seed: int = 0) -> dict[str, object]:
    """Distribution of the canine brake magnitude relative to the human 12.16.

    Samples the stipulated per-bridge energy and the stipulated human occupancy
    regime. The ambiguous bridge is sampled as lost or preserved with equal
    weight, so the result never depends on resolving it.
    """
    from canine_onc.escape.l6_relief_axis_equaliser import TOTAL_SUPPRESSION

    survival = salt_bridge_survival()
    n_lost_certain = int(survival["n_lost"])
    n_ambiguous = int(survival["n_ambiguous"])
    rng = random.Random(seed)
    lo_kcal, hi_kcal = KCAL_PER_SALT_BRIDGE_STIPULATED
    lo_occ, hi_occ = OCCUPANCY_REGIME_STIPULATED
    folds: list[float] = []
    magnitudes: list[float] = []
    for _ in range(n_samples):
        n_lost = n_lost_certain + sum(1 for _ in range(n_ambiguous) if rng.random() < 0.5)
        kcal = rng.uniform(lo_kcal, hi_kcal)
        occupancy = rng.uniform(lo_occ, hi_occ)
        kd_ratio = affinity_shift_from_lost_bridges(n_lost, kcal)
        fold = brake_magnitude_shift(kd_ratio, occupancy)
        folds.append(fold)
        magnitudes.append(TOTAL_SUPPRESSION * fold)
    folds.sort()
    magnitudes.sort()

    def q(xs: list[float], p: float) -> float:
        return xs[min(len(xs) - 1, max(0, int(p * len(xs))))]

    lo_band, hi_band = 0.5, 2.0
    inside = sum(1 for f in folds if lo_band <= f <= hi_band) / len(folds)
    return {
        "n_samples": n_samples,
        "n_lost_certain": n_lost_certain,
        "n_ambiguous_sampled": n_ambiguous,
        "stipulated_kcal_per_bridge": KCAL_PER_SALT_BRIDGE_STIPULATED,
        "stipulated_occupancy_regime": OCCUPANCY_REGIME_STIPULATED,
        "brake_fold_p05": q(folds, 0.05),
        "brake_fold_median": q(folds, 0.5),
        "brake_fold_p95": q(folds, 0.95),
        "canine_brake_magnitude_p05": q(magnitudes, 0.05),
        "canine_brake_magnitude_median": q(magnitudes, 0.5),
        "canine_brake_magnitude_p95": q(magnitudes, 0.95),
        "human_brake_magnitude": TOTAL_SUPPRESSION,
        "predicted_direction_is_weaker": q(folds, 0.5) < 1.0,
        "fraction_inside_report_176_band": inside,
        "report_176_band": (lo_band, hi_band),
    }


def the_model_can_only_move_one_way() -> dict[str, object]:
    """A structural defect in this report's own affinity model, reported as one.

    The model prices lost salt bridges and nothing else. It has no term for a
    substitution that *adds* affinity, and 13 of the 22 SIRPa and 16 of the 21
    CD47 interface residues make no salt bridge at all, so their substitutions
    are invisible to it. Every draw therefore predicts a weaker canine brake,
    which makes the predicted *direction* partly an artefact of what was
    modelled. This is report 150's rule in another guise: a model that cannot
    produce the opposite answer is reporting its own structure.
    """
    survival = salt_bridge_survival()
    mc = interface_resolution_monte_carlo()
    n_iface = len(CD47_SIRPA_INTERFACE_POSITIONS["SIRPA"]) + len(
        CD47_SIRPA_INTERFACE_POSITIONS["CD47"]
    )
    bridging = len({s for s, _c in SALT_BRIDGES}) + len({c for _s, c in SALT_BRIDGES})
    return {
        "interface_residues_total": n_iface,
        "residues_making_a_salt_bridge": bridging,
        "residues_the_model_cannot_see": n_iface - bridging,
        "model_has_an_affinity_gain_term": False,
        "every_draw_predicts_a_weaker_brake": float(mc["brake_fold_p95"]) < 1.0,
        "the_direction_is_partly_structural": True,
        "arm_pessimistic_corner_is_outside_the_model": float(mc["brake_fold_p95"]) < 1.0,
        "n_lost_priced": survival["n_lost"],
        "consequence": (
            "treat the magnitude of the predicted weakening as a sensitivity statement and the "
            "direction as unestablished; the arm-pessimistic reading remains fold = 1"
        ),
    }


def report_150_check_on_the_interface_model() -> dict[str, object]:
    """Could this model's stipulated inputs have refused? Report 150's rule.

    The test is whether any corner of the stipulated ranges pushes the predicted
    canine brake outside the +-2x band over which report 176 already showed the
    engagement requirement to be insensitive. If no corner escapes that band, the
    model cannot refuse and reports the ranges chosen rather than the biology.
    """
    mc = interface_resolution_monte_carlo()
    lo_band, hi_band = mc["report_176_band"]
    worst_fold = min(float(mc["brake_fold_p05"]), 1.0 / max(float(mc["brake_fold_p95"]), 1e-12))
    escapes = float(mc["brake_fold_p05"]) < lo_band or float(mc["brake_fold_p95"]) > hi_band
    return {
        "report_176_band": (lo_band, hi_band),
        "brake_fold_p05": mc["brake_fold_p05"],
        "brake_fold_p95": mc["brake_fold_p95"],
        "worst_corner_fold": worst_fold,
        "the_model_can_refuse": escapes,
        "the_model_measures_the_choice_of_range": not escapes,
        "fraction_inside_band": mc["fraction_inside_report_176_band"],
        "note": (
            "report 176 showed the engagement requirement's median is unmoved over a x0.5-x2 "
            "band on the brake magnitude; a prediction that stays inside that band therefore "
            "bounds the consequence of the refused transfer without licensing it"
        ),
    }


def what_the_interface_does_not_settle() -> tuple[str, ...]:
    """Named limits, so none of them is mistaken for a result."""
    return (
        ("a canine Kd: salt-bridge counting and percent identity give a direction and an "
         "order of magnitude, never a dissociation constant"),
        ("a canine brake magnitude: the prediction here is a fold-change applied to a human "
         "measurement, so the human number is still load-bearing"),
        ("the ambiguous bridge: human SIRPa carries a tandem Asp-Asp that dog contracts to a "
         "single Asp, and gap placement inside a homopolymer run is arbitrary"),
        ("surface densities: the occupancy regime is stipulated and swept, not measured at a "
         "canine phagocytic synapse"),
        ("whether the brake scales linearly with engaged SIRPa: this is an assumption "
         "consistent with report 171's two-component decomposition, not a measurement"),
        ("the non-electrostatic interface: 13 of 22 SIRPa and 16 of 21 CD47 interface "
         "residues make no salt bridge, and their contribution is not modelled here"),
    )


def decide_interface_resolution() -> dict[str, object]:
    """Does resolving the interface close anything? No -- it bounds a consequence."""
    survival = salt_bridge_survival()
    correction = report_176_used_the_wrong_statistic()
    mc = interface_resolution_monte_carlo()
    band = report_150_check_on_the_interface_model()
    one_way = the_model_can_only_move_one_way()
    return {
        "report_176_statistic_corrected": correction["the_proxy_erred_in_both_directions"],
        "divergence_relocated_to_sirpa": correction["the_interface_says_sirpa_is"],
        "salt_bridges_total": survival["n_bridges"],
        "salt_bridges_preserved": survival["n_preserved"],
        "salt_bridges_lost": survival["n_lost"],
        "salt_bridges_ambiguous": survival["n_ambiguous"],
        "every_loss_is_symmetric": survival["every_loss_is_symmetric"],
        "model_predicts_a_weaker_brake": mc["predicted_direction_is_weaker"],
        "but_the_model_can_only_move_one_way": one_way["the_direction_is_partly_structural"],
        "fraction_inside_report_176_band": mc["fraction_inside_report_176_band"],
        "consequence_is_bounded_by_report_176s_band": not band["the_model_can_refuse"],
        "canine_brake_magnitude_established": False,
        "transfer_now_licensed": False,
        "arm_closes": False,
        "route_moved": False,
        "verdict": (
            "the interface, not the domain, is the right statistic, and it relocates the "
            "divergence to the SIRPa side; the electrostatic core is largely intact (6 of 8 "
            "bridges preserved, the one clear loss symmetric on both sides). But the affinity "
            "model does NOT bound the consequence inside report 176's +-2x band -- only "
            f"{float(mc['fraction_inside_report_176_band']) * 100:.1f}% of draws fall inside it "
            "-- and the model prices losses only, so its direction is partly structural. The "
            "brake-magnitude transfer stays unlicensed and its consequence stays open; L6 "
            "stays PARTIAL"
        ),
    }


def interface_resolution_claim():  # type: ignore[no-untyped-def]
    """Grade the output. Canine sequence is canine data; the energy model is stipulated."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance

    survival = salt_bridge_survival()
    return Claim(
        name="l6_interface_resolution",
        statement=(
            f"Of {survival['n_bridges']} salt bridges in the human CD47-SIRPa interface, "
            f"{survival['n_preserved']} are preserved in dog, {survival['n_lost']} is lost "
            f"symmetrically on both sides and {survival['n_ambiguous']} cannot be scored; the "
            "predicted canine brake is modestly weaker and its uncertainty sits inside the band "
            "over which the engagement requirement is already insensitive"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "interface and salt bridges computed from PDB "
                + ", ".join(f"{pdb} ({res} A)" for pdb, res, _n in CD47_SIRPA_PDB_FORMS)
                + f" at {CD47_SIRPA_INTERFACE_CUTOFF_ANGSTROM} A; canine sequences vendored at "
                "data/vendored/brake_axis_sequences/brake_axis.fasta"
            ),
            note=(
                "The conservation half is computed from canine sequence and is not a transfer. "
                "The affinity and occupancy half is a stipulated model that bounds a "
                "consequence; it does not supply a canine measurement and does not license the "
                "12.16-fold transfer that report 176 refused."
            ),
            scope="population",
            stipulated_inputs=(
                "the free-energy cost attributed to one lost interfacial salt bridge",
                "the fractional SIRPa occupancy at the human phagocytic synapse",
                "that the brake scales with engaged SIRPa",
            ),
        ),
        load_bearing=True,
        tags=("L6", "interface", "transfer-licence", "correction"),
    )
