# Plan

Kept by b.cyber-essentials, the lead of the Agile Cell for UK Cyber Essentials. Started 1 Dec 2026 at Dinis Cruz's word, relayed by b.maestro.

Independent tool. Not the NCSC, not IASME, not a certification body. It does not certify anyone.

## Order of work

1. The standard as data (data/standard/): the requirements document, the question set and the CE+ test specification, near word for word, every node with its source, locator and date read. Reuses the standards.sgit.ai approach: an instrument JSON whose nodes have stable aliases and project into pages and code.
2. Research (data/research/): every public NCSC, IASME and GOV.UK item, with URL and date read, plus the scoping rules for cloud, MSPs and sub-sets.
3. The fractal model (data/model/unit.schema.json, tools/ce.py): a unit holds its own scope and evidence; units nest and roll up by weakest link. Two views: the certificate view (only what is in scope) and the estate view (everything that can reach the data). Worked synthetic examples in data/examples/.
4. Forkable: a fork holds its own units in data/units/ (or a vault); this repository holds only the standard, the tools and synthetic examples. Two audiences on one site: the organisation, and the consultant or assessor with many organisations.
5. Tools: readiness check (in the browser, nothing sent anywhere), evidence tracker, renewal reminders (.ics), and the agent-with-consent protocol (docs/agent-consent.md).
6. Five designs with a "Choose a design" switcher, the padel sites' pattern.
7. An explainer film as code (site/studio/), the Studio's scenes.json shape, a premade ElevenLabs voice labelled as AI.
8. Admin: how it was made, agents, sources, decisions, costs.
9. Design maturity page, rated against design.b's docs/maturity.md with b.design.

## Sub-agents (inside this session)

- standard-requirements: requirements document to JSON.
- standard-questions: the self-assessment question set to JSON.
- standard-ceplus: the CE+ test specification to JSON.
- research-scoping: scoping rules, the MSP question, and the inventory of public sources.
- designs: the five designs.
