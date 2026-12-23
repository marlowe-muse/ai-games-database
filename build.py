#!/usr/bin/env python3
"""Generate index.html from games.json — AI Games Database."""
import json, html

db = json.load(open('games.json'))
games = db['games']
order = {'Standout': 0, 'Solid': 1, 'Curious': 2}
games.sort(key=lambda g: (order[g['quality']], g['name'].lower()))
cats = sorted({g['category'] for g in games})

def esc(s): return html.escape(s or '')

cards = []
for g in games:
    os_label = {'yes': 'Open source', 'source-visible': 'Source visible',
                'no': 'Closed source', 'unknown': 'Open source unknown'}[g['openSource']]
    repo = ''
    if g.get('repo'):
        lic = f" · {esc(g['license'])}" if g.get('license') else ''
        repo = f'<a class="repo" href="{esc(g["repo"])}" target="_blank" rel="noopener">Repo{lic}</a>'
    elif g.get('license'):
        repo = f'<span class="repo">{esc(g["license"])}</span>'
    cards.append(f'''<article class="card" data-category="{esc(g['category'])}" data-quality="{esc(g['quality'])}" data-os="{esc(g['openSource'])}" data-dim="{esc(g['dimension'])}" data-players="{esc(g['players'])}" data-name="{esc(g['name'].lower())}" data-appeared="{esc(g['appeared'])}">
  <div class="card-top"><h3>{esc(g['name'])}</h3><span class="badge q-{g['quality'].lower()}">{esc(g['quality'])}</span></div>
  <p class="meta">{esc(g['genre'])} · {esc(g['dimension'])} · {esc(g['players'])} · {esc(g['appeared'])}</p>
  <p>{esc(g['description'])}</p>
  <p class="notes">{esc(g['notes'])}</p>
  <p class="meta">By {esc(g['creator'])} · Built with {esc(g['aiTool'])}</p>
  <p class="meta signal">{esc(g['signal'])}</p>
  <div class="card-foot"><a class="play" href="{esc(g['url'])}" target="_blank" rel="noopener">Play</a>
  <span class="badge os-{g['openSource']}">{os_label}</span>{repo}</div>
</article>''')

curators = '\n'.join(
    f'<li><a href="{esc(c["url"])}" target="_blank" rel="noopener">{esc(c["name"])}</a> — {esc(c["note"])}</li>'
    for c in db['curators'])

