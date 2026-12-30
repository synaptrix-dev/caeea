# CAEEA Project State

Last audited: 2026-12-30

## Repository status

- Branch: `main`, tracking `origin/main`.
- Initial commit: `f33c889` (`Initial commit`).
- Live working tree contains `docs/`, `architecture/` and `.github/` additions/moves.
- Git reports the original `Knowledge_Base/` and `README.md` as deleted and `docs/` plus new architecture files as untracked. This indicates a directory move/reorganization, not completed architecture implementation.
- Do not silently resolve these moves or overwrite existing user changes during later milestones.

## Existing capabilities

| Area | Evidence | Current status |
|---|---|---|
| Copilot firmware agent | `.github/agents/Embedded-Firmware-Engineer.agent.md` | Present; broad embedded role but ESP8266 knowledge base path is outdated (`docs/Knowledge_Base` vs repo context) and no proven runtime implementation |
| Engineering instructions | `.github/instructions/Engineering Project Standards.instructions.md` | Present; matches global copy except final newline |
| Global Copilot agent/instructions | VS Code User `prompts/` | Identical firmware agent; instruction copy differs only by final newline |
| Hardware evidence policy | `docs/Knowledge_Base/README.md` and board/profile docs | Present; C1–C5 scheme is strong and clearly separates chip/board/config facts |
| ESP8266 board profile | `docs/Knowledge_Base/BOARD_PROFILE.md` | Present; exact board/PCB/module revision remain C5 |
| ESP8266 pin mapping | `docs/Knowledge_Base/GPIO_PIN_MAPPING.md` | Present; boot, flash and peripheral conflicts documented |
| Peripheral knowledge | Multiple reference/review files | Present for GPIO, digital input and UART |
| Engineering review records | GPIO/digital-input/UART review documents | Present; clearly distinguish host, build and physical validation |
| Architecture proposals | `architecture/proposal.md`, `repo_structure.md`, `Road_Map.md` | Present as planning proposals only |
| MCP environment | VS Code `mcp.json` | GitHub and Playwright MCP entries configured; availability or successful authorization is not established by this repository audit |

## Missing or unverified capabilities

- No live `platformio.ini`, `src/`, `include/`, `lib/`, `test/` or `boards/` directories were found.
- No active build/test result can be reproduced from the live working tree alone.
- Review documents refer to GPIO/digital-input/UART source and host suites that are absent from the live tree.
- No C1 evidence exists for UART, digital input or exact LoLin board identity beyond the previously documented onboard LED test.
- No exact C2 schematic, ESP8266EX errata sheet or exact LoLin V3 PCB/module revision was found.
- No CAEEA core, state schema, classifier, specialist module or model adapter exists.
- No cost ledger or provider usage integration exists.
- No machine-readable requirements or verification traceability exists.
- No independent validation runner exists.

## Hardware project baseline

- Target: ESP8266 NodeMCU V3 LoLin, Arduino ESP8266, PlatformIO `nodemcuv2`.
- Blue onboard LED D4/GPIO2 active-low behavior: C1 for the tested board.
- D1/GPIO5, D2/GPIO4, UART0 and other mappings: C3/C4 evidence; external and board behavior require C1/C2 as applicable.
- Exact PCB/module revision, flash part, regulator, LED resistor, pulls and ADC divider: C5 until verified.

## Immediate baseline decisions

- Preserve `.github/agents/` and instructions as initial Copilot adapter artifacts.
- Preserve `docs/Knowledge_Base/` as the current evidence source, with later migration to a neutral knowledge domain if needed.
- Do not restore or implement firmware as part of this milestone.
- Resolve the knowledge-base move and stale instructions only in a separately accepted repository update.
- Treat all prior build metrics as historical until reproduced from live source/configuration.

## Known working-state risks

- Directory move may make repository instructions, README links and review links stale.
- Broad agent instructions duplicate global configuration and can drift.
- The architecture proposal includes a large target tree that could encourage premature abstraction.
- The evidence scheme is strong but not backed by machine-readable records or automated enforcement.
- MCP availability is environment configuration, not proof of tool behavior or permission.

## Milestone 02 live update

- Repository integrity: HEAD is `29eb84d`; the knowledge-base move is committed; no source trees or uncommitted user files remain.
- Git recovery: no alternate branches or dangling objects were found. No trustworthy historical firmware source/configuration is recoverable from local Git objects.
- Live firmware baseline: unavailable. No `platformio.ini`, `src/`, `include/`, `lib/`, `test/` or `boards/` files exist.
- PlatformIO availability: the `platformio` command is installed, but the local package fails at startup with `PlatformioCLI.resultcallback`/Click incompatibility. No firmware build was run.
- Host tests: 11 deterministic CAEEA tests pass.
- JSON validation: 12 schema/example JSON files pass syntax validation and 6 example records pass reference/status checks.
- First executable core: `core/task_classifier.py`, `core/context_selector.py`, `core/validation_processor.py`, `core/project_state.py` and `core/record_validator.py` are implemented.
- Physical hardware: no hardware test was performed in Milestone 02.
- Reproducible build baseline: blocked until source and compatible PlatformIO configuration are restored or intentionally created.

## Milestone 03 runtime update

- CLI: `scripts/caeea.py` provides `classify`, `context`, `workflow` and `reference` commands.
- Workflow engine: integrates classification, context selection, validation processing and project-state merging.
- Structured reports: JSON task reports include workflow, classification, context, validation, traceability and acceptance status.
- Reference workflow: `workflows/esp8266_gpio.json` demonstrates an ESP8266 GPIO engineering task independent of old firmware source.
- Validation integration: reference workflow includes source-review passed, build not-run and physical validation not-run records.
- Integration tests: 17 total tests pass, including CLI and full reference-workflow execution.
- Physical hardware: no upload or hardware observation was performed.

## Milestone 04 tool-execution update

- Isolated PlatformIO: `.venv` contains PlatformIO Core 6.2.0.
- PlatformIO build: not-run because the live repository has no `platformio*.ini`.
- Host test execution: 28 tests passed and captured in `records/executions/host-tests.json`.
- Cppcheck: 2.13.0 available; static analysis of `core/` was not-run because no C/C++ source files exist there.
- Hardware intake: a pending V3 record exists and no physical claim is active.
- AI/model integration remains out of scope.

## Milestone 05 reference-project update

- A separate reproducible project exists at `reference/esp8266-gpio/`.
- PlatformIO 6.2.0 successfully built `nodemcuv2` with Arduino ESP8266 3.1.2.
- Build memory: 28104/81920 RAM; 261495/1044464 flash.
- An unknown-board build failed with exit 1, confirming controlled failure capture.
- A C++11 LED policy host test passed.
- Cppcheck 2.13.0 passed against the reference C/C++ source.
- The GPIO LED target remains unuploaded and unobserved; physical evidence is pending human confirmation.
- The exact board/PCB/module revision remains C5.

## Milestone 06 AI-orchestration update

- Provider-neutral `ModelRequest` and `ProviderAdapter` interfaces exist.
- A deterministic mock provider is implemented and tested.
- L0-L3 and R2/R3 orchestration policy is implemented.
- Context duplicate elimination and character-budget enforcement exist.
- Seven specialist contracts are defined, not implemented as independent agents.
- Usage records preserve unknown token/credit/cost values instead of fabricating them.
- Timeout and provider-failure paths are tested.
- Automatic model switching and production Copilot API integration remain out of scope.
