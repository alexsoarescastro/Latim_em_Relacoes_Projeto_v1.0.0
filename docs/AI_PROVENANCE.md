# AI assistance and model provenance

## What can be established

This project emerged from an AI-assisted conversation about Latin learning.
The recovered generator contains content and presentation code, but **no API
requests, backend model IDs, sampling configuration, token usage or immutable
model snapshots**. Application/interface names are not sufficient to infer those
fields. They are recorded as `null` or `unknown`, never guessed.

The current release was prepared in Codex. The assistant environment describes
the assistant as GPT-6-based; an exact API model identifier, build/snapshot and
sampling settings are not exposed in the available record. This is an environment
declaration, not an independently verified per-request API log.

See [models.json](../provenance/models.json) for the machine-readable ledger.
No runtime model, fine-tuning dataset, retrieval service, model weights or API key
is needed to execute or rebuild the HTML application.

## Roles

| Contribution | Evidence / attribution |
|---|---|
| Learning needs, course scope, requested syntax-first method | Alex Castro's requests in the working conversation |
| Course sequence and some examples | Supplied Latin I materials; see sources and notice |
| Draft explanations and implementation | AI-assisted working process; full historical generation logs unavailable |
| Release refactoring, tests and documentation | AI-assisted Codex work directed by Alex's request |
| Independent subject-expert validation | Not established |
| Measured learning impact | Not conducted |

No claim is made that AI generated error-free Latin or that software tests replace
expert review. The release should not be presented as entirely hand-coded by Alex.

## Prompt provenance

The [prompt record](../provenance/prompts.md) preserves selected **user requirements**
visible in the conversation and identifies reconstructed summaries separately.
It is not a complete transcript and does not expose private exam photographs or
grades. Historical system/developer instructions, intermediate model outputs and
tool traces are not reconstructed as if they were available experiment artifacts.

For a future AI-assisted change, use the blank record template in
`provenance/future-generation-record.template.json`. Record the exact model ID
returned by the service, prompt and output files, generation time, parameters,
tool versions, changed files, reviewer and validation. Leave unavailable fields
unknown. Do not publish secrets or credentials.

## What “reproducible” means here

**Supported:** rebuild the released page from the supplied source without a model;
obtain identical HTML bytes; run the included checks; inspect editorial input and
answer keys; reconstruct the archived legacy generator's output.

**Not supported:** replay every earlier conversation to recover the same prose or
code; identify all historical model versions from source alone; reproduce a
learning-effect experiment that was never performed. Generated screenshots and
browser rendering can also differ by browser, operating system and fonts.

This ledger is exhaustive about the known AI stages of the **HTML project** and
explicit about gaps. Other PDFs, video lessons and audio synthesis in the wider
course conversation are separate artifacts and are not dependencies of this release.
