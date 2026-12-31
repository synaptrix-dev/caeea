# Milestone 10 — Live Engineering Validation and Acceptance

## Status

Local formatting and staged-safety evidence is available. Live provider verification remains blocked by the unresolved OpenAI authorization state. No live OpenAI request was made during M10 implementation.

## Local verification environment

- Project virtualenv: `.venv/bin/clang-format` version 19.1.7.
- Dependency pin: `clang-format>=18,<20` in `requirements.txt`.
- Configuration: `.clang-format` uses LLVM, 4-space indentation, C++ column limit 100, and no tabs.
- Reference formatting baseline was checked with `clang-format --dry-run --Werror -style=file`.
- The reference project currently reports violations in `reference/esp8266-gpio/src/main.cpp` and `include/led_policy.h`; the check is observable and non-zero. This is evidence of an unresolved formatting defect, not a formatting pass.
- M10 tests cover formatter installation, pass/failure behavior, temporary-directory cleanup, symlink ancestors, traversal rejection, and provider-preflight secret redaction.

## Live provider boundary

The credential variables are set locally, but the earlier live attempt returned HTTP 401. M10 does not retry provider calls until authorization is corrected outside the source tree. Run the redacted preflight only:

```sh
.venv/bin/python scripts/provider_preflight.py
```

This script reports key/model state and never prints credential values. Live verification and the existing `generate-firmware` command remain opt-in and should be run only after authorization is corrected.

## First live experiment

The first experiment remains intentionally narrow:

```sh
.venv/bin/python scripts/caeea.py generate-firmware \
  "Implement a non-blocking GPIO2 LED policy update"
```

The candidate must be staged in the temporary copy and evaluated for formatting, static analysis, host tests, firmware build, GPIO/boot constraints, requirement coverage and human approval. No live candidate or accepted outcome exists yet.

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

## Remaining live work

1. Correct the API key/project authorization outside source control.
2. Run `scripts/provider_preflight.py` and the minimal live provider check if authorization becomes valid.
3. Capture a successful provider response and reported usage once, not in a retry loop.
4. Run the narrow GPIO2 generation task.
5. Link passed candidate validation records to all applicable REQ-GPIO IDs.
6. Compare A/B/C with explicit call and cost records, accepting only an independently reviewed outcome.
