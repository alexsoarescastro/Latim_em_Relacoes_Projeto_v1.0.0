# Validation report — release 1.0.0

Recorded on **2026-12-08**. Do not interpret planned or blocked checks as passes.

| Check | Observed result |
|---|---|
| Python structural/build tests | **11 passed** with Python 3.9.6 |
| JavaScript pure-logic tests | **11 passed** with Node.js 24.22.3 |
| JavaScript syntax checks | Passed for application and optional browser test files |
| Source-to-HTML equality | Passed; generated HTML equals committed artifact |
| Different working directory | Passed in a temporary output directory |
| Topic/question/table inventory | 8 topics, 22 worked examples, 28 tables, 16 questions |
| Full browser interaction suite | **Not run to completion**; matching bundled Chromium missing; local Chrome launch blocked |
| Visual desktop/mobile inspection | **Not completed**; browser tool blocked the local-file URL |
| GitHub-hosted workflow | Not yet run; repository has not been published by this task |
| Independent Latin expert review | Not established |
| Screen-reader audit / WCAG conformance | Not conducted / not claimed |
| Learning-outcome study | Not conducted |

## What passed tests establish

Python checks verify deterministic output, working-directory independence, unique
IDs, valid internal anchor targets, the current inventory, selected structural
accessibility features, absence of runtime external assets and personal filesystem
paths, question schema validation, escaping of quiz text, and failure on stale HTML.

JavaScript tests verify accent/case normalization (including a historical search
regression), matching against actual lesson text, unanswered-question behavior,
correct/incorrect answer comparison, dynamic totals, replacement of retry results,
and exactly one selectable keyed answer in each current question.

These tests do not simulate every browser event and do not prove the correctness
of all grammatical explanations. A key can be structurally valid but linguistically
wrong; expert review remains a separate task.

## Browser scenarios supplied for later execution

`tests/browser.cjs` tests actual page loading, the skip link, search, no-result state,
anchor navigation, all correct quiz choices, answer changes, reset, opening analyses,
print-state restoration, page overflow at 390px/1440px, no-JavaScript reading, script
errors and absence of HTTP runtime asset requests. It uses Playwright and Chromium.

The included optional GitHub workflow can run these scenarios after upload. A green
standard CI result covers the default structural and logic checks only. Preserve
that distinction when presenting the project to an external reviewer.

## Review still needed

Inspect long tables and print pages, use a screen reader and keyboard throughout,
check Safari/Firefox, and review the Latin explanations against their sources.
The first release does not include fabricated preview screenshots or benchmark
results in place of those checks.