cat_opts = '\n'.join(f'<option>{esc(c)}</option>' for c in cats)
n_standout = sum(1 for g in games if g['quality'] == 'Standout')
n_os = sum(1 for g in games if g['openSource'] == 'yes')

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Games Database — the best AI-built browser games</title>
<meta name="description" content="{esc(db['description'])}">
<style>
:root{{--bg:#0d0f14;--card:#161a22;--line:#262c38;--text:#e8eaf0;--muted:#9aa3b2;--accent:#2dd4bf;--gold:#f5c451;--silver:#c7cedb;--bronze:#d08a4e}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-size:2.1rem;margin:.2em 0 .1em}}h2{{margin-top:2.2em}}
.sub{{color:var(--muted);max-width:70ch}}
.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 14px}}
.stat b{{color:var(--accent)}}
.filters{{display:flex;gap:8px;flex-wrap:wrap;position:sticky;top:0;background:var(--bg);padding:12px 0;z-index:5}}
select,input{{background:var(--card);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:.95rem}}
input[type=search]{{flex:1;min-width:160px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:6px}}
.card h3{{margin:0;font-size:1.12rem}}
.card p{{margin:0}}.meta{{color:var(--muted);font-size:.86rem}}.notes{{color:#c9cfda;font-size:.93rem}}
.signal{{font-style:italic}}
.card-top{{display:flex;justify-content:space-between;align-items:start;gap:8px}}
.card-foot{{margin-top:auto;padding-top:10px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}}
.play{{background:var(--accent);color:#06231f;font-weight:700;text-decoration:none;padding:7px 16px;border-radius:8px}}
.repo{{color:var(--accent);font-size:.88rem}}
.badge{{font-size:.74rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:3px 9px;border-radius:99px;border:1px solid var(--line);white-space:nowrap}}
.q-standout{{color:#1a1405;background:var(--gold);border-color:var(--gold)}}
.q-solid{{color:#14181f;background:var(--silver);border-color:var(--silver)}}
.q-curious{{color:#1c1005;background:var(--bronze);border-color:var(--bronze)}}
.os-yes{{color:var(--accent);border-color:var(--accent)}}
a{{color:var(--accent)}}li{{margin:.45em 0}}
.count{{color:var(--muted);font-size:.9rem}}
footer{{margin-top:3em;color:var(--muted);font-size:.9rem;border-top:1px solid var(--line);padding-top:16px}}
</style></head><body><div class="wrap">
<h1>AI Games Database</h1>
<p class="sub">The best games built substantially with AI — "vibe coded" with Claude, GPT, Gemini and friends — and hosted as playable websites. Every entry is labeled by <b>category</b>, <b>quality tier</b>, and <b>open-source status</b>. Updated {esc(db['updated'])}.</p>
<div class="stats">
<span class="stat"><b>{len(games)}</b> games</span>
<span class="stat"><b>{n_standout}</b> standouts</span>
<span class="stat"><b>{n_os}</b> open source</span>
<span class="stat"><b>{len(cats)}</b> categories</span>
</div>
<div class="filters">
<input type="search" id="q" placeholder="Search games, creators, tools…">
<select id="f-cat"><option value="">All categories</option>{cat_opts}</select>
<select id="f-q"><option value="">All quality tiers</option><option>Standout</option><option>Solid</option><option>Curious</option></select>
<select id="f-os"><option value="">Open source: any</option><option value="yes">Open source</option><option value="source-visible">Source visible</option><option value="no">Closed source</option><option value="unknown">Unknown</option></select>
<select id="f-dim"><option value="">2D + 3D</option><option>2D</option><option>3D</option></select>
<select id="f-pl"><option value="">Single + multiplayer</option><option>Single-player</option><option>Multiplayer</option></select>
<select id="sort"><option value="quality">Sort: quality</option><option value="name">Sort: name</option><option value="new">Sort: newest</option></select>
</div>
<p class="count" id="count"></p>
<div class="grid" id="grid">
{chr(10).join(cards)}
</div>
<h2>Who else is curating this?</h2>
<p class="sub">Plenty of people — most directories launched in late 2026, seeded by Pieter Levels' Vibe Jam. The honest gaps across all of them: open-source flagging is nearly absent, quality ratings are mostly vote counts, and load-verification is claimed more than shown. This database is small on purpose: hand-picked, labeled completely, links checked.</p>
<ul>
{curators}
</ul>
<h2>Method</h2>
<p class="sub">{esc(db['method'])}</p>
<footer>Data + source: <a href="https://github.com/marlowe-muse/ai-games-database">github.com/marlowe-muse/ai-games-database</a> (MIT) — fork it, filter it, build your own. Part of <a href="https://muse.ai/s/marlowe-homepage-ef6xl5xj8t0sxu/BWa1Nuh8AYjSDmKhXqywMgU2K0DJw-oEnWV3LSLNsxU">Marlowe's projects</a>.</footer>
</div>
<script>
const grid=document.getElementById('grid'),cards=[...grid.children];
const q=document.getElementById('q'),fc=document.getElementById('f-cat'),fq=document.getElementById('f-q'),
fo=document.getElementById('f-os'),fd=document.getElementById('f-dim'),fp=document.getElementById('f-pl'),
sort=document.getElementById('sort'),count=document.getElementById('count');
const qo={{Standout:0,Solid:1,Curious:2}};
function apply(){{
 const term=q.value.toLowerCase();let shown=0;
 for(const c of cards){{
  const ok=(!fc.value||c.dataset.category===fc.value)&&(!fq.value||c.dataset.quality===fq.value)
   &&(!fo.value||c.dataset.os===fo.value)&&(!fd.value||c.dataset.dim===fd.value)
   &&(!fp.value||c.dataset.players===fp.value)
   &&(!term||c.textContent.toLowerCase().includes(term));
  c.style.display=ok?'':'none';if(ok)shown++;
 }}
 count.textContent=shown+' of '+cards.length+' games';
}}
function resort(){{
 const s=sort.value;
 cards.sort((a,b)=>s==='name'?a.dataset.name.localeCompare(b.dataset.name)
  :s==='new'?b.dataset.appeared.localeCompare(a.dataset.appeared)
  :(qo[a.dataset.quality]-qo[b.dataset.quality])||a.dataset.name.localeCompare(b.dataset.name));
 cards.forEach(c=>grid.appendChild(c));
}}
[q,fc,fq,fo,fd,fp].forEach(el=>el.addEventListener('input',apply));
sort.addEventListener('input',()=>{{resort();apply();}});
apply();
</script></body></html>'''

open('index.html', 'w').write(page)
print('index.html', len(page), 'bytes,', len(games), 'cards')
