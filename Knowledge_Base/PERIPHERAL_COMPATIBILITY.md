# ESP8266 NodeMCU V3 — Peripheral Compatibility

## GPIO

- Chip: 17 GPIO pins; 16 general GPIOs plus GPIO16/RTC-related GPIO16.
- GPIO0/GPIO2/GPIO15 are boot-sensitive.
- GPIO16 cannot trigger the general GPIO interrupt and is suitable for RTC/deep-sleep wake applications only after board verification.
- GPIO edge/level interrupt support is documented for the general GPIO module.

References: official datasheet §4.1, printed p. 12; Technical Reference §2.2.4–§2.2.5, printed pp. 8–9.

## UART

- UART0: GPIO3 RX and GPIO1 TX, RTS/CTS on GPIO13/GPIO15; UART0 supports flow control.
- UART1: transmit-only UART documented on GPIO2.
- UART1 receive pin is not a normal hardware receive interface.
- Maximum documented transfer rate is 115200 × 40 (4.5 Mbps).
- UART0 emits boot/firmware prints by default in the documented configuration.

References: official datasheet §4.6, printed p. 15; Technical Reference §11.4, printed pp. 82–87.

Compatibility: use UART0 for serial/automatic download. GPIO1/GPIO3 and GPIO15 boot behavior require care. Do not add high-power loads or alternate outputs on boot UART pins.

## SPI and HSPI

- General SPI/SDIO multiplexed pins: GPIO6–GPIO11 and GPIO0/GPIO1.
- General SPI is documented up to 80 MHz master and 20 MHz slave.
- HSPI pins: GPIO14 CLK/D5, GPIO12 MISO/D6, GPIO13 MOSI/D7, GPIO15 CS/D8.
- HSPI is documented up to 20 MHz in the datasheet.
- GPIO6–GPIO11 belong to flash/SDIO and are unsuitable for ordinary header GPIO use.

References: official datasheet §§4.2–4.3.2, printed pp. 13–14; Technical Reference §4.1.2, printed p. 21.

Compatibility: software SPI is possible where another peripheral/pin use does not conflict. Do not assume arbitrary SPI pin remapping overrides flash or boot constraints.

## Software I2C

- One I2C is documented, implemented through software programming.
- Master and slave modes are documented with a maximum clock of 100 kHz.
- Project sources use GPIO4/D2 as SDA and GPIO5/D1 as SCL.
- Pull-up resistors, bus capacitance, 3.3 V compatibility and sensor supply must be verified for the actual I2C circuit.

References: official datasheet §4.4, printed p. 14; Technical Reference §9, printed pp. 67–70.

Compatibility: GPIO4/GPIO5 are not boot-strapping pins and are suitable for application I2C in the project, subject to electrical load and sensor voltage.

## ADC

- One 10-bit SAR ADC on TOUT/pin 6.
- External TOUT range: 0–1.0 V.
- Board A0 may be divided on the legacy NodeMCU schematic by 220 kΩ and 100 kΩ.
- The exact LoLin V3 ADC divider is unverified.

Reference: official datasheet §4.9, printed p. 17.

Compatibility: do not apply 3.3 V or 5 V directly to A0/TOUT until the actual board divider and protection are verified.

## FRC1 and FRC2

- FRC1: 23-bit decreasing hardware timer, edge/level interrupt and reload/prescaler fields.
- FRC2: 32-bit increasing timer with alarm, edge/level interrupt and prescaler fields.
- Legacy PWM implementation mounts NMI on FRC1 and conflicts with `hw_timer.c` APIs.

References: Technical Reference §12.1.1–§12.1.2, printed p. 89; Appendix 4, printed p. 104.

Compatibility: Arduino PWM/timer ownership is framework-dependent; do not infer legacy Non-OS SDK timer ownership for Arduino code.

## PWM

- The chip datasheet documents PWM as a software/function implementation, with GPIO and timer-based output.
- The legacy Technical Reference documents 44–45 ns resolution in a specific SDK implementation and up to eight channels in that implementation.
- PWM on FRC1 conflicts with legacy `hw_timer.c` use and is restricted during some sleep modes.

Reference: Technical Reference §1.7 and §12.1, printed pp. 4 and 89.

Compatibility: use Arduino-core PWM APIs only after checking framework pin/timer allocation for the actual environment. The hardware LED D4/GPIO2 can be PWM-controlled only if boot strap and polarity are considered.

## I2S and DMA

- I2S input/output is documented with linked-list DMA.
- SDIO packet transfer is documented with linked-list DMA and packet memory-list processing.
- This establishes DMA for these documented paths only; it does not establish a general-purpose DMA engine.

