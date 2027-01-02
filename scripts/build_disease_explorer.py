"""Build the interactive, layman-readable disease escape-closure explorer.

This renders ONE self-contained HTML page (no external assets, no network) from
the live escape-closure ledgers, so a non-specialist can see, for every common and
uncommon canine cancer in the mission scope:

  * what the tumour's *escape routes* are (every modelled way it can survive a
    program),
  * whether each route is CLOSED / PARTIAL / OPEN, and on what evidence,
  * whether the route list is complete against an external taxonomy, and
  * the computed kill-vs-bar / survival margins where grounded data exists.

Nothing here is authored by hand: every route, status, mechanism, evidence grade
and margin is read from ``canine_onc.escape`` at build time. The only prose added
is a fixed, disease-agnostic glossary (definitions of "escape route", "growth
bar", CLOSED/PARTIAL/OPEN, etc.) and plain-English labels for the mechanistic
axes. Catalogue metadata (friendly name, common/uncommon, one-line epidemiology)
is read from ``CANCER_CATALOG.json``.

Reproduce:  ``PYTHONPATH=src python scripts/build_disease_explorer.py``
Output:     ``docs/disease_explorer.html`` (+ ``docs/disease_explorer_data.json``)

This is a research hypothesis explorer, NOT a clinical tool. Every OPEN route is
shown as OPEN; a positive margin on one axis is never dressed up as a cure.
"""

from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path

from canine_onc.escape import (
    ANCHORED_SURVIVAL,
    ClosureStatus,
    audit_universe,
    available_cancers,
    ledgers_for,
    model_margin_ledger,
    quantitative_margin_ledger,
    survival_margin_status,
)

ROOT = Path(__file__).resolve().parent.parent

# registry key -> CANCER_CATALOG cancer_id (explicit; 8 common + 14 uncommon = 22)
_REGISTRY_TO_CATALOG = {
    "lymphoma": "lymphoma_multicentric",
    "mct": "mast_cell_tumor",
    "hemangiosarcoma": "hemangiosarcoma",
    "osteosarcoma": "osteosarcoma_appendicular",
    "mammary": "mammary_carcinoma",
    "melanoma": "melanoma_oral",
    "soft_tissue_sarcoma": "soft_tissue_sarcoma",
    "urothelial": "urothelial_carcinoma",
    "histiocytic_sarcoma": "histiocytic_sarcoma",
    "multiple_myeloma": "multiple_myeloma",
    "leukemia": "leukemia",
    "agasaca": "anal_sac_adenocarcinoma",
    "insulinoma": "insulinoma",
    "thyroid_carcinoma": "thyroid_carcinoma",
    "ctvt": "ctvt",
    "nasal_carcinoma": "nasal_carcinoma",
    "pulmonary_carcinoma": "pulmonary_carcinoma",
    "hepatocellular_carcinoma": "hepatocellular_carcinoma",
    "gastric_intestinal_carcinoma": "gastrointestinal_carcinoma",
    "pheochromocytoma": "pheochromocytoma",
    "cns_tumour": "cns_glioma_meningioma",
    "oral_scc": "oral_squamous_cell_carcinoma",
}

# plain-English gloss for each mechanistic axis the ledgers use (definitions, not
# disease claims). Any axis not listed falls back to a title-cased version.
_AXIS_PLAIN = {
    "pharmacokinetic": "Getting the drug to the cell (absorption, efflux, clearance)",
    "target": "Loss of the exact molecule the drug grabs onto",
    "bypass": "The cell reroutes survival signalling around the blocked step",
    "apoptosis": "The cell's self-destruct programme is disabled",
    "phenotypic": "Cells go dormant and ride out drugs that only kill dividing cells",
    "sanctuary": "A hiding place (e.g. behind the blood-brain barrier) the drug can't reach",
    "heterogeneity": "A rare pre-existing resistant sub-clone regrows",
    "microenvironment": "Surrounding tissue shelters the tumour cells",
    "immune": "The tumour hides from or switches off immune attack",
    "metabolic": "The cell rewires its metabolism to remove a dependency",
    "lineage_survival": "A survival signal tied to the cell's identity, not the drug's target",
    "cell_cycle": "The cell-cycle brake the drug relies on is lost",
    "angiogenesis": "The tumour re-grows its own blood supply",
    "stemness": "A stem-like cell repopulates the tumour",
    "delivery": "Physical delivery (radiation field / local control)",
}

_STATUS_PLAIN = {
    "CLOSED": "A specific named mechanism beats this route, backed by real data or a "
              "rigorous model that clears the bar.",
    "PARTIAL": "Beaten in most cases, but a defined subset (named below) still escapes.",
    "OPEN": "No mechanism yet meets the bar. Reported honestly as unresolved — the "
            "mechanism and the evidence that would close it are named.",
}

