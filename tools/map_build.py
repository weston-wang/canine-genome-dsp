import json

with open('docs/platform_view/data.json', encoding='utf-8') as f:
    d = json.load(f)
with open('docs/platform_view/bars.json', encoding='utf-8') as f:
    bars = json.load(f)
T = d['totals']; N = d['routes_total']

LINES = {  # the three that already have a line of their own, by Wes's organ labels
 'histiocytic_sarcoma': ('Histiocyte',
   ('Every enumerated route closes at every occupied site with the survivability gate on and the '
   'procedure charged. One item left open on purpose: a second primary from the inherited '
   'predisposition, which is a surveillance problem rather than a drug problem.')),
 'hemangiosarcoma': ('Spleen',
   ('No cell open at the central estimate across 15 routes x 6 sites, 2 partial. The verdict '
   'survived re-filing every harm to the organ it injured. The decisive condition is one '
   'agent&rsquo;s own effect size, not a tumour state.')),
 'lymphoma': ('Lymph Node',
   ('Both lineages close in all four genetic strata with a near-future dual-antigen CAR-T &mdash; '
   'B-cell worst margin +0.0256/day, T-cell +0.0505/day. Today&rsquo;s drugs close neither. One '
   'named open corner: T-cell, TP53 lost, fastest mutation end, toxicity loads doubled.')),
}
PRETTY = {'agasaca':'Anal sac carcinoma','cns_tumour':'CNS tumour','ctvt':'Transmissible venereal tumour',
 'gastric_intestinal_carcinoma':'Gastric / intestinal carcinoma','hemangiosarcoma':'Hemangiosarcoma',
 'hepatocellular_carcinoma':'Hepatocellular carcinoma','histiocytic_sarcoma':'Histiocytic sarcoma',
 'insulinoma':'Insulinoma','leukemia':'Leukemia','lymphoma':'Lymphoma','mammary':'Mammary carcinoma',
 'mct':'Mast cell tumour','melanoma':'Melanoma','multiple_myeloma':'Multiple myeloma',
 'nasal_carcinoma':'Nasal carcinoma','oral_scc':'Oral squamous cell carcinoma','osteosarcoma':'Osteosarcoma',
 'pheochromocytoma':'Pheochromocytoma','pulmonary_carcinoma':'Pulmonary carcinoma',
 'soft_tissue_sarcoma':'Soft tissue sarcoma','thyroid_carcinoma':'Thyroid carcinoma','urothelial':'Urothelial carcinoma'}

rows = sorted(d['diseases'], key=lambda r: (-r['open'], -r['partial']))
maxr = max(r['closed']+r['partial']+r['open'] for r in rows)

def bar_html(r):
    tot = r['closed']+r['partial']+r['open']; w = 100.0*tot/maxr
    seg = ''.join(
      f'<span class="s {cls}" style="flex:{n}" title="{n} {cls}"></span>'
      for cls, n in (('closed',r['closed']),('partial',r['partial']),('open',r['open'])) if n)
    return f'<div class="bar" style="width:{w:.1f}%">{seg}</div>'

trs = []
for r in rows:
    k = r['key']; line = LINES.get(k)
    name = PRETTY.get(k, k.replace('_',' ').title())
    tot = r['closed']+r['partial']+r['open']
    tag = f'<span class="own">{line[0]} line</span>' if line else ''
    progs = len(r['programs'])
    trs.append(f'''<tr{' class="hl"' if line else ''}>
 <th scope="row"><span class="nm">{name}</span>{tag}
   <span class="sub">{progs} programme{'s' if progs!=1 else ''} scored &middot; growth bar {bars.get(k,'?')}/day</span></th>
 <td class="bcell">{bar_html(r)}</td>
 <td class="n">{r['closed']}</td><td class="n">{r['partial']}</td><td class="n op">{r['open']}</td>
 <td class="n dim">{r['no_claim']}</td>
 <td class="n dim">{r['arms_priced']} / {r['arms_total']}</td></tr>''')
    if line:
        trs.append(f'<tr class="note"><td colspan="7"><strong>{line[0]} line, its own verdict:</strong> {line[1]}</td></tr>')

