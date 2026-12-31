# Milestone 07 — Specialist Orchestration and Controlled AI Execution

## Status

Implemented as a controlled orchestration foundation with deterministic mock and an opt-in OpenAI Responses API adapter. Live OpenAI execution is not claimed unless run with network access and a configured credential.

## Specialist coordination

- `core/specialist_coordinator.py` selects specialists from task classification and runs them in a deterministic dependency order.
- Firmware requires an accepted hardware recommendation; PCB requires hardware; integration requires hardware and firmware.
- Requests are checked against specialist contracts. Outputs must include the contract's fields and citations limited to submitted context paths.
- Context content is budgeted before submission. Deferred context is listed in the report.
- Conflicting overlapping recommendation fields are flagged for human resolution.
- Specialist request results and decision history are attached to the report and appended to project state.
- Hardware recommendations at R2/R3 are marked pending human approval. Model output never counts as physical validation.
- Requirement coverage remains explicitly `not_assessed` unless structured requirement records are provided.

## Model execution

- The core remains provider-neutral; `OpenAIResponsesProvider` implements the OpenAI Responses API in `core/model_provider.py` using the standard library.
- The CLI loads workspace-root `.env` with `python-dotenv`; `OPENAI_API_KEY` is read from the process environment and is not serialized. `OPENAI_MODEL` is optional and defaults to `gpt-4.1-mini`.
- `.env` is Git-ignored. Start from `.env.example`, set restrictive file permissions, and do not commit real credentials. Existing shell variables take precedence.
- Provider-reported input/output token usage is captured when available. Credit, estimated currency cost and measured currency cost remain unknown unless exposed by a provider.
- Timeouts are bounded. Retries are bounded to two retries by default and only occur for errors explicitly classified as retryable. Automatic model switching is disabled.

## Demonstration

```sh
.venv/bin/python scripts/caeea.py orchestrate "Review ESP8266 GPIO reference implementation and validation evidence" --provider mock --validations records/examples/esp8266_m05_validations.json --max-context-chars 12000
.venv/bin/python scripts/caeea.py orchestrate "Review ESP8266 GPIO hardware constraints" --provider openai --output /tmp/caeea-m07-report.json
.venv/bin/python -m unittest tests.test_m07_orchestration -v
```

The mock demonstration exercises routing, structured output validation and report traceability alongside the existing M05 build/host/static-analysis records. Those records include pending physical validation, so the resulting report remains blocked. The mock recommendation is not engineering authority, and no physical board test is inferred from software execution.