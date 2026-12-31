"""The scope decision, the escape routes and the site table, as one record that is computed.

Nothing here is typed twice: the tables in docs/SOFT_TISSUE_STATUS.md and on the page are produced
by `render_markdown()` and checked against it by a test, so the document cannot drift from the code.
"""
from __future__ import annotations

from . import evidence as ev
from . import routes as rt
from . import scope as sc
from . import sites as st

LANGUAGES_SEARCHED = {
    "English": "PubMed, about 95 records read",
    "Japanese": "web search in Japanese plus J-STAGE and university repositories; four usable sources "
                "(a limb radiation series in a Japanese-language journal, a light-and-heat adjuvant, "
                "a dye-and-light adjuvant in another tumour, an eye-harm series for head radiation)",
    "Korean": "web search in Korean plus KoreaScience; node imaging by grade, a biopsy that read the "
              "grade too low, a skin nerve-sheath series, two cases of out-of-scope entities",
    "Chinese": "web search in Chinese; one case report with no rates, otherwise owner leaflets",
    "German": "dissertation repositories; no canine series for this group",
    "French": "one fluorescence-guided surgery study; thesis repositories refused automated access",
    "Portuguese": "one review thesis with no new primary data; the controlled electro-chemotherapy "
                  "study was reached through PubMed",
    "Italian": "the Italian groups publish in English and were reached through PubMed",
}


def findings() -> dict[str, object]:
    site_check = st.validate()
    route_check = rt.validate()
    return {
        "scope": sc.scope_record(),
        "sites": site_check,
        "routes": route_check,
        "sources": len(ev.SOURCES),
        "figures": len(ev.FIGURES),
        "languages": dict(LANGUAGES_SEARCHED),
        "subject_audit": ev.subject_audit(),
    }


def _pct(x: float) -> str:
    return f"{100 * x:.0f}%"


def _cites(keys) -> str:
    return "; ".join(ev.SOURCES[k].cite() for k in keys) or "none found"


def render_markdown() -> str:
    f = findings()
    out: list[str] = []
    a = out.append
    a(f"Computed from the package: {f['routes']['routes']} routes, {f['sites']['sites']} sites, "
      f"{f['routes']['cells']} route-by-site cells each written out, {f['sources']} sources, "
      f"{f['figures']} figures.")
    a("")
    a("#### Scope")
    a("")
    for q, text in sc.THE_THREE_ANSWERS.items():
        a(f"- **{q.replace('_', ' ').capitalize()}.** {text}")
    g = f["scope"]["grade_evidence"]
    a(f"- Figures behind that: recurrence after a marginal first operation "
      f"{', '.join(_pct(ev.figure(f'recurrence_marginal_grade{i}').observed()) for i in (1, 2, 3))} by grade "
      f"({ev.figure('recurrence_marginal_grade1').cite()}); lung nodules at presentation "
      f"{', '.join(_pct(ev.figure(f'lung_nodules_at_presentation_grade{i}').observed()) for i in (1, 2, 3))} "
      f"({ev.figure('lung_nodules_at_presentation_grade1').cite()}); biopsy grade right in "
      f"{_pct(ev.figure('biopsy_grade_concordant').observed())}, too low in "
      f"{_pct(ev.figure('biopsy_grade_underestimated').observed())} ({ev.figure('biopsy_grade_concordant').cite()}).")
    a("")
    a("Tissue types carried as measured departures from the pooled rate:")
    a("")
    for d in sc.TYPE_DEPARTURES:
        a(f"- {d.entity}: {d.what_departs} ({_cites({ev.figure(n).source for n in d.figures})}).")
    a(f"- Pooled at the grade rate: {', '.join(sc.POOLED_WITHOUT_A_RATE_OF_THEIR_OWN)}. {sc.POOLING_STATEMENT}")
    a("")
    a("Presentations ruled out as different diseases (their own mark, OUT OF SCOPE):")
    a("")
    a("| Presentation | Why it is a different disease | What excluding it leaves uncovered | Source |")
    a("|---|---|---|---|")
    for x in sc.OUT_OF_SCOPE:
        a(f"| {x.entity} | {x.why_a_different_disease} | {x.cost_of_excluding_it} | "
          f"{_cites(sorted({ev.figure(n).source for n in x.figures}))} |")
    a("")
    a("#### Escape routes")
    a("")
    a("| # | Route | Family | Evidence | What is known | Operates at | Source |")
    a("|---|---|---|---|---|---|---|")
    for i, r in enumerate(rt.ROUTE_ORDER, 1):
        rec = rt.ROUTES[r]
        n_sites = rec.grid.count(rt.OPERATES)
        a(f"| {i} | {r.value} | {rec.family} | {rec.evidence_status} | {rec.what_is_known} | "
          f"{n_sites} sites | {_cites(rec.evidence)} |")
    a("")
    a("Ways a dog dies that are not a surviving tumour cell, each charged with its own denominator:")
    a("")
    for name, (key, text) in rt.DEATH_MODES.items():
        a(f"- {name}: {text} ({ev.SOURCES[key].cite()}).")
    a("")
    a("#### Site table")
    a("")
    a("| # | Site | Kind | Occupancy | Routes operating | Note | Source |")
    a("|---|---|---|---|---|---|---|")
    for i, s in enumerate(st.SITE_ORDER):
        occ = st.SITE_OCCUPANCY[s]
        n_routes = sum(1 for rec in rt.ROUTES.values() if rec.grid[i] == rt.OPERATES)
        a(f"| {i + 1} | {s.value} | {occ.kind} | {occ.status.split(':')[0]} | {n_routes} | "
          f"{occ.note or ''} | {_cites(occ.evidence)} |")
    a("")
    by = f["sites"]["by_status"]
    a("Row count by occupancy, checked to cover every row exactly once: "
      + ", ".join(f"{k.split(':')[0].lower()} {v}" for k, v in by.items()) + f"; total {f['sites']['sites']}.")
    a("")
    a("#### Route-by-site grid")
    a("")
    a("Y: the mechanism operates there. A dot: it does not. x: the site is a different disease. "
      "Columns are the sites in the order of the table above.")
    a("")
    a("```")
    a("route                              " + "".join(str((i + 1) % 10) for i in range(len(st.SITE_ORDER))))
    for r in rt.ROUTE_ORDER:
        a(f"{r.name.lower():<35}" + rt.ROUTES[r].grid.replace("-", "."))
    a("```")
    a("")
    a("#### Languages searched")
    a("")
    for lang, what in LANGUAGES_SEARCHED.items():
        a(f"- {lang}: {what}.")
    return "\n".join(out) + "\n"