_GLOSSARY = [
    ("Escape route",
     ("A concrete way the cancer can survive the treatment program. We try to list "
      "every one, not just the obvious ones.")),
    ("Growth bar",
     ("How fast the most treatment-resistant cells regrow. A therapy only wins a route "
      "if it kills faster than this bar.")),
    ("Closed / Partial / Open",
     ("Closed = a named mechanism beats the route with bar-meeting evidence. Partial = "
      "beaten except for a named subset. Open = honestly unresolved.")),
    ("Durable = a conjunction, not odds",
     ("A program holds only if EVERY route is closed at once (a logical AND). We never "
      "report a single percentage chance of cure.")),
    ("Evidence grade",
     ("MEASURED (real canine data) and DERIVED/TRANSFERRED (a rigorous model from "
      "measured inputs) can close a route; ASSUMED cannot.")),
    ("Complete against taxonomy",
     ("Whether the route list covers every category an external, independent "
      "cancer-biology taxonomy demands (so we can't 'win' by forgetting a route).")),
]


def _load_catalog() -> dict:
    data = json.loads((ROOT / "CANCER_CATALOG.json").read_text())
    return {c["cancer_id"]: c for c in data["cancers"]}


def _model_margin_json(key: str) -> dict | None:
    """JSON-safe program-level model margin, provenance included rather than dropped."""
    if key not in ANCHORED_SURVIVAL:
        return None
    r = dict(model_margin_ledger(key))
    claim = r.pop("claim")
    r["claim_statement"] = claim.statement
    r["claim_grade"] = claim.provenance.grade.name
    r["claim_source"] = claim.provenance.source
    r["claim_assumption"] = claim.provenance.note
    return r


def _collect() -> dict:
    """Read every disease's live ledger into a plain JSON-able structure."""
    catalog = _load_catalog()
    anchored = {k.strip().lower().replace(" ", "_") for k in ANCHORED_SURVIVAL}
    diseases = []
    for key in available_cancers():
        ledgers = ledgers_for(key)
        # Mission is COMBINATION discovery, not just standard of care: show the best
        # available program (most routes closed, then fewest left open) as the
        # headline, while still listing every program scored. This never fabricates
        # closure -- it reports the strongest grounded result among the worked
        # programs, which for most diseases is still OPEN.
        primary = max(
            ledgers,
            key=lambda L: (L.conjunction()["n_closed"], -len(L.conjunction()["open_routes"])),
        )
        conj = primary.conjunction()
        audit = audit_universe(primary)
        meta = catalog.get(_REGISTRY_TO_CATALOG.get(key, ""), {})

        # Build the per-route records straight from the ledger closures, so the
        # layman-facing mechanism SENTENCE (absent from conjunction()'s summary) and
        # the evidence provenance travel with each route.
        routes = []
        for c in primary.closures:
            prov = c.evidence.provenance if c.evidence is not None else None
            routes.append({
                "tag": c.route.tag,
                "name": c.route.name,
                "axis": c.route.axis,
                "status": c.status.name,
                "mechanism": c.route.mechanism,
                "closing_mechanism": c.closing_mechanism,
                "evidence_grade": prov.grade.name if prov is not None else None,
                "evidence_source": prov.source if prov is not None else None,
                # report 032: an OPEN route may carry measured evidence that FAILS the
                # bar; a reader must never mistake the grade for support.
                "evidence_meets_bar": (
                    None if prov is None else c.status is not ClosureStatus.OPEN
                ),
                "sites_open": list(c.sites_open),
            })

        # programs: lymphoma carries CHOP + a candidate; show every ledger's verdict
        programs = []
        for led in ledgers:
            c = led.conjunction()
            programs.append({
                "program": c["program"],
                "verdict": c["verdict"],
                "n_routes": c["n_routes"],
                "n_closed": c["n_closed"],
            })

        # survival-derived net-rate margin, where anchored
        survival = None
        if key in anchored:
            status, claim = survival_margin_status(ANCHORED_SURVIVAL[key])
            survival = {
                "status": status,
                "detail": claim.statement,
                "grade": claim.provenance.grade.name,
            }

        # priced kill-vs-bar margin, where grounded (today: lymphoma)
        priced = quantitative_margin_ledger(key)
        priced = priced if priced.get("status") == "PRICED" else None

        diseases.append({
            "key": key,
            "name": meta.get("name", key.replace("_", " ").title()),
            "category": meta.get("category", "unknown"),
            "lineage": meta.get("tissue_or_lineage", ""),
            "epidemiology": meta.get("epidemiology", ""),
            "display": conj["cancer"],
            "verdict": conj["verdict"],
            "decidable": conj["decidable"],
            "n_routes": conj["n_routes"],
            "n_closed": conj["n_closed"],
            "n_partial": len(conj["partial_routes"]),
            "n_open": len(conj["open_routes"]),
            "primary_program": conj["program"],
            "programs": programs,
            "routes": routes,
            "partial_sites": {r["tag"]: r["sites_open"] for r in routes if r["sites_open"]},
            "taxonomy_complete": audit["complete_against_taxonomy"],
            "new_gaps": audit["new_gaps"],
            "survival": survival,
            "priced": priced,
            # report 034: the program-level model margin. Carried HERE, in the record the
            # headline is built from, because report 033 found the HSA branch's headline
            # dropped exactly this kind of condition.
            "model_margin": _model_margin_json(key),
        })
    diseases.sort(key=lambda d: (d["category"] != "common", d["name"]))
    return {
        "generated": datetime.now(tz=timezone.utc).date().isoformat(),
        "n_diseases": len(diseases),
        "axis_plain": _AXIS_PLAIN,
        "status_plain": _STATUS_PLAIN,
        "glossary": _GLOSSARY,
        "diseases": diseases,
    }


