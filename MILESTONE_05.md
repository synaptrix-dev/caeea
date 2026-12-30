# Milestone 05 — Reproducible ESP8266 Reference Engineering

## Status

Milestone 05 provides a real, isolated ESP8266 NodeMCU PlatformIO reference project and an end-to-end CAEEA execution report. Physical hardware validation remains pending human confirmation.

## Reference project

Location: `reference/esp8266-gpio/`

- Board: PlatformIO `nodemcuv2`
- Framework: Arduino ESP8266 3.1.2
- Platform: Espressif8266 4.2.1
- PlatformIO: 6.2.0
- Active-low onboard LED target: GPIO2 / D4
- Initial physical state: HIGH / LED off
- No external hardware dependency

Important boundaries:

- The project is separate from all historical or missing firmware implementations.
- GPIO2 is boot-sensitive. The application initializes physical HIGH.
- GPIO0, GPIO15 and GPIO6-GPIO11 are not used.
- The exact PCB/module revision remains C5.
- Build and host/static results are V1 evidence, not physical evidence.

## Real build

Executed through:

```sh
.venv/bin/python scripts/caeea.py execute-build \
  --project reference/esp8266-gpio \
  --environment nodemcuv2 \
  --output records/executions/esp8266-gpio-build.json
```

Result:

- Exit code: 0
- RAM: 28104 / 81920 bytes (34.3%)
- Flash: 261495 / 1044464 bytes (25.0%)
- Tool: PlatformIO Core 6.2.0
- Evidence level: V1
- Physical claim: false

The build emitted two existing `elf2bin.py` Python `SyntaxWarning`s for `\s` escape strings. No C++ compiler warning was captured.

## Intentional failure

Executed through:

```sh
.venv/bin/python scripts/caeea.py execute-build \
  --project reference/esp8266-gpio \
  --config reference/esp8266-gpio/platformio_invalid.ini \
  --environment invalid_board \
  --output records/executions/esp8266-gpio-invalid-build.json
```

Result:

- Exit code: 1
- Error: Unknown board ID `caeea_board_that_does_not_exist`
- Evidence: `records/executions/esp8266-gpio-invalid-build.json`

This negative test confirms failure and exit-code capture. It does not represent a firmware defect.

## Host test

The LED policy test is firmware-independent and compiled with C++11:

- Source: `reference/esp8266-gpio/test/led_policy_test.cpp`
- Policy: `reference/esp8266-gpio/include/led_policy.h`
- Result: exit code 0
- Evidence: `records/executions/esp8266-gpio-host-test.json`
- Evidence level: V1

This test validates logical-to-physical mapping only. It does not prove an actual LED or board behavior.

## Static analysis

Cppcheck 2.13.0 was run with C++11 against the actual reference include, source and test files.

- Result: exit code 0
- Evidence: `records/executions/esp8266-gpio-static.json`
- Evidence level: V1

## Physical hardware status

No upload or physical observation was performed. The pending intake record is:

- `records/examples/physical_validation_pending.json`

A future human confirmation must supply:

- Exact board/PCB/module revision if identifiable
- GPIO procedure
- Actual observation
- Supporting photo/video/log evidence
- Human confirmer identity

Automatic marking of physical hardware as passed is not implemented.

## End-to-end report

Generate the M05 report with:

```sh
.venv/bin/python scripts/caeea.py reference esp8266-m05 \
  --output /tmp/caeea-m05-report.json
```

The report links:

- Requirement `REQ-M05-ESP8266-001`
- Decision `DEC-M05-001`
- Build evidence `EV-M05-BUILD-001`
- Board uncertainty `EV-M05-BOARD-001`
- Build, negative-build, host, static and physical validation records

## Acceptance status

The software workflow is reproducible and the build/host/static evidence is present. Overall acceptance remains blocked until physical validation is performed and human-confirmed.
