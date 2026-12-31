"""WHAT WAS TAKEN FROM THE OLDER LINES, AND WHAT WAS NOT.

The instruction for this line: inherit the MACHINERY, never the NUMBERS. This module makes both
halves checkable.

NUMBERS. No figure in the Bone line comes from another disease line. That is enforced by
construction and checked by a test: every module of this subpackage may import only the Python
standard library and its sibling Bone modules, and none may open a file. source_audit() scans the
source and raises on a violation, so the statement is a property of the code and not a promise.

MACHINERY (rule 3). When told to carry a method over, every component of the reference is listed
as ported, adapted, new, not yet or not applicable, with a reason. A partial port is never called
the method. The reference is the Spleen line as it stood at the branch point, plus the working
rules the other lines added afterwards.
"""

from __future__ import annotations

import ast
import pathlib

PORTED = "ported"
ADAPTED = "adapted"
NEW = "new on this line"
NOT_YET = "not yet: belongs to the closing work"
NOT_APPLICABLE = "not applicable yet"
STATUSES = (PORTED, ADAPTED, NEW, NOT_YET, NOT_APPLICABLE)

BRANCHED_FROM = "project/spleen at commit e2f49a1"

# No number is carried from another line. If one ever is, it is listed here with its source line,
# what it is, and the direction of the transfer, and the test that this tuple is empty is changed
# on purpose rather than quietly.
NUMBERS_FROM_OTHER_LINES: tuple = ()

ALLOWED_IMPORTS = frozenset({"__future__", "dataclasses", "enum", "re", "ast", "pathlib",
                             "math", "random"})
FILE_READING_CALLS = frozenset({"open", "read_csv", "load", "loads", "read_text", "read_bytes"})


class InheritedNumber(ImportError):
    """A Bone module reaches outside the Bone subpackage and the standard library."""


class UnknownName(KeyError):
    """A status this module does not define."""


