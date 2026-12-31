"""The Soft tissue line.

Self-contained on purpose. The older lines bind their disease constants at module level, so
importing any of their modules would carry another disease's numbers into this one, and an
inherited figure that reads as measured is the defect this project has paid most for. Nothing
in this subpackage imports a module of another line; `tests/test_soft_tissue_scope.py` fails
if that ever changes. The machinery is re-stated here, the numbers are sourced here.

Naming: the organ label only. Tissue types are named by what they are made of.
"""
