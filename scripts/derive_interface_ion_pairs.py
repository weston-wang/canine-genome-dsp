#!/usr/bin/env python3
"""Regenerate report 247's CD47-SIRPalpha interface census from deposited coordinates.

This script is NOT run in CI: it needs network access to fetch mmCIF files from RCSB. It exists so
that the census transcribed into
``canine_onc.escape.l6_the_chemistry_cannot_reach_the_bond.WILD_TYPE_CENSUS`` and
``ENGINEERED_VARIANT_CENSUS`` is reproducible rather than asserted.

Usage::

    python3 scripts/derive_interface_ion_pairs.py 2JJS 1 2
    python3 scripts/derive_interface_ion_pairs.py 4KJY 2 1

The two trailing arguments are the mmCIF entity ids of the SIRPalpha-side and CD47-side polymers,
in that order; they differ between entries and are printed by ``--entities``.

Method, matching :mod:`canine_onc.escape.l6_interface_resolution`: interface residues are heavy
atoms within 4.5 A across the chain pair; an ion pair is a carboxylate oxygen (OD1, OD2, OE1, OE2,
OXT) within 4.0 A of a basic nitrogen (NZ, NH1, NH2, NE, ND1, NE2). Only model 1 and altloc "." or
"A" are read. Chain numbering is the construct's; UniProt numbering is the construct number plus 30
for SIRPalpha and plus 18 for CD47, the offsets that reproduce
``l6_interface_resolution.CD47_SIRPA_INTERFACE_POSITIONS`` exactly.
"""

from __future__ import annotations

import collections
import sys
import urllib.request

INTERFACE_CUTOFF_ANGSTROM = 4.5
ION_PAIR_CUTOFF_ANGSTROM = 4.0
CARBOXYLATE_OXYGENS = frozenset({"OD1", "OD2", "OE1", "OE2", "OXT"})
BASIC_NITROGENS = frozenset({"NZ", "NH1", "NH2", "NE", "ND1", "NE2"})
BASIC_RESIDUES = frozenset({"LYS", "ARG", "HIS"})
ACIDIC_RESIDUES = frozenset({"ASP", "GLU"})


def fetch(pdb_id: str) -> str:
    url = f"https://files.rcsb.org/download/{pdb_id.upper()}.cif"
    with urllib.request.urlopen(url, timeout=120) as handle:
        return handle.read().decode("utf-8", "replace")


def atoms(text: str) -> list[dict[str, object]]:
    """Parse the atom_site loop. Column order is fixed in RCSB-served mmCIF."""
    rows: list[dict[str, object]] = []
    for line in text.splitlines():
        if not line.startswith("ATOM"):
            continue
        field = line.split()
        if len(field) < 21:
            continue
        if field[20] != "1" or field[4] not in (".", "A") or field[2] == "H":
            continue
        rows.append(
            {
                "element": field[2],
                "atom": field[3],
                "residue": field[5],
                "entity": field[7],
                "x": float(field[10]),
                "y": float(field[11]),
                "z": float(field[12]),
                "number": field[16],
                "chain": field[18],
            }
        )
    return rows


def near(a: dict[str, object], b: dict[str, object], cutoff: float) -> bool:
    dx = float(a["x"]) - float(b["x"])
    dy = float(a["y"]) - float(b["y"])
    dz = float(a["z"]) - float(b["z"])
    return dx * dx + dy * dy + dz * dz <= cutoff * cutoff


def census(rows: list[dict[str, object]], sirpa_entity: str, cd47_entity: str) -> None:
    grouped: dict[tuple[str, str], list[dict[str, object]]] = collections.defaultdict(list)
    for row in rows:
        grouped[(str(row["entity"]), str(row["chain"]))].append(row)
    sirpa_chains = sorted(c for (e, c) in grouped if e == sirpa_entity)
    cd47_chains = sorted(c for (e, c) in grouped if e == cd47_entity)
    for sirpa_chain in sirpa_chains:
        side_a = grouped[(sirpa_entity, sirpa_chain)]
        best: tuple[str, int] | None = None
        for cd47_chain in cd47_chains:
            side_b = grouped[(cd47_entity, cd47_chain)]
            count = len(
                {
                    (a["residue"], a["number"])
                    for a in side_a
                    for b in side_b
                    if near(a, b, INTERFACE_CUTOFF_ANGSTROM)
                }
            )
            if best is None or count > best[1]:
                best = (cd47_chain, count)
        assert best is not None
        cd47_chain, n_interface = best
        side_b = grouped[(cd47_entity, cd47_chain)]
        interface = {
            (str(a["residue"]), str(a["number"]))
            for a in side_a
            for b in side_b
            if near(a, b, INTERFACE_CUTOFF_ANGSTROM)
        }
        acidic = sorted((r for r in interface if r[0] in ACIDIC_RESIDUES), key=lambda r: int(r[1]))
        basic = sorted((r for r in interface if r[0] in BASIC_RESIDUES), key=lambda r: int(r[1]))
        on_sirpa: set[tuple[str, str]] = set()
        on_cd47: set[tuple[str, str]] = set()
        for a in side_a:
            for b in side_b:
                if not near(a, b, ION_PAIR_CUTOFF_ANGSTROM):
                    continue
                key = (f"{a['residue']}{a['number']}", f"{b['residue']}{b['number']}")
                if (
                    str(a["residue"]) in ACIDIC_RESIDUES
                    and str(a["atom"]) in CARBOXYLATE_OXYGENS
                    and str(b["residue"]) in BASIC_RESIDUES
                    and str(b["atom"]) in BASIC_NITROGENS
                ):
                    on_sirpa.add(key)
                if (
                    str(a["residue"]) in BASIC_RESIDUES
                    and str(a["atom"]) in BASIC_NITROGENS
                    and str(b["residue"]) in ACIDIC_RESIDUES
                    and str(b["atom"]) in CARBOXYLATE_OXYGENS
                ):
                    on_cd47.add(key)
        print(f"--- SIRPalpha chain {sirpa_chain} vs CD47 chain {cd47_chain} ---")
        print(f"  interface residues                         : {n_interface}")
        print(f"  SIRPalpha-side interface carboxylates       : {len(acidic)} {acidic}")
        print(f"  SIRPalpha-side interface basic residues     : {len(basic)} {basic}")
        print(f"  ion pairs with the carboxylate on SIRPalpha : {len(on_sirpa)} {sorted(on_sirpa)}")
        print(f"  ion pairs with the carboxylate on CD47      : {len(on_cd47)} {sorted(on_cd47)}")


def main(argv: list[str]) -> int:
    if len(argv) == 2 and argv[1] == "--entities":
        print("pass a PDB id with --entities to list its polymer entities, e.g. 2JJS --entities")
        return 2
    if len(argv) == 3 and argv[2] == "--entities":
        text = fetch(argv[1])
        inside = False
        for line in text.splitlines():
            if line.startswith("_entity.details"):
                inside = True
                continue
            if inside:
                if line.startswith("#"):
                    break
                print(line.rstrip())
        return 0
    if len(argv) != 4:
        print(__doc__)
        return 2
    census(atoms(fetch(argv[1])), argv[2], argv[3])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