MACHINERY: tuple[tuple[str, str, str], ...] = (
    # (component of the reference, status here, where it lives or why it waits)
    ("measured outcomes held as TESTS the model must pass, each read as the interval its own "
     "denominator supports", NEW,
     "bone.calibration: ten measured survival shares across five arms, arm-matched, which "
     "identified the comparator's shape and refuted the single-burden model outright"),
    ("the log-kill arithmetic that a stopped course forces, against a derived starting burden",
     NEW,
     "bone.clearance: closing a route is not clearing the tumour. The burden is derived twice "
     "and the two agree, and the arm-matched prediction lands inside the measured interval"),
    ("one place a route may be marked closed, with the guards in front of the scoring", NEW,
     "bone.closure: the agent's mechanism may not be what the escape removes (111 of 525 "
     "pairings refused), the reading is declared, and the operation decides which sites exist"),
    ("every route scored at every site under a named programme, counted rather than read off "
     "the binding cell", NEW,
     "bone.scoring: 625 cells a programme, open split into nothing-arrives and nothing-that-"
     "arrives-kills, both the holding and the clearing verdict on each cell, and robustness read "
     "off how the dose is distributed rather than off the margin"),
    ("how often a site is involved at all, graded before any plan is built for it", NEW,
     "bone.scoring.HOW_OFTEN: a site resting on one dog or on a bundled count is left "
     "deliberately unscored rather than closed on a flattering guess or opened on an "
     "unflattering one (the eye and the meninges, 50 cells)"),
    ("which question each measured delay answered, because two of them shared one label", NEW,
     "bone.readout: survival and time-to-relapse were one constant in the effect table, so a "
     "kill could be read off days a dog lived AFTER the disease came back; the two cohorts "
     "reporting both readouts show the survival reading overstating the kill fivefold"),
    ("what a piece of evidence licenses, separately from how strong it is", NEW,
     "bone.readout.what_each_kill_may_be_used_for: a median delay is holding evidence whatever "
     "its cohort size, and the share still free of disease many course-lengths after the last "
     "dose is the one quantity here an arrest cannot imitate"),
    ("a growth rate per prognostic stratum rather than one rate for every dog", NEW,
     "bone.gates.growth_bar_per_stratum: the two blocks the largest trial randomised on differ "
     "1.60-fold, measured inside one arm, and the ratio is a ceiling because the intervals are "
     "measured under treatment"),
    ("a kill measured by cells failing to form colonies, which is the only readout here "
     "entitled to assert clearance from a dish", NEW,
     "bone.cytotoxic: four canine cell lines of this tumour, a clonogenic colony-forming assay "
     "and a linear-quadratic fit, turned into a log kill for a bone-seeking radionuclide that "
     "needs no aiming; 1.67 logs credited against a 3.45-log shortfall"),
    ("an aimed route reaches only what can be seen AND only where it is put", NEW,
     "bone.reach.AIMED: the previous label restricted nothing and a beam was credited at 31 of "
     "37 sites including the brain; it reaches four, and a lung probe reaches none"),
    ("one compartment per row in the site table", PORTED, "bone.sites.Site, 37 rows"),
    ("marks cover every row exactly once, so an absent row cannot read as closed", ADAPTED,
     "bone.sites.marks_cover_every_row_exactly_once. Tightened: the marks are declared twice, on "
     "the row and in MARK_SETS, and the two are compared"),
    ("OUT OF SCOPE as its own mark, separate from N/A", PORTED, "bone.sites, four rows"),
    ("a reach table that must declare every row, each 'reaches' with a written basis", PORTED,
     "bone.sites.validate_reach_is_explicit. The table is EMPTY: the guard is in place before "
     "the first treatment is typed"),
    ("every site the literature names must have a row", NEW,
     "bone.sites.every_documented_site_is_enumerated"),
    ("the case stated and every finding scoped to it", PORTED, "bone.sites.CASE"),
    ("patient taken as neutered and otherwise healthy", PORTED,
     "bone.sites, row GONADS marked N/A with the measured neuter rate"),
    ("removing the eye is not an accepted closure", PORTED,
     "bone.sites row EYE and bone.escapes entry painful_eye"),
    ("organs that are both a tumour site and a harm budget, to be drawn together", ADAPTED,
     "bone.sites.COUPLED_ORGANS declares them; the joint draw itself is closing work"),
    ("harms charged to the organ injured, not to the mechanism", PORTED,
     "bone.sites.COUPLED_ORGANS names organs only"),
    ("independent audit of the escape list", ADAPTED,
     "bone.escapes: three passes, each with a guard that raises (by class, by site, by what "
     "each failed trial teaches). The second and third are new"),
    ("strength of evidence kept separate: measured, transferred, derived, assumed", ADAPTED,
     "bone.escapes.strength computes it from what each figure was measured in, instead of a "
     "typed grade"),
    ("the headline is a decidable conjunction, never odds", PORTED,
     "bone.escapes.conjunction. It decides nothing yet: every cell is NOT YET SCORED"),
    ("candidate universe listed class by class before any search for a programme", PORTED,
     "bone.candidates, 19 classes"),
    ("tiers: exists today, near-future, theoretical", ADAPTED,
     "bone.candidates.closure_eligible reads the tier. On the reference line no function did"),
    ("measured negatives kept so they are not re-proposed", NEW,
     "bone.candidates.measured_negatives, tied to the escapes they point at"),
    ("nothing gated on a test being run", PORTED,
     "bone.escapes.MAY_NOT_BECOME_A_GATE lists the splits that must be swept, with what is "
     "known of each spread"),
    ("natural lifespan as the ceiling, ten years as a conservative stand-in for cure", PORTED,
     "bone.escapes entry natural_lifespan, on life-table figures sourced for this population"),
    ("every new constraint verified to bind, and an unrecognised name raising", PORTED,
     "tests/test_bone_*.py break each table on purpose and expect the guard to raise"),
    ("current answer at the top of an append-only record", PORTED, "docs/BONE_STATUS.md"),
    ("tables generated from code, with the generator committed", PORTED,
     "bone.report and tools/bone_status.py; a test fails when the document is stale"),
    ("citation-subject check: the paper cited is about the thing claimed", ADAPTED,
     "run by hand this pass and recorded in docs/BONE_STATUS.md. It is not a committed test "
     "because it reads the abstracts, which are not this project's to republish"),
    ("sourced kill rates, growth rate and access figures", ADAPTED,
     "bone.gates for the growth rate and bone.kill for the effects: eleven agents with an effect "
     "derived from a published outcome, three with a cleared readout, six held as a response "
     "ceiling only. No rate is typed anywhere and no source string is retyped either -- each row "
     "reads its source from the candidate entry, after nine of fifteen PubMed IDs typed from "
     "memory in the first draft turned out wrong. Access figures are still NOT YET: the reach "
     "table is empty by design"),
    ("a response rate may not stand as a kill; a delay may not stand as a cure; an agent may not "
     "be credited where its endpoint never looked", NEW,
     "bone.kill, three guards that raise. The first two came from sibling lines that had each "
     "reversed a result on them; the third is the compartment rule, and bone.kill.credit() is "
     "what the scoring will have to call"),
    ("whole-course harm limit as a hard gate, loads derived from trial event counts", NOT_YET,
     "the organs are declared; no load is typed"),
    ("treatment mortality per episode, and net survival over the whole curve against standard "
     "care", NOT_YET, "the comparator figures are recorded; the curve is not built"),
    ("a procedure charged once, a drug charged per session", ADAPTED,
     "bone.gates.day_zero_charge counts ANAESTHETIC EPISODES rather than procedures, which is "
     "the form that fits this line: the charge is per episode and compounded, so a construct "
     "with revisions and a course of radiation are charged for what they really repeat. The "
     "drug half is still to come with the kill rates"),
    ("chance-constrained optimisation and shadow prices", NOT_YET,
     "needs doses and loads, which do not exist yet. The lesson carried with it: a shadow price "
     "prices the margin, not the verdict"),
    ("one-parameter sweep of how treatments add", NOT_YET,
     "needs two scored treatments to add. The lesson carried with it: state whether the closure "
     "depends on them adding, because on two older lines it does"),
    ("stated prior and Monte Carlo sweep over each bounded unknown, dominant unknown named",
     NOT_YET, "the unknowns are listed in bone.escapes.MAY_NOT_BECOME_A_GATE"),
    ("verdicts reported across a state rather than at one mixture", NOT_YET, "no verdict exists"),
    ("route-to-closure diagram generated from code", NOT_YET,
     "there is no closure to draw; the generator will be committed with it"),
    ("disclosure of a stale layer", NOT_APPLICABLE, "nothing has been superseded yet"),
)

