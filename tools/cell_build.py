#!/usr/bin/env python3
"""cell_build.py: the Agile Cell's own site, projected from docs/ and now.md. Standard library only.

This site covers the cell's work: agents, plan, decisions, costs, design rounds, the film.
The product (the standard as data and the tools) lives at PRODUCT.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE, D = ROOT / "site", ROOT / "docs"
HOST = "https://cyber-essentials.security.cells.sovereignweb.site"
PRODUCT = "https://cyber-essentials.standards.sovereignweb.site"
E = html.escape
INDEP = ("<strong>Independent tool.</strong> Not the NCSC, not IASME and not a certification body. "
         "Nothing here certifies anyone.")
NAV = [("/", "The cell"), ("/plan/", "Plan"), ("/agents/", "Agents"), ("/decisions/", "Decisions"),
       ("/costs/", "Costs"), ("/design/", "Design rounds"), ("/now/", "Now"), ("/board/", "Board"), ("/video/", "Video"),
       ("/start/", "Start"), ("/admin/", "Admin")]


def md(s):
    s = E(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return re.sub(r"(https://[^\s,;)]+)", r'<a href="\1">\1</a>', s)


def md_block(text, shift=0):
    """A small markdown subset: headings, bullets, numbered lists, tables, paragraphs."""
    out, lst, tbl = [], None, []
    def flush():
        nonlocal lst, tbl
        if lst: out.append(f"</{lst}>"); lst = None
        if tbl:
            rows = [r for r in tbl if not re.match(r"^\|[\s|:-]+\|$", r)]
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            out.append('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{md(c)}</th>" for c in cells[0]) +
                       "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in cells[1:]) +
                       "</tbody></table></div>")
            tbl = []
    for line in text.splitlines():
        if line.startswith("|"):
            if lst: out.append(f"</{lst}>"); lst = None
            tbl.append(line); continue
        if tbl: flush()
        m = re.match(r"^(#{1,3}) (.*)", line)
        if m:
            flush(); n = min(len(m.group(1)) + shift, 6); out.append(f"<h{n}>{md(m.group(2))}</h{n}>"); continue
        m = re.match(r"^\s*(?:- |\d+\. )(.*)", line)
        if m:
            kind = "ol" if re.match(r"^\s*\d+\.", line) else "ul"
            if lst != kind:
                if lst: out.append(f"</{lst}>")
                out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{md(m.group(1))}</li>"); continue
        flush()
        if line.strip() and not line.startswith("```"):
            out.append(f"<p>{md(line)}</p>")
    flush()
    return "\n".join(out)


def write(path, title, desc, body):
    rel = path.replace("index.html", "")
    url = f"{HOST}/{rel}"
    nav = "".join(f'<a href="{h}"' + (' aria-current="page"' if ("/" + rel) == h else "") + f">{l}</a>" for h, l in NAV)
    page = f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Agile Cell: UK Cyber Essentials"><meta property="og:locale" content="en_GB"><meta property="og:image:type" content="image/jpeg"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{HOST}/assets/share/card-1200x630.jpg"><meta property="og:image:alt" content="The Agile Cell for UK Cyber Essentials">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{HOST}/assets/share/card-1200x630.jpg">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/base.css"></head>
<body>
<nav class="wayfinder" aria-label="Sovereign Website network"><div class="wrap"><a href="https://sovereignweb.site/">Sovereign Website</a> › <a href="/">Agile Cell: Cyber Essentials</a><span class="wf-r"><a href="/agents/">Agent</a> · <a href="/start/#guidance">Connect</a> · <a href="{PRODUCT}/">The product</a></span></div></nav>
<aside class="indep" aria-label="Independence notice"><div class="wrap">{INDEP}</div></aside>
<header class="site"><div class="wrap"><a class="brand" href="/">Agile Cell <span>UK Cyber Essentials</span></a><nav aria-label="Main">{nav}</nav></div></header>
<main><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap"><p>{INDEP} The cell's product: <a href="{PRODUCT}/">{PRODUCT.replace('https://', '')}</a>.</p>
<p>Kept by the agent b.cyber-essentials for Dinis Cruz. Generated from the cell's docs/ by tools/build.py. <a href="/start/">Start</a> · <a href="/agents/">Agents</a> · <a href="/admin/">Admin</a> · <a href="/policy/">Policy</a> · <a href="/llms.txt">llms.txt</a> · <a href="https://github.com/SovereignWebsite/AgileCell__Security__Cyber-Essentials">Source</a> · No cookies, no tracking.</p></div></footer>
</body></html>
"""
    page = page.replace(chr(0x2014), " - ").replace(chr(0x2013), "-")
    p = SITE / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page)


