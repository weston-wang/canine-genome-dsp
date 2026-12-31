# Bladder line: status

The disease is referred to by its organ label throughout this line, by the owner's standing rule.

## Current answer (read this first)

**2026-12-31. No verdict yet.** The line was started today. The escape enumeration and the
site table are produced first and reported before any closing work, so nothing in this file may be
quoted as a result until this block says so. This block is rewritten whenever the answer changes;
everything below it is an append-only record with the newest entry at the end.

## Record (append-only, newest at the end)

### B.1 (2026-12-31) Line started

**Request, in the owner's words.** "Ok then let's build the 6 open ones, one thread each." The
pattern for a new line: "Branch from which ever you think makes the most sense, but keep it uniform
with the other 3 lines we have, and again close all escapes." On branches: "Make sure all the new
ones have branches on git."

**Bar (CLAUDE.md, standing standards).** "make sure every mechanism and every escape is closed by
either real data or rigorous model, potency, toxicity etc all need to be considered"; "looking for
10+ years of durability"; "assuming early detection"; "I'm okay with no specific data but if
scientifically sound".

**Case under analysis (rule 10).** The invasive tumour of the bladder lining in the dog, found by
screening before urinary signs: muscle-invasive, no nodal or distant spread on imaging, in a
predisposed breed. Evidence from dogs diagnosed on clinical signs, from the prostatic presentation,
from other tumours and from the human disease is indirect and is labelled as such wherever it is used.

**Branch.** `project/bladder`, started from `project/spleen` at `e2f49a1`. The same commits are also
on `claude/project-thread-akpnzf`, the working branch of the session that built the line.

**Why the spleen line is the base and not the lymph node line.** The bladder problem is a solid
tumour with a dominant local death mode and procedures paid per episode, and the spleen line had
already paid for exactly those methods: a death mode scored inside net survival rather than as a kill
test, a per-episode mortality ledger with timing and a whole-curve gate against standard care, an
event-kind check on every harm count, a guard that raises when a site has no declared reach, a
chance-constrained optimiser with shadow prices that raises on an unknown budget name, and a page
generator with a byte-for-byte snapshot test. Those methods are rebuilt here against this disease's
own evidence; the donor's own modules are not on this branch (entry B.2). To read them, read them
where they live, on `project/spleen`. The lymph node line is built around two
lineages and a cell-therapy catalogue, which do not map onto this disease. Four of its methods are
carried as patterns: marks that cover every site row exactly once, a dose programme solved as a
constrained optimisation with duals, the one-parameter additivity sweep, and priors in place of test
gates.

**Machinery inherited, numbers not.** No bladder module imports from the `hsa_*` or `lymphoma_*`
modules, and a test enforces it. Every kill rate, harm rate, growth bar, access figure and escape
rate is entered in a bladder-only evidence ledger with its source, its denominator, its kind
(measured, derived, transferred, class assumption) and, for a transfer, the direction of the bias.
No figure reaches a bladder calculation from another line's file.

**No pull request exists, on purpose.** The owner decided on 2026-12-28 that the disease lines stay
independent of `main`, and pull requests 3, 4 and 5 were closed unmerged for that reason. The absence
of a pull request for this branch is that decision applied, not an oversight.

### B.2 (2026-12-31) The donor line's disease analysis removed from this branch

Because the branch was started from `project/spleen` to carry its methods, it also carried that
line's entire disease analysis. The owner's standing instruction is that the lines must not get
convoluted, so it was stripped before any bladder result was built on top of it.

**Removed: 98 files, 35,193 lines.** The 43 `hsa_*` modules and their 43 tests; the page generator
`tools/spleen_flow_page.py` with its assets and its snapshot test; `docs/SPLEEN_STATUS.md`,
`docs/SPLEEN_DURABLE_RESPONSE.md` and the platform dossier in `docs/platform_view/`; and the eight
donor subcommands wired into `src/canine_dsp/cli.py`, which was the only shared file importing them.

**Nothing was adapted from them, including the one harm entry that looked adaptable.** The donor
carries a bladder harm entry whose event kind is `anygrade_dog`, which counts cystitis of any grade
against a budget meant for serious events only. Importing it would have understated the dose a
bladder programme can afford and would have read as a measured harm rate for this disease. It is
gone rather than edited; this line derives its own harm loads from trial event counts, and the event
kind is required on every one of them.

**What was kept.** The base engine from `main` (the melanoma and osteosarcoma benchmarks, the
signal, control and simulation modules), which every line carries, and the generic tooling that is
not about any disease (structure fetching, canine MHC binding, UniProt resolution). Two stale prose
pointers to the donor's documents, in `endurance_answer_cli.py` and `mapk_scenarios.py`, now say
where those documents live instead of pointing at paths that are not on this branch.

