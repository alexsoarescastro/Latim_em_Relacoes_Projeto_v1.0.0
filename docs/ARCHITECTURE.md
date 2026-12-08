# Architecture and engineering decisions

## Build flow

```mermaid
flowchart LR
  A[Topic HTML fragments] --> B[Python standard-library builder]
  Q[Question bank and references: JSON] --> B
  S[Template, CSS, JavaScript] --> B
  B --> H[Self-contained index.html]
  H --> U[Offline browser]
  H --> P[Static hosting]
```

`tools/build.py` reads paths relative to its own location, validates the question
bank, escapes plain-text question/reference fields and inserts the topic fragments
into `src/template.html`. CSS and both JavaScript files are embedded. It writes
UTF-8 bytes with LF newlines; no time, random seed, environment path or network
response is inserted. The checked-in `index.html` is a convenience artifact, not
the editorial source.

Topic fragments are **trusted repository HTML**, not sanitized user input. The
application does not accept uploaded lessons or arbitrary remote content.
Adding such a feature would require a different trust model and sanitization.

## Decisions and tradeoffs

| Decision | Reason | Cost / limit |
|---|---|---|
| Static HTML and native browser controls | Immediate access, small deployment surface, offline reading | No account, synchronized progress or adaptive recommendations |
| Python standard library for the build | Easy inspection and no package installation | More hand-maintained rendering than a large content framework |
| Topic HTML + question JSON | Preserve rich explanations; validate structured assessment fields | Lesson HTML needs editorial care; not a general authoring CMS |
| Prewritten answer explanations | Stable, inspectable feedback | Cannot assess free-form translations |
| In-memory quiz state | No personal-data collection or storage | Refreshing loses progress |
| No live LLM | Stable content, no API cost, no answer drift while studying | Content updates require review and a rebuild |
| Embedded assets | A single shareable file | Larger repeated output than external shared assets on multi-page sites |

## Runtime responsibilities

- `src/logic.js`: accent normalization, answer comparison, score formatting.
- `src/app.js`: events, section filtering, disclosure state, print snapshot/restore,
  quiz feedback and optional navigation highlighting.
- `src/styles.css`: responsive layout, focus styling, horizontally scrollable
  tables, print rules and reduced-motion behavior.

Question IDs stay stable if questions are reordered. Scores are based on the
current checked answers; changing a radio choice invalidates that question's
previous score until it is checked again. Search caches normalized section text
on startup. Native anchor navigation clears the filter before following a link.

The optional `IntersectionObserver` only highlights navigation. If unavailable,
reading and practice still work. Without JavaScript, explanations remain available
through native `details/summary`; dynamic controls are hidden.

## Accessibility intent, not certification

The page includes a skip link, document language, main landmark, labeled search,
fieldsets/legends, live feedback, column headers, keyboard-focusable table regions
and visible focus states. Structural tests check selected properties. No WCAG
conformance, screen-reader coverage or successful visual audit is claimed.
