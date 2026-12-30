# Milestone 06 — Cost-Aware AI Orchestration and Specialist Architecture

## Status

Implemented with a deterministic mock provider. No production model provider or GitHub Copilot API is assumed.

## Provider-neutral model foundation

- `core/model_provider.py`: provider interface and mock provider.
- `core/model_orchestrator.py`: L0-L3 policy, provider timeout and failure handling.
- `schemas/model_request.schema.json`: structured model request.
- `schemas/model_response.schema.json`: structured model response and observable usage fields.

GitHub Copilot integration remains out of scope unless a supported general-purpose interface becomes available.

## Reasoning policy

- L0: deterministic tools or source review.
- L1: lightweight mock/light model tier.
- L2: standard model tier with independent review.
- L3: advanced model tier with independent review and human gate.
- R2/R3: verification remains independent of model output.
- Automatic model switching is disabled.

## Context management

- Existing task-specific context selector is preserved.
- `core/context_budget.py` estimates characters, rough tokens and duplicate items.
- `select_context_with_budget()` removes duplicate context and defers items beyond the configured character budget.
- Rough token estimates are labeled estimates, not provider token accounting.

## Specialists

Contracts exist for:

- system architect
- hardware engineer
- PCB engineer
- firmware engineer
- integration engineer
- test engineer
- optimization engineer

These are interfaces and coordination rules, not seven independent agents.

## Usage and cost

`core/usage_records.py` records only provider-exposed usage. The mock provider reports no tokens, credits or cost. No exact currency or credit value is fabricated.

Usage fields include:

- execution time
- input/output tokens when provider-reported
- credits/cost when provider-reported
- correction cycles
- accepted engineering outcome
- validation quality

## CLI

```sh
.venv/bin/python scripts/caeea.py model-plan "Implement ESP8266 UART peripheral driver"
.venv/bin/python scripts/caeea.py model-run "Summarize GPIO constraints" --specialist firmware_engineer
.venv/bin/python scripts/caeea.py context-budget "Review ESP8266 GPIO hardware constraints" --max-chars 5000
.venv/bin/python scripts/caeea.py specialists firmware_engineer
```

## Remaining limitations

- Mock provider output is not engineering authority.
- No production provider adapter is claimed.
- Automatic provider/model switching is disabled.
- Provider-reported token or credit usage depends on future provider support.