# --------------------------------------------------------------------------- HTML
_CSS = """
:root{--bg:#0f1115;--panel:#171a21;--card:#1d222b;--ink:#e8ecf3;--muted:#9aa5b5;
--line:#2a313c;--closed:#3fb950;--partial:#d29922;--open:#f85149;--accent:#58a6ff;}
@media(prefers-color-scheme:light){:root{--bg:#f6f8fa;--panel:#fff;--card:#fff;
--ink:#1c2128;--muted:#59636e;--line:#d0d7de;--accent:#0969da;}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
background:var(--bg);color:var(--ink)}
header{padding:28px 22px 14px;max-width:1100px;margin:0 auto}
h1{font-size:25px;margin:0 0 6px}.sub{color:var(--muted);max-width:760px}
.wrap{max-width:1100px;margin:0 auto;padding:0 22px 60px}
.legend{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin:16px 0}
.legend h2{font-size:14px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin:0 0 8px}
.legend dl{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;margin:0}
.legend dt{font-weight:600}.legend dd{margin:0;color:var(--muted)}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:18px 0}
.controls input,.controls select{background:var(--card);border:1px solid var(--line);color:var(--ink);
border-radius:8px;padding:8px 11px;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;cursor:pointer;
transition:transform .08s,border-color .12s}
.card:hover{transform:translateY(-2px);border-color:var(--accent)}
.card h3{margin:0 0 4px;font-size:16px}
.tag{display:inline-block;font-size:11px;padding:2px 8px;border-radius:20px;border:1px solid var(--line);color:var(--muted)}
.verdict{float:right;font-weight:700;font-size:12px;padding:2px 9px;border-radius:20px}
.v-OPEN{background:rgba(248,81,73,.15);color:var(--open)}
.v-CLOSED{background:rgba(63,185,80,.15);color:var(--closed)}
.bars{display:flex;height:8px;border-radius:6px;overflow:hidden;margin:10px 0 6px;background:var(--line)}
.bar-c{background:var(--closed)}.bar-p{background:var(--partial)}.bar-o{background:var(--open)}
.counts{font-size:12px;color:var(--muted)}
.counts b.c{color:var(--closed)}.counts b.p{color:var(--partial)}.counts b.o{color:var(--open)}
dialog{border:none;border-radius:16px;padding:0;max-width:860px;width:94%;background:var(--panel);color:var(--ink)}
dialog::backdrop{background:rgba(0,0,0,.55)}
.modal{padding:22px 24px 26px}
.modal h2{margin:0 4px 2px 0;font-size:22px;display:inline}
.close{float:right;background:none;border:1px solid var(--line);color:var(--muted);border-radius:8px;
cursor:pointer;font-size:18px;width:34px;height:34px}
.meta{color:var(--muted);margin:6px 0 14px;font-size:14px}
.margin-box{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:10px 0}
.margin-box h4{margin:0 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
.route{border:1px solid var(--line);border-left-width:4px;border-radius:9px;padding:11px 13px;margin:9px 0;background:var(--card)}
.route.OPEN{border-left-color:var(--open)}.route.CLOSED{border-left-color:var(--closed)}
.route.PARTIAL{border-left-color:var(--partial)}
.route .rh{display:flex;justify-content:space-between;gap:10px;align-items:baseline}
.route .rn{font-weight:650}
.st{font-size:11px;font-weight:700;padding:2px 8px;border-radius:20px;white-space:nowrap}
.st.OPEN{background:rgba(248,81,73,.15);color:var(--open)}
.st.CLOSED{background:rgba(63,185,80,.15);color:var(--closed)}
.st.PARTIAL{background:rgba(210,153,34,.15);color:var(--partial)}
.axis{font-size:12px;color:var(--accent);margin:3px 0}
.mech{font-size:13.5px;margin:5px 0}.closing{font-size:13px;color:var(--muted);margin:4px 0}
.ev{font-size:12px;color:var(--muted);margin-top:4px}
.ev .g{display:inline-block;border:1px solid var(--line);border-radius:5px;padding:0 6px;margin-right:6px;color:var(--ink)}
.ev .subbar{color:#b4532a;font-style:italic}
.flag{font-size:12.5px;color:var(--partial);margin-top:4px}
.foot{color:var(--muted);font-size:12.5px;margin-top:18px;border-top:1px solid var(--line);padding-top:12px}
"""

