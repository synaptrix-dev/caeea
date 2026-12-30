# ESP8266EX Hardware Profile

## Evidence labels

- **VERIFIED**: Explicitly stated by an authoritative source cited below.
- **CONFIGURATION-SPECIFIC**: Depends on the board, SDK, framework, or build configuration.
- **UNVERIFIED**: Not established by the available documentation.
- **CONFLICTING**: References use inconsistent descriptions or counts.

## Device identity and source scope

The chip-level profile below is based primarily on Espressif's *ESP8266EX Datasheet*, revision 2025.11. The local file `01_MCU_datasheets/ESP8266.PDF` is not that datasheet: it is *ESP8266 Technical Reference*, Version 1.3 (2017), with extracted text at `08_Extracted_Documentation/ESP8266.txt`. See [DOCUMENT_INDEX.md](DOCUMENT_INDEX.md) for source locations and status.

## CPU and frequency

- **VERIFIED**: ESP8266EX integrates a Tensilica L106 32-bit RISC processor. The datasheet states a maximum CPU clock speed of **160 MHz**. Source: *ESP8266EX Datasheet*, §3.1.1, printed p. 7.
- **UNVERIFIED**: The reviewed datasheet does not identify a more specific Xtensa ISA/core revision. It refers readers to an Xtensa ISA summary, which is not included in this knowledge base.
- **CONFIGURATION-SPECIFIC**: This project's `platformio.ini` selects `board = nodemcuv2` and `framework = arduino`. A prior PlatformIO build report for this selection displayed an 80 MHz ESP8266 clock. That build setting is not the silicon maximum and does not prove a particular physical module's clock configuration.

## Memory architecture

- **VERIFIED**: The SoC integrates a memory controller, SRAM, and ROM, accessed through iBus, dBus, and AHB interfaces. Source: *ESP8266EX Datasheet*, §3.1.2, printed pp. 7-8.
- **UNVERIFIED**: The reviewed datasheet does not state the total physical SRAM capacity as a single byte count.
- **VERIFIED**: The datasheet says SDK-available Heap + Data memory is around **50 kB maximum** while connected to a router in Station mode. This is usable application memory under that condition, not total SRAM capacity. Source: §3.1.2, printed p. 8.
- **VERIFIED**: The datasheet states there is no programmable on-chip ROM for user programs; user programs are stored in external SPI flash. Source: §3.1.2, printed p. 8.

## External flash

- **VERIFIED**: ESP8266EX uses external SPI flash for user programs and supports a theoretical capacity of up to **16 MB**. The datasheet lists minimum flash capacities of **512 kB** without OTA and **1 MB** with OTA. Source: *ESP8266EX Datasheet*, §3.1.3, printed p. 8.
- **VERIFIED**: The datasheet names Standard SPI, Dual SPI, and Quad SPI flash modes. The correct mode must be selected when flashing. Source: §3.1.3, printed p. 8.
- **CONFIGURATION-SPECIFIC**: The project selects the NodeMCU 1.0 / `nodemcuv2` PlatformIO board definition. Prior PlatformIO output reported 4 MB flash for that selected target. The actual flash fitted to a particular physical board was not independently checked against its module marking or schematic.

## ADC

- **VERIFIED**: One embedded **10-bit SAR ADC** is documented, on TOUT (chip pin 6). When TOUT measures an external input, the specified input range is **0 to 1.0 V**. Measuring external TOUT voltage and measuring VDD3P3 are alternative modes and cannot be done simultaneously. Source: *ESP8266EX Datasheet*, §4.9, printed p. 17.
- **VERIFIED (schematic-level)**: The available *NODE MCU DEVKIT V1.0* schematic shows A0/ADC_EX feeding R13 = **220 kOhm** in series to the ADC node and R14 = **100 kOhm** from that node to ground (PDF sheet 7; the sheet title block says Version 0.9, 20-Nov-2014). The board header labels A0/ADC_EX (PDF sheet 5), and the bill of materials lists the resistor values (PDF sheet 9).
- **Derived, not a board rating**: For ideal resistor values, the divider ratio is $100/(220+100)=0.3125$, so 3.2 V at A0 would correspond to 1.0 V at the ESP8266 TOUT node. This calculation does not establish an absolute maximum, tolerance margin, input protection, or measured behavior.
- **UNVERIFIED for the user's unit**: The schematic cover says DevKit V1.0, but the ADC sheet itself is revision 0.9 and no physical board revision has been identified. Do not apply the derived A0 value to a board until its design/revision is matched to this schematic.

