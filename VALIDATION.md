# CAEEA Validation Policy

## 1. Verification ladder

CAEEA distinguishes four verification levels. A project record must state the highest level actually achieved for each claim.

| Level | Meaning | Example evidence |
|---|---|---|
| V0 — Source review | Code/docs/configuration inspected | file/diff review, static source facts |
| V1 — Automated software | Determinable by build/test/static analysis | host test, compiler, unit test, memory report |
| V2 — Runtime/simulation | Software behavior exercised without physical hardware | emulator, simulation, instrumented runtime |
| V3 — Physical validation | Actual board/system measured or operated | upload, oscilloscope, DMM, communication peer, bench test |

Compilation is V1, not V3. Successful upload is V3 only for behavior actually observed. An uploaded binary that does not have a measured result does not prove full firmware behavior.

## 2. Hardware evidence

Hardware claims use C1–C5 evidence:

- **C1:** directly physically tested on the named actual board and behavior.
- **C2:** exact matching board schematic for the exact PCB/module revision.
- **C3:** official Espressif MCU/module datasheet or technical reference.
- **C4:** PlatformIO/framework/build/configuration-derived evidence.
- **C5:** unverified, assumed or not established.

C1 is scoped to the tested board and behavior. C1 evidence for the blue LED does not prove GPIO0 boot circuits or ADC divider values.

## 3. Requirement verification

Each requirement should include:

- stable requirement ID;
- normal and edge behavior;
- target hardware/board scope;
- evidence class needed for approval;
- verification procedure;
- result and artifact link;
- unresolved risks.

Status values: `unverified`, `partially_verified`, `verified`, `blocked` and `not_applicable`. “Compiled” is not an approved verification result unless the requirement is defined at the compile/build level.

## 4. Engineering risk classification

- **R0 — Informational:** no implementation or hardware consequence.
- **R1 — Reversible software:** local change with host/build validation.
- **R2 — Hardware-facing software:** pin/peripheral/boot or electrical behavior that could affect a board.
- **R3 — Safety/equipment/uncertain hardware:** unknown board identity, power, protection, actuation or destructive risk.

R2 requires targeted source/build evidence and hardware review. R3 requires C1/C2/C3 evidence appropriate to the hazard and explicit human approval; AI cannot make the physical test occur.

## 5. Local build and test gate

Before calling a firmware change complete:

1. Confirm the actual target environment and source filter.
2. Run the relevant build environment.
3. Run host/unit tests independently from the build where available.
4. Inspect warnings and compiler diagnostics.
5. Inspect RAM/flash reports and compare against the baseline.
6. Save command, environment versions and result.
7. Report unresolved runtime/physical gaps.

A successful build is never described as a hardware success.

## 6. Static and source gate

Review:

- pin/pull/alternate-function conflicts;
- boot straps and flash-reserved pins;
- interrupts, concurrency and ISR scope;
- blocking behavior and memory allocation;
- integer, buffer and state-machine bounds;
- error and timeout handling;
- documentation/evidence consistency.

Static findings remain V0/V1 until runtime or physical verification makes the relevant claim testable.

## 7. Physical validation gate

A physical validation record must identify:

- exact board/module/PCB markings or lack thereof;
- firmware/configuration and build ID;
- measured pins/signals and equipment;
- test setup, safety limits and operator;
- observed result, pass/fail and artifact;
- remaining uncertainty.

Upload capability, serial access or MCP configuration is not evidence that the hardware test was performed.

## 8. Acceptance rule

A task is complete only when its lifecycle deliverable is traced to requirements and the highest relevant verification level is reported accurately. Unknown evidence remains `blocked` or `unverified` even if implementation code was produced.

## 9. Milestone 01 validation result

- Repository structure and live working state: source review completed.
- Existing GitHub agent/instruction parity: source review completed.
- Knowledge-base evidence and review records: source review completed.
- Prior build and physical claims: not reproduced because live source/configuration are absent.
- Automated builds/tests: not executed in this milestone.
- Physical hardware validation: not performed in this milestone.

## 10. Milestone 02 validation result

- Repository and Git history source review: completed.
- Knowledge-base relative Markdown/PDF/PNG link audit: completed; no broken relative targets were found.
- Live firmware source/configuration inventory: no firmware files or `platformio.ini` found.
- PlatformIO startup: attempted; local package 4.3.4 failed because `PlatformioCLI` lacks the Click `resultcallback` API expected by the installed package code.
- Firmware build: not-run due to absent source/configuration and incompatible local PlatformIO startup.
- Host/core tests: 11 tests passed.
- JSON syntax: 12 schema/example files parsed successfully.
- Example record validation: 6 records passed status/reference checks.
- Physical hardware validation: not performed; no C1 claim is created by this milestone.

## 11. Milestone 03 validation result

- Workflow engine source review: completed.
- CLI classify/context/workflow/reference execution: verified through integration tests.
- ESP8266 reference source-review record: V0 passed.
- ESP8266 reference build record: V1 not-run.
- ESP8266 physical LED record: V3 not-run.
- Physical-validation flag: false.
- Complete integration suite: 17 tests passed.
- No model provider or physical hardware result was added.

## 12. Milestone 04 validation result

- PlatformIO isolation: verified as PlatformIO Core 6.2.0 in the project virtual environment.
- PlatformIO controlled execution: attempted; no build ran because no platform configuration exists.
- Host test execution: 28 tests passed in one captured run.
- Cppcheck adapter: available as Cppcheck 2.13.0; result not-run because no C/C++ source existed in the selected path.
- Physical hardware: a pending human-controlled intake record was created; no human confirmation or physical claim exists.
- Integration suite: execution, failure-path and physical-intake tests passed.

## 13. Milestone 05 validation result

- Isolated ESP8266 reference project: source review completed.
- Valid PlatformIO build: passed, exit 0, V1 evidence.
- Build memory: 28104 bytes RAM and 261495 bytes flash reported.
- Intentional invalid-board build: failed as expected, exit 1, demonstrating failure capture.
- C++11 LED policy host test: passed, V1 evidence.
- Cppcheck 2.13.0 against actual reference C/C++ source: passed, V1 evidence.
- Physical upload and GPIO LED observation: not performed.
- Human physical-confirmation record: pending.
- Overall M05 acceptance: blocked until V3 human-confirmed hardware evidence exists.

## 14. Milestone 06 validation result

- Mock provider: passed structured-response tests.
- L0-L3 reasoning policy: passed deterministic tests.
- Provider failure and timeout handling: passed.
- Context duplicate and budget tests: passed.
- Seven specialist contracts: validated.
- Usage records: mock usage reports no fabricated tokens or cost.
- Full suite: 46 tests passed.
- Production provider integration: not implemented or claimed.
