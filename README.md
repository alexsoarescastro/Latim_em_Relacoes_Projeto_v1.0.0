# Latim em relações

**An offline educational web application for learning Latin through syntactic analysis.**

Developed from a Portuguese-speaking learner's questions, the guide helps users
move from a verb to its subject, complements and modifiers, then reconstruct the
meaning of a sentence. It combines worked examples, reference tables and
multiple-choice practice with explanatory feedback.

**Project direction:** Alex Castro. **Implementation and content drafting:**
AI-assisted, with roles and missing historical metadata disclosed below.
This is an educational software portfolio project, not a validated learning
intervention or an automatic Latin parser.

[Português](README.pt-BR.md) · [Portfolio case study](docs/PORTFOLIO_CASE_STUDY.md) ·
[Reproduce the build](docs/REPRODUCIBILITY.md) · [AI provenance](docs/AI_PROVENANCE.md) ·
[Validation report](docs/VALIDATION.md)

## Try it

Download this repository and **open `index.html` in a browser**. No installation,
account, API key or internet connection is needed to read and use the guide.
External reference links require internet only when followed. GitHub's file viewer
shows HTML source; use the downloaded file or publish with
[GitHub Pages](docs/PUBLISHING.md) to see the application.

The interface and learning content are in Brazilian Portuguese. Project
documentation is provided in English for external reviewers.

## What is implemented

| Capability | Implementation |
|---|---|
| Eight topical lessons | Cases, nominal syntax, verbs, complements, comparison, passive voice and pronouns |
| 22 worked examples | Collapsible analyses beginning with verbal structure |
| 28 reference tables | Frequent paradigms and constructions, not an exhaustive grammar |
| 16 practice questions | Immediate explanatory feedback, retries and reset |
| Search | Case- and accent-insensitive filtering of complete sections |
| Offline delivery | One generated HTML file with embedded CSS and JavaScript |
| Progressive enhancement | Reading, anchors and native disclosure elements work without JavaScript |
| Printing | Opens explanations and temporarily clears filtering, then restores state |

Answers remain in browser memory and disappear on reload. There is no analytics,
login, server, API integration or runtime language model. Answer keys are visible
in the HTML: the quiz is for practice, not secure assessment.

## Rebuild and check

Python 3.9+ is sufficient to rebuild; Node.js 20+ runs the independent logic tests.
Neither step installs dependencies or calls an AI service.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tests -p 'test_*.py' -v
node --test tests/logic.test.cjs
```

On Windows, use `py` instead of `python3` if that is your Python launcher.
The included HTML must match the source **byte for byte**. A separate optional
Playwright suite covers browser scenarios; its local execution is **pending**,
not counted among passed tests. See [validation](docs/VALIDATION.md).

## How the project is organized

```text
content/                 Editable lessons, question bank, navigation and references
src/                     Page template, styles, pure logic and browser interactions
tools/build.py           Dependency-free, deterministic HTML builder
tests/                   Structural tests, logic tests and optional browser scenarios
index.html               Complete generated application
archive/legacy/          Original generator and reconstructed historical baseline
provenance/              Model ledger, hashes and release metadata
docs/                    Design, evaluation plan, sources and reproduction instructions
.github/workflows/       Automated checks and an optional browser workflow
```

[Architecture and decisions](docs/ARCHITECTURE.md) explain why the application uses
static output instead of a framework, database or live LLM. See
[CONTRIBUTING.md](CONTRIBUTING.md) for changes to lessons and questions.

## Evidence and limits

The release passes **11 Python checks and 11 JavaScript logic checks**. These
establish source/output consistency and specific software behavior, not the
accuracy of every Latin statement. A full independent academic review, user study,
assistive-technology evaluation and cross-browser validation remain future work.

Historical exact model IDs, sampling settings and full request/response logs were
not retained in the recovered HTML source. The [model ledger](provenance/models.json)
marks those fields as unknown. The released software is reproducible from committed
source; the earlier AI conversations are not replayable experiments.

## Attribution and reuse

The topic sequence draws on João Batista Toledo Prado's *Língua Latina I —
Anotações de aula* (FCL/UNESP, 2007). Grammar references include Allen & Greenough
at Dickinson College and the Ohio State University Department of Classics.
[Source notes](docs/SOURCES.md) distinguish inherited course examples from
project-authored explanations. Original course PDFs, exam photographs and private
conversation transcripts are not distributed.

The implementation is offered under the [MIT license](LICENSE). That license does
not relicense third-party instructional material or grant reuse rights over the
entire educational text; see [NOTICE.md](NOTICE.md). This is an independent project,
with no claimed affiliation with or endorsement by NYU, UNESP or the cited institutions.
