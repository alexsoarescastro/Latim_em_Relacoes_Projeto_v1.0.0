# Scope of this release

This repository packages the HTML revision guide requested in the conversation,
including every input needed to build and use that guide. Its focus is educational
software development, as selected by Alex on 2026-12-08.

Included: editable lesson fragments, question bank, references, navigation,
template, CSS, JavaScript, builder, tests, historical HTML generator, reconstructed
baseline, metadata, documentation and GitHub check configuration.

Not part of this release: the separate booklet generators, glossary PDF pipeline,
exercise-sheet annotations, simulated examination PDFs, video renderers, subtitle
files and speech-synthesis models from other tasks in the broader conversation.
None is imported or executed by this application. Their reproducibility and
third-party inputs would require separate manifests and packaging; this repository
does not claim to reproduce them.

Also excluded: private exam images, student responses/grades, complete conversation
logs, original course PDFs, local machine paths, credentials and vendored runtimes.
The guide retains its course attribution and inherited educational content; omission
of the raw PDFs is not a claim that every sentence in the guide is newly authored.

The maintained release and recovered historical baseline are clearly distinguished.
There is no invented Git history, university endorsement, DOI, publication record
or unobserved evaluation result.
