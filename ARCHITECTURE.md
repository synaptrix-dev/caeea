# CAEEA Architecture Baseline

Status: Milestone 01 foundation audit. This document separates implemented capabilities from the proposed foundation; it is not evidence that proposed components exist.

## 1. Purpose and scope

CAEEA (Cost-Aware Embedded Engineering Agent) is an evidence-driven framework for the embedded engineering lifecycle: requirements, architecture, component and MCU selection, circuit and PCB work, firmware, integration, testing, debugging, optimization and deployment.

The initial reference project is ESP8266 NodeMCU V3. The target is platform-independent enough to support different models, IDEs and MCU ecosystems without embedding one provider or environment in engineering logic.

## 2. Current implementation boundary

### Implemented/documented now

- A repository-local GitHub Copilot agent: `.github/agents/Embedded-Firmware-Engineer.agent.md`.
- Repository and global Engineering Project Standards instructions.
- An ESP8266 hardware knowledge base under `docs/Knowledge_Base/`.
- C1–C5 evidence classification and separation of chip, module, board and configuration facts.
- ESP8266 board/pin, boot, peripheral and hardware constraint records.
- Engineering review records for GPIO, digital input and UART behavior.
- VS Code MCP configuration for GitHub and Playwright integration.
- Initial architectural and roadmap notes under `architecture/`.

### Not established in the live working tree

- `platformio.ini`, firmware source, host test sources and PlatformIO test environments.
- Executable CAEEA core, orchestration engine or specialist modules.
- A model/provider abstraction implementation.
- Persistent project-state database or machine-readable decisions/validation records.
- An automatic task classifier, cost meter, context index or tool registry.
- A PCB, schematic, component-selection or requirements engine.

Some review documents mention prior GPIO, digital-input and UART source/build artifacts. Those artifacts are not present in the live working tree and must not be treated as currently available implementation. The review documents are evidence of prior work and the stated validation level, not proof of the current files.

## 3. Required separation

```mermaid
flowchart LR
    UI[Platform Adapter] --> CORE[Core Orchestrator]
    AI[AI Model Adapter] --> CORE
    CORE --> TASK[Task Classification and Workflow]
    TASK --> SPEC[Engineering Specialists]
    SPEC --> CTX[Context and Project State]
    SPEC --> KNOW[Hardware and Engineering Knowledge]
    SPEC --> TOOLS[Execution and Development Tools]
    TOOLS --> VAL[Validation and Quality Gates]
    VAL --> MEM[Persistent Project Records]
    CORE --> COST[Cost Measurement and Policies]
```

### Core orchestration

The core owns provider-neutral workflow state and invariants: task normalization, classification, workflow selection, specialist routing, context budgets, evidence requirements, quality gates and persistent project records. It must not depend on Copilot APIs or VS Code.

### Platform adapters

A platform adapter translates an IDE or CLI environment into core tool calls and presents core results. It owns editor session state, UI prompts and environment-specific tool discovery. Initial implementation: a GitHub Copilot/VS Code adapter. Future: CLI, web and other IDE adapters.

### AI/model adapters

A model adapter implements provider-neutral operations such as text generation and structured JSON output. It should expose capabilities and usage information available from the provider. Provider-specific prompts, secrets, token accounting and retry behavior stay in the adapter. The core must not claim automatic switching or exact billing if the provider exposes neither.

### Engineering specialists

Specialists are bounded engineering roles, not independent AI personalities. Recommended initial specialists: requirements/system architecture, hardware/component, schematic/PCB, firmware, integration, test/validation and optimization. Each specialist consumes a typed task and evidence context and produces typed artifacts and decisions.

### Context management

Context retrieval must combine task relevance with evidence class and scope. Retrieval should prefer project state, requirements, exact board profile, relevant datasheet sections and validation records. Raw document text and extracted PDFs are retrieval sources, not authority overrides.

### Hardware and engineering knowledge

Knowledge is versioned, source-traceable content with evidence metadata. Preserve the distinction between C1 physical test, C2 exact schematic, C3 official documentation, C4 configuration/build evidence and C5 assumptions. General hardware facts must not be conflated with board-level or part-level facts.

### Execution tools

Execution tools use a capability interface: read files, search, build, test, static analysis, upload or measurement. Tools must return structured outcomes and retain command/environment evidence. Physical upload and measurement tools cannot be assumed merely because a terminal or MCP server exists.

### Validation and quality assurance

Validation is an independent quality gate. It evaluates requirements coverage, build/test evidence, source review, static findings and physical validation status. A pass on one layer does not imply a pass at a higher layer.

### Cost measurement

Cost policy consumes provider-reported usage and local execution measures. Provider-neutral fields include model, task complexity, input/output quantities where available, wall time, tool calls and estimated cost. Exact monetary cost is unknown until pricing and provider usage are supplied.

### Persistent project records

Keep small, append-oriented Markdown or JSON records initially: decisions, project state, requirements with verification records, defects, validation runs and handovers. Avoid a database until structured querying or concurrent workflows justify it.

## 4. Copilot adapter responsibilities

Remain in the Copilot/VS Code layer:

- Loading repository-local agent and instruction files.
- Presenting VS Code actions and prompts.
- Mapping Copilot chat/agent tool availability to core tool capabilities.
- MCP discovery and environment-specific credential handling.
- Formatting results for Copilot users.
- Using repository instructions to reduce unsafe or out-of-scope actions.

Do not keep platform-independent classification rules, evidence semantics, task state or validation requirements solely in Copilot instruction text. Instruction files may encode user-facing defaults and enforce policies, but the core must own machine-readable policy data.

## 5. Task classification and orchestration

A task is normalized into: scope, target hardware, lifecycle phase, deliverables, constraints, evidence needs, estimated complexity and validation requirements.

