# Site brief: Cyber Essentials, as data, for every unit

One page, written before the first real build (record 2026-11-24__block-03). design.b writes the design parts; security.b signs off the security part in the same checklist. The request's design_brief field links here.

Drafted by the designs sub-agent of the Cyber Essentials Agile Cell (lead: b.cyber-essentials), 1 December 2026.

## Who the site is for
Two readers: the owner or office manager of a small UK organisation who has heard of Cyber Essentials but not read the standard, and the consultant or assessor who helps many such organisations and knows the scheme well.

## The one action
Open your door: "We are doing it ourselves" (/fork/) or "I help many organisations" (/consultants/). On the first screen of every design is the independence notice, the start, agents and admin links, and the way to the doors; on design 1 the certificate and estate switch is the first thing to press.

## Five ideas from the owner's world
For each: its name, the one sentence saying what it is a metaphor for, and which of the owner's own facts it draws. Each rebuilds the page; five colour skins of one layout do not count (guidelines 2a).
1. **Control room** (dark first, live; a designed daylight version under prefers-color-scheme: light, with a dark console strip over a pale dotted floor and lit status tiles): the home page as a security operations status board, where each organisation is a board and each control a lamp; it draws the roll-up of both fictional examples (Harbour Lane, Keystone and its three clients) from their units.json files, a unit-by-control heat map, the controls each provider hands to others, the count of statuses the estate view changes, countdown clocks for every certificate in the examples, and an alert for each uncertified unit that feeds controls to clients.
2. **Blueprint**: the estate as a technical drawing, where the certificate's scope is a dashed boundary on a plan; it draws Keystone's corporate IT, uncertified delivery estate and three client environments, and Harbour Lane's shared IT platform, six units and separated guest Wi-Fi, from the same data, plus a schedule of the five controls with requirement counts and units still short.
3. **Ledger**: the exercise as the spreadsheet it really is, where units are rows, controls are columns and the roll-up is a formula; it draws every unit of both examples as sortable rows, a formula bar showing where each value comes from (held here or inherited from which unit), a roll-up sheet with a certificate or estate scenario cell, and requirements per control counted live from requirements.json.
4. **Field guide**: a friendly illustrated guide for a small business owner, where the five controls are five plain steps on a walk; it draws, under each step, how many of Harbour Lane's seven parts have that control done, a donut of all its checks, and a plain sentence on Keystone's uncovered delivery estate, with AI-made illustrations labelled as such.
5. **Brief** (plain, printable): a one-page briefing note, where the whole site is what you would hand someone before a meeting; it draws the five controls with requirement counts, CE, CE+ and 12-month validity, a table of both examples in the certificate and estate views, and the four questions to ask an MSP.

## Words and sources
Facts come only from what the site already holds: the NCSC Requirements for IT Infrastructure v3.3 (effective 27 April 2026, question set Danzell) in data/standard/requirements.json, the CE+ test specification v3.2 in ceplus.json, scope rules and the MSP reading in data/research/scoping.json (inference marked as inference), and the 12-month recertification rule from the cited IASME and NCSC sources. IASME-only points still marked "unverified" (remote or on-site testing, sampling method; the CE+ 90-day window is now cited from IASME's Knowledge Hub) are not stated on the home designs. Harbour Lane Studio Ltd and Keystone Managed IT Ltd are fictional and labelled so. No real person is named.

## Checklist (design and security together)
- [x] Static files only; no server, cookies or tracking
- [ ] CSP: every outside source named, and why (no outside source is loaded on page load; a CSP header of 'self' still to be set by the host)
- [x] No private person's details without consent
- [x] Share card 1200x630; /start/, /agents/, /admin/, llms.txt (all present; checked by tools/check.py)
- [x] axe clean, light and dark, in all five designs; under 8,000 px on a phone (checked at 390 and 1366 px, both schemes, also after the estate switch and with the chooser open; heights at 390 px, light: 6323, 5223, 4516, 6745, 4535; Blueprint drawings are laid out at their frame width so every SVG label renders at 14 px or more on a 390 px phone)
- [ ] The wayfinder (guidelines 2b): a first version on every inner page (breadcrumb, up, agent, connect); the seed component replaces it when it ships. The agent's area: waits for the live site.
- [ ] security.b: reviewed (date, commit)

## Cost
Designs sub-agent, first build: 6 image calls to OpenRouter (google/gemini-2.5-flash-image), US$0.23 in total, each logged in docs/spend.json before the call. Session cost of the agent itself not recorded here.
