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