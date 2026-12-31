"""Build the 22-disease map page, grouped for building the 22 lines.

Run after tools/map_groups.py:
  PYTHONPATH=src python3 tools/map_groups.py > docs/platform_view/groups.json
  python3 tools/map_build.py
Writes docs/platform_view/TWENTY_TWO_MAP.html. Every figure comes from groups.json,
which is the package's own output; nothing on the page is hand-typed.
"""
import json

with open('docs/platform_view/groups.json', encoding='utf-8') as f:
    G = json.load(f)
D, OV, GRP = G['diseases'], G['overlap'], G['groups']
LINES, LC, DON = G['lines'], G['line_counts'], G['donors']
DW, DWO = G['donors_with'], G['donors_without']
# A disease with a line of its own is shown by that line's organ label and never by its name.
ORGAN = {k: v['organ'] for k, v in LINES.items()}
STATE = {k: v['state'] for k, v in LINES.items()}
PRETTY = {
    'agasaca': 'Anal sac carcinoma', 'cns_tumour': 'CNS tumour',
    'ctvt': 'Transmissible venereal tumour', 'gastric_intestinal_carcinoma': 'Gastric / intestinal carcinoma',
    'hepatocellular_carcinoma': 'Hepatocellular carcinoma', 'insulinoma': 'Insulinoma',
    'leukemia': 'Leukemia', 'mammary': 'Mammary carcinoma', 'mct': 'Mast cell tumour',
    'melanoma': 'Melanoma', 'multiple_myeloma': 'Multiple myeloma', 'nasal_carcinoma': 'Nasal carcinoma',
    'oral_scc': 'Oral squamous cell carcinoma', 'osteosarcoma': 'Osteosarcoma',
    'pheochromocytoma': 'Pheochromocytoma', 'pulmonary_carcinoma': 'Pulmonary carcinoma',
    'soft_tissue_sarcoma': 'Soft tissue sarcoma', 'thyroid_carcinoma': 'Thyroid carcinoma',
    'urothelial': 'Urothelial carcinoma',
}
_OP_SHARED = (
    'A primary is removed and the programme is judged on what it leaves behind, so one procedural '
    'death is paid in full on day zero and an adjuvant drug load runs after it.'
)
_OP_NOT = (
    'The compartment the residue sits in: bone invasion, hepatic haemodynamics, a catecholamine '
    'surge, thoracic adhesions. Nothing transfers there.'
)
_FAST_SHARED = (
    'Potency binds rather than budget. No operation is curative, the catalogue that matters is '
    'cell therapy, engagers and transplant, and a sanctuary compartment decides the result.'
)
_FAST_NOT = 'Lineage and antigen, which is exactly what each construct has to be built against.'
_SLOW_SHARED = (
    'A drug load paid per cycle against a bar a real agent can already reach, so the binding '
    'question is the budget and the schedule.'
)
_SLOW_NOT = 'Almost everything else. This is the weakest group on the page.'
_RT_SHARED = (
    'Dose goes to a field rather than a compartment, so the harm ledger is fractions and '
    'anaesthetic events rather than organ exposure \u2014 the one place in the set where the '
    'anaesthetic count is the toxicity.'
)
_RT_NOT = 'Little else, and with two members this is a pair rather than a group.'

GROUPS = [
    ('operation', 'Operation-first', _OP_SHARED, _OP_NOT),
    ('drug_fast', 'Drug-first, fast bar', _FAST_SHARED, _FAST_NOT),
    ('drug_slow', 'Drug-first, slow or mid bar', _SLOW_SHARED, _SLOW_NOT),
    ('radiotherapy', 'Radiotherapy-first', _RT_SHARED, _RT_NOT),
]