# The base engine on the main branch carries benchmark figures for this disease. They were
# re-read at their source and NOT loaded: no Bone module opens that file.
MAIN_BRANCH_FIGURES_RECHECKED = (
    ("standard care: relapse at a median of 180 days, death at 282 days",
     "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315", "matches the abstract"),
    ("standard care with sirolimus: 204 and 280 days",
     "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315", "matches the abstract"),
)


# WHAT WAS REMOVED FROM THE BRANCH, AND WHAT WAS KEPT.
#
# This branch was cut from the Spleen line to inherit its METHOD, and a branch carries files, so
# it arrived holding that line's whole disease analysis as well. A reader of this branch could
# otherwise take a figure from it, or believe that disease was analysed here. The rule applied:
#
#   a file goes if its subject is one tumour's analysis; it stays if it is generic machinery or
#   species-level tooling, even where a comment in it cites a tumour as an example.
#
# No Bone module could have imported any of it in any case -- source_audit() forbids an import
# from outside this subpackage -- so nothing below was a dependency. The machinery was carried as
# a method, re-implemented here and inventoried in MACHINERY above, never as a shared import.
REMOVED: tuple[tuple[str, str, str], ...] = (
    # (what, how many files, why)
    ("the donor line's own modules, src/canine_dsp/hsa_*.py", "45",
     "its disease analysis: kill rates, toxicity loads, conditions, optimiser runs and audits, "
     "all for another tumour"),
    ("their tests, tests/test_hsa_*.py", "44",
     "they test the removed modules. They also took about half an hour to run, which is why a "
     "suite on this branch is now the Bone tests plus the shared ones"),
    ("the donor line's records, docs/SPLEEN_STATUS.md and docs/SPLEEN_DURABLE_RESPONSE.md", "2",
     "its settled-results ledger and its full report, 63 KB and 167 KB of another tumour"),
    ("its cross-reading of the 22-disease platform, docs/platform_view/", "1",
     "written about that tumour, from a branch that is not this one"),
    ("its diagram, the generator that drew it and its test, tools/spleen_flow*", "6",
     "the picture is of that tumour's routes. This line will generate its own from its own code"),
    ("a third line's disease modules, histiocytic_origin.py and histiocytic_cli.py", "3",
     "they came with the branch from an older lineage. Same reason: a driver landscape and a "
     "command line for another tumour, with its test"),
    ("the older lineage's answer assembler, endurance_answer_cli.py", "2",
     "it answers 'is a durable response achievable' for that tumour by assembling its constants. "
     "An answer, not machinery, with its test"),
    ("EDITED, NOT REMOVED: the donor narrative in README.md, 2,398 lines down to main's 295", "0",
     "roughly 2,100 lines of conclusions about two other tumours. Restored from main rather than "
     "edited, so what is left is the shared base's own description"),
    ("EDITED, NOT REMOVED: the subcommands that ran the removed code, src/canine_dsp/cli.py", "0",
     "eight of the donor's and two of the older lineage's, with their dispatch. The rest of the "
     "shared command line is untouched"),
)