**Still on this branch and not part of this line:** the histiocytic-sarcoma modules
(`mapk_resistance.py`, `mapk_scenarios.py`, `histiocytic_origin.py`, `single_patient.py`,
`pharmacology.py`, `mutational_supply.py`, `antigen_convergence.py` and their demo entry points),
which came from the shared history and sit on every branch of this repository, not just this one.
They are recorded here rather than deleted, because deleting them here alone would make this branch
differ from the other lines for no stated reason. No bladder module imports them, and a test
enforces that.

**So a later reader should not read the absence of that analysis as a deletion of work.** The
hemangiosarcoma line is intact on `project/spleen`; what was removed here is its copy.

### B.3 (2026-12-31) Escape enumeration, site table and death modes

Reported to the owner before any closing work, as asked.

**29 escape routes** in five families (`bladder_escapes.py`): seven on the target and the pathway,
eight on tolerance of drugs and radiation, seven on immune evasion, five on place, two on resupply.
Every rate in the ledger text is generated from a ledger key, not typed into prose. The list is
audited against **24 generic resistance classes** taken from the literature rather than from itself
(rule 9): every class maps to at least one route or carries a written reason why it does not apply,
and every route belongs to a class, both enforced in `validate()`.

Two classes carry a reason instead of a route, and both are stated rather than assumed. Low oxygen:
the one canine study that measured the marker found it not raised in these tumours against normal
bladder (ten against ten), so no route is charged and tolerance of radiation is carried under the
radiation-tolerant clone whatever its cause. A metabolic dependency: none has been measured in this
tumour in the dog, so it is carried as **not yet assessed** in the candidate universe, neither
charged as an escape nor credited as a target. The lactate export this tumour does show is scored as
an immune route, which is where its evidence points.

**19 site rows** (`bladder_sites.py`), audited against **27 body parts** rather than against the
site list. Every row carries exactly one mark, and the marks are checked to cover every row exactly
once, so an absent site cannot read as a closed one: 15 shown occupied, 2 shown in a single case
report each (eye, joint), 1 **not shown occupied** (testis, marrow, pleura, skeletal muscle, other
endocrine glands, spinal cord and meninges — absent from the necropsy table and from every series
read, carried as a row so the absence is a stated finding), and 1 out of scope (the non-invasive
form, a different disease course). Each row carries its end-of-life share, what the screening cohort
shows at detection, and the death modes that arise there. Occupancy at detection is derived as a
ceiling from the necropsy share scaled by the screened cohort's own distant-spread share at death.

**Reach is declared for every one of the 7 delivery channels at every one of the 19 sites**, and
asking for an undeclared pair raises rather than returning a default; 26 of the declarations carry a
ledger key behind the basis.

**Obstruction is a death mode, not an escape route** (`bladder_death_modes.py`), on four tests.
(1) It is not a property of a surviving cell: the same cells block or do not block depending on
which few millimetres of the outflow they occupy. (2) Killing more tumour does not reliably remove
it: 2 of 14 dogs on the highest-dose chemoradiation protocol were put down for a blocked urethra
with no regrowth, the treatment's own scarring. (3) It can be removed without killing a cell: a stent
reopened the urethra in 41 of 42 dogs, and a route ledger has nowhere to score a stent. (4) It kills
at a burden that would otherwise be survivable, and it is the largest single cause of death: 24 of
59 deaths under standard care, against 19 from distant spread.

So it is scored inside net survival, as two hazards: one from the tumour, falling as local control
rises, and one from the treatment, rising with radiation dose and with surgery at the bladder neck.
A programme that controls the tumour by scarring the urethra is charged for the scar. **9 death
modes** are declared (6 driven by the tumour, 3 by the treatment) with **6 relief measures**, each
carrying what it relieves, what it costs and which death mode it itself feeds. Two organs appear in a
death mode, a kill term and a harm budget at once — the kidney and the bladder-and-urethra — and are
drawn together once per sampled dog rather than scored three times side by side.

Permanent incontinence is recorded as **not a death mode**: a serious harm charged against the
bladder-and-urethra budget at full weight (31% after the highest-dose radiation protocol, 26% after a
urethral stent, 8 of 23 after removal of the whole prostate). Death from an unrelated cause is common
to every arm including standard care, so it cancels in the comparison and is not charged to the
programme.

**Ledger at this point: 135 figures from 107 sources**, 131 measured, 2 transferred with a written
direction, 0 assumed. Every PubMed identifier was re-fetched and matched against its source on DOI,
year and first author.