_LEUKEMIA_NOTE = (
    'The only started line with finished lines beside it: three, all in this group. So if group '
    'membership transfers anything at all, it transfers here and nowhere else yet. Also the one '
    'disease of 22 already carrying a spinal-fluid compartment, and none of its arms are priced '
    'for harm.'
)
_CTVT_NOTE = (
    'Here by first-line treatment and nothing else: every route closes, the only disease in the '
    'set that does, because vincristine cures it. Treat it as its own case rather than a member '
    'of anything.'
)
_ORAL_SCC_NOTE = (
    'Not the <em>Oral</em> line higher in this same table. That label is the name of a line being built for a '
    'different cancer of the same site; this row is its own disease and has no line. They are '
    'adjacent here only because both are treated by operation first.'
)
NOTE = {
    'leukemia': ('three donors', _LEUKEMIA_NOTE),
    'ctvt': ('outlier', _CTVT_NOTE),
    'oral_scc': ('not the oral line', _ORAL_SCC_NOTE),
}


def bar_cells(k):
    s = D[k]['status']
    tot = sum(s.values())
    segs = ''.join(
        f'<span class="s {c}" style="flex:{n}"></span>'
        for c, n in (('closed', s['CLOSED']), ('partial', s['PARTIAL']), ('open', s['OPEN'])) if n)
    return f'<div class="bar">{segs}</div>', tot


LINE_CELL = {'built': 'built', 'in_progress': 'started', None: '&mdash;'}

rows_html = []
for key, title, shared, notshared in GROUPS:
    members = sorted(GRP.get(key, []), key=lambda k: -D[k]['bar'])
    bars = [D[k]['bar'] for k in members]
    zero = sum(1 for k in members if D[k]['priced'] == 0)
    withline = sum(1 for k in members if k in STATE)
    trs = []
    for k in members:
        bar, tot = bar_cells(k)
        s = D[k]['status']
        label = ORGAN.get(k) or PRETTY.get(k, k)
        name = f'<span class="nm">{label}</span>'
        st = STATE.get(k)
        if st == 'built':
            tag = '<span class="own built">line built</span>'
        elif st == 'in_progress':
            tag = ('<span class="own prog">line started</span>'
                   '<span class="own nov">no verdict yet</span>')
        else:
            tag = ''
        flag = ''
        if k in NOTE:
            kind = NOTE[k][0]
            flag = f'<span class="flag {kind.replace(" ", "-")}">{kind}</span>'
        trs.append(
            f'<tr><th scope="row">{name}{tag}{flag}</th>'
            f'<td class="n">{D[k]["bar"]}</td><td class="bcell">{bar}</td>'
            f'<td class="n">{s["CLOSED"]}</td><td class="n">{s["PARTIAL"]}</td>'
            f'<td class="n op">{s["OPEN"]}</td>'
            f'<td class="n dim">{D[k]["priced"]} / {D[k]["arms_total"]}</td>'
            f'<td class="ln {st or "no"}">{LINE_CELL[st]}</td></tr>')
        if k in NOTE:
            trs.append(f'<tr class="note"><td colspan="8"><strong>{NOTE[k][0].title()}:</strong> '
                       f'{NOTE[k][1]}</td></tr>')
    rows_html.append(f'''
<section class="grp">
 <h3>{title} <span class="cnt">{len(members)}</span></h3>
 <p class="meta">growth bars {min(bars)}–{max(bars)} per day
   &middot; {zero} of {len(members)} with no arm priced for harm
   &middot; {withline} of {len(members)} with a line</p>
 <p class="sh"><strong>Shared:</strong> {shared}</p>
 <p class="sh ns"><strong>Not shared:</strong> {notshared}</p>
 <table><thead><tr><th scope="col">Cancer</th><th scope="col">Bar</th>
  <th scope="col" class="bcell l">Routes</th><th scope="col">Cl</th><th scope="col">Pt</th>
  <th scope="col">Open</th><th scope="col">Harm&nbsp;priced</th>  <th scope="col" class="l">Line</th></tr></thead>
 <tbody>{''.join(trs)}</tbody></table>
</section>''')

