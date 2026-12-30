# ESP8266 NodeMCU V3 — Board Profile

## Evidence status

- **PHYSICALLY VERIFIED**: Confirmed by direct hardware testing for this project.
- **VERIFIED**: Explicitly confirmed by an authoritative source.
- **SCHEMATIC-DERIVED**: Present in the available board schematic but not verified on the user's physical board.
- **CONFIGURATION-SPECIFIC**: Depends on PlatformIO, the framework, build target or SDK.
- **UNVERIFIED**: Not established by the available documentation or hardware test.

## Evidence and confidence system

- **C1 — Physically verified:** confirmed on the actual board.
- **C2 — Exact board schematic:** confirmed by a matching schematic for the exact PCB/module revision.
- **C3 — Official MCU/module documentation:** Espressif datasheet or Technical Reference.
- **C4 — Derived configuration:** PlatformIO/framework/build result; not proof of fitted board hardware.
- **C5 — Unverified/assumed:** missing evidence or not established for this board.

## Physical board identity

- **Observed module text:** C1 — `ESP8266MOD`, `NEW NodeMCU V3`, `ISM: 2.4 GHz`.
- **Observed USB-to-serial IC:** C1 — `CH340C`.
- **Exact PCB revision:** C5 — pending inspection of the PCB silkscreen/revision marking.
- **ESP module family/revision:** C5 — the observed text confirms the module/board label but not a specific ESP-12E/ESP-12F part revision.
- **Board manufacturer/revision:** C5 — pending comparison of the PCB and markings with a matching schematic.
- **Project build target:** C4 — `nodemcuv2` with Arduino ESP8266.

Do not assume every LoLin V3 board uses the same regulator, flash part, antenna, USB-serial circuit, LED resistor or ADC divider.

## Project identity

- **Target board name:** ESP8266 NodeMCU V3 LoLin
- **PlatformIO board ID:** `nodemcuv2`
- **Framework:** Arduino ESP8266
- **Chip:** ESP8266EX
- **Module:** `ESP8266MOD`, with `NEW NodeMCU V3` and `ISM: 2.4 GHz` markings observed; exact ESP-12 family/revision remains pending
- **Platform package:** Espressif8266 4.2.1 was reported in current builds
- **Framework package:** Arduino ESP8266 3.1.2 was reported in current builds
- **F_CPU build setting:** 80 MHz in the PlatformIO `nodemcuv2` board definition

These board/package facts describe the build environment. They do not prove the physical module revision or fitted components.

## Physically verified board facts

- The blue onboard LED works and is active-low on GPIO2, board label D4.
- GPIO LOW turns the blue onboard LED ON.
- GPIO HIGH turns the blue onboard LED OFF.
- This mapping is verified only for the tested physical LoLin board; it must not be generalized to every ESP8266 board.
- GPIO4/D2 was used for an earlier external-LED implementation. This does not make GPIO4 an onboard LED.

## Chip-level facts

- Tensilica L106 32-bit RISC CPU, maximum documented clock 160 MHz.
- External SPI flash stores user firmware; external flash capacity is up to 16 MB theoretically.
- One 10-bit SAR ADC on TOUT/pin 6; external TOUT range is 0–1.0 V.
- Two UARTs, two SPI/HSPI interfaces, software I2C, I2S with linked-list DMA and SDIO DMA paths are documented.
- No integrated CAN controller is established by the reviewed datasheet or Technical Reference.

Source: `01_MCU_datasheets/ESP8266ex_datasheet.pdf`, §3.1.1–§3.1.3 and §4.2–§4.9, especially printed pp. 7–17.

## Board-level configuration

- PlatformIO reports 4 MB flash for the `nodemcuv2` board definition and selects a DIO 1 MB OTA linker layout.
- The PlatformIO board JSON defines 80 MHz CPU, DIO flash mode and 4 MB maximum flash.
- The exact fitted flash part was not identified from the user's board marking or board test.
- The board is not assumed to have the exact regulator, USB-serial device or protection parts shown in a schematic unless they are confirmed by the physical board or a matching schematic.

## Boot-strapping and startup

