# Embedded Engineering Knowledge Base

## Purpose

This directory contains verified and explicitly classified hardware and software documentation for firmware development.

## Evidence classifications

- **PHYSICALLY VERIFIED**: Direct hardware testing was performed.
- **VERIFIED**: Explicitly confirmed by an authoritative source.
- **SCHEMATIC-DERIVED**: Present in a board schematic but not tested on the user's board.
- **CONFIGURATION-SPECIFIC**: Depends on board, PlatformIO, SDK or framework configuration.
- **UNVERIFIED**: Not established by available evidence.
- **CONFLICTING**: References provide inconsistent information.

## ESP8266 documentation

- [Document index](DOCUMENT_INDEX.md): sources, revisions, relevance and verification status.
- [Board profile](BOARD_PROFILE.md): LoLin V3/NodeMCU V3 identity and chip-versus-board distinctions.
- [GPIO pin mapping](GPIO_PIN_MAPPING.md): D-label/GPIO mapping, boot straps and conflicts.
- [Hardware constraints](HARDWARE_CONSTRAINTS.md): startup, voltage, ADC, timer and GPIO constraints.
- [Peripheral compatibility](PERIPHERAL_COMPATIBILITY.md): UART, SPI/HSPI, I2C, ADC, timers, PWM, I2S and DMA.
- [ESP8266EX hardware profile](ESP8266EX_Hardware_Profile.md): chip memory, clock, flash and interface profile.
- [ESP8266 peripheral reference](ESP8266_Peripheral_Reference.md): legacy/peripheral source sections and pages.
- [ESP8266 constraints](ESP8266_Constraints_and_Limitations.md): unresolved and existing chip constraints.

## Source locations and classification

- `01_MCU_datasheets/ESP8266.PDF` is ESP8266 Technical Reference V1.3 (2017), not a datasheet. Its text is `08_Extracted_Documentation/ESP8266.txt`.
- `01_MCU_datasheets/ESP8266ex_datasheet.pdf` is the local official Espressif ESP8266EX datasheet, revision 2025.11.
- `02_Reference_Manuals/Master_FreeRTOS.pdf` is FreeRTOS documentation, not ESP8266 MCU documentation.
- `02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf` is a legacy NodeMCU DevKit schematic, not a verified LoLin V3 schematic.
- `03_Pin_Out_Specs/` contains pinout images whose authority and physical-board match are not established.
- No ESP8266EX errata sheet was found in the local inventory.

## Engineering rules

- Consult this knowledge base before GPIO or peripheral implementation.
- Inspect the exact board module, marking and schematic before making board-level claims.
- Separate chip specifications from board wiring and from PlatformIO target defaults.
- Check GPIO0/GPIO2/GPIO15 boot requirements before configuring outputs.
- Do not classify documented features or successful builds as physically tested hardware behavior.
- Preserve source document names and printed page numbers.

## Evidence and confidence system

Every important hardware statement should carry one of these evidence levels:

- **C1 — Physically verified:** directly tested on the actual development board.
- **C2 — Exact board schematic:** proven from an exact, matching PCB revision and schematic.
- **C3 — Official MCU/module documentation:** proven by Espressif's datasheet, module datasheet or technical reference.
- **C4 — Derived from configuration:** derived from PlatformIO, Arduino framework or build configuration; it is not proof of fitted hardware.
- **C5 — Unverified/assumed:** not established by matching evidence and must not be treated as a confirmed specification.

The legacy LED labels, pinout images and old NodeMCU schematic do not by themselves establish C2 evidence for the user's board. The blue onboard LED is C1 only for the board on which it was physically tested. Chip-level facts are C3. Build output is C4. An exact matching board schematic and verified PCB/module markings are required for C2.

## Milestone 02 live index

Use [DOCUMENT_INDEX_RECONCILED.md](DOCUMENT_INDEX_RECONCILED.md) for the concise live source inventory and [KNOWLEDGE_RECONCILIATION.md](KNOWLEDGE_RECONCILIATION.md) for repaired and unresolved references.
