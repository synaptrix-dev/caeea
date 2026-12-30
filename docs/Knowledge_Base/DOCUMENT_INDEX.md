# Documentation Index — Legacy Section

> **Milestone 02 reconciliation notice:** This legacy file contains repeated/duplicate sections and historical source references. Use [DOCUMENT_INDEX_RECONCILED.md](DOCUMENT_INDEX_RECONCILED.md) as the live concise index. Historical claims below remain preserved but must not be interpreted as a newly reproduced firmware baseline. In particular, no `platformio.ini` or firmware source directory exists in the live repository at this milestone.

Status terminology: **PHYSICALLY VERIFIED** means direct hardware testing was performed. **VERIFIED** means authoritative source confirmation. **SCHEMATIC-DERIVED** means present in a board schematic. **CONFIGURATION-SPECIFIED** means dependent on board/build/SDK/framework configuration. **UNVERIFIED** means not established by available evidence. **CONFLICTING** means sources disagree.

## ESP8266 sources

| Document name                                                | Category                                                                 | Manufacturer or source                                  | Revision/version                                                 | Relevance                                                                      | Verification status                                                                                                                                                                                                              |
| ------------------------------------------------------------ | ------------------------------------------------------------------------ | ------------------------------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `01_MCU_datasheets/ESP8266.PDF`                            | ESP8266 Technical Reference; incorrectly stored in the datasheets folder | Espressif                                               | Version 1.3, copyright 2017; release notes identify 2017.05      | GPIO, SPI/HSPI, I2C, I2S, UART, timers, interrupts, DMA paths and SDK examples | **VERIFIED** identity from PDF/extracted front matter. **Not a datasheet** and does not replace the manufacturer datasheet.                                                                                          |
| `08_Extracted_Documentation/ESP8266.txt`                   | Extracted searchable text of the Technical Reference                     | Derived from `ESP8266.PDF`; not independent authority | Extracted from V1.3 (2017)                                       | Searchable source copy                                                         | **VERIFIED** extraction pairing. Printed source pages are preserved in references.                                                                                                                                         |
| `01_MCU_datasheets/ESP8266ex_datasheet.pdf`                | Official ESP8266EX manufacturer datasheet                                | Espressif Systems                                       | Revision 2025.11; 31 PDF pages                                   | CPU, memory, flash, GPIO, peripherals, ADC and electrical/power specifications | **VERIFIED** local official datasheet. Official URL: [https://documentation.espressif.com/0a-esp8266ex_datasheet_en.pdf](https://documentation.espressif.com/0a-esp8266ex_datasheet_en.pdf). NRND status is not an erratum. |
| `02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf` | Legacy NodeMCU DevKit board schematic                                    | NodeMCU Team                                            | Cover/title sheet V1.0, 25-Jan-2015; ADC sheet V0.9, 20-Nov-2014 | Boot pins, header mappings and nominal A0 divider                              | **SCHEMATIC-DERIVED**. The exact LoLin V3 physical board match is unverified.                                                                                                                                              |
| `02_Reference_Manuals/Master_FreeRTOS.pdf`                 | FreeRTOS tutorial guide; not ESP8266 MCU documentation                   | Richard Barry and the FreeRTOS Team; AWS copyright      | Release 1.1.0; copyright 2023                                    | RTOS concepts only                                                             | **VERIFIED** identity from title page.                                                                                                                                                                                     |
| `08_Extracted_Documentation/Master_FreeRTOS.txt`           | Extracted text of the FreeRTOS guide                                     | Derived from `Master_FreeRTOS.pdf`                    | Release 1.1.0                                                    | Searchable RTOS content                                                        | **VERIFIED** extraction pairing.                                                                                                                                                                                           |
| `03_Pin_Out_Specs/nodemcu-v3-lolin.png`                    | LoLin V3 pinout image                                                    | Publisher/source not established                        | Not established                                                  | Visual board-label summary                                                     | **UNVERIFIED** authoritative board source.                                                                                                                                                                                 |
| `03_Pin_Out_Specs/Nodemcu V3 pinout.png`                   | NodeMCU V3 pinout summary                                                | Publisher/source not established                        | Not established                                                  | Visual D-label/GPIO summary                                                    | **UNVERIFIED** authoritative board source.                                                                                                                                                                                 |
| `03_Pin_Out_Specs/NodeMCU-Pin specs.png`                   | NodeMCU pin-specification summary                                        | Publisher/source not established                        | Not established                                                  | Visual GPIO/pin summary                                                        | **UNVERIFIED** authoritative board source.                                                                                                                                                                                 |
| ESP8266EX errata sheet                                       | Manufacturer errata                                                      | No local or verified official source                    | Not available                                                    | Silicon-revision limitations and workarounds                                   | **UNVERIFIED / MISSING**.                                                                                                                                                                                                  |
| Actual physical NodeMCU/LoLin V3 revision                    | Hardware identity                                                        | User's physical board                                   | Not established                                                  | Exact module, flash, regulator, USB bridge, pull resistors and onboard circuit | **UNVERIFIED** except for directly tested onboard LED behavior.                                                                                                                                                            |
| Blue onboard LED                                             | Physically verified board behavior                                       | User's LoLin V3 board                                   | Current board                                                    | GPIO2/D4; LOW = ON; HIGH = OFF                                                 | **PHYSICALLY VERIFIED** for the tested board only.                                                                                                                                                                         |
| Reusable GPIO demo upload                                   | C1 hardware behavior                                                     | Actual LoLin V3 board                                   | Current gpio_demo.cpp                                            | Upload succeeded; blue LED blinked through GPIO2/D4                            | C1 for GPIO2/D4 output and active-low LED behavior only.                                                                                                                            |
| Physical module marking                                       | C1 board-label evidence                                                  | Actual LoLin V3 board                                   | Current                                                         | Text observed: `ESP8266MOD`, `NEW NodeMCU V3`, `ISM: 2.4 GHz`                 | C1 for the observed text; exact ESP-12 family/revision remains C5.                                                                                                 |
| Physical USB-to-serial IC                                    | C1 component identification                                             | Actual LoLin V3 board                                   | CH340C                                                          | USB-to-UART bridge component                                                  | C1 for the component marking; reset/serial circuitry remains C5.                                                                                                  |

## Generated knowledge-base references

| Document                                                                        | Scope                                                                    |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [BOARD_PROFILE.md](BOARD_PROFILE.md)                                             | Board identity, verified facts and chip-versus-board distinctions        |
| [GPIO_PIN_MAPPING.md](GPIO_PIN_MAPPING.md)                                       | D-label/GPIO mappings, boot straps and peripheral conflicts              |
| [HARDWARE_CONSTRAINTS.md](HARDWARE_CONSTRAINTS.md)                               | Boot, electrical, ADC, timer, GPIO and missing-specification constraints |
| [PERIPHERAL_COMPATIBILITY.md](PERIPHERAL_COMPATIBILITY.md)                       | UART, SPI/HSPI, I2C, ADC, timers, PWM, I2S, SDIO DMA and CAN status      |
| [ESP8266EX_Hardware_Profile.md](ESP8266EX_Hardware_Profile.md)                   | Chip-level profile and external-flash/memory/DMA facts                   |
| [ESP8266_Peripheral_Reference.md](ESP8266_Peripheral_Reference.md)               | Peripheral capabilities and source page citations                        |
| [ESP8266_Constraints_and_Limitations.md](ESP8266_Constraints_and_Limitations.md) | Existing chip constraints and unresolved information                     |
| `include/esp8266_gpio_policy.h`, `src/esp8266_gpio_policy.cpp` | Hardware-independent ESP8266 pin validation policy | Project source | Current | Invalid/reserved/boot-sensitive/boot-safe output rules | C4 implementation; ESP8266 restrictions cite C3 datasheet/Technical Reference. |
| [GPIO_DRIVER_REVIEW.md](GPIO_DRIVER_REVIEW.md) | GPIO driver engineering review and validation report | Project/source/build | Current | Initialization, host tests, build metrics and physical validation scope | C1 for user-uploaded LED test; C4 for build metrics and host tests. |

## Project configuration source

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement in the generated profile pages should carry C1, C2, C3, C4 or C5 evidence. Existing legacy terms in older sections are retained for compatibility, but C1-C5 is the controlling confidence scheme for future firmware work.

| Document name            | Category            | Source  | Revision/version           | Relevance                                                                                           | Verification status                                                                           |
| ------------------------ | ------------------- | ------- | -------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `../../platformio.ini` | Build configuration | Project | Current workspace contents | Selects Espressif8266 platform, `nodemcuv2`, Arduino framework and per-environment source filters | **CONFIGURATION-SPECIFIC**; does not prove the physical board revision or fitted parts. |

## C1-C5 evidence and confidence system

- **C1:** Directly tested on the actual board.
- **C2:** Exact matching board schematic for the exact PCB/module revision.
- **C3:** Official Espressif MCU/module documentation.
- **C4:** Software or build configuration derived; not fitted-hardware proof.
- **C5:** Unverified or assumed; requires physical inspection, exact schematic or official source.

Every hardware statement