- **SCHEMATIC-DERIVED / chip boot behavior:** the ESP8266 boot state depends on GPIO0, GPIO2 and GPIO15.
- GPIO0: LOW selects flashing/download mode; HIGH is run mode.
- GPIO2: required HIGH for normal boot in the available NodeMCU schematic.
- GPIO15: required LOW at boot/reset/wakeup in the available NodeMCU schematic.
- GPIO2 is more sensitive because the physically verified onboard blue LED is active-low. Firmware must avoid making GPIO2 LOW during the boot strap window.

Source: `02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf`, printed/sheet 2 boot note. ESP8266 Technical Reference, strapping register entry Appendix 6, p. 104.

## Schematic conflicts

- The old NodeMCU V1.0 schematic shows an LED circuit associated with GPIO16 in the board/key sheet.
- The LoLin V3 blue onboard LED is physically verified as GPIO2/D4, active-low.
- Therefore, do not use the old schematic's GPIO16 LED connection to infer the LoLin V3 LED location.
- The old schematic cover and ADC sheet have inconsistent title-block revisions (V1.0 and V0.9). It is not a confirmed LoLin V3 schematic.

## Board-level unknowns

- Fitted external flash part and actual usable capacity
- 5 V to 3.3 V regulator current/thermal behavior on the actual board
- Maximum GPIO source/sink current and board decoupling values
- Exact onboard LED resistor and circuit topology
- Logic-level pull resistors and external loads on all GPIO headers
- Exact reset/flash button circuitry
- Availability and pin assignment of accessible SDIO pins

Do not claim these values until confirmed by the board marking, matching LoLin schematic or physical measurement.

## Physically identified components

- **MCU/module marking:** C1 — the marking reads `ESP8266MOD`, `NEW NodeMCU V3`, and `ISM: 2.4 GHz`.
- **USB-to-serial IC:** C1 — `CH340C`.
- This confirms the ISM radio-band marking and USB-serial bridge identification observed on the physical board.
- It does not by itself confirm the ESP module family/revision, PCB revision, fitted flash part or internal RF/USB circuitry.

## Board and chip evidence table

| Specification | Evidence level | Source |
|---|---|---|
| Blue onboard LED: GPIO2/D4, active-low | C1 | Direct physical test on the actual board |
| ESP8266EX Tensilica L106, 160 MHz maximum | C3 | `01_MCU_datasheets/ESP8266ex_datasheet.pdf`, §3.1.1, printed p. 7 |
| External SPI flash, up to 16 MB theoretical | C3 | Official datasheet, §3.1.3, printed p. 8 |
| 10-bit TOUT ADC, 0–1.0 V external input | C3 | Official datasheet, §4.9, printed p. 17 |
| `nodemcuv2` target / Arduino framework / 80 MHz build setting | C4 | `../../platformio.ini` and PlatformIO board JSON `nodemcuv2.json` |
| 4 MB fitted board flash | C4 | PlatformIO build target; not C1/C2 proof of the physical flash part |
| ESP-12E module and LoLin V3 PCB revision | C5 | Pending board module marking and PCB revision inspection |
| Exact regulator, USB-serial bridge, LED resistor and pull resistors | C5 | No exact matching LoLin V3 schematic or board measurement |
| Module text: ESP8266MOD / NEW NodeMCU V3 / ISM 2.4 GHz | C1 | Direct visual observation on the physical board/module |
| USB-to-serial IC: CH340C | C1 | Direct visual identification on the physical board |
| Reusable GPIO demo: gpio_demo.cpp uploaded, LED blinked | C1 | Direct test with user firmware confirming GPIO2/D4 mapping |

## References

- `01_MCU_datasheets/ESP8266ex_datasheet.pdf`: official local Espressif datasheet, revision 2025.11
- `01_MCU_datasheets/ESP8266.PDF`: ESP8266 Technical Reference V1.3 (2017)
- `02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf`: legacy NodeMCU DevKit schematic
- `03_Pin_Out_Specs/nodemcu-v3-lolin.png`: LoLin V3 pinout image
- `03_Pin_Out_Specs/Nodemcu V3 pinout.png`: pinout summary image
- `03_Pin_Out_Specs/NodeMCU-Pin specs.png`: pin-specification summary image
