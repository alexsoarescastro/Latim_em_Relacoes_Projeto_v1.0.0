# Recovered historical source

`build.py` and `check.js` are preserved byte-for-byte from the existing HTML project.
Despite its name, **check.js is application code, not an automated test suite**.
The generator contains instructional content and requires an `outputs` directory.
It is retained for provenance; use `tools/build.py` for the maintained release.
Its final diagnostic f-string requires Python 3.12+. `tools/recover_legacy.py`
executes the verified content-generation portion and substitutes only the final
file-writing/diagnostic wrapper, so the reconstruction also works with Python 3.9.

The original generated HTML was absent from the available project folder. Its
baseline was reconstructed from the recovered generator on 2026-12-08. File hashes
are in `provenance/legacy.json`. The new release changes code organization,
search normalization, score invalidation, printing state and provenance notices.

These files do not contain API request logs, model identifiers or sampling settings.
They cannot establish which historical model generated each line. The historical
source's consultation date is a statement in that source, not an independently
verified browsing log. No historical commit timeline has been fabricated.
