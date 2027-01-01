# Milestone 10 — Live Engineering Validation and Acceptance

## Status

Local formatting and staged-safety evidence is available. Live provider verification remains blocked by the unresolved OpenAI authorization state. No live OpenAI request was made during M10 implementation.

## Local verification environment

- Project virtualenv: `.venv/bin/clang-format` version 19.1.7.
- Dependency pin: `clang-format>=18,<20` in `requirements.txt`.
- Configuration: `.clang-format` uses LLVM, 4-space indentation, C++ column limit 100, and no tabs.
- Reference formatting baseline was checked with `clang-format --dry-run --Werror -style=file`.
- The two previously failing reference files were formatted and now pass `clang-format --dry-run --Werror -style=file`. The pass is observable and exit code 0.
- M10 tests cover formatter installation, reference pass behavior, malformed-candidate failure behavior, temporary-directory cleanup, symlink ancestors, traversal rejection, and provider-preflight secret redaction.

## Live provider boundary

The OpenAI SDK model-catalog request succeeded and returned 95 accessible models, confirming key authentication for that endpoint. The first Responses API generation request then returned `insufficient_quota` (HTTP 429); this is a non-retryable quota/billing condition, not an invalid-key diagnosis. No generated candidate or provider usage was returned. The request was made once with automatic retries disabled. The full sanitized report is at `/tmp/caeea-m10-gpio2-live-report.json`.

Do not make another model call until the API project has available quota/billing. The redacted preflight does not test quota:

```sh
.venv/bin/python scripts/provider_preflight.py
```

This script reports key/model state and never prints credential values. Re-run generation only after quota/billing is corrected.

## First live experiment

The first experiment remains intentionally narrow:

```sh
.venv/bin/python scripts/caeea.py generate-firmware \
  "Implement a non-blocking GPIO2 LED policy update"
```

The candidate must be staged in the temporary copy and evaluated for formatting, static analysis, host tests, firmware build, GPIO/boot constraints, requirement coverage and human approval. The first attempt was rejected before content generation because of `insufficient_quota`; no live candidate or accepted outcome exists yet.

## Requirement linkage

Five approved-to-draft requirements were added to `records/examples/m10_gpio_requirement_001.json` through `m10_gpio_requirement_005.json`:

- `REQ-GPIO-001`: GPIO2 LED policy implementation
- `REQ-GPIO-002`: non-blocking execution behavior
- `REQ-GPIO-003`: active-low output handling
- `REQ-GPIO-004`: no flash-pin use
- `REQ-GPIO-005`: boot-state assumptions

Their pending validation envelope is in `records/examples/m10_gpio_validations.json`. Physical validation is not-run and remains human-controlled.

## Cost benchmark configurations

- A: `firmware_engineer` only
- B: `hardware_engineer` + `firmware_engineer`
- C: hardware + firmware + independent `test_engineer`

`core/m10_benchmark.py` defines these configurations and records calls, provider-reported token fields, correction cycles, verification results, accepted outcomes, and unknown measured/estimated costs without inventing values.

## Local evidence completed

- Reference host test passed.
- Reference `nodemcuv2` PlatformIO build passed: RAM 28,104 / 81,920 bytes (34.3%), flash 261,495 / 1,044,464 bytes (25.0%).
- Reference formatting dry-run passed after remediation.
- Physical GPIO behavior remains unverified until actual hardware testing.

## Remaining live work

1. Enable API billing or restore quota for the project associated with the key; do not rotate a valid key solely because of `insufficient_quota`.
2. After quota is available, make one minimal Responses API request and capture provider-reported usage.
3. Run the narrow GPIO2 generation task once.
5. Link passed candidate validation records to all applicable REQ-GPIO IDs.
6. Compare A/B/C with explicit call and cost records, accepting only an independently reviewed outcome.