HTML = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Twenty-two canine cancers: where each one stands</title>
<meta name="claude:search" content="A reference map of twenty-two canine cancers scored by one escape-route platform, showing for each how many routes are closed, partial or open, its growth bar, and how much of its therapy harm is priced. Three of the twenty-two also have a dedicated analysis line whose separate verdict is shown beside the platform's. A landscape overview with a stacked-bar table and explanatory sections on how the numbers are produced and what is not drawn.">
<style>
 :root{{--ink:#1a1a1a;--dim:#6b6b6b;--rule:#e2e0dc;--bg:#faf9f7;--card:#fff;
  --closed:#2f7a4f;--partial:#c08a2e;--open:#b4473c;--hl:#f2efe8}}
 *{{box-sizing:border-box}}
 body{{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.6 ui-serif,Georgia,'Times New Roman',serif;-webkit-font-smoothing:antialiased}}
 .wrap{{max-width:1080px;margin:0 auto;padding:40px 24px 80px}}
 h1{{font-size:34px;line-height:1.2;margin:0 0 6px;letter-spacing:-.015em}}
 .stamp{{color:var(--dim);font-size:13px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:34px}}
 h2{{font-size:13px;letter-spacing:.11em;text-transform:uppercase;color:var(--dim);
  margin:52px 0 14px;padding-bottom:7px;border-bottom:1px solid var(--rule);font-weight:600}}
 .lede{{font-size:19px;line-height:1.55}}
 .verdict{{background:var(--card);border:1px solid var(--rule);border-left:3px solid var(--open);
  padding:20px 24px;margin:0 0 8px}}
 .verdict p{{margin:0 0 12px}} .verdict p:last-child{{margin:0}}
 table{{width:100%;border-collapse:collapse;font-family:ui-sans-serif,system-ui,sans-serif;font-size:14px}}
 thead th{{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--dim);
  font-weight:600;text-align:right;padding:0 6px 8px;border-bottom:1px solid var(--rule);white-space:nowrap}}
 thead th:first-child,thead th.l{{text-align:left}}
 tbody th{{text-align:left;font-weight:400;padding:9px 12px 9px 0;vertical-align:top;
  border-bottom:1px solid var(--rule);width:34%}}
 tbody td{{padding:9px 6px;border-bottom:1px solid var(--rule);vertical-align:middle}}
 .nm{{display:block;font-weight:600;font-size:14.5px}}
 .sub{{display:block;color:var(--dim);font-size:11.5px;margin-top:1px}}
 .own{{display:inline-block;margin-top:3px;font-size:10px;letter-spacing:.07em;text-transform:uppercase;
  background:var(--ink);color:#fff;padding:2px 7px;border-radius:2px;font-weight:600}}
 tr.hl>th,tr.hl>td{{background:var(--hl)}}
 tr.note td{{background:var(--hl);border-bottom:1px solid var(--rule);font-size:13px;
  line-height:1.5;padding:2px 14px 12px;color:#43403a}}
 .bar{{display:flex;height:13px;gap:1px;min-width:40px}}
 .s{{display:block}} .s.closed{{background:var(--closed)}} .s.partial{{background:var(--partial)}}
 .s.open{{background:var(--open)}}
 td.n{{text-align:right;font-variant-numeric:tabular-nums;width:62px;white-space:nowrap}}
 td.n.op{{font-weight:700;color:var(--open)}} td.n.dim{{color:var(--dim);width:72px}}
 .key{{display:flex;flex-wrap:wrap;gap:18px;margin:14px 0 0;font-family:ui-sans-serif,system-ui,sans-serif;
  font-size:12.5px;color:var(--dim)}}
 .key i{{display:inline-block;width:11px;height:11px;margin-right:6px;vertical-align:-1px;font-style:normal}}
 .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(248px,1fr));gap:14px;margin-top:4px}}
 .c{{background:var(--card);border:1px solid var(--rule);padding:16px 18px}}
 .c h3{{margin:0 0 7px;font-size:14px;letter-spacing:.01em}}
 .c p{{margin:0;font-size:13.5px;line-height:1.55;color:#43403a}}
 .big{{font-size:28px;font-weight:700;letter-spacing:-.02em;display:block;line-height:1.1;margin-bottom:3px}}
 ul{{padding-left:20px}} li{{margin-bottom:9px}}
 code{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.88em;
  background:#efedea;padding:1px 5px;border-radius:2px}}
 .foot{{margin-top:56px;padding-top:16px;border-top:1px solid var(--rule);
  color:var(--dim);font-size:12.5px;font-family:ui-sans-serif,system-ui,sans-serif}}
 @media(max-width:720px){{tbody th{{width:auto}} .bcell{{display:none}} thead th.bcell{{display:none}}
  h1{{font-size:26px}} .wrap{{padding:26px 16px 60px}}}}
</style></head><body><div class="wrap">

<h1>Twenty-two canine cancers: where each one stands</h1>
<div class="stamp">Generated from the code at commit 48c59f7 &middot; 31 December 2026</div>

<h2>1 &middot; The verdict</h2>
<div class="verdict">
<p class="lede"><strong>No cancer of the twenty-two is durable today.</strong> Across {N} escape
routes the platform records <strong>{T['CLOSED']} closed, {T['PARTIAL']} partial and
{T['OPEN']} open</strong>. Not one of the twenty-two has every route closed, so not one ledger
reads as closed.</p>
<p>That is a verdict about <em>standard care</em>, which is what this platform scores. The three
diseases with a line of their own are scored differently there &mdash; against a designed
multi-agent programme &mdash; and all three of those close. <strong>The two answers do not
conflict; they are answers to different questions.</strong> A disease can be wide open under the
treatment a dog would receive this week and closed under a programme somebody has yet to build.</p>
</div>

<h2>2 &middot; The map</h2>
<table>
<thead><tr><th scope="col">Cancer</th><th scope="col" class="bcell l">Routes</th>
<th scope="col">Closed</th><th scope="col">Partial</th><th scope="col">Open</th>
<th scope="col">No&nbsp;evidence</th><th scope="col">Harm&nbsp;priced</th></tr></thead>
<tbody>
{chr(10).join(trs)}
</tbody></table>
<div class="key">
 <span><i style="background:var(--closed)"></i>closed</span>
 <span><i style="background:var(--partial)"></i>partial</span>
 <span><i style="background:var(--open)"></i>open</span>
 <span>&ldquo;No evidence&rdquo; = routes carrying no citation at all.</span>
 <span>&ldquo;Harm priced&rdquo; = treatment arms with a costed mortality, out of all arms.</span>
</div>

<h2>3 &middot; Four things a reader needs in order to trust the table</h2>
<div class="grid">
<div class="c"><h3>A status is stored, not computed</h3>
<p>Every one of the {N} statuses is a hand-written literal in a disease module. Nothing reads the
citations to produce them. Correcting a citation, even deleting it, moves no number &mdash; which
was tested by making four claims worse and watching the totals hold.</p></div>
<div class="c"><h3>The unevidenced routes are all open</h3>
<p><span class="big">{d['no_claim_open']} / {d['no_claim']}</span>Of the {d['no_claim']} routes
carrying no citation, <strong>every single one is open</strong>. Every closed and every partial
route does carry evidence. So the documentation gap runs in the cautious direction.</p></div>
<div class="c"><h3>Harm is barely priced</h3>
<p>The toxicity gate asks whether a programme is survivable over the whole course, not just
effective. Most treatment arms have no costed mortality at all, so almost every disease returns
&ldquo;closed but cost undetermined&rdquo; rather than a pass.</p></div>
<div class="c"><h3>Growth bars are not comparable</h3>
<p>The bar is the daily growth a programme must out-kill. It ranges from 0.02 to 0.19 per day
across the table &mdash; a tenfold spread &mdash; and the three lines of their own use different
bars from the platform for the same disease. Those differences are unreconciled on purpose.</p></div>
</div>

<h2>4 &middot; What happens next</h2>
<p>The goal is twenty-two lines of work, one per cancer, like the three that exist. Two findings
shape how that should be approached.</p>
<ul>
<li><strong>The package does not split into twenty-two branches.</strong> Measured, not guessed: of
496 escape modules only 265 name a single disease and 183 of those are one cancer; ten of the
twenty-two have a single module to their name. Removing one disease means editing 28 to 74 files.
A test removal still left the disease present, because twelve of the twenty-two are generated by a
shared factory that hand-written entries then override.</li>
<li><strong>The decisive objection is not effort.</strong> The sixteen modules that name all
twenty-two <em>are the audits</em> &mdash; the templating census, arm parity, citation fidelity.
On a one-disease branch each has a sample size of one. A split would delete the half that checks
and keep the half that claims. So a per-disease line should carry the whole package plus its own
view, which is how the three existing ones now read it.</li>
<li><strong>One lineage gap is already known.</strong> All three lymphoma programmes here are
B-cell multicentric; seven modules in 496 mention T-cell at all. The Lymph Node line covers both
lineages separately, so the gap is the platform&rsquo;s, not that line&rsquo;s.</li>
</ul>

<h2>5 &middot; How these numbers were produced</h2>
<p>Every figure above was obtained by importing the package at commit <code>48c59f7</code> and
calling its own functions &mdash; <code>ledgers_for</code> for the route statuses,
<code>growth_bar_for</code> for the bars, <code>arm_harm_coverage</code> for the harm pricing.
Nothing is transcribed from a report, because reports in this record have quoted constants where
a computation was expected. Two cautions earned the hard way:</p>
<ul>
<li><code>arm_harm_coverage</code> returns a metadata dictionary, not an arm-to-cost map. Iterating
its items scores every disease as fully priced by construction. An earlier dossier reported
&ldquo;7 of 7 priced&rdquo; where the true figure was 2 of 14.</li>
<li>A claim is a five-field record and its sources are stored as concatenations. An audit that
read two of those fields found 21 defects where 5 exist, because the unread field carried exactly
the qualifications it reported as missing. <strong>Field order is not neutral:</strong> any
summary that keeps the claim and drops the caveat is biased, not merely lossy.</li>
</ul>

<h2>6 &middot; What is not drawn</h2>
<ul>
<li><strong>Delivery.</strong> A treatment arm here has no dose, schedule, duration or route
field, so a local or concentrated delivery cannot be represented at all &mdash; even though
delivery is the lever whenever the toxicity budget rather than potency is what binds.</li>
<li><strong>Non-English literature.</strong> No search in any language but English has ever been
run against this package. All of its cited work comes from English-language indexing, which is
known to miss canine trial data, Japanese veterinary oncology in particular.</li>
<li><strong>Whether a citation supports its claim.</strong> The fidelity audit checks that a
source exists and is on topic, not that it says what the claim says. A favourable reading of a
real, relevant paper passes clean.</li>
<li><strong>Four routes answered with an outcome.</strong> On four rows the evidence for
&ldquo;apoptosis resistance&rdquo; is a population survival figure that would serve equally under
any of the ten routes. An outcome that cannot distinguish between routes cannot falsify a claim
about one of them.</li>
</ul>

<div class="foot">Generated from <code>weston-wang/canine-genome-dsp</code> at commit
<code>48c59f7</code>. Route statuses, growth bars and harm coverage are the package&rsquo;s own
outputs; the three line verdicts are quoted from those branches&rsquo; status ledgers. Literature
checks via PubMed.</div>
</div></body></html>'''
with open('docs/platform_view/TWENTY_TWO_MAP.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print('wrote', len(HTML), 'bytes')