_JS = """
const DATA = __DATA__;
const el = (t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;};
const esc = s => (s==null?'':String(s)).replace(/[&<>]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[m]));
const axisPlain = a => DATA.axis_plain[a] || (a||'').replace(/_/g,' ');

function card(d){
  const c=el('div','card'); c.onclick=()=>openModal(d);
  const tot=d.n_routes||1;
  c.innerHTML=`<span class="verdict v-${d.verdict}">${d.verdict}</span>
    <h3>${esc(d.name)}</h3>
    <span class="tag">${d.category}</span> <span class="tag">${esc(d.lineage)}</span>
    <div class="bars">
      <div class="bar-c" style="width:${100*d.n_closed/tot}%"></div>
      <div class="bar-p" style="width:${100*d.n_partial/tot}%"></div>
      <div class="bar-o" style="width:${100*d.n_open/tot}%"></div></div>
    <div class="counts"><b class="c">${d.n_closed} closed</b> ·
      <b class="p">${d.n_partial} partial</b> · <b class="o">${d.n_open} open</b>
      · ${d.n_routes} routes</div>`;
  return c;
}

function routeHTML(r,d){
  const sites=(d.partial_sites[r.tag]||[]);
  let ev='';
  if(r.evidence_grade){
    const subBar = r.evidence_meets_bar===false;
    const note = subBar ? ' <span class="subbar">measured, but does not meet the bar</span>' : '';
    ev=`<div class="ev"><span class="g">${esc(r.evidence_grade)}</span>${esc(r.evidence_source||'')}${note}</div>`;
  }
  let flag='';
  if(r.status==='PARTIAL'&&sites.length) flag=`<div class="flag">Still escapes at: ${sites.map(esc).join(', ')}</div>`;
  return `<div class="route ${r.status}">
    <div class="rh"><span class="rn">${esc(r.name)}</span><span class="st ${r.status}">${r.status}</span></div>
    <div class="axis">${esc(axisPlain(r.axis))}</div>
    <div class="mech">${esc(r.mechanism||'')}</div>
    <div class="closing"><b>How we try to close it:</b> ${esc(r.closing_mechanism||'—')}</div>
    ${ev}${flag}</div>`;
}

function marginHTML(d){
  let h='';
  if(d.priced){
    const p=d.priced, m=p.margins_per_day;
    h+=`<div class="margin-box"><h4>Computed kill-vs-bar margin (grounded agents)</h4>
      Growth bar ${p.growth_bar}/day. `+
      Object.keys(m).map(k=>`<b>${esc(k)}</b>: ${m[k]>0?'+':''}${m[k]}/day`).join(' · ')+
      `<div class="closing">${esc(p.closure_conditions||'')}</div></div>`;
  }
  if(d.survival){
    h+=`<div class="margin-box"><h4>Survival-derived net-rate margin</h4>
      ${esc(d.survival.detail)} <b>→ ${esc(d.survival.status)}</b></div>`;
  }
  return h;
}

function openModal(d){
  const dlg=document.getElementById('dlg');
  const taxo=d.taxonomy_complete?'complete against the external taxonomy'
    :`INCOMPLETE — gaps: ${d.new_gaps.map(g=>esc(g.name)).join(', ')||'none named'}`;
  dlg.innerHTML=`<div class="modal">
    <button class="close" onclick="document.getElementById('dlg').close()">×</button>
    <h2>${esc(d.name)}</h2> <span class="tag">${d.category}</span>
    <div class="meta">${esc(d.display)} · ${esc(d.epidemiology)}</div>
    <div class="margin-box"><h4>Verdict for ${esc(d.primary_program)}</h4>
      <b class="st ${d.verdict}">${d.verdict}</b> —
      ${d.n_closed} of ${d.n_routes} routes closed, ${d.n_partial} partial, ${d.n_open} open.
      Route list is ${taxo}.
      ${d.programs.length>1?'<div class="closing">Programs scored: '+
        d.programs.map(p=>esc(p.program)+' ('+p.verdict+', '+p.n_closed+'/'+p.n_routes+')').join('; ')+'</div>':''}
    </div>
    ${marginHTML(d)}
    <h4 style="margin:16px 0 2px;color:var(--muted);text-transform:uppercase;font-size:13px;letter-spacing:.04em">Escape routes</h4>
    ${d.routes.map(r=>routeHTML(r,d)).join('')}
    <div class="foot">Research hypotheses, not clinical advice. OPEN routes are shown as open;
      a positive margin on one route is not a closed program.</div>
  </div>`;
  dlg.showModal();
}

function render(){
  const q=(document.getElementById('q').value||'').toLowerCase();
  const cat=document.getElementById('cat').value;
  const ver=document.getElementById('ver').value;
  const grid=document.getElementById('grid'); grid.innerHTML='';
  let shown=0;
  DATA.diseases.forEach(d=>{
    if(cat!=='all'&&d.category!==cat) return;
    if(ver!=='all'&&d.verdict!==ver) return;
    if(q&&!(d.name.toLowerCase().includes(q)||d.lineage.toLowerCase().includes(q)||
      d.routes.some(r=>r.name.toLowerCase().includes(q)))) return;
    grid.appendChild(card(d)); shown++;
  });
  document.getElementById('count').textContent=shown+' of '+DATA.n_diseases+' diseases';
}
['q','cat','ver'].forEach(id=>document.getElementById(id).addEventListener('input',render));
render();
"""


