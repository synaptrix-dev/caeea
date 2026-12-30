# ESP8266 Peripheral Reference

This document records peripheral behavior explicitly present in the cited documents. A documented capability is not evidence that it has been tested on this project's board or under its Arduino framework.

## GPIO and interrupts

- **VERIFIED**: The chip has 17 GPIO pins overall; the Technical Reference calls GPIO0-GPIO15 the 16 general IOs and treats GPIO16 separately as RTC-associated. GPIO pins are multiplexed with functions such as UART, I2C, I2S, PWM, and SPI. Sources: *ESP8266EX Datasheet*, §4.1, printed p. 12; *ESP8266 Technical Reference*, §§2.1-2.2.5, printed pp. 6-9.
- **VERIFIED**: The Technical Reference lists rising-edge, falling-edge, double-edge, low-level, and high-level GPIO interrupt modes. GPIO interrupt status is represented in a 16-bit status field and cleared by writing the corresponding bit to the clear register. Source: Technical Reference §2.2.4, printed p. 8.
- **VERIFIED**: GPIO16 belongs to the RTC module and can be used for deep-sleep wake-up, but it cannot trigger the general GPIO interrupt. Source: Technical Reference §2.2.5, printed p. 9.
- **UNVERIFIED**: The cited documents do not provide a complete CPU interrupt vector table, full core interrupt-controller model, or comprehensive interrupt-priority map.

## UART

- **VERIFIED**: UART0 and UART1 are documented. UART0 has RX/TX and RTS/CTS signals; UART1 has TX only and is typically used for logging. Source: *ESP8266EX Datasheet*, §4.6, printed p. 15; *ESP8266 Technical Reference*, §1.6, printed p. 3.
- **VERIFIED**: The datasheet states a data transfer speed up to **115200 × 40 (4.5 Mbps)** and says UART0 supports flow control. Source: datasheet §4.6, p. 15.
- **VERIFIED**: The Technical Reference describes UART interrupt status, enable, raw, and clear registers; multiple UART event sources are combined into one request and software reads status to identify events. Source: Technical Reference §11.4, printed pp. 82-83.
- **CONFIGURATION-SPECIFIC**: The Technical Reference says UART0 emits boot-time output by default. It describes baud rates associated with 40 MHz and 26 MHz crystal configurations; actual boot output and usable baud rates depend on board, crystal, firmware, and serial link. Source: Technical Reference §1.6, printed p. 3.

## SPI and HSPI

- **VERIFIED**: The official datasheet describes a general SPI master/slave interface with a maximum of **80 MHz as master** and **20 MHz as slave**, and HSPI with a documented maximum of **20 MHz**. Sources: *ESP8266EX Datasheet*, §§4.3.1-4.3.2, printed pp. 13-14.
- **VERIFIED**: The Technical Reference's SPI API documentation states support for master and slave modes, data buffers up to 64 bytes, up to three CS pins, and clock rates up to 80 MHz master / 20 MHz slave. Source: *ESP8266 Technical Reference*, §4.1.2, printed p. 21.
- **CONFLICTING**: The Technical Reference §1.3, p. 1, counts three SPIs by listing general SPI, slave SDIO/SPI, and general HSPI. The current datasheet §4.3, pp. 13-14, describes two SPI interfaces (general SPI and HSPI) and describes SDIO separately. Use the interface-specific descriptions rather than relying on an unqualified total controller count.

## I2C

- **VERIFIED**: One I2C interface is documented; it is implemented through software programming, supports master and slave operation, and has a maximum clock frequency of **100 kHz**. Sources: *ESP8266EX Datasheet*, §4.4, printed p. 14; *ESP8266 Technical Reference*, §1.4, printed p. 2.
- **CONFIGURATION-SPECIFIC**: The Technical Reference provides an I2C master guide and examples (§9, printed pp. 67-70); software timing depends on the selected SDK implementation and execution environment.

## ADC

- **VERIFIED**: One **10-bit precision SAR ADC** is documented on TOUT (pin 6). External TOUT input range is **0 to 1.0 V**. TOUT external measurement and VDD3P3 measurement are mutually exclusive modes. Source: *ESP8266EX Datasheet*, §4.9, printed p. 17.
- **VERIFIED for the schematic only**: `02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf`, sheet 7, shows a nominal R13 = **220 kOhm** from A0/ADC_EX to the ADC node and R14 = **100 kOhm** from that node to ground; sheet 5 shows the A0/ADC_EX header label and sheet 9 lists the resistor values. The ADC sheet title block is Version 0.9, 20-Nov-2014. The ideal ratio is 0.3125, meaning 3.2 V at A0 would yield 1.0 V at the chip ADC node in the ideal divider calculation.
- **CONFIGURATION-SPECIFIC / UNVERIFIED for the user's unit**: The schematic cover identifies NODE MCU DEVKIT V1.0 (25-Jan-2015), but the ADC sheet has a different revision. The physical board has not been matched to this drawing; the calculated 3.2 V is not a guaranteed maximum or evidence of protection/tolerance margin.
- The chip TOUT limit of 1.0 V must not be interpreted as the board connector limit without confirming the actual board circuit.

## FRC1 and FRC2 timers

- **VERIFIED**: FRC1 is described as a **23-bit hardware timer**. Its appendix registers include a decreasing counter, enable, automatic reload, prescaler selection, and edge/level interrupt type. Source: *ESP8266 Technical Reference*, §12.1.1, printed p. 89; Appendix 4, printed p. 104.
- **VERIFIED**: FRC2 is described in Appendix 4 as a **32-bit increasing counter** with an alarm register and interrupt status when the count equals the alarm. Source: Technical Reference, Appendix 4, printed p. 104.
- **UNVERIFIED**: The cited Technical Reference does not give a single, complete timer inventory for every system use, nor reconcile all SDK timer abstractions with the hardware timer registers.

## PWM implementation

- **VERIFIED**: The Technical Reference documents software PWM based on FRC1, using an NMI and GPIO output. It describes multi-channel PWM, up to eight channels in that implementation, and resolution as low as 45 ns. Source: *ESP8266 Technical Reference*, §§12.1.1-12.1.2, printed p. 89. The overview in §1.7, p. 4, separately reports four PWM output interfaces and 44 ns; retain the section-specific values rather than treating those differently scoped statements as an exact universal guarantee.
- **VERIFIED**: The guide warns that PWM cannot be used concurrently with APIs in `hw_timer.c` because they share the same hardware timer. It also documents restrictions during light sleep and says PWM must be stopped before deep sleep. Source: Technical Reference §12.1.1, printed p. 89.
- **CONFIGURATION-SPECIFIC**: This is a Non-OS SDK implementation description; it does not establish Arduino-core PWM channel count, resolution, frequency, or timer allocation.

## I2S and SDIO DMA

- **VERIFIED**: ESP8266EX has one I2S input and one output interface and supports linked-list DMA. Source: *ESP8266EX Datasheet*, §4.5, printed p. 14.
- **VERIFIED**: The Technical Reference describes SDIO RX/TX packet movement through a linked-list DMA module, including operation without CPU packet copying/processing in the described SDIO flow. Source: *ESP8266 Technical Reference*, §3.1, printed p. 13; see also §3.3, printed pp. 15-17.
- **UNVERIFIED**: These citations establish DMA for these documented paths only. They do not establish an unrestricted, general-purpose DMA controller or support for arbitrary UART/SPI/ADC transfers.