## Communication interfaces

| Interface | Verified ESP8266EX capability | Evidence |
|---|---|---|
| GPIO | 17 GPIO pins overall; GPIO muxing includes peripheral functions. The GPIO16 interrupt exception is detailed in the Technical Reference. | Datasheet §4.1, p. 12; Technical Reference §§2.1-2.2.5, pp. 6-9 |
| SDIO | One slave SDIO interface; 4-bit SDIO v1.1 at 25 MHz and 4-bit SDIO v2.0 at 50 MHz are documented in the Technical Reference. | Technical Reference §1.2, printed p. 1 |
| SPI / HSPI | Datasheet §4.3 describes general SPI and HSPI as two master/slave SPI interfaces; mode-specific limits are in [ESP8266_Peripheral_Reference.md](ESP8266_Peripheral_Reference.md). | Datasheet §§4.3.1-4.3.2, pp. 13-14 |
| I2C | One software-implemented I2C interface; master and slave operation; maximum clock 100 kHz. | Datasheet §4.4, p. 14 |
| I2S | One I2S input and one I2S output interface; linked-list DMA is supported. | Datasheet §4.5, p. 14 |
| UART | UART0 and UART1; UART1 has transmit only. Datasheet states transfer speed up to 115200 × 40 (4.5 Mbps). | Datasheet §4.6, p. 15 |
| CAN | **UNVERIFIED / not listed** in the reviewed datasheet or local Technical Reference. No integrated CAN controller is established by these sources. | Datasheet §4, pp. 12-17; Technical Reference §1, pp. 1-5 |

## Timers and PWM

- **VERIFIED**: The Technical Reference describes FRC1 as a 23-bit hardware timer. Appendix 4 shows FRC1 as a decreasing counter and FRC2 as a 32-bit increasing counter with an alarm comparison. Source: *ESP8266 Technical Reference*, §12.1.1, printed p. 89; Appendix 4, printed p. 104.
- **VERIFIED**: The reference documents software-generated multi-channel PWM based on FRC1 and an NMI. Its implementation notes PWM output on GPIO and up to eight channels in that documented SDK implementation. Source: Technical Reference §§12.1.1-12.1.2, printed p. 89.
- **CONFIGURATION-SPECIFIC**: PWM channel count, timing behavior, and timer ownership depend on the documented Non-OS SDK implementation. They are not a guarantee of Arduino-core API behavior.

## DMA

- **VERIFIED**: Linked-list DMA is documented for I2S. Source: *ESP8266EX Datasheet*, §4.5, printed p. 14.
- **VERIFIED**: The Technical Reference documents linked-list DMA for SDIO packet transfers and says packet movement can occur without CPU processing. Source: *ESP8266 Technical Reference*, §3.1, printed p. 13.
- **UNVERIFIED**: The reviewed sources do not establish a general-purpose DMA controller with arbitrary peripheral channels, a complete channel map, or DMA availability for every peripheral. See [ESP8266_Constraints_and_Limitations.md](ESP8266_Constraints_and_Limitations.md).

## Board versus chip

The chip specifications above are not board-level electrical guarantees. The current project configuration selects `nodemcuv2` with Arduino framework. A NodeMCU DevKit V1.0 schematic is available, but its ADC sheet has a Version 0.9 title block and the actual board has not been identified. The schematic provides design evidence for A0 scaling; actual physical flash capacity, pin exposure, regulator/current capability, and correspondence to that schematic remain unverified for the user's particular board.