def _render_html(data: dict) -> str:
    glossary = "".join(
        f"<dt>{html.escape(t)}</dt><dd>{html.escape(d)}</dd>" for t, d in data["glossary"]
    )
    total = len(data["diseases"])
    n_common = sum(1 for d in data["diseases"] if d["category"] == "common")
    js = _JS.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Canine Cancer Escape-Closure Explorer</title>
<style>{_CSS}</style></head><body>
<header>
  <h1>Canine Cancer Escape-Closure Explorer</h1>
  <p class="sub">For each of {total} canine cancers ({n_common} common, {total - n_common} uncommon),
  this shows every modelled way the tumour can <em>escape</em> treatment, and whether each route is
  closed by real-world evidence or a rigorous model. A program is durable only if <em>every</em> route
  is closed at once — so an honest answer often reads OPEN. Click any disease for the full breakdown.</p>
  <div class="legend"><h2>How to read this</h2><dl>{glossary}</dl></div>
</header>
<div class="wrap">
  <div class="controls">
    <input id="q" placeholder="Search disease, tissue, or escape route…" size="34">
    <select id="cat"><option value="all">All categories</option>
      <option value="common">Common</option><option value="uncommon">Uncommon</option></select>
    <select id="ver"><option value="all">All verdicts</option>
      <option value="OPEN">Open</option><option value="CLOSED">Closed</option></select>
    <span id="count" class="counts"></span>
  </div>
  <div id="grid" class="grid"></div>
  <p class="foot">Generated {data['generated']} from the live <code>canine_onc.escape</code> ledgers by
  <code>scripts/build_disease_explorer.py</code>. Outputs are research hypotheses, never clinical
  recommendations. Evidence is graded; OPEN routes are reported faithfully and never promoted to closed.</p>
</div>
<dialog id="dlg"></dialog>
<script>{js}</script>
</body></html>
"""


def main() -> None:
    data = _collect()
    out_html = ROOT / "docs" / "disease_explorer.html"
    out_json = ROOT / "docs" / "disease_explorer_data.json"
    out_json.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    out_html.write_text(_render_html(data))
    # one-line reproducible summary to stdout
    n_open = sum(1 for d in data["diseases"] if d["verdict"] == "OPEN")
    n_routes = sum(d["n_routes"] for d in data["diseases"])
    n_closed = sum(d["n_closed"] for d in data["diseases"])
    print(f"wrote {out_html.relative_to(ROOT)} and {out_json.relative_to(ROOT)}")
    print(f"{data['n_diseases']} diseases · {n_routes} routes · {n_closed} closed · "
          f"{n_open} diseases OPEN overall")


if __name__ == "__main__":
    main()