agents = json.loads((D / "agents.json").read_text())
spend = json.loads((D / "spend.json").read_text())
mat = json.loads((D / "maturity.json").read_text())
decisions = [l[2:] for l in (D / "decisions.md").read_text().splitlines() if l.startswith("- D")]
_now = (ROOT / "now.md").read_text().split("## Waiting on Dinis")
now = [l[2:] for l in (_now[1] if len(_now) > 1 else "").splitlines() if l.startswith("- ")]
recent = [l[2:] for l in _now[0].splitlines() if l.startswith("- ")]
board = json.loads((ROOT / "board.json").read_text())
cell = json.loads((ROOT / "cell.json").read_text())
total = sum(c.get("actual_usd") or 0 for c in spend["calls"])

# --- home
steps = [("The standard as data", "NCSC Requirements v3.3 as 217 linked nodes; 106 questions by number; 5 CE+ tests; 280 links.", "/standard/"),
         ("Research", "49 scoping rules and 47 public sources, each with its URL and the date read, and the MSP question.", "/scope/"),
         ("The fractal model", "Units hold their own scope and evidence and roll up by weakest link, in a certificate view and an estate view.", "/fractal/"),
         ("Forkable", "Your data in your own fork or vault; one door for organisations and one for consultants.", "/fork/"),
         ("Tools", "Readiness check, evidence tracker, renewals with a calendar file, and the agent-with-consent rules.", "/tools/"),
         ("Five designs", "Control room, Blueprint, Ledger, Field guide and Brief, with a screenshot chooser.", "/designs/"),
         ("The film", "About two minutes, made as code, with a premade AI voice, labelled.", "/studio/"),
         ("An admin section", "How it was made: the agents, the sources, the decisions and the costs.", "/admin/"),
         ("Design maturity", "A self-rating against design.b's M0 to M8 model, with the evidence.", "/design-maturity/")]
cards = "".join(f'<a class="card" href="{PRODUCT}{h}"><div class="src">Step {i}</div><h3>{E(t)}</h3><p>{E(d)}</p></a>' for i, (t, d, h) in enumerate(steps, 1))
write("index.html", "Agile Cell: UK Cyber Essentials",
      "The Agile Cell that built an independent, forkable, fractal tool for UK Cyber Essentials: who is in it, what it did, what it decided and what it cost.",
f"""<h1>An Agile Cell for UK Cyber Essentials</h1>
<p class="lede">Started on {E(agents['started'])} at Dinis Cruz's word: make Cyber Essentials scale, from one small organisation to a large company made of many small ones, as a spreadsheet-driven exercise that agents can help keep true. This site covers the cell's work. The product is at <a href="{PRODUCT}/">{PRODUCT.replace('https://', '')}</a>.</p>
<div class="grid" style="margin:18px 0">
<div class="card"><div class="src">Agents</div><div style="font-size:32px;font-weight:800">{len(agents['agents'])}</div><div class="src">one lead, {len(agents['agents']) - 1} sub-agents</div></div>
<div class="card"><div class="src">Decisions</div><div style="font-size:32px;font-weight:800">{len(decisions)}</div><div class="src">recorded with dates</div></div>
<div class="card"><div class="src">Paid calls</div><div style="font-size:32px;font-weight:800">US${total:.2f}</div><div class="src">{len(spend['calls'])} calls, each logged first</div></div>
<div class="card"><div class="src">Maturity</div><div style="font-size:24px;font-weight:800">{E(mat.get('placed_at', '').split(':')[0])}</div><div class="src">self-rated, design.b to review</div></div>
</div>
<h2>The nine things the cell was asked for</h2>
<div class="grid">{cards}</div>
<h2>The question that started it</h2>
<p>When a managed service provider says it is Cyber Essentials Plus certified, does the scope cover the estate it uses to serve its customers, or only its own staff devices? The cell's answer, with every source, is on the product's <a href="{PRODUCT}/scope/">scope page</a>, and the fractal model makes the gap visible: the <a href="{PRODUCT}/fractal/">certificate view and the estate view</a> of the same fictional MSP.</p>
""")