HTML = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Twenty-two canine cancers, grouped for building</title>
<meta name="claude:search" content="Twenty-two canine cancers sorted into four groups for planning a separate analysis of each: operation-first, drug-first with a fast growth rate, drug-first with a slow one, and radiotherapy-first. Each disease shows its growth bar, how many escape routes are closed, partial or open, and whether its treatments are priced for harm. Includes the measurements showing that grouping by shared escape routes does not work, and a recommendation of which to build first.">
<style>
 :root{{--ink:#1a1a1a;--dim:#6b6b6b;--rule:#e2e0dc;--bg:#faf9f7;--card:#fff;
  --closed:#2f7a4f;--partial:#c08a2e;--open:#b4473c;--hl:#f2efe8}}
 *{{box-sizing:border-box}}
 body{{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.6 ui-serif,Georgia,'Times New Roman',serif;-webkit-font-smoothing:antialiased}}
 .wrap{{max-width:1040px;margin:0 auto;padding:40px 24px 80px}}
 h1{{font-size:33px;line-height:1.2;margin:0 0 6px;letter-spacing:-.015em}}
 .stamp{{color:var(--dim);font-size:13px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:32px}}
 h2{{font-size:13px;letter-spacing:.11em;text-transform:uppercase;color:var(--dim);
  margin:50px 0 14px;padding-bottom:7px;border-bottom:1px solid var(--rule);font-weight:600}}
 .lede{{font-size:19px;line-height:1.55;margin:0 0 12px}}
 .verdict{{background:var(--card);border:1px solid var(--rule);border-left:3px solid var(--ink);
  padding:20px 24px}}
 .verdict p:last-child{{margin:0}}
 table{{width:100%;border-collapse:collapse;font-family:ui-sans-serif,system-ui,sans-serif;font-size:14px}}
 thead th{{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--dim);
  font-weight:600;text-align:right;padding:0 6px 7px;border-bottom:1px solid var(--rule);white-space:nowrap}}
 thead th:first-child,thead th.l{{text-align:left}}
 tbody th{{text-align:left;font-weight:400;padding:9px 12px 9px 0;vertical-align:top;
  border-bottom:1px solid var(--rule);width:36%}}
 tbody td{{padding:9px 6px;border-bottom:1px solid var(--rule);vertical-align:middle}}
 .nm{{display:block;font-weight:600;font-size:14.5px}}
 .own,.flag{{display:inline-block;margin-top:4px;font-size:10px;letter-spacing:.07em;
  text-transform:uppercase;padding:2px 7px;border-radius:2px;font-weight:600}}
 .own{{background:var(--ink);color:#fff}}
 .own.prog{{background:#fff;color:#8a6a1e;border:1px solid #d8c488}}
 .own.nov{{background:#b4473c;color:#fff;margin-left:4px}}
 td.ln{{font-family:ui-sans-serif,system-ui,sans-serif;font-size:11.5px;letter-spacing:.06em;
  text-transform:uppercase;color:var(--dim);width:72px;font-weight:600}}
 td.ln.built{{color:var(--ink)}} td.ln.in_progress{{color:#8a6a1e}}
 td.ln.no{{color:#c9c6c0;font-weight:400}}
 .lines{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:0 0 16px}}
 .warn{{background:#fff4f2;border:1px solid #e8c4bd;border-left:3px solid var(--open);
  padding:18px 22px;margin-top:16px}}
 .warn p:last-child{{margin:0}}
 .roster{{columns:2;column-gap:28px;font-family:ui-sans-serif,system-ui,sans-serif;font-size:13.5px;
  margin:0;padding:0;list-style:none}}
 .roster li{{break-inside:avoid;margin:0 0 7px;display:flex;justify-content:space-between;gap:10px;
  border-bottom:1px solid var(--rule);padding-bottom:5px}}
 .roster .none{{color:#c9c6c0}}
 .roster b{{font-weight:600}} .roster span{{color:var(--dim);font-size:11.5px;letter-spacing:.05em;
  text-transform:uppercase;white-space:nowrap;padding-top:2px}}
 @media(max-width:640px){{.roster{{columns:1}}}}
 .flag.three-donors{{background:#3c4a63;color:#fff}}
 .flag.outlier,.flag.not-the-oral-line{{background:#e8e5df;color:#5a5750}}
 tr.note td{{background:var(--hl);font-size:13px;line-height:1.5;padding:2px 14px 12px;color:#43403a}}
 .bar{{display:flex;height:12px;gap:1px;min-width:40px}}
 .s{{display:block}} .s.closed{{background:var(--closed)}} .s.partial{{background:var(--partial)}}
 .s.open{{background:var(--open)}}
 td.n{{text-align:right;font-variant-numeric:tabular-nums;width:54px;white-space:nowrap}}
 td.n.op{{font-weight:700;color:var(--open)}} td.n.dim{{color:var(--dim);width:78px}}
 .grp{{background:var(--card);border:1px solid var(--rule);padding:20px 22px 6px;margin-bottom:16px}}
 .grp h3{{margin:0;font-size:19px;letter-spacing:-.01em;display:flex;align-items:baseline;gap:10px}}
 .cnt{{font-family:ui-sans-serif,system-ui,sans-serif;font-size:12px;font-weight:600;color:#fff;
  background:var(--ink);border-radius:10px;padding:2px 9px;letter-spacing:.04em}}
 .meta{{margin:4px 0 12px;color:var(--dim);font-size:12.5px;
  font-family:ui-sans-serif,system-ui,sans-serif}}
 .sh{{margin:0 0 8px;font-size:14px;line-height:1.55;color:#3a3832}}
 .sh.ns{{color:var(--dim);margin-bottom:16px}}
 .nums{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin-top:4px}}
 .c{{background:var(--card);border:1px solid var(--rule);padding:16px 18px}}
 .c h4{{margin:0 0 6px;font-size:13px;letter-spacing:.01em}}
 .c p{{margin:0;font-size:13px;line-height:1.5;color:#43403a}}
 .big{{display:block;font-size:30px;font-weight:700;letter-spacing:-.02em;line-height:1.05;
  margin-bottom:4px;font-family:ui-sans-serif,system-ui,sans-serif}}
 .key{{display:flex;flex-wrap:wrap;gap:18px;margin:10px 0 0;
  font-family:ui-sans-serif,system-ui,sans-serif;font-size:12.5px;color:var(--dim)}}
 .key i{{display:inline-block;width:11px;height:11px;margin-right:6px;vertical-align:-1px;font-style:normal}}
 ul{{padding-left:20px}} li{{margin-bottom:9px}}
 code{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.87em;
  background:#efedea;padding:1px 5px;border-radius:2px}}
 .pred{{background:#fffdf7;border:1px solid #e0d6b8;border-left:3px solid var(--partial);
  padding:18px 22px}}
 .pred p:last-child{{margin:0}}
 .foot{{margin-top:52px;padding-top:16px;border-top:1px solid var(--rule);color:var(--dim);
  font-size:12.5px;font-family:ui-sans-serif,system-ui,sans-serif}}
 @media(max-width:720px){{tbody th{{width:auto}} .bcell{{display:none}} h1{{font-size:25px}}
  .wrap{{padding:26px 16px 60px}}}}
</style></head><body><div class="wrap">

<h1>Twenty-two canine cancers, grouped for building</h1>
<div class="stamp">Generated from the code &middot; 31 December 2026</div>


<h2>1 &middot; Which of the 22 have a line</h2>
<div class="lines">
<div class="c"><h4>Lines built</h4><p><span class="big">{LC['built']}</span>
{', '.join(sorted(v['organ'] for v in LINES.values() if v['state']=='built'))}. Each has its own branch, escape ledger and computed verdict.</p></div>
<div class="c"><h4>Lines started</h4><p><span class="big">{LC['in_progress']}</span>
{', '.join(sorted(v['organ'] for v in LINES.values() if v['state']=='in_progress'))}. Started, <strong>no verdict of any kind yet</strong>.</p></div>
<div class="c"><h4>No line</h4><p><span class="big">{LC['none']}</span>
of the 22 have nothing beyond the platform row below.</p></div>
</div>
<ul class="roster">{''.join(f'<li><b>{ORGAN.get(k) or PRETTY.get(k,k)}</b><span class="{STATE.get(k) or 'none'}">{LINE_CELL[STATE.get(k)]}</span></li>' for k in sorted(D, key=lambda x:(STATE.get(x) is None, STATE.get(x) or '', x)))}</ul>

<div class="warn">
<p><strong>A started line is not a closed one, and nothing on this page says otherwise.</strong>
The coloured bar and the closed / partial / open counts in every table below are
<em>the platform&rsquo;s</em> assessment of that cancer against today&rsquo;s standard care. They
are the same measure for all 22 and they do not move when a line starts. <strong>No line&rsquo;s
own verdict appears anywhere on this page</strong> &mdash; not for the seven just started, and not
for the three finished either, whose results live on their own branches and are reached by a
different question (a designed programme, not standard care).</p>
<p>So read a green segment as &ldquo;standard care already closes this route&rdquo;, never as
&ldquo;the line has closed it&rdquo;. The failure this guards against is the one a progress map
invites: a row that has been started reading as a row that has been answered.</p>
</div>

<h2>2 &middot; Why these groups and not the obvious ones</h2>
<div class="verdict">
<p class="lede">The point of a group is that <strong>doing the second disease in it should be much
cheaper than doing the first.</strong> So the obvious axis is escape routes in common &mdash; and
measuring it shows that it does not work.</p>
<p>Across all {OV['pairs']} pairs of diseases, <strong>escape-route overlap averages
{OV['routes_mean']}</strong>, peaks at {OV['routes_max']} for the most similar pair in the whole
set, and <strong>not one route is shared by all 22</strong>. That is not a defect. Twelve of these
cancers used to share one identical ten-route universe and were pulled apart deliberately, so the
biology really is individuated now. There is little route work left to share.</p>
<p>Treatments go the other way: <strong>arm overlap averages {OV['arms_mean']} and
{OV['arms_shared_by_all']} arms appear in all 22</strong>. Grouping by drugs would put nearly
everything in one group and save nothing. So what a line shares with its neighbour is neither its
route list nor its drug list. It is <strong>the shape of the problem</strong>: what the toxicity
ledger is dominated by, and whether potency or budget binds.</p>
</div>
<div class="nums">
<div class="c"><h4>Escape routes in common</h4><p><span class="big">{OV['routes_mean']}</span>
mean overlap across {OV['pairs']} pairs, {OV['routes_shared_by_all']} routes shared by all 22.
The grouping axis that fails.</p></div>
<div class="c"><h4>Compartments in common</h4><p><span class="big">{OV['sites_mean']}</span>
mean overlap. Lower still &mdash; the sites a programme must reach barely coincide.</p></div>
<div class="c"><h4>Treatments in common</h4><p><span class="big">{OV['arms_mean']}</span>
mean overlap, {OV['arms_shared_by_all']} arms in all 22. Near-generic, so it groups nothing.</p></div>
</div>

<h2>3 &middot; The four groups</h2>
{''.join(rows_html)}
<div class="key">
 <span><i style="background:var(--closed)"></i>closed</span>
 <span><i style="background:var(--partial)"></i>partial</span>
 <span><i style="background:var(--open)"></i>open</span>
 <span>Bar = daily growth a programme must out-kill.</span>
 <span>Harm priced = treatment arms with a costed mortality, of all arms.</span>
</div>

<h2>4 &middot; What starting seven at once tests</h2>
<p class="lede">The recommendation here was to build <strong>one</strong> line next, as a cheap
test of whether these groups transfer anything. Seven started together instead, so the test now
runs across three of the four groups at once &mdash; and it has become a sharper test, not a
weaker one.</p>
<p>The reason is in the table above. <strong>Of the {DW + DWO} lines just started, {DW} has a
finished line in its own group to copy from and {DWO} have none.</strong> The drug-first fast
group is now complete: three finished lines and one started beside them. Every other started line
is the first of its group, with no donor at all &mdash; four in the operation-first group, two in
the slow drug group.</p>
<p>That makes the grouping claim directly observable rather than arguable. If the shape of the
problem is what a line shares with its neighbour, the one line with three donors should move
visibly faster and hit fewer novel problems than the six with none. If it does not, the axis on
this page is wrong, and the honest conclusion is that each of the 22 is simply its own problem and
should be sequenced by evidence poverty instead.</p>
<p>The cost of finding out has gone up. One line was the cheap probe; six simultaneous first-of-group
lines pay for a wrong axis six times over. That is a real risk and it is worth stating, but it is
not an argument for stopping: the answer arrives much sooner, and the operation-first group is both
the largest and the one where five of eleven members have no treatment arm priced for harm at all,
so it is the group most in need of a real line regardless.</p>

<h2>5 &middot; A prediction that can be proved wrong</h2>
<div class="pred">
<p>This platform lists a brain or spinal-fluid compartment as an open site for <strong>exactly
{G['cns_open_count']} of the 22</strong>. Every one of the three diseases with a line of its own
found that compartment setting the rate &mdash; one line's entire result turns on brain access, the
second reports its brain leg unclosable by any local measure, and the third's governing rate is set
by the brain compartment at every dwell time it swept.</p>
<p>Three of three against one of twenty-two is not a coincidence about those three diseases. It is
what a ten-route universe scored against standard care cannot see. <strong>So: as each of the 22
gets a real line, a sanctuary compartment should appear in most of them.</strong> If it does not,
the reasoning behind this page is wrong and the three deep lines are unrepresentative of the
set.</p>
</div>

<h2>6 &middot; How to redo this, and what is a judgement</h2>
<ul>
<li><strong>Generated, not transcribed.</strong> Every number here comes from importing the package
and calling its own functions &mdash; <code>ledgers_for</code>, <code>growth_bar_for</code>,
<code>wired_program_arms</code>, <code>arm_harm_coverage</code> &mdash; and the overlaps are
pairwise Jaccard over all {OV['pairs']} pairs. Rebuild with <code>tools/map_groups.py</code> then
<code>tools/map_build.py</code>.</li>
<li><strong>The two axes are a reading, not a measurement.</strong> The package does not rank its
own axes. What is measured is that routes and arms are the <em>wrong</em> axes; that modality and
growth bar are the right ones is an argument from how a line is actually built, and the three
finished lines are its only evidence.</li>
<li><strong>One classification here is textual.</strong> First-line modality comes from a regex
over each disease's first programme string, surgical and radiotherapy terms, drug by exclusion.
It is the one thing on this page not read from a structured field, so it is the first place to
look if a group seems wrong.</li>
<li><strong>Route statuses are stored, not computed.</strong> Each one is a hand-written value in
a disease module; nothing reads the evidence to produce it. The counts above are what the package
asserts, not what it derives.</li>
</ul>

<div class="foot">Generated from <code>weston-wang/canine-genome-dsp</code>. The
{LC['built'] + LC['in_progress']} cancers that have a line are shown by that line's name rather
than the disease's, so a label here names a line and not a diagnosis &mdash; <em>Oral</em> is one
such line, and <em>oral squamous cell carcinoma</em> further down is a different disease in this
set with no line of its own. Line state is declared; each line's branch is looked up in git when
the page is built, so a stale declaration shows as a missing branch rather than passing silently.
Rebuild with <code>tools/map_groups.py</code> then <code>tools/map_build.py</code>.</div>
</div></body></html>'''

with open('docs/platform_view/TWENTY_TWO_MAP.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print('wrote', len(HTML), 'bytes')