References: official datasheet §4.5, printed p. 14; Technical Reference §3.1, printed p. 13.

## CAN

- No CAN controller or CAN pinout is established by the official datasheet or local Technical Reference.
- External CAN transceiver/controller hardware would be required if CAN is intended, but routing and electrical compatibility have not been established.

## Project peripheral usage

- I2C: MPU6050 and LCD I2C sources use GPIO4/SDA and GPIO5/SCL.
- LED: current application uses GPIO2/D4 onboard blue LED, active-low.
- ESP-NOW: sender/receiver use Wi-Fi and UART diagnostics; no explicit application GPIO is selected by the source for the radio operation.
- LCD: I2C address 0x27 is code-specified and must be physically verified.

## Hardware testing status

No peripheral implementation is considered physically validated solely because documentation or compilation exists. The reusable `gpio_demo.cpp` uploaded successfully and the blue onboard LED blinked through GPIO2/D4; this validates the GPIO output mapping and active-low behavior for this board and application. Other peripherals remain unvalidated unless individually tested.

## Evidence and peripheral summary

| Peripheral | Implementation | GPIO/electrical requirements | Modes | Interrupt/DMA | Conflicts | Evidence |
|---|---|---|---|---|---|---|
| GPIO | Dedicated pads; software interrupt controller | GPIO0–GPIO16; boot straps and board pull loads | Input, output, interrupt edge/level | Edge/falling/rising/double-edge/level | GPIO0/2/15 straps; GPIO16 RTC-only interrupt limitation | C3 chip; C1 onboard LED D4 only |
| UART0 | Dedicated UART hardware | GPIO1 TX, GPIO3 RX; optional GPIO15 RTS/GPIO13 CTS | Communication, loopback, flow control, baud/parity/stop data | RX/TX FIFO/status interrupts; no DMA established | Boot print, download/reset circuit | C3 |
| UART1 | Dedicated transmit-only UART hardware | GPIO2 TX only in documented pin map | Printing/logging transmit mode | UART interrupt/status registers | GPIO2 is boot strap and onboard LED | C3 |
| SPI | Dedicated general SPI and HSPI controllers | General SPI GPIO6–11/GPIO0/GPIO1; HSPI GPIO12–15 | Master/slave, programmable polarity/byte order | SPI transmit/status/receive interrupts; no general DMA established | Flash/SDIO pins and boot/strapping pins | C3 |
| I2C | Software implementation | Project GPIO4 SDA/GPIO5 SCL; 3.3 V compatibility/pull-ups required | Software master/slave; max 100 kHz | No dedicated-I2C interrupt/dma capability established | GPIO2 shares I2C SDA in chip mux; project avoids it | C3 implementation; C4 project pins; C5 actual bus loads |
| ADC | Dedicated 10-bit SAR ADC | TOUT/pin 6; external input 0–1.0 V | TOUT external voltage or VDD33 supply test, mutually exclusive | ADC hardware sampling only; no DMA established | A0 board divider unverified | C3 chip; C2/C1 only with exact schematic/measurement |
| FRC1 | Dedicated 23-bit timer | Timer/pin output implementation dependent | Decreasing count, reload, prescaler; legacy PWM/NMI | Edge/level timer interrupt | Legacy conflict with `hw_timer.c` PWM; Arduino-core ownership is framework-dependent | C3 Technical Reference; C4 Arduino use |
| FRC2 | Dedicated 32-bit timer/counter | GPIO-independent hardware; alarm and SDK mapping | Increasing count, alarm, reload/prescaler | Edge/level timer interrupt | SDK/framework timer allocation | C3 Technical Reference; C4 Arduino use |
| PWM | Software implementation plus timer/NMI in legacy SDK | GPIO/PWM pin | 8-channel software PWM in documented SDK; Arduino-core behavior differs | FRC1 timer interrupt/NMI | Light/deep-sleep and `hw_timer.c` conflict | C3 legacy SDK; C4 for Arduino configuration |
| I2S | Dedicated I2S interface | Multiplexed GPIO12–15/GPIO2/GPIO3 | Input/output serial audio | Linked-list DMA | GPIO mux, PWM/SPI/HSPI conflicts | C3 |
| SDIO | Dedicated slave SDIO/SPI interface | GPIO6–GPIO11 | 25 MHz SDIO v1.1 / 50 MHz SDIO v2.0, 1/4-bit and SPI compatibility | Linked-list DMA packet transfer | Reserved flash/download pins | C3 |
| CAN | No established hardware controller | Not established | Not established | No established interrupt/DMA support | External controller/transceiver required; not documented | C5 |