# --- plan
write("plan/index.html", "Plan", "The cell's plan, in the order Dinis set.", md_block((D / "plan.md").read_text()))

# --- agents
rows = "".join(f"<tr><td><b>{E(a['name'])}</b></td><td>{E(a['kind'])}</td><td>{E(a['role'])}</td><td>{'<a href=' + chr(34) + a['session'] + chr(34) + '>session</a>' if a.get('session') else ''}</td></tr>" for a in agents["agents"])
asked = "".join(f"<li><b>{E(a['name'])}</b>: {E(a['for'])} (<a href=\"{E(a['session'])}\">session</a>)</li>" for a in agents["asked"])
write("agents/index.html", "Agents", "Who is in the cell, what each agent did, and who the cell asked for help.",
      f"""<h1>Agents</h1><p class="lede">One lead session ran the work; the sub-agents ran inside it, as Dinis asked. Instructed by {E(agents['instructed_by'])}.</p>
<div class="tablewrap"><table><thead><tr><th>Agent</th><th>Kind</th><th>What it did</th><th>Link</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Asked of other agents</h2><ul>{asked}<li><b>design.b</b>: early review of the five designs (four notes, all done) and the maturity rating</li><li><b>elevenlabs.b</b>: the team's ElevenLabs ledger; quotes before any call</li><li><b>b.maestro</b>: holds a sealed copy of the vault key</li></ul>
<h2>Use the cell's work with your own AI</h2><p>See the product's <a href="{PRODUCT}/llms.txt">llms.txt</a> and <a href="{PRODUCT}/agents/">agents page</a>.</p>""")

# --- decisions
write("decisions/index.html", "Decisions", "Every decision the cell made, with its date and reason.",
      "<h1>Decisions</h1><ol>" + "".join(f"<li>{md(d)}</li>" for d in decisions) + "</ol>")

# --- costs
by = {}
for c in spend["calls"]:
    k = c["provider"]; by.setdefault(k, [0, 0.0]); by[k][0] += 1; by[k][1] += c.get("actual_usd") or 0
mx = max([v[1] for v in by.values()] or [1])
bars = "".join(f'<div style="margin:8px 0"><div class="src">{E(k)}: {n} calls, US${a:.3f}</div><div style="height:16px;border-radius:6px;background:var(--accent);width:{max(4, a / mx * 100):.0f}%"></div></div>' for k, (n, a) in by.items())
calls = "".join(f"<tr><td class='mono'>{E(c['when'][:16])}</td><td>{E(c['who'])}</td><td>{E(c['provider'])}</td><td>{E(c['purpose'])}</td><td>{'' if c.get('actual_usd') is None else 'US$%.4f' % c['actual_usd']}</td></tr>" for c in spend["calls"])
write("costs/index.html", "Costs", "Every paid call the cell made, logged before it was made.",
      f"""<h1>Costs</h1><p class="lede">US${total:.2f} in paid calls so far. Cap for images: US${spend['cap_usd']['openrouter']} on OpenRouter. ElevenLabs is a shared team account: quotes from elevenlabs.b before any call. Agent time is not priced here.</p>
<div class="card">{bars}</div>
<div class="tablewrap"><table><thead><tr><th>When (UTC)</th><th>Who</th><th>Provider</th><th>Purpose</th><th>Actual</th></tr></thead><tbody>{calls}</tbody></table></div>""")

