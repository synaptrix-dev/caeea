# CAEEA

## Cost-Aware Embedded Engineering Agent

Architecture direction established
AI environment

Hybrid: GitHub Copilot initially → independent agent framework eventually.

### Engineering scope

Complete embedded product lifecycle: requirements, hardware architecture, component selection, circuit design, PCB, firmware, integration, testing, debugging, optimization and deployment.

### Primary objective

An evidence-driven engineering agent that minimizes unnecessary AI expenditure without compromising engineering quality

## Milestone 02 executable baseline

- Provider-independent core: `core/`
- Deterministic tests: `tests/test_m02_core.py`
- JSON schemas: `schemas/`
- Example engineering records: `records/examples/`
- Knowledge context manifest: `knowledge/context_manifest.json`
- Reconciled ESP8266 index: `docs/Knowledge_Base/DOCUMENT_INDEX_RECONCILED.md`

Run core tests with:

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_records.py
```

## Milestone 03 runtime

- CLI: `scripts/caeea.py`
- Workflow engine: `core/workflow_engine.py`
- Reference workflow: `workflows/esp8266_gpio.json`
- Structured report schema: `schemas/task_report.schema.json`

```sh
.venv/bin/python scripts/caeea.py classify "Implement ESP8266 GPIO pin configuration"
.venv/bin/python scripts/caeea.py context "Validate ESP8266 GPIO boot constraints"
.venv/bin/python scripts/caeea.py reference esp8266-gpio --output /tmp/esp8266-gpio-report.json
```

The reference workflow is a planning and evidence-traceability demonstration. It does not include the historical firmware project or claim physical hardware validation.

## Milestone 04 engineering execution

```sh
.venv/bin/python scripts/caeea.py execute-build --output records/executions/platformio-build.json
.venv/bin/python scripts/caeea.py execute-test --output records/executions/host-tests.json
.venv/bin/python scripts/caeea.py execute-static --path core --output records/executions/static-analysis.json
.venv/bin/python scripts/caeea.py physical-intake --board "ESP8266 LoLin V3" --procedure "Observe onboard LED" --expected "Active-low behavior" --output /tmp/physical.json
.venv/bin/python scripts/caeea.py physical-confirm /tmp/physical.json --confirmed-by "Engineer" --method "photo/video" --actual "Observed result" --outcome passed --evidence photo.jpg
```

Physical confirmation is manual and requires supporting evidence. Software build/test results never become physical hardware evidence.

## Milestone 05 reproducible ESP8266 project

```sh
.venv/bin/python scripts/caeea.py execute-build --project reference/esp8266-gpio --environment nodemcuv2 --output records/executions/esp8266-gpio-build.json
.venv/bin/python scripts/caeea.py execute-test --test-command .venv/bin/python scripts/run_reference_host_test.py --output records/executions/esp8266-gpio-host-test.json
.venv/bin/python scripts/caeea.py execute-static --path reference/esp8266-gpio --output records/executions/esp8266-gpio-static.json
.venv/bin/python scripts/caeea.py reference esp8266-m05 --output /tmp/caeea-m05-report.json
```

See `MILESTONE_05.md` for evidence boundaries and the intentional invalid-build case.

## Milestone 06 provider-neutral AI orchestration

```sh
.venv/bin/python scripts/caeea.py model-plan "Implement ESP8266 UART peripheral driver"
.venv/bin/python scripts/caeea.py model-run "Summarize GPIO constraints" --specialist firmware_engineer
.venv/bin/python scripts/caeea.py context-budget "Review ESP8266 GPIO hardware constraints" --max-chars 5000
.venv/bin/python scripts/caeea.py specialists firmware_engineer
```

The current provider is a deterministic mock. No Copilot API, exact credit accounting or automatic model switching is assumed.

## Milestone 07 specialist orchestration

The coordinator selects specialists from task classification and runs them sequentially in dependency order. It validates contract output fields and citations against submitted context, tracks decisions/conflicts, enforces a context character budget and marks consequential hardware recommendations as pending human approval. Requirement coverage is explicitly reported as unassessed unless structured requirement records are supplied.

The supported production adapter is the OpenAI Responses API. Install the CLI dependency with `.venv/bin/pip install -r requirements.txt`, copy `.env.example` to `.env`, and set `OPENAI_API_KEY` there. `OPENAI_MODEL` is optional and defaults to `gpt-4.1-mini`. The CLI loads the workspace-root `.env` without overriding variables already exported by the shell. `.env` is ignored by Git; keep its permissions private (for example, `chmod 600 .env`) and never paste credentials into source code, task text, records, or commits. Credentials are not stored in CAEEA reports. The API adapter captures provider-reported token counts; currency costs remain unknown rather than being inferred. OpenAI calls are opt-in; the mock remains the default.

```sh
.venv/bin/python scripts/caeea.py orchestrate "Review ESP8266 GPIO reference implementation and validation evidence" --provider mock --validations records/examples/esp8266_m05_validations.json --max-context-chars 12000
.venv/bin/python scripts/caeea.py orchestrate "Review ESP8266 GPIO hardware constraints" --provider openai --output /tmp/caeea-m07-report.json
```

The mock path validates routing and report shape, not engineering correctness. Live provider behavior requires an explicitly configured credential and network access. Human approval is required for R2/R3 hardware decisions; no model response constitutes physical validation.

See `MILESTONE_07.md` for implemented orchestration behavior, verification boundaries and the focused test command.

## Milestone 08 AI quality assurance

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/caeea.py qa-check host_test
.venv/bin/python scripts/caeea.py qa-check static_analysis
.venv/bin/python scripts/caeea.py qa-check firmware_build
```
## Milestone 09 verified execution

```sh
.venv/bin/python scripts/caeea.py generate-firmware "Implement a non-blocking GPIO2 LED policy update"
.venv/bin/python scripts/caeea.py verify-generated candidate.json --output /tmp/verification.json
.venv/bin/python scripts/caeea.py benchmark benchmark-runs.json
```

Generated firmware candidates are checked only in a temporary project copy. Missing format tooling, live provider authentication, requirement evidence, or human review prevents an accepted outcome. See `MILESTONE_09.md` for input format and current verification results.

AI outputs remain unverified until independent evidence is linked. The deterministic tool registry accepts fixed tool names only; model-generated shell commands are never executed. See `MILESTONE_08.md` for rubric, security, provider-usage and validation limitations.