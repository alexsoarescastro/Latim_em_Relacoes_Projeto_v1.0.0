# Contributing

1. Edit `content/topics/*.html` for lessons, `content/questions.json` for practice,
   `content/references.json` for sources, or `src/` for presentation and behavior.
2. Keep question IDs stable; `answer` is a zero-based option index. Every question
   needs an explanation and a topic integer from 0 to 7.
3. Use ordinary text in question/reference JSON fields. The builder escapes it.
   Lesson fragments are trusted HTML and should be reviewed as code.
4. Explain substantive Latin corrections with a specific source and reasoning.
   Preserve the distinction between morphology, syntactic function and translation.
5. Rebuild and run the standard checks in the README. If inventory changes are
   intentional, update the inventory test and documentation together.
6. Run browser scenarios for interaction/layout changes and record the environment
   and result. Do not mark blocked checks as passed.
7. Document AI-assisted contributions, leaving unavailable model fields unknown.
8. Update `CHANGELOG.md`; refresh the release manifest after the final edits.

Keep third-party course PDFs, private student work, credentials and large generated
media out of this repository. Do not edit the historical archive to repair errors:
make corrections in the maintained content and record the difference.
