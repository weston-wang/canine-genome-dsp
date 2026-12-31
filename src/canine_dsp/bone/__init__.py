"""The Bone line.

Self-contained on purpose. The older lines bind their disease constants when a module is imported,
so importing any of their modules would carry another disease's numbers into this one, and an
inherited figure that reads as measured is the defect this project has paid most for. Nothing in
this subpackage imports a module of another line or reads a data file of another line;
`tests/test_bone_inheritance.py` fails if that ever changes. The machinery is re-stated here and
the numbers are sourced here.

Naming: the organ label only. In text the disease is "this tumour" or "this disease". Papers are
cited by first author, year and PubMed ID or DOI, without their titles.

Modules, in the order they are meant to be read:
  sites        where a cell of this tumour can sit, one compartment per row
  escapes      every way the disease gets past treatment, and every way the dog is lost
  candidates   every kind of treatment that could bear on it, with its tier
  inheritance  what was taken from the older lines (machinery) and what was not (numbers)
  report       the tables of docs/BONE_STATUS.md, rendered from the modules above
"""
