# CAEEA Implementation Roadmap

## Baseline status

Milestone 01 has audited the repository and established architectural policies. It did not add firmware or runtime framework code.

### Existing capabilities

- GitHub Copilot firmware agent and Engineering Project Standards instructions.
- ESP8266 board, GPIO, peripheral, constraint and document-index knowledge.
- C1–C5 evidence classifications and detailed physical/build/source distinctions.
- Prior engineering review records for GPIO, digital input and UART.
- Initial architectural proposal and target structure notes.
- VS Code MCP configuration entries for GitHub and Playwright.

### Missing capabilities

- Live firmware/source/build/test files and reproducible build baseline.
- Provider-neutral core orchestration and typed specialist contracts.
- Machine-readable project state, requirements and validation records.
- Context index and deterministic retrieval.
- Model/provider adapters and tool registry.
- Cost measurement and provider usage ingestion.
- Independent build/test validation automation.
- PCB, circuit/component, integration and lifecycle specialist workflows.

### Known historical evidence

The GPIO/digital-input/UART reviews document prior source and validation. They are not proof that those source files currently exist or that builds remain reproducible. Only verified live repository content and newly executed tests may be claimed in future status records.

## Phase 0 — Repository baseline and cleanup

**Purpose:** establish an intentional working tree before implementation.

**Work:**

- Decide whether `Knowledge_Base/` remains under `docs/Knowledge_Base/`; preserve Git move history and update stale links.
- Restore or intentionally document the absence of firmware/config/test files.
- Reconcile global and repository Copilot instruction copies; keep only one authoritative source of shared standards.
- Add or update root README and repository inventory.
- Preserve existing untracked architecture proposals and existing user changes.

**Dependencies:** repository owner decision on move, source recovery where applicable.

**Acceptance:**

- Git working-tree state is explainable and intentional.
- README and instruction paths resolve.
- Live source/config/test inventory is recorded in `PROJECT_STATE.md`.
- No existing working firmware is modified or overwritten.

## Phase 1 — Evidence and state foundation

**Purpose:** create machine-readable engineering state without heavy infrastructure.

**Work:**

- Define small JSON/Markdown schemas for requirements, decisions, evidence, defects and validation runs.
- Add ESP8266 project-state data derived from the existing knowledge base.
- Implement a repository scanner that inventories requirements, sources and validation records.
- Define task and evidence data types in a small core package.

**Dependencies:** stable repository paths and evidence scheme.

**Acceptance:**

- Every hardware fact in a sample task can carry C1–C5 metadata and source.
- Every validation record names V0–V3 level and artifact/result.
- Unit tests cover record parsing and evidence scope.

## Phase 2 — Deterministic task engine

**Purpose:** classify and route work before model invocation.

**Work:**

- Implement L0–L3 task classification using explicit rules.
- Implement R0–R3 engineering risk classification.
- Implement workflow definitions and specialist selection.
- Add quality gates and escalation for missing requirements/evidence.
- Add a provider-neutral task/state interface.

**Dependencies:** project-state/evidence schemas.

**Acceptance:**

- Representative lookup, firmware, cross-cutting and hardware-risk tasks produce stable classifications and routes.
- Unsafe/high-consequence tasks stop or require review instead of guessing.
- Host tests cover routing and escalation.

## Phase 3 — Context and knowledge intelligence

**Purpose:** reduce context while preserving traceability.

**Work:**

- Build a lightweight local index for project files and knowledge documents.
- Support exact document/page/source filtering.
- Implement task-specific context ranking with evidence and scope metadata.
- Record the selected context and any excluded high-risk information.

**Dependencies:** deterministic task engine and stable knowledge location.

**Acceptance:**

- Sample tasks retrieve relevant files and evidence without whole-repository context.
- A board-specific task retrieves board/pin constraints before peripheral implementation.
- Context selection output is reproducible and testable.

## Phase 4 — Adapter and specialist baseline

**Purpose:** integrate the current environment and one real engineering workflow.

**Work:**

- Add provider-neutral model and tool interfaces.
- Add a VS Code/Copilot adapter.
- Add a firmware specialist workflow for ESP8266 GPIO as the reference implementation.
- Keep an independent local execution adapter for build/test commands.

**Dependencies:** provider/tool capability discovery, existing source baseline.

**Acceptance:**

- Core logic executes in tests without Copilot or VS Code.
- Copilot adapter only translates platform operations.
- ESP8266 GPIO task retrieves evidence, executes validation and returns accurate V0/V1/V3 status.

## Phase 5 — Validation and cost observability

**Purpose:** integrate quality gates and transparent cost measurement.

**Work:**

- Add build/test result parsers and validation artifacts.
- Add memory report and warning tracking.
- Add provider-usage fields if the provider/model adapter exposes them.
- Add local wall-time/tool-call records.
- Add cost uncertainty reporting; do not infer hidden billing.

**Dependencies:** adapter interfaces and provider usage support.

**Acceptance:**

- One end-to-end task has source, build/test and cost records where available.
- Missing provider usage is marked unknown, not zero or estimated as exact currency.
- Validation cannot promote source/build evidence to physical evidence.

## Phase 6 — Lifecycle expansion

**Purpose:** extend from ESP8266 firmware to the complete engineering lifecycle.

**Work:**