Complexity:

- **L0:** lookup, explanation or non-modifying summary.
- **L1:** bounded file change or deterministic analysis with local validation.
- **L2:** multi-file implementation or cross-checking hardware and software evidence.
- **L3:** lifecycle-critical, high-risk or uncertain hardware work requiring staged execution and independent validation.

Routing starts with deterministic rules: lifecycle keyword, target evidence, touched components and validation dependencies. AI routing is advisory only. The core should escalate an ambiguous or safety-critical task instead of guessing.

## 6. Context selection policy

Select context in this order:

1. Active task and explicit requirements.
2. Current project state and decisions.
3. Relevant source/configuration/test files.
4. Matching hardware profile and pin/peripheral constraints.
5. Local evidence sources and revision-specific sections.
6. General engineering standards and architecture records.

Stop when the task can be executed without unresolved evidence. Do not include the entire knowledge base for routine edits. Prefer source identifiers and exact sections/printed pages over broad document dumps.

## 7. Hardware evidence lifecycle

Every hardware claim needs evidence metadata and must distinguish: chip capability, module pin availability, board exposure, fitted board circuit and runtime behavior.

An evidence record contains: claim, C level, source, revision/page or tool output, date, scope and known gaps. C1 is only valid for direct testing of the named board and behavior. C2 requires exact board revision and matching schematic. C3 requires authoritative chip/module documentation. C4 is build/configuration evidence. C5 is unresolved assumption and cannot be treated as approved design evidence.

## 8. Validation integration

Validation is a workflow gate with four levels:

- **Source review:** implementation and evidence traceability.
- **Automated software:** build, host/unit tests and static analysis.
- **Runtime system:** simulation, emulation or benchmark where available.
- **Physical hardware:** upload, measurement and external peer/signals.

The core records command, tool, environment, result and artifact hashes where practical. A workflow cannot label a result C1 unless the platform reports a direct hardware observation.

## 9. Practical initial implementation sequence

1. Restore and document a minimal ESP8266 repository baseline: source/config/tests only if they are intentionally selected for Milestone 02.
2. Add machine-readable project-state and validation schemas.
3. Add a deterministic task classifier and context selector.
4. Add provider-neutral model and tool interfaces.
5. Implement a VS Code/Copilot adapter against those interfaces.
6. Add one firmware specialist workflow for ESP8266 GPIO/validation.
7. Add cost accounting after provider usage fields are available.

No framework should be created until the state machine, evidence model and validation gates are represented in small tested modules.

## 10. Milestone 02 executable boundary

The following components are implemented and provider-independent:

- `core/task_classifier.py`: deterministic L0-L3, domain and R0-R3 classification.
- `core/context_selector.py`: metadata/tag-driven document selection and missing-document reporting.
- `core/validation_processor.py`: passed/failed/not-run/inconclusive normalization and V0-V3 separation.
- `core/project_state.py`: lightweight state merging for defects and validations.
- `core/record_validator.py`: standard-library JSON record/status/reference validation.
- `schemas/`: initial JSON schemas for requirements, evidence, decisions, validation and project state.
- `records/examples/`: traceable example records.
- `knowledge/context_manifest.json`: local context metadata.

No model provider, Copilot API, vector database, automatic model switching or autonomous multi-agent orchestration is implemented.

## 11. Milestone 03 runtime foundation

The Milestone 03 runtime adds:

- `scripts/caeea.py`: provider-independent CLI for classify, context, workflow and reference commands.
- `core/workflow_engine.py`: orchestrates classification, context selection, validation normalization and project-state updates.
- `core/report_validator.py`: verifies required report structure and prohibits V1/V2 results from becoming physical claims.
- `schemas/task_report.schema.json`: structured execution-report contract.
- `workflows/esp8266_gpio.json`: reference engineering workflow for GPIO planning.
- `records/examples/esp8266_gpio_validations.json`: source-review/build/physical-validation fixtures.

This runtime is not a model agent. It performs deterministic local workflow operations only. It does not provide or imply AI model routing.

## 12. Milestone 04 tool execution and evidence intake

Milestone 04 adds controlled local execution adapters:

- `core/execution_tools.py`: subprocess execution, exit-code capture, timeout handling, output capture and memory-report parsing.
- `core/hardware_intake.py`: pending human physical-validation records and explicit confirmation.
- CLI commands: `execute-build`, `execute-test`, `execute-static`, `physical-intake` and `physical-confirm`.
- Execution artifacts: `records/executions/`.
- PlatformIO is isolated in `.venv` with PlatformIO Core 6.2.0.

Execution records remain `V0` or `V1` unless a human-confirmed `V3` physical-intake record is supplied. Host tests and static analysis never imply hardware validation.

## 13. Milestone 05 reproducible ESP8266 reference

The M05 boundary is `reference/esp8266-gpio/`, not the historical firmware project. It contains:

- A valid `nodemcuv2` PlatformIO configuration.
- An active-low GPIO2/D4 LED application.
- A firmware-independent C++11 host test.
- Cppcheck-compatible C/C++ source.
- A valid build, negative invalid-board build and pending physical intake.

The generated M05 report is traceable to requirement, decision, implementation, build, host, static and physical-validation records.

## 14. Milestone 06 provider-neutral model and specialist foundation

Milestone 06 adds an optional provider-neutral orchestration layer:

- `core/model_provider.py` and mock provider
- `core/model_orchestrator.py` with L0-L3 reasoning policy
- `core/context_budget.py` for duplicate removal and context limits
- `core/specialist_contracts.py` and contract JSON
- `core/usage_records.py` for observable usage only

The existing deterministic workflow remains the default. AI output is advisory and cannot replace build, test or human physical validation.
