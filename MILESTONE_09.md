# Milestone 09 — Verified AI Engineering Execution and Cost Benchmarking

## Status

Partially implemented. Offline verification and safety controls are available. Live OpenAI authentication failed with HTTP 401, and a formatter is not installed; therefore no live-generated firmware outcome or full generated-code acceptance is claimed.

## Provider verification

- One minimal Responses API request with no repository context reached the endpoint and returned HTTP 401.
- No successful provider response, token count, or live cost was captured. Do not retry until the local API credential/project authorization is corrected.
- Offline tests cover response parsing, token extraction, rate-limit classification, timeout paths (inherited M07 tests), and provider failure reporting.

## Generated firmware verification

When API authentication is valid, the controlled one-call generation pipeline is:

```sh
.venv/bin/python scripts/caeea.py generate-firmware "Implement a non-blocking GPIO2 LED policy update"
```

It uses the OpenAI adapter, supplies budgeted hardware context, requests only a relative-path/source mapping plus citations and uncertainty notes, validates that response, then invokes the temporary-copy verifier below. Generated files are never written to the workspace. Its call count, provider token usage (when reported), and correction cycle count are included in output; there is no automatic correction loop and engineering acceptance remains pending.

Prepare a JSON object mapping only relative paths under `src/`, `include/`, or `test/` to source text, for example:

```json
{"src/main.cpp":"#include <Arduino.h>\nvoid setup() {}\nvoid loop() {}\n"}
```

Then run:

```sh
.venv/bin/python scripts/caeea.py verify-generated candidate.json --output /tmp/verification.json
```

The verifier caps input size and candidate size/count, rejects path traversal and project metadata changes, copies the reference project to a disposable temporary directory, and runs formatting check, cppcheck, host compile/test, and a fixed `nodemcuv2` PlatformIO build there. It never writes candidate files into the working tree. Current environment lacks `clang-format`, so format is `not-run` and complete verification remains inconclusive. A passing tool suite still leaves engineering acceptance pending human review; no physical validation is inferred.

A minimal hand-authored smoke candidate was run through the staged verifier: cppcheck, host test and firmware build passed; GPIO and knowledge citation checks passed; formatting was not-run. Result was `inconclusive`, `accepted: false`, and `original_project_modified: false`. This verifies the staging pipeline only; it is not an AI-generated engineering result.

GPIO screening rejects literal GPIO6-GPIO11 use and GPIO16 general interrupt use, and flags GPIO0/GPIO2/GPIO15 for human boot-state review. It cites the local board/GPIO/hardware constraint documents, but citation presence is not proof every generated technical claim is correct.

## Independent QA and benchmarks

- `core/engineering_qa.py` checks citation paths exist within the repo and computes requirement coverage only from passed validation records that explicitly name requirement IDs. It does not claim semantic truth from citations alone.
- `core/benchmarking.py` aggregates model calls, reported input/output tokens, estimated cost, measured cost, correction cycles and explicitly accepted outcomes. Unknown cost remains null. The `benchmark` CLI compares recorded single- and multi-specialist run arrays; it does not itself make provider calls.
- No accepted live outcomes exist yet, so cost per accepted outcome and model-tier comparison remain unavailable.

Example benchmark input:

```json
{
  "single_specialist": [{"response":{"provider":"openai","usage":{"provider_reported":true,"input_tokens":100,"output_tokens":20,"estimated_cost":0.01,"measured_cost":null}},"correction_cycles":0,"engineering_acceptance":"pending"}],
  "multi_specialist": []
}
```

```sh
.venv/bin/python scripts/caeea.py benchmark benchmark-runs.json
```

## Security boundaries

- Provider requests redact credential-like assignments and bearer/API-key patterns from task, context and prior input; `.env` files are omitted. Response content is redacted before report persistence.
- Retrieved documents are passed as untrusted data and cannot authorize tool execution.
- Model-generated commands are rejected. The fixed QA registry and staged verifier use hard-coded commands and do not accept executable arguments.
- Candidate path traversal, external paths, project config changes, oversized payloads and unauthorized working-tree writes are rejected or isolated.
- Destructive operations are not registered. Consequential hardware decisions remain behind human approval.

## Validation performed

- Offline M09 tests cover malicious/instruction-like context, secret redaction, command injection, candidate path/size restrictions, GPIO boot/flash rules, requirement coverage, citation paths, cost nullability, single/multi run deltas, and temporary-copy isolation.
- The checked-in reference project was previously verified with 63 passing host tests, cppcheck, and a successful PlatformIO build (RAM 28,104 / 81,920 bytes; flash 261,495 / 1,044,464 bytes). Those checks were run before the M09 candidate verifier and do not establish generated-code acceptance.

Remaining work: correct the API credential authorization, install/configure `clang-format`, run the new live generation command with an explicitly approved non-sensitive task, connect structured requirement IDs to generated-candidate validations, and independently review output plus linked evidence before marking any outcome accepted. Do not send the API key in chat; update the ignored local `.env` or use an authorized process secret.