# Judgement calls worth stating, because they are the ones that could be argued either way.
KEPT_ON_PURPOSE: tuple[tuple[str, str], ...] = (
    ("the generic clonal-escape engine, mapk_resistance.py, and its preset table, "
     "mapk_scenarios.py",
     "the engine is machinery and the presets are what five tests of KEPT engines exercise it "
     "with. The presets name other tumours; they are illustrations, and no Bone module may read "
     "them. Removing them would have meant rewriting five shared modules to strip a figure this "
     "line cannot reach"),
    ("pharmacology.py, single_patient.py, antigen_convergence.py, mutational_supply.py",
     "each is a generic argument or bridge that cites a tumour as its worked example. One carries "
     "a lomustine constant for another line's disease. They stay as machinery, and this line "
     "sources its own numbers"),
    ("alphafold.py, dla_binding.py, uniprot.py and their command lines",
     "species-level or database tooling with no disease in them at all"),
    ("comments in five kept modules that name a removed file",
     "they record a method lesson, for instance that a constant in the removed module had been "
     "recentred against a real outcome. They assert no figure. Editing them would add drift to "
     "files this branch shares with the others, which is the cost the naming rule exists to avoid"),
    ("the osteo benchmark documents and data rows that main already carries",
     "main's base holds two documents and two trial cohorts for THIS line's disease, including a "
     "152-dog and a 157-dog cohort. They are not the donor's, they are the shared base's, and "
     "they are a source this line checks rather than inherits"),
    ("one data row for another line's cell lines in data/sources.csv",
     "an index row pointing at a public dataset, cited by a kept module's context. A pointer, "
     "not a result"),
)


NEW_GATES_ON_THIS_LINE: tuple[tuple[str, str], ...] = (
    ("the growth bar is derived from this disease's own measured intervals",
     "bone.gates.growth_bar. Three inputs, swept: how long a dog lives after the deposits become "
     "visible (measured in this disease), what burden 'visible' means (measured in dogs: 7 to 9 "
     "mm on a radiograph against about 1 mm on CT), and what burden kills (transferred, and the "
     "weakest). An independent check from a canine line in mice lands inside the swept range"),
    ("the comparator is a whole curve and the amputation is netted out of both sides",
     "bone.gates.beats_standard_care, run at the demanding end of the measured spread by "
     "default. The arms and their sources are in bone.gates.ARMS"),
    ("every gate is handed a case it must reject",
     "bone.gates.verify_the_gates_bite, because this project has shipped a constraint that "
     "matched nothing and passed silently, and a guard that was never run"),
)


def validate() -> dict:
    for name, status, note in MACHINERY:
        if status not in STATUSES:
            raise UnknownName(f"{name}: unknown status {status!r}")
        if not name or not note:
            # Rule 3: a component listed without a reason is not an inventory entry.
            raise UnknownName(f"{name or '(unnamed)'}: listed {status} with no reason given")
    return {s: sum(1 for _, st, _ in MACHINERY if st == s) for s in STATUSES}


def _package_dir() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent


def source_audit(sources: dict[str, str] | None = None) -> dict:
    """Raise if any Bone module imports from outside the subpackage, or opens a file.

    `sources` maps a module name to its source text; by default the files of this subpackage are
    read. A test passes in a deliberately bad source to prove that the guard fires.
    """
    if sources is None:
        sources = {p.name: p.read_text() for p in sorted(_package_dir().glob("*.py"))}
    imports_seen: set[str] = set()
    for name, text in sources.items():
        tree = ast.parse(text)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    root = alias.name.split(".")[0]
                    imports_seen.add(root)
                    if root not in ALLOWED_IMPORTS:
                        raise InheritedNumber(f"{name} imports {alias.name}")
            elif isinstance(node, ast.ImportFrom):
                if node.level >= 1:
                    if node.level > 1:
                        raise InheritedNumber(f"{name} imports from above the Bone subpackage")
                    continue
                root = (node.module or "").split(".")[0]
                imports_seen.add(root)
                if root not in ALLOWED_IMPORTS:
                    raise InheritedNumber(f"{name} imports from {node.module}")
            elif isinstance(node, ast.Call):
                fn = node.func
                called = fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", "")
                if called in FILE_READING_CALLS and name != "inheritance.py":
                    raise InheritedNumber(f"{name} calls {called}(), so it may be reading a file")
    return {"modules": len(sources), "imports_seen": tuple(sorted(imports_seen))}


def findings() -> dict:
    return {
        "branched_from": BRANCHED_FROM,
        "numbers_from_other_lines": len(NUMBERS_FROM_OTHER_LINES),
        "machinery": validate(),
        "files_removed": sum(int(n) for _, n, _ in REMOVED),
        "source_audit": source_audit(),
    }
