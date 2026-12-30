# ESP8266 NodeMCU V3 — Hardware Constraints

## Purpose

This page records constraints that must be considered before GPIO or peripheral firmware implementation. It deliberately distinguishes chip facts, schematic facts, project configuration and unverified board details.

## Boot and reset constraints

- **SCHEMATIC-DERIVED / VERIFIED board boot conditions:** the available schematic requires GPIO15 LOW, GPIO2 HIGH and GPIO0 HIGH for normal run mode. GPIO0 LOW requests flash mode.
- GPIO2 is boot-sensitive and also carries the physically verified onboard blue LED. Make the initial state safe and avoid strong low output during reset/boot.
- GPIO15 is boot-sensitive; external loads or output drivers must not pull it high at reset.
- GPIO0 should not be held low unintentionally because it can place the board in flashing/download mode.
- GPIO16 has a RTC/deep-sleep wake role in the board and cannot trigger the general GPIO interrupt according to the Technical Reference.

## Electrical constraints

- **VERIFIED chip operating voltage:** 2.5 V to 3.6 V for ESP8266EX.
- **SCHEMATIC-DERIVED board rail:** the legacy NodeMCU schematic shows 3.3 V and 5 V branches; working output is described as 3.3 V / 800 mA.
- **UNVERIFIED actual LoLin V3:** regulator part, rated output current, USB power capacity, thermal limit and exact supply decoupling.
- **UNVERIFIED:** maximum GPIO source/sink current for the actual board header.
- **UNVERIFIED:** whether a header pin includes series resistance, a pull resistor, protection diode or external load.
- Do not drive 5 V logic directly into ESP8266 GPIO unless a level-compatible circuit is verified.

## ADC constraints

- **VERIFIED chip:** TOUT/pin 6 is a 10-bit SAR ADC and external input range is 0–1.0 V.
- **SCHEMATIC-DERIVED:** legacy V1.0 board has a nominal 220 kΩ / 100 kΩ A0 divider.
- **Derived only:** nominal divider ratio is 0.3125, suggesting 3.2 V at A0 gives 1.0 V at TOUT.
- Tolerance, resistor population, protection, maximum voltage and measured behavior are unverified.
- TOUT external voltage measurement and VDD3P3 measurement are mutually exclusive.

## GPIO restrictions

- GPIO16 has no general GPIO interrupt capability.
- GPIO2 and GPIO15 are boot-strapping pins and can affect startup.
- GPIO0 controls run versus flash mode.
- GPIO1 and GPIO3 are UART0 TX/RX and boot-printing pins.
- GPIO6–GPIO11 are flash/SDIO-associated and must not be casually used.
- GPIO2 shares I2C SDA, UART1 TX, I2S WS and onboard LED alternate/board roles.
- GPIO12–GPIO15 are HSPI pins and GPIO15 is boot-critical.

## Timer and interrupt constraints

- FRC1 is a 23-bit timer documented for NMI/PWM and cannot be used concurrently with `hw_timer.c` APIs in the legacy Non-OS SDK documentation.
- FRC2 is a 32-bit increasing timer with alarm register.
- GPIO interrupts support rising, falling, double-edge, low-level and high-level triggers.
- The available Technical Reference does not provide a complete CPU interrupt-vector/priority architecture.
- The actual Arduino-core timer ownership and interrupt behavior must be measured or checked in framework source before claiming use of a timer.

## Peripheral conflicts

- Software I2C currently uses GPIO4/SDA and GPIO5/SCL in project sources.
- HSPI pins GPIO12–GPIO15 overlap D6–D8 and GPIO15 is boot-critical.
- UART0 on GPIO1/GPIO3 is the framework serial interface and boot output can appear there.
- UART1 is transmit-only and GPIO2 is a boot strap.
- SPI flash uses GPIO6–GPIO11 and must not be shared as ordinary application pins.
- CAN is not established in the reviewed chip documentation.
- DMA is documented for I2S and SDIO paths, not as a general-purpose arbitrary DMA engine.

## Platform and build constraints

- `nodemcuv2` board JSON: 80 MHz CPU, DIO flash mode, 4 MB maximum flash, 81,920-byte reported RAM and ESP8266-12E module target.
- The user’s physical module may not match the ESP-12E module assumption.
- Arduino ESP8266 code may use framework scheduling and yield/idle behavior that differs from a bare-metal implementation.
- Fitting a hardware peripheral is not proof of electrical safety or board compatibility.

## Missing documentation

- ESP8266EX errata sheet
- Exact LoLin V3 schematic for the current board revision
- Module marking/ESP-12 variant identification
- Fitted flash part and firmware partition layout
- USB-serial chip and reset circuit for the exact board
- GPIO and regulator current/voltage limits measured for the board
- Complete CPU interrupt-controller/priority reference

## Physically identified interfaces

- **C1 — USB-to-serial:** CH340C is present on the actual board.
- **C1 — Module text:** `ESP8266MOD / NEW NodeMCU V3 / ISM: 2.4 GHz`.
- CH340C identification confirms the bridge device type; exact reset/DTR/RTS wiring and voltage circuitry remain C5 until verified by schematic or measurement.
- The module text `ESP8266MOD / NEW NodeMCU V3 / ISM: 2.4 GHz` is C1; exact ESP-12 family/revision remains C5.
- CH340C is C1; the exact reset/DTR/RTS/UART circuit remains C5.

## Evidence-keyed constraint table

| Constraint | Evidence level | Required source or validation |
|---|---|---|
| ESP8266 operating voltage 2.5–3.6 V | C3 | Official datasheet operating-voltage specification; see §5.1 electrical characteristics, printed p. 18 |
| GPIO0 run/flash strap behavior | C3 chip; C2 exact board pull | Official datasheet/Technical Reference plus exact LoLin PCB schematic |
| GPIO2 boot HIGH and onboard LED active-low | C3/C2 boot and C1 LED | Technical Reference/schematic plus direct physical test for LED only |
| GPIO15 boot LOW | C3 chip; C2 exact board pull | Official datasheet/Technical Reference plus exact LoLin PCB schematic |
| TOUT 0–1.0 V | C3 | Official datasheet §4.9, printed p. 17 |
| A0 divider population | C5 until exact schematic/measurement | Legacy sheet is not exact LoLin V3 evidence |
| GPIO drive/source/sink limits and header protection | C5 | Matching board schematic or measurement and manufacturer pin limits |
| Exact regulator/current capability | C5 | PCB marking, regulator datasheet and board measurement |
| ESP8266EX errata applicability | C5/missing | Obtain exact silicon/module revision and manufacturer errata |
| Flash fitted on the actual board | C5/C4 | C4 PlatformIO target only; C1/C2/C3 needed for fitted part |

The exact LoLin V3 PCB and module markings must be inspected. No board-level value in C5 may be promoted to C2 or C1 without matching schematic or direct measurement.

## Source references

- Official ESP8266EX datasheet: §3.1–§3.5 and §§4.1–4.9
- Technical Reference V1.3: §2.2.4–2.2.5, §§11.4, §12.1, Appendix 4
- Legacy NodeMCU DevKit schematic: sheet 2 boot note, sheet 5 header, sheet 7 ADC divider
