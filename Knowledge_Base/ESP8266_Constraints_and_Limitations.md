# ESP8266 Constraints and Limitations

Evidence labels follow [ESP8266EX_Hardware_Profile.md](ESP8266EX_Hardware_Profile.md): **VERIFIED**, **CONFIGURATION-SPECIFIC**, **UNVERIFIED**, and **CONFLICTING**.

## Verified hardware limitations

- **GPIO16 interrupt limitation — VERIFIED**: GPIO16 is associated with the RTC module; the Technical Reference says it can support deep-sleep wake-up but cannot trigger the general GPIO interrupt. Source: *ESP8266 Technical Reference*, §2.2.5, printed p. 9.
- **ADC voltage — VERIFIED**: External voltage at chip pin TOUT is specified from **0 to 1.0 V**. TOUT external measurement and VDD3P3 measurement cannot be performed simultaneously. Source: *ESP8266EX Datasheet*, §4.9, printed p. 17.
- **FRC1 ownership — VERIFIED**: The documented Non-OS SDK PWM implementation and `hw_timer.c` APIs use the same hardware timer and cannot be used together. The guide also documents PWM restrictions during light sleep and requires PWM to be stopped before deep sleep. Source: *ESP8266 Technical Reference*, §12.1.1, printed p. 89.
- **UART1 direction — VERIFIED**: UART1 exposes transmit only in the documented pin table; UART0 is the interface described for communication and flow control. Source: *ESP8266EX Datasheet*, §4.6, printed p. 15.
- **UART boot output — VERIFIED as a documented default; CONFIGURATION-SPECIFIC in deployment**: The Technical Reference says UART0 emits boot information by default. The actual effect depends on board pin use, boot configuration, crystal and firmware. Source: *ESP8266 Technical Reference*, §1.6, printed p. 3.
- **SPI clock ceilings — VERIFIED as documented maxima**: General SPI is listed up to 80 MHz master / 20 MHz slave, while HSPI is listed up to 20 MHz in the current datasheet. These are source-stated interface maxima, not demonstrated application throughput. Source: *ESP8266EX Datasheet*, §§4.3.1-4.3.2, printed pp. 13-14.

## Documentation differences and unresolved hardware detail

- **SPI count — CONFLICTING terminology/counting**: The Technical Reference §1.3, p. 1, calls out three SPIs, counting general SPI, slave SDIO/SPI, and HSPI. The official datasheet §4.3, pp. 13-14, describes general SPI and HSPI as two SPI interfaces and documents SDIO in a separate section. Treat SDIO/SPI compatibility as a separately documented interface path; do not state a bare controller count without explaining this difference.
- **SRAM capacity — UNVERIFIED total**: The official datasheet confirms integrated SRAM but does not state total physical SRAM capacity in the reviewed text. It gives around **50 kB maximum Heap + Data** for Station mode connected to a router (§3.1.2, printed p. 8). Do not use that SDK-available figure as total SRAM.
- **Board ADC input circuit — VERIFIED for the available schematic; CONFIGURATION-SPECIFIC/UNVERIFIED for the user's unit**: `02_Reference_Manuals/NODEMCU_DEVKIT_V1.0- schematics.pdf`, sheet 7, shows a nominal 220 kOhm / 100 kOhm divider from A0/ADC_EX to the ADC node and ground; sheet 5 labels the header input A0/ADC_EX, and sheet 9 lists the resistor values. The ideal ratio gives 3.2 V at A0 for 1.0 V at TOUT, but this is a calculation from the drawing, not an absolute board rating or electrical test. The cover is Version 1.0 (25-Jan-2015), while sheet 7 is Version 0.9 (20-Nov-2014); the physical board's match to this drawing is unverified.
- **Physical flash — CONFIGURATION-SPECIFIC / not independently verified**: The project selects `nodemcuv2`; prior PlatformIO output reported 4 MB for the target definition. The flash part on the actual board has not been checked. The chip datasheet's theoretical external flash support of up to 16 MB (§3.1.3, printed p. 8) does not identify the fitted board flash.

## DMA limitations and uncertainties

- **VERIFIED scope**: Linked-list DMA is documented for I2S in the official datasheet (§4.5, printed p. 14), and for SDIO packet transfer in the Technical Reference (§3.1, printed p. 13).
- **UNVERIFIED generalization**: The cited sources do not establish a general-purpose DMA engine, full channel inventory, unrestricted memory/peripheral routing, or DMA support for each UART/SPI/ADC use. Do not infer such support from the two documented paths.

## CPU interrupt architecture gaps

- **UNVERIFIED / not documented by these sources**: The reviewed materials do not establish a complete CPU interrupt-controller architecture, vector table, core-wide priority scheme, or complete mapping of peripheral interrupt sources to CPU exceptions.
- The Technical Reference does document GPIO trigger/status behavior (§2.2.4, printed p. 8), UART's combined request/status registers (§11.4, printed pp. 82-83), and the Non-OS PWM use of NMI (§12.1.2, printed p. 89). These peripheral-specific descriptions are not a substitute for a complete CPU interrupt architecture reference.

## Errata availability

- **UNVERIFIED**: No ESP8266EX errata sheet was found in the local knowledge base or among the sources reviewed for this profile. No silicon erratum or workaround is asserted here. Check for an Espressif errata document applicable to the exact chip revision before safety- or reliability-critical design decisions.
- The official datasheet is revision 2025.11 and labels the product **NRND**. NRND is a product-status notice, not an erratum. Datasheet §§1-2 and footer, printed pp. 1-2 and 26.