- Add requirements/system architecture specialist.
- Add hardware/component and schematic/PCB specialist boundaries.
- Add integration, test and optimization specialists.
- Add external design-tool adapters only for tools with confirmed capabilities.
- Add EDA/PCB import/export and BOM workflows only after evidence formats are defined.

**Dependencies:** stable core/state schemas and at least one proven specialist workflow.

**Acceptance:**

- A single project can carry requirements through firmware and validation records.
- Specialist outputs are typed, traceable and reviewed.
- EDA/manufacturer integrations remain optional adapters.

## Phase 7 — Independent runtime and benchmarks

**Purpose:** prove platform/model independence.

**Work:**

- Add a CLI/runtime entry point.
- Add at least one second model adapter when supported by provider APIs and credentials.
- Add benchmark tasks with engineering quality, cost and context measurements.
- Compare against the original Copilot workflow only using reproducible tasks.

**Dependencies:** stable core contracts and usage data from providers.

**Acceptance:**

- Core tasks run outside VS Code/Copilot.
- Results are comparable for quality and validation, not just model output.
- Unsupported integrations and exact cost remain explicitly unavailable.

## Risks and limitations

- GitHub Copilot capabilities and MCP tools may vary by environment and authorization.
- Provider APIs do not necessarily expose exact credit, hidden context or internal routing cost.
- A successful build or host test cannot prove board behavior.
- Physical upload, measurement and external signal testing require human/hardware access.
- EDA/PCB, manufacturing and component distributor APIs may be unavailable or changing.
- Board identity and component data may remain C5 until exact inspection/schematics are provided.
- A large multi-agent framework would add cost and coordination risk before state and validation foundations exist.

## Milestone 02 status

Completed:

- Repository and Git history audited.
- Knowledge-base live index reconciled and historical duplication flagged.
- Missing firmware artifacts documented; no blind restoration performed.
- JSON schemas and example records created.
- Deterministic core implemented and tested.
- 11 core tests pass; six example records pass validation.
- PlatformIO startup failure documented; no firmware build or physical claim made.

## Milestone 03 status

Completed:

- Deterministic CLI entry point.
- Workflow orchestration across classification, context, validation and project state.
- Structured JSON task-execution reports.
- Independent ESP8266 GPIO reference workflow.
- Explicit build and physical-validation separation.
- CLI and integration tests.

## Recommended Milestone 03

**Milestone 03 — Restored ESP8266 reference implementation and first executable workflow.**

1. Restore the firmware source/configuration only from an identifiable trustworthy source, or create a minimal new baseline explicitly approved by the project owner.
2. Repair or isolate the local PlatformIO toolchain compatibility issue.
3. Add host tests and one PlatformIO environment for a GPIO reference task.
4. Run and record actual build/test outputs, tool versions and RAM/Flash results.
5. Promote the core into a small CLI entry point for classification, context, validation and state operations.
6. Add a fixture for a real software build result and an explicit physical-validation not-run record.

## Milestone 04 status

Completed:

- Isolated PlatformIO installation in `.venv`.
- Controlled build, host-test and static-analysis execution adapters.
- Compiler/test/static output capture and exit-code records.
- Human-controlled physical-validation intake and confirmation.
- Workflow integration for software and physical validation records.
- Failure-path and integration tests.

## Recommended Milestone 05

**Milestone 05 — A reproducible ESP8266 execution baseline.**

1. Restore or create one intentionally approved ESP8266 PlatformIO project.
2. Run real host/build/static validation through the Milestone 04 adapters.
3. Capture memory reports and compiler diagnostics.
4. Conduct a human-controlled GPIO hardware test with board revision and supporting evidence.
5. Promote only that confirmed hardware behavior to C1 evidence.

## Milestone 05 status

Completed:

- Isolated ESP8266 NodeMCU `nodemcuv2` PlatformIO reference project.
- Real successful PlatformIO build with RAM/Flash evidence.
- Intentional invalid-board build with exit-code and failure capture.
- Firmware-independent C++11 LED policy host test.
- Cppcheck static analysis against actual C/C++ source.
- Human-controlled pending physical-validation intake.
- End-to-end M05 CLI workflow report.

## Recommended Milestone 06

**Milestone 06 — Physical validation and deployment evidence.**

1. Identify exact board, PCB and module revision from physical markings or matching schematic.
2. Upload the isolated reference firmware through a controlled tool if hardware is available.
3. Observe GPIO2/D4 LED behavior and record human-confirmed supporting evidence.
4. Promote only that actual board behavior to C1 evidence.
5. Add deployment/release or target-environment validation only after hardware acceptance.

## Milestone 06 status

Completed:

- Provider-neutral model request and provider adapter interfaces.
- Deterministic mock provider.
- L0-L3 cost-aware reasoning policy.
- Context duplicate elimination and character-budget enforcement.
- Seven specialist contracts and coordination rules.
- Structured usage and cost observation records with unknown values preserved.
- Timeout and provider-failure handling.

## Recommended Milestone 07

**Milestone 07 — Verified specialist workflows and provider adapters.**

1. Integrate one provider only after confirming supported API, usage and timeout capabilities.
2. Implement a firmware or test specialist against a small real workflow.
3. Add model-output review against deterministic validation.
4. Add correction-cycle and accepted-outcome recording.
5. Benchmark context budgets and model tiers without claiming exact provider costs unless exposed.