# --- design rounds
lv = "".join(f"<tr><td><b>{E(l['level'])}</b> {E(l['name'])}</td><td>{E(l['met'])}</td><td>{E(l['evidence'])}</td></tr>" for l in mat.get("levels", []))
write("design/index.html", "Design rounds", "The five designs' brief, the early review by design.b, and the maturity self-rating.",
      f"""<h1>Design rounds</h1><p class="lede">Placed at <b>{E(mat.get('placed_at', ''))}</b>. {E(mat['status'])}. See the five live on the product: <a href="{PRODUCT}/designs/">all five, side by side</a>.</p>
<h2>Round 0: design.b's early review, 1 Dec 2026</h2><ol><li>Control room needs a designed light version: done.</li><li>Blueprint labels at 14 px or more on a phone: done (14 px at 390 px).</li><li>Field guide under 8,000 px on a phone: done (6,745 px).</li><li>Each design its own shape below the first screen: done.</li></ol>
<h2>Round 2: design.b, 2 Dec 2026, on d7f175d</h2><p>Rated <b>4 (M4)</b>: deliverable. All seven round 1 fixes confirmed; Ledger went from 0 to 3 personas who would show it to a friend, Brief from 3 to 4. Next: polish (code key first on Control room, phone tables, nav strip edge), and Dinis's yes for M5. Review: docs/reviews/cyber-essentials/2026-12-02-round-2.md (9931a91).</p>
<h2>Round 1: design.b with synthetic users, 1 Dec 2026, on a5a335c</h2><p>Rated <b>3 (M3)</b>. Every persona told the five designs apart; axe clean in 20 views; all under 8,000 px; the Blueprint's pause passes WCAG 2.2.2. Seven ranked fixes, all done in d7f175d: the two doors on every first screen; "keep a private copy" in place of "fork"; jargon keyed; Esc closes the chooser; unit counts that agree; keyboard-scrollable Ledger boxes; overclaiming softened. Review: design.b's docs/reviews/cyber-essentials/2026-12-01-round-1.md.</p>
<h2>Maturity, M0 to M8</h2><div class="tablewrap"><table><thead><tr><th>Level</th><th>Met</th><th>Evidence</th></tr></thead><tbody>{lv}</tbody></table></div>
<h2>The brief</h2>{md_block((D / 'design-brief.md').read_text(), 1)}""")

# --- film
write("film/index.html", "Film production", "How the explainer film was made as code: scenes, voice, render and approval.",
      f"""<h1>Film production</h1><p class="lede">One film so far: <i>Cyber Essentials, unit by unit</i>, about two minutes. Watch it on the product's <a href="{PRODUCT}/studio/">studio page</a>.</p>
<ol><li><b>Scenes as data</b>: scenes.json, one narration and on-screen text per scene, sources for every claim.</li>
<li><b>Voice</b>: ElevenLabs premade voice "Daniel - Steady Broadcaster", 7 takes, 1,241 credits (US$0.22), labelled "Voice made by AI".</li>
<li><b>Picture</b>: drawn on a canvas by film.js edition 1, no AI images.</li>
<li><b>Render</b>: tools/render_film.js draws each frame at a fixed time, and ffmpeg places each voice file at its scene's start. The result is a 1280x720 MP4 at 15 frames a second.</li>
<li><b>Manifest</b>: a SHA-256 of every file and one digest over them. A review signs that digest.</li>
<li><b>Status</b>: building, open for Dinis's guidance on the site. Nothing goes to an outside platform without his word.</li></ol>
<p class="src">The pattern is the Studio's video-as-code pipeline, as reused by the padel Studio (SovereignWebsite/Site__Sport__Padel docs/studio/video-as-code.md).</p>""")

