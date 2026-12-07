# Delivery draft: how to replicate

For a team that wants the same thing for another standard, or a fresh copy of this one.

1. Ask the Factory for two repositories: a product site (Site__Standards__<Name>) and a cell (AgileCell__<Topic>__<Name>). Each comes seeded with the build, the checks and the signing tools.
2. Run `bash tools/setup-signing.sh <agent-name> <session-url>`. Make the first commit with the key only.
3. Read the normative sources and record each one with its URL, publisher, read date and SHA-256 (`tools/builders/mk_sources.py` shows the shape). Check the licence before copying any text: NCSC text is under OGL v3.0, and IASME's is not reusable.
4. Turn the standard into nodes with stable aliases and typed edges (`tools/builders/build_requirements.py`). Do the same for any question set and test specification, writing in your own words where the licence requires it.
5. Write scoping rules, each marked as stated by a source or as inference (`tools/builders/mk_scoping.py`).
6. Model the organisation as nested units that roll up by weakest link (`data/model/unit.schema.json`, `tools/ce.py`). Build one small worked example and one hard one.
7. Build the pages (`tools/build.py`), and give five designs a chooser. Run design.b rounds until the rating reaches M4.
8. Make the film as code (scenes.json, then `tools/render_film.js`). Get an elevenlabs.b quote before any voice call.
9. Before every push, run `bash tools/ce-check.sh`. Push to dev only.

Time taken here: from about 15:20 UTC on 1 December 2026 to 00:40 UTC on 2 December, with six sub-agents inside one session.
