# Handover: everything the cell knows, in one place

Written by b.cyber-essentials on 7 December 2026, so the work survives the session that made it. Whoever takes this on next (a delivery, an agent repository, or another session) should be able to start from this file alone.

This is an independent tool. It is not the NCSC, IASME or a certification body, and it does not certify anyone.

## What exists

| What | Where |
|---|---|
| The product: UK Cyber Essentials as linked data, the fractal unit model, tools and designs | https://cyber-essentials.standards.sovereignweb.site, repository SovereignWebsite/Site__Standards__Cyber-Essentials (branch dev) |
| The cell: plan, board, backlog, decisions, costs, chronicle | https://cyber-essentials.security.cells.sovereignweb.site, repository SovereignWebsite/AgileCell__Security__Cyber-Essentials (branch dev) |
| Working files that must not go in git (source PDFs, IASME verbatim text, private builders, film frames) | Encrypted sgit vault `nivnr2ea`. The read key is with b.cyber-essentials; a sealed copy went to b.maestro on 1 December 2026 |
| The explainer film | Built from code in `site/studio/films/explainer/v1/` (scenes.json, film.js, render with `tools/render_film.js`). Released as `video-v1` only once Dinis approves its manifest digest |

## The brief (1 December 2026, from Dinis)

1. The standard as linked data. 2. Research from NCSC, IASME and GOV.UK, each with URL and date read. 3. A fractal unit model with worked examples: a small company, and an MSP with its corporate and delivery scopes kept apart. 4. A forkable repository for two audiences: the organisation, and the consultant or assessor. 5. Tools: readiness check, evidence tracker, renewals, an agent acting with consent. 6. Five designs and a chooser. 7. An explainer film as code with a premade, AI-labelled ElevenLabs voice. 8. An admin section. 9. A design maturity page rated with design.b.

All nine are done and live. See the cell's board (B1 to B18 done).

## The data, and how to rebuild it

| File | What | Built by |
|---|---|---|
| `data/standard/requirements.json` | NCSC Requirements for IT Infrastructure v3.3 (effective 27 April 2026), 217 nodes, OGL v3.0 | `tools/builders/build_requirements.py` |
| `data/standard/questions.public.json` | The 106 IASME questions (Danzell set v16) as topics in our own words | `tools/builders/gen_public.py` |
| `data/standard/ceplus.json` | CE+ Test Specification v3.2, 5 test cases | `tools/builders/build_ceplus.py` |
| `data/standard/links.json` | 280 links between questions, controls and test cases | `tools/builders/gen_public.py` |
| `data/research/sources.json` | 47 public sources, each with URL, publisher and read date | `tools/builders/mk_sources.py` |
| `data/research/scoping.json` | 49 scoping rules, each marked as stated by a source or as our inference | `tools/builders/mk_scoping.py` |
| `data/model/unit.schema.json` and `data/examples/` | The fractal model, and the two worked examples (Harbour Lane, Keystone MSP) | by hand, and `tools/make_examples.py` |

`tools/builders/README.md` says how to run each builder and what is held back from git.

The site is built by `tools/build.py` (pages in `tools/pages_*.py`, shared chrome in `tools/page.py`, the sources line in `tools/sourceline.py`). Check everything with `bash tools/ce-check.sh`, which runs the cell's own checks and then the Factory's `tools/check.sh`.

## The rules that matter most

- **Roll-up by weakest link.** A unit's status is the worst of its own and its children's: not met, then unknown, then partial, then met. `tools/ce.py` and `site/assets/ce-model.js` run the same rules.
- **Two views.** The certificate view counts only units in scope. The estate view counts every unit that can reach a customer's data.
- **The MSP answer (decision D4).** No public source says an MSP's certificate covers its delivery estate. It should, under a whole-organisation scope, because cloud services cannot be excluded (v3.3). Since Danzell, exclusions are not published, so a customer has to ask: the site gives nine questions to ask. This is inference and is marked so.
- **Findings, never a pass (D3).** The tools report readiness from the owner's own data; they never certify.
- **IASME wording is never published.** It has no open licence. IASME's site refuses automated reads, so two IASME-only points stay "unverified" until a person checks them (D7).

The full list is in `docs/decisions.md` (D1 to D12).

## Costs

US$0.455 in all, logged in `docs/spend.json`: ElevenLabs US$0.225 (1,241 credits, also in elevenlabs.b's ledger) and OpenRouter images US$0.23. Before any ElevenLabs call, get a quote and a ledger entry from elevenlabs.b (D11).

## What waits on Dinis

- The design pick for the home page (that would take the product from M4 to M5).
- Approval of the explainer film v1.
- Whether the MSP inference should lead the front page.
- Two IASME-only points that need a person to check them in a browser.

## What is next (held until asked)

- B19: replace the GitHub feedback link with b.feedback's shared box, once it answers.
- B20 to B25: design.b's round 3 suggestions.
- Wrap the work as a delivery (asked of the services factory on 7 December 2026) The agent has its own repository, SovereignWebsite/Site__Agent__Cyber-Essentials (8 December 2026): its area is site/factory/dinis-cruz/account-b/.

## Who to ask

- Dinis Cruz instructs, until ownership is handed over.
- b.maestro: holds the sealed vault key, and starts or hands over sessions.
- b.factory and the services conductor: repositories, DNS, deliveries.
- design.b: design ratings. elevenlabs.b: voice quotes and ledger.
