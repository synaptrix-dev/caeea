# Reconciled ESP8266 Documentation Index

This is the concise live index for Milestone 02. Relative links are repository-local and point to files that exist.

## Evidence rules

- C1: directly physically tested on the named actual board.
- C2: exact matching schematic for the exact PCB/module revision.
- C3: official Espressif MCU/module documentation.
- C4: PlatformIO/framework/build/configuration evidence; not fitted-hardware proof.
- C5: unverified or assumed.

Chip capability, module pin availability, development-board exposure and fitted-board behavior are separate scopes.

## Local sources

| Document | Scope | Evidence level |
|---|---|---|
| [ESP8266EX_Hardware_Profile.md](ESP8266EX_Hardware_Profile.md) | Chip memory, CPU, flash and interface profile | C3; C4/C5 where noted |
| [ESP8266_Peripheral_Reference.md](ESP8266_Peripheral_Reference.md) | Peripheral capabilities and source-page citations | C3; gaps remain C5 |
| [HARDWARE_CONSTRAINTS.md](HARDWARE_CONSTRAINTS.md) | Boot, voltage, ADC, GPIO and timing constraints | C2/C3/C4/C5 according to claim |
| [BOARD_PROFILE.md](BOARD_PROFILE.md) | Tested facts and unknown LoLin board identity | C1 for scoped LED behavior; C5 for exact board |
| [GPIO_PIN_MAPPING.md](GPIO_PIN_MAPPING.md) | D-label/GPIO mapping, boot straps and conflicts | C1/C3/C4/C5 according to claim |
| [PERIPHERAL_COMPATIBILITY.md](PERIPHERAL_COMPATIBILITY.md) | UART, SPI, I2C, ADC, PWM, I2S and DMA status | C3/C4/C5 according to claim |
| [ESP8266_Constraints_and_Limitations.md](ESP8266_Constraints_and_Limitations.md) | Known limits and unresolved information | C3-C5 |
| [GPIO_DRIVER_REVIEW.md](GPIO_DRIVER_REVIEW.md) | Historical GPIO implementation/build/physical report | Historical C1/C4; source absent now |
| [DIGITAL_INPUT_REVIEW.md](DIGITAL_INPUT_REVIEW.md) | Historical digital-input implementation report | Historical C3/C4/C5; source absent now |
| [UART_DRIVER_REVIEW.md](UART_DRIVER_REVIEW.md) | Historical UART implementation/build report | Historical C3/C4/C5; source absent now |

## Official and reference files

- [ESP8266EX datasheet](01_MCU_datasheets/ESP8266ex_datasheet.pdf): local official Espressif datasheet, revision 2025.11.
- [ESP8266 Technical Reference](01_MCU_datasheets/ESP8266.PDF): ESP8266 Technical Reference V1.3, not a datasheet.
- [ESP8266 extracted text](08_Extracted_Documentation/ESP8266.txt): derived searchable copy of the Technical Reference.
- [Legacy NodeMCU V1.0 schematic](02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf): not confirmed as a LoLin V3 schematic.
- [FreeRTOS guide](02_Reference_Manuals/Master_FreeRTOS.pdf): RTOS reference, not ESP8266 MCU authority.
- [Pinout image](03_Pin_Out_Specs/nodemcu-v3-lolin.png): publisher authority and board match not established.

## Live repository gaps

- No `platformio.ini` exists at the repository root.
- No firmware `src/`, `include/`, `lib/`, `test/` or `boards/` directory exists in the live tree.
- No ESP8266EX errata sheet is present.
- No exact LoLin V3 PCB/module schematic or fitted-component evidence is present.
- Historical source paths referenced by review documents are unavailable and must not be presented as live implementation.
