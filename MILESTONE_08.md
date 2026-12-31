# Milestone 08 — AI Engineering Quality Assurance and Provider Verification

## Implemented controls

- Specialist output quality has machine-checkable contract, citation, uncertainty, physical-claim, and tool-request checks. Each specialist also has a domain-specific review rubric in `core/specialist_quality.py`.
- Quality scores describe structural checks only. They are not engineering acceptance. Coordinator outputs remain `unverified` and `pending_independent_verification`; no generated recommendation can receive accepted status from schema validity alone.
- Provider input treats retrieved material as untrusted data and instructs the model not to follow embedded instructions. `.env` files are omitted, credential-like values are redacted from context/task/prior inputs, and response content is scrubbed before it can enter reports.
- Raw model command/tool requests are rejected. The separate deterministic tool registry accepts only fixed tool names and empty argument objects; it exposes host tests, reference-project static analysis, and a fixed PlatformIO build target.
- OpenAI response usage fields are captured where available. Rate-limit failures are classified retryable and bounded by the existing orchestrator retry policy. Estimated and measured cost fields stay distinct; currency amounts are not invented.

## Verification results

- Offline provider adapter tests cover structured output parsing, reported token extraction, rate-limit classification, credential redaction and injected context handling.
- A minimal live OpenAI request was attempted with no repository context. The endpoint returned HTTP 401; no successful response or provider token usage was obtained. Correct the local credential/authorization before retrying. The secret was not printed or changed.
- The registered host test suite passed: 63 tests.
- Cppcheck passed on the checked-in ESP8266 reference project.
- The fixed `nodemcuv2` PlatformIO reference build passed: RAM 28,104 / 81,920 bytes (34.3%), flash 261,495 / 1,044,464 bytes (25.0%). This was a build only, not a hardware upload or test. PlatformIO emitted two upstream Python `SyntaxWarning`s for invalid `\\s` escapes.

## Verification commands

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/caeea.py qa-check host_test
.venv/bin/python scripts/caeea.py qa-check static_analysis
.venv/bin/python scripts/caeea.py qa-check firmware_build
```

The fixed tools verify the checked-in reference project and repository tests, not arbitrary model-generated code. Generated source is not applied or executed automatically. A successful live provider check only verifies API connectivity and response parsing, not engineering quality. Physical validation and consequential hardware approval remain human-controlled.

## Quality limitations

- Rubric items requiring semantic review are surfaced for human review; the numeric score covers only deterministic structural/security criteria.
- Requirement traceability is not marked covered unless structured requirements and matching independent test evidence are supplied.
- Provider list-price estimates are not calculated. Measured currency cost remains unavailable unless the provider reports it.
- Token/cost benchmarking and correction-cycle quality comparisons remain incomplete because live authentication failed. Compare model tiers/providers only with explicit user approval because live calls can incur charges. Do not retain prompts or outputs containing sensitive project data in benchmark artifacts.
