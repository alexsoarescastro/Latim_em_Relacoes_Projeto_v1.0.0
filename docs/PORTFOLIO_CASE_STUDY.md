# Educational software case study

**Project:** Latim em relações  
**Project direction:** Alex Castro  
**Release:** 1.0.0, 2026-12-08  
**Domain:** educational software for Latin morphosyntax  
**Status:** working static prototype with reproducible build; evaluation incomplete

## Problem and intended users

Beginning university Latin students can recognize individual endings yet struggle
to determine how the words in a sentence depend on one another. A form such as
*puellae* is ambiguous without a construction; translating word by word can conceal
that ambiguity. Alex's study requests repeatedly focused on identifying the verbal
phrase first, assembling nominal phrases, explaining adjective agreement and
preserving tense during passive transformations.

The resulting product makes those operations visible. A learner reads a sentence,
attempts an analysis, opens the worked explanation and practices a related
distinction. Reference tables are available in the same document, reducing the
need to switch between files during revision.

## Contribution and collaboration

Alex established the learning needs, selected the curricular scope, supplied course
materials and requested increasingly explicit explanations. Those requirements
shaped the interaction model and the order of analysis. This evidence supports a
claim of project direction and learner-informed requirements; it does **not**
establish that Alex independently wrote all the software.

AI assistance was used to draft explanations, examples and implementation, and
to prepare this release's refactoring, tests and documentation. The historical
source lacks exact model-level generation records. This release documents that
gap instead of reconstructing a fictional experiment log.

## Engineering response

The application uses native HTML disclosure controls for worked examples, a
structured JSON question bank and a deterministic Python build. It embeds its
assets in one file so that learners can study without a network connection or API
key. Pure JavaScript functions separate search and scoring logic from DOM events.

The release includes a historical source archive, byte-level reproduction checks,
data validation, logic tests and optional real-browser scenarios. This makes the
project inspectable at three levels: instructional content, interaction behavior
and the process that produces the distributable file.

## A five-minute review path

1. Open `index.html` and find topic 1. Read the sentence with *leaena* and *lupum*;
   expand the analysis to see why word order does not decide the subject.
2. Search for `reddetis` and inspect the future/present distinction in topic 3.
3. Read topic 6's *Magistra discipulos laudavit* transformation. Notice that tense
   is preserved while the subject and participle agreement change.
4. In the practice section, answer a question, check it, change the choice and
   check again. Inspect the explanation and score behavior.
5. Run the reproducibility commands and inspect the model ledger and validation
   report. Review the distinction between deterministic software reproduction
   and unavailable historical AI generation metadata.

## Evidence available now

The repository contains 8 topics, 22 worked examples, 28 tables and 16 questions.
Eleven structural/build tests and eleven pure-logic tests passed locally. These
are engineering checks, not measurements of learning improvement. Browser
interaction scenarios are supplied, but their local execution and visual review
were blocked by environment restrictions and remain pending.

## Evaluation to conduct next

A future study could ask students to identify the verb, subject and complements
in parallel unseen sentences before and after using the guide. Record correctness
by syntactic operation, completion time and recurring misconceptions. A comparison
with an ordinary reference handout would help separate the effect of explanatory
sequencing from additional practice. This is a proposed design; no participants,
results or learning gains are claimed.

Before such a study, a Latin instructor should review the explanations and
adapted examples, and an accessibility evaluation should include keyboard,
screen-reader, mobile and print use. Content provenance should be refined at
example level where a legacy sentence was inherited from course notes.

## Why present this project

The project demonstrates how a specific learning difficulty can become concrete
software requirements, how a small system can remain inspectable and usable
offline, and how AI assistance can be disclosed without confusing generation
with verification. It is prepared for external academic or software review,
including a possible NYU portfolio audience. It makes no claim to satisfy a
particular admissions requirement, to have been reviewed by NYU, or to be an
institutional collaboration.
