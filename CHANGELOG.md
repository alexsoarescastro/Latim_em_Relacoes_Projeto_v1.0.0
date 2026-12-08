# Changelog

## 1.0.0 — 2026-12-08

- Recovered the HTML generator and reconstructed its baseline output.
- Separated lessons, questions, references, template, styles and runtime behavior.
- Added a portable, standard-library Python builder and byte-equality checks.
- Corrected accent-insensitive search normalization from the legacy JavaScript.
- Invalidated stale quiz results when a learner changes a checked answer.
- Derived score totals from the question bank instead of a fixed runtime constant.
- Preserved filter and disclosure state around printing; added native no-JavaScript
  reading guidance, keyboard-focusable tables and reduced-motion styling.
- Added 11 Python tests, 11 JavaScript logic tests and optional browser scenarios.
- Documented AI assistance, missing historical model metadata, sources, licensing
  boundaries, validation limits and a proposed evaluation plan.
- Added English/Portuguese documentation and a reproducible distribution manifest.

This is the first packaged repository release, not a reconstruction of the full
historical development timeline. The inherited lesson inventory remains 8 topics,
22 worked examples, 28 tables and 16 questions.