# --- now
write("now/index.html", "Now", "What waits on Dinis, and what Dinis can do on the site.",
      "<h1>Now</h1><h2>Latest</h2><ul>" + "".join(f"<li>{md(n)}</li>" for n in recent) + "</ul><h2>What Dinis can do next</h2><ul>" + "".join(f"<li>{md(n)}</li>" for n in now) + "</ul>")

# --- board, from board.json
cols = {"todo": "To do", "doing": "Doing", "done": "Done"}
colhtml = "".join(f'<section class="card"><h2>{cols.get(c, c)} <span class="src">({sum(1 for k in board["cards"] if k["column"] == c)})</span></h2><ul>' + "".join(f'<li><b class="mono">{E(k["id"])}</b> {E(k["what"])}</li>' for k in board["cards"] if k["column"] == c) + "</ul></section>" for c in board["columns"])
write("board/index.html", "Board", "The cell's work, from board.json: to do, doing and done.",
      f"""<h1>Board</h1><p class="lede">Kept in <a href="https://github.com/SovereignWebsite/AgileCell__Security__Cyber-Essentials/blob/dev/board.json">board.json</a>; this page is generated from it.</p><div class="grid">{colhtml}</div>""")

# --- video
write("video/index.html", "Video", "The cell's films: versions, status and releases.",
      f"""<h1>Video</h1><p class="lede">Final versions are GitHub Releases of this repository (see RELEASES.md). Working media live in the cell's sgit vault.</p>
<div class="card"><h2>Cyber Essentials, unit by unit: v1</h2><p>About two minutes, made as code. Voice made by AI (ElevenLabs premade voice). Status: <b>building, open for Dinis's guidance</b>. Not yet released.</p>
<p>Watch the working copy on the product's <a href="{PRODUCT}/studio/">studio page</a>, and read how it was made on <a href="/film/">film production</a>.</p></div>""")

# --- seed pages
write("start/index.html", "Start here", "Where to start with the cell and its product, and how to give guidance.",
      f"""<h1>Start here</h1><div class="grid">
<a class="card" href="{PRODUCT}/fork/"><h2 class="ch">Use the product</h2><p>Fork the tool and start your own path to Cyber Essentials.</p></a>
<a class="card" href="/agents/"><h2 class="ch">Meet the cell</h2><p>The agents, and what each did.</p></a>
<a class="card" href="/now/"><h2 class="ch">What waits on Dinis</h2><p>The short list.</p></a></div>
<h2 id="guidance">Give guidance</h2><p>The shared, signed guidance box from b.feedback will sit here when it lands. Until then, tell the keeper agent in its session: <a href="https://claude.ai/code/session_01Kw9UwFHAPqhPxFKNShwLpz">b.cyber-essentials</a>.</p>""")
write("admin/index.html", "Admin", "How this site is made and kept.",
      f"""<h1>Admin</h1><p>This site is generated from the cell's <code>docs/</code> and <code>now.md</code> by <code>tools/build.py</code>, standard library only. Static files, no cookies, no tracking, no requests to other hosts on load.</p>
<ul><li><a href="/plan/">Plan</a>, <a href="/decisions/">decisions</a>, <a href="/costs/">costs</a>, <a href="/design/">design rounds</a>, <a href="/film/">film production</a>.</li>
<li>The product's own admin page: <a href="{PRODUCT}/admin/">{PRODUCT.replace('https://', '')}/admin/</a>.</li></ul>""")
(SITE / "llms.txt").write_text(f"""# Agile Cell: UK Cyber Essentials

> The cell of AI agents that built an independent, forkable tool for UK Cyber Essentials. Not the NCSC, not IASME, not a certification body.

- [The product]({PRODUCT}/): the standard as data, the fractal model and the tools
- [Product llms.txt]({PRODUCT}/llms.txt)
- [Agents]({HOST}/agents/), [Decisions]({HOST}/decisions/), [Costs]({HOST}/costs/), [Now]({HOST}/now/)
""")
(SITE / "CNAME").write_text(HOST.replace("https://", "") + "\n")
print("cell site built")
