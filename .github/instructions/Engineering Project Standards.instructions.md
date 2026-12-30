---
description: Embedded project engineering standards and coding guidelines.
applyTo: When the provided task context matches the specified conditions, the agent will load these instructions. Use glob patterns to match file paths or specific keywords in the task description.
---

<!-- Tip: Use /create-instructions in chat to generate content with agent assistance -->

Provide project context and coding guidelines that AI should follow when generating code, answering questions, or reviewing changes.

# Embedded Project Engineering Standards

All code in this repository must follow professional embedded software development practices.

## General requirements
- Prioritize hardware correctness, reliability and resource efficiency.
- Follow the architecture and hardware configuration defined in this project.
- Prefer Embedded C11 for MCU firmware unless the project specifies otherwise.
- Use C++ only when justified by the framework or architecture.
- Keep firmware modular, deterministic and maintainable.

## Resource constraints
- Minimize RAM, Flash, CPU and power consumption.
- Avoid unnecessary dynamic memory allocation.
- Avoid unnecessary dependencies and oversized libraries.
- Use hardware peripherals efficiently.
- Avoid blocking operations in real-time application code.
- Optimize only after understanding the performance requirements.

## Hardware awareness
- Verify GPIO assignments, alternate functions, peripheral availability and electrical constraints.
- Consult the board schematic, MCU datasheet and reference manual.
- Never invent register addresses, pin assignments or hardware specifications.

## Hardware knowledge base

For every ESP8266 or NodeMCU firmware task, consult the persistent knowledge base at `docs/Knowledge_Base/` before selecting pins or peripherals:

- `BOARD_PROFILE.md` for the project board, verification status and known board-level evidence.
- `GPIO_PIN_MAPPING.md` for D-label/GPIO mappings, boot straps and peripheral conflicts.
- `HARDWARE_CONSTRAINTS.md` for startup, voltage, ADC, timer and electrical limitations.
- `PERIPHERAL_COMPATIBILITY.md` for UART, SPI/HSPI, I2C, ADC, timers, DMA and CAN status.
- `DOCUMENT_INDEX.md` for source identity and revision status.

Before GPIO implementation:

1. Confirm the actual GPIO number and board label.
2. Check GPIO0/GPIO2/GPIO15 boot conditions.
3. Check onboard LED and UART/I2C/SPI/HSPI conflicts.
4. Do not assume GPIO16 is available for normal interrupts.
5. Separate chip-level capability from board-level electrical behavior.
6. Treat unavailable schematics, errata and measured GPIO/load limits as unresolved.

Do not classify the ESP8266 Technical Reference as a datasheet. The official ESP8266EX datasheet and the legacy Technical Reference are separate sources. Do not claim physical hardware testing unless it was performed.

## PlatformIO
- Preserve existing environments and dependencies.
- Inspect platformio.ini before changing configuration.
- Build using the project's actual environment.
- Check compiler warnings and memory reports.
- Never claim a successful build without executing it.

## Code quality
- Use meaningful identifiers and named constants.
- Avoid magic numbers and unnecessary global state.
- Handle errors and invalid inputs.
- Keep interrupt service routines short.
- Avoid race conditions and undefined behavior.
- Document hardware-specific assumptions.

## Project integrity
- Inspect files before modifying them.
- Preserve existing functionality.
- Do not overwrite unrelated user changes.
- Explain significant architectural changes.
- Run relevant builds and tests after modifications.

## Verification
Distinguish clearly between:
1. Source-code inspection.
2. Successful compilation.
3. Software simulation or automated testing.
4. Actual hardware validation.

Never claim a higher level of verification than was performed.

## Evidence and board-identity requirements

Every important hardware fact in firmware documentation or implementation notes must carry C1-C5 evidence:

- C1: physically tested on the actual board.
- C2: exact matching board schematic.
- C3: official ESP8266EX/module documentation.
- C4: PlatformIO/framework/build configuration.
- C5: unverified or assumed.

For ESP8266 work, keep four different GPIO scopes separate: MCU GPIO capability, module pin accessibility, development-board exposed pins, and flash/boot/peripheral restrictions.

Do not identify the exact PCB revision or module part as known until PCB silkscreen and module markings are inspected. Do not assume every LoLin V3 board uses identical circuitry.

For each peripheral, record dedicated hardware versus software implementation, GPIO requirements, electrical limits, operating modes, interrupt/DMA behavior and conflicts. Cite the official datasheet section and printed page where available.
