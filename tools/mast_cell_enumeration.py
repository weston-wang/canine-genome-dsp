#!/usr/bin/env python3
"""Write docs/MAST_CELL_ENUMERATION.md from the Mast cell package.

    PYTHONPATH=src python3 tools/mast_cell_enumeration.py            # rewrite the committed document
    PYTHONPATH=src python3 tools/mast_cell_enumeration.py --check    # exit 1 if the document has drifted
    PYTHONPATH=src python3 tools/mast_cell_enumeration.py --out DIR  # also write a copy into DIR
"""
import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from canine_dsp.mast_cell import enumeration  # noqa: E402

DOC = ROOT / "docs" / "MAST_CELL_ENUMERATION.md"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    text = enumeration.render()
    if a.check:
        if not DOC.exists() or DOC.read_text(encoding="utf-8") != text:
            print("docs/MAST_CELL_ENUMERATION.md has drifted from the code; re-run this tool without --check")
            return 1
        print("docs/MAST_CELL_ENUMERATION.md matches the code")
        return 0
    DOC.write_text(text, encoding="utf-8")
    if a.out:
        d = pathlib.Path(a.out)
        d.mkdir(parents=True, exist_ok=True)
        (d / DOC.name).write_text(text, encoding="utf-8")
    print("wrote %s (%d bytes)" % (DOC, len(text.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
