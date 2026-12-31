"""The Mast cell line: tumours of mast cells arising in the skin of the dog.

Inherits MACHINERY from the lymph node line it was branched from (typed evidence that refuses to be read for the
wrong population) and inherits NO NUMBER from it or from any other line: every figure used here is registered in
`facts.py` with its own source, or is a labelled transfer with its direction stated. `tests/test_mast_cell_firewall.py`
enforces both halves.

Import order matters: the registries fill as the modules load, so `facts` is imported here before anything reads it.
"""

from . import sources, evidence, facts  # noqa: F401  (registration, in this order)
