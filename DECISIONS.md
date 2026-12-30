# Architectural Decisions

## ADR-001: Preserve Copilot configuration as the initial adapter

**Status:** Accepted

**Decision:** Keep the repository-local and global firmware agent/instructions as the first platform adapter configuration. They remain responsible for VS Code/Copilot-specific prompt loading and tool usage.

**Rationale:** This is the installed environment and provides immediate value. It is small and reversible.

**Consequences:** Copilot-specific behavior must not become the dependency boundary of CAEEA core logic.

## ADR-002: Split the platform-independent core from AI and IDE adapters

**Status:** Accepted

**Decision:** Implement provider-neutral core contracts for task state, specialist requests, tool calls, context, validation and cost records. GitHub Copilot and model-provider APIs remain outside the core.

**Rationale:** Platform and provider independence cannot be achieved when orchestration logic depends directly on chat or API SDK behavior.

**Consequences:** Initial work should be interfaces plus a deterministic workflow, not an immediate standalone runtime.

## ADR-003: Use bounded specialists, not a large autonomous agent mesh

**Status:** Accepted

**Decision:** Represent requirements, system, hardware, PCB, firmware, integration, test and optimization as explicit specialist boundaries. Start with one or two specialists for the ESP8266 reference project.

**Rationale:** Specialist isolation improves testability and context control without premature inter-agent communication.

**Consequences:** Do not add autonomous multi-agent debate, self-replicating agents or background agents until deterministic orchestration has proven useful.

## ADR-004: Keep evidence in versioned project and knowledge records

**Status:** Accepted

**Decision:** Preserve C1–C5 hardware evidence, source/revision/page metadata and requirement/validation traceability in persistent records.

**Rationale:** Evidence is an engineering invariant and must survive model/provider changes.

**Consequences:** Markdown is the initial format; machine-readable JSON records can be added only when automation needs structured querying.

## ADR-005: Use lightweight local-first execution

**Status:** Accepted

**Decision:** Prefer deterministic local tools and source/test/build operations for task execution. AI is used for synthesis, diagnosis and planning, not repeated deterministic work.

**Rationale:** Builds, tests and calculations are cheaper and more reliable outside model context.

**Consequences:** Tool results and commands become validation evidence rather than model assertions.

## ADR-006: Verification layers remain distinct

**Status:** Accepted

**Decision:** Track source review, host/software tests, compilation, runtime/simulation and physical hardware as separate verification levels.

**Rationale:** Compilation and host tests do not prove electrical or board behavior.

**Consequences:** Quality gates must explicitly name the evidence level and cannot promote C4/C5 results to C1.

## ADR-007: Initial roadmap excludes firmware implementation changes

**Status:** Accepted

**Decision:** Milestone 01 audits and documents; it does not modify working firmware or restore missing source artifacts.

**Rationale:** The live repository is in an uncertain move state and contains planning evidence but no confirmed implementation baseline.

**Consequences:** Milestone 02 must establish the source baseline before executable orchestration.

## ADR-008: Cost accounting is observational until provider usage is exposed

**Status:** Accepted

**Decision:** Record model/task execution metadata and provider-reported usage if available. Do not claim exact credit or currency cost without authoritative pricing and usage data.

**Rationale:** Copilot credits, hidden context overhead and third-party API billing are not directly comparable.

**Consequences:** Initial policies optimize context and local execution; they do not promise precise global cost optimization.

## ADR-009: Implement Milestone 02 core with Python standard library

**Status:** Accepted

**Decision:** Implement task classification, context selection, validation processing and project-state merging with Python 3 standard-library modules. JSON is the initial record format.

**Rationale:** The initial use cases are deterministic and do not justify a database, vector index or third-party framework.

**Consequences:** Provider independence is established for the initial core. A future CLI or adapter can reuse the modules without importing Copilot APIs.

## ADR-010: Add a deterministic CLI and workflow engine

**Status:** Accepted

**Decision:** Milestone 03 uses a local Python CLI and workflow engine. It composes existing deterministic classifier, context, validation and project-state components.

**Rationale:** This establishes an executable runtime without a database, multi-agent framework or model-provider integration.

**Consequences:** The reference GPIO workflow is planning evidence only. Build and physical validations remain separate and require real evidence later.

## ADR-011: Require explicit human confirmation for physical evidence

**Status:** Accepted

**Decision:** Tool execution may record build, test and static-analysis results, but only a human-controlled physical-intake confirmation may generate a V3 physical validation claim.

**Rationale:** Software execution cannot prove board behavior or electrical correctness.

**Consequences:** The physical workflow remains non-automatic, evidence-backed and auditable.

## ADR-012: Use a new isolated ESP8266 reference project

**Status:** Accepted

**Decision:** Milestone 05 creates `reference/esp8266-gpio/` instead of restoring or modifying historical firmware source.

**Rationale:** A fresh project provides reproducible build evidence and avoids fabricated recovery claims.

**Consequences:** All board behavior remains unclaimed until a separately human-confirmed physical test exists.

## ADR-013: Provider-neutral mock orchestration with explicit verification

**Status:** Accepted

**Decision:** Milestone 06 introduces provider interfaces, deterministic mock execution, context budgets and specialist contracts without a production provider or automatic switching.

**Rationale:** This separates orchestration from provider APIs and proves timeout, failure and usage behavior safely.

**Consequences:** Production adapters require verified provider capabilities. Model output cannot replace deterministic validation or human evidence.
