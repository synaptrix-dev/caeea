# CAEEA Cost Policy

Status: initial policy; no automated cost switching or exact provider credit accounting is implemented.

## 1. Objectives

1. Preserve engineering correctness and evidence quality.
2. Reduce unnecessary model calls and large context windows.
3. Prefer deterministic tools for repeatable analysis and verification.
4. Record cost observability without fabricating precision.
5. Make model allocation policy explicit and overridable.

## 2. Task complexity

- **L0 — Lookup/summary:** small context, no source modification. Prefer direct retrieval and one concise response.
- **L1 — Bounded change:** one file or small deterministic implementation. Use only relevant source and tests.
- **L2 — Cross-cutting change:** several files, board/peripheral/evidence dependencies or integration validation. Use staged planning and targeted specialist context.
- **L3 — High consequence/uncertain hardware:** lifecycle-critical, electrically risky, uncertain board identity or difficult debugging. Require staged execution, independent evidence review and explicit physical validation where applicable.

Complexity is estimated from scope, uncertainty, verification requirements and consequence—not by token volume alone.

## 3. Model allocation policy

No current environment evidence proves automatic model switching. Until a model adapter and usage accounting exist:

- L0: use the smallest model already configured that can follow the task and cite evidence.
- L1: use the normal coding model; avoid a larger model when a deterministic tool or focused file is sufficient.
- L2: use the strongest model available only for architecture synthesis or ambiguous cross-cutting analysis, then return to targeted execution.
- L3: use high-capability reasoning and mandatory human review. A higher-cost model does not replace physical validation.

Provider/model availability and user/subscription constraints override this policy.

## 4. Context selection

A context budget is requested before model invocation:

- Start with task summary and project state.
- Add only requirements and files directly needed for execution.
- For hardware work, add the board profile, relevant pin/peripheral record and exact source section/page.
- Prefer focused excerpts and file identifiers over whole PDFs or full repositories.
- Do not re-send unchanged evidence across turns.
- Stop context expansion when the unresolved engineering question is identified.

No exact token estimate is required in Milestone 01. A future implementation should record actual provider-reported counts where possible.

## 5. Local deterministic execution

Use local tools first for:

- file search and symbol lookup;
- source inspection and diffs;
- build and host/unit test execution;
- static analysis and memory report parsing;
- pin-policy validation and calculations;
- checksum, source revision and artifact metadata.

A model call is appropriate for synthesis, ambiguous diagnosis, design trade-offs and evidence interpretation—not for arithmetic or operations a script/tool can prove.

## 6. Provider usage and measurement

Store these fields if/when available:

- task ID and complexity;
- model/provider identifier;
- provider request ID when supplied;
- input, output and cached token counts if exposed;
- local start/end time;
- tool count and build/test execution count;
- provider-reported or externally calculated cost;
- uncertainty or unsupported-metering flag.

Do not convert Copilot premium-request usage into dollars or credits without an authoritative mapping. Do not infer hidden provider cost from source length or wall time.

## 7. Cost review rules

- Repeated failed calls at L1 indicate poor context or missing tools, not reason to scale models automatically.
- Escalation to L2/L3 requires an explicit reason: ambiguous requirements, cross-file dependencies, hardware risk or unresolved evidence.
- Cost is reported alongside outcome and validation level; a cheap task without engineering validation is not a successful outcome.
- Local build/test cost is measured as time and compute, while model cost is measured only from provider usage available to the implementation.

## 8. User controls

Future adapters may expose per-project budgets or model caps, but no budget should disable engineering quality gates. Unsafe or C5-only hardware actions should not proceed merely to save cost; they should stop or request the missing evidence/human action.

## Milestone 02 implementation status

- No automatic model switching is implemented.
- No provider usage or credit accounting is implemented.
- The deterministic core performs local file and JSON operations without model invocation.
- Cost values remain unavailable unless a provider adapter supplies authoritative usage data.

## Milestone 06 implementation status

- Provider-neutral model interfaces and a mock provider are implemented.
- L0 tasks prefer deterministic execution.
- L1-L3 tasks use explicit lightweight, standard or advanced policy tiers.
- R2/R3 tasks require independent verification and human gates.
- Context budgets are enforced locally before model calls.
- Exact tokens, credits and cost remain unknown unless the provider explicitly reports them.
- Automatic model switching is disabled; provider selection is explicitly configured.
