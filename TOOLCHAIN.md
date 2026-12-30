# Milestone 04 Engineering Toolchain Evidence

## Toolchain versions

- Python: 3.12.3
- PlatformIO Core: 6.2.0, isolated in `.venv`
- Cppcheck: 2.13.0
- PlatformIO executable for CAEEA: `.venv/bin/platformio`
- The system PlatformIO 4.3.4 was found incompatible with the system Click API and is not used by the CAEEA execution adapter.

## Repository execution baseline

- PlatformIO build: not-run because no `platformio*.ini` exists in the live repository.
- Host tests: executed with the project virtual-environment Python; 28 tests passed.
- Static analysis: cppcheck executed through the adapter; no C/C++ source files exist in the analyzed `core/` path, so the result is not-run rather than passed.
- Physical validation: no board upload or measurement was performed.

## Evidence locations

- `records/executions/platformio-build.json`
- `records/executions/host-tests.json`
- `records/executions/static-analysis.json`
- `records/examples/physical_validation_pending.json`

## Interpretation rules

- `V1` means build, host test or static-analysis evidence only.
- `V3` is reserved for human-confirmed physical hardware evidence.
- A PlatformIO build or host-test pass does not set `physical_claim=true`.
- A physical-intake record remains pending until a human explicitly confirms it and supplies evidence.

## Milestone 05 reference evidence

- Valid PlatformIO build: passed, `nodemcuv2`, exit 0, 28104 bytes RAM and 261495 bytes flash.
- Intentional invalid board: failed, exit 1, unknown board ID captured.
- Firmware-independent C++11 LED policy host test: passed.
- Cppcheck 2.13.0: passed against actual reference C/C++ source.
- Physical upload: not performed.

See `MILESTONE_05.md` for report and evidence details.
