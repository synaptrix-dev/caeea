# NodeMCU V3 LoLin — GPIO Pin Mapping

## Mapping source precedence

1. Physically verified project facts
2. PlatformIO/Arduino `nodemcuv2` variant aliases
3. Espressif chip datasheet and Technical Reference
4. Available NodeMCU schematic and pinout images

Pinout images and the legacy schematic are supporting references, not proof that the physical LoLin V3 matches their revision.

## Verified Arduino alias mapping

| Board label | Arduino GPIO number | ESP8266 function/alias | Evidence |
|---|---:|---|---|
| D0 | 16 | GPIO16/WAKE | PlatformIO variant + legacy schematic |
| D1 | 5 | GPIO5; I2C SCL in project | `pins_arduino.h`, project source |
| D2 | 4 | GPIO4; I2C SDA in project; earlier external LED | `pins_arduino.h`, project source |
| D3 | 0 | GPIO0; boot mode / flash | PlatformIO variant + schematic boot note |
| D4 | 2 | GPIO2; onboard blue LED on tested LoLin board | **PHYSICALLY VERIFIED** active-low |
| D5 | 14 | GPIO14/HSPI CLK | PlatformIO variant + datasheet HSPI table |
| D6 | 12 | GPIO12/HSPI MISO | PlatformIO variant + datasheet HSPI table |
| D7 | 13 | GPIO13/HSPI MOSI | PlatformIO variant + datasheet HSPI table |
| D8 | 15 | GPIO15/HSPI CS; boot strap | PlatformIO variant + schematic |
| D9 | 3 | GPIO3/U0RXD | PlatformIO variant + datasheet UART table |
| D10 | 1 | GPIO1/U0TXD | PlatformIO variant + datasheet UART table |

Source: PlatformIO/Arduino variant `variants/nodemcu/pins_arduino.h` and official datasheet §§4.3–4.6.

## Onboard and project usage

- **D4 / GPIO2:** physically verified onboard blue LED. LOW = ON, HIGH = OFF.
- **D2 / GPIO4:** external LED used earlier; also used for software I2C SDA by the MPU6050/LCD sources.
- **D1 / GPIO5:** software I2C SCL in MPU6050 and LCD projects.
- **D9 / GPIO3:** UART0 RX.
- **D10 / GPIO1:** UART0 TX.
- `src/get_mac.cpp`, `sender.cpp`, `receiver.cpp` use the framework/ESP8266 radio and UART APIs but do not select explicit application GPIOs beyond framework defaults.

## Boot-critical pins

| GPIO | Risk at reset/boot | Safe application guidance |
|---|---|---|
| 0 / D3 | LOW selects download mode; HIGH required for run mode | Do not hold low while booting unless intentionally forcing flash mode |
| 2 / D4 | Required HIGH for normal boot in the available schematic; also UART1 TX/I2C SDA/I2S WS | Avoid strong low output or low loads during reset/boot; account for active-low onboard LED |
| 15 / D8 | Required LOW at reset/boot/wakeup | Do not pull high or float with an external circuit that defeats the boot condition |
| 16 / D0 | RTC wake pin; no general GPIO interrupt per ESP8266 Technical Reference | Suitable for RTC/deep-sleep wake use only after board circuit verification |

The first three are chip/board boot-strap constraints, not normal GPIOs to use casually.

## Flash and SDIO pins

GPIO6–GPIO11 are flash/SDIO-associated pins. They are not normal exposed application GPIO pins on the common NodeMCU mapping and must not be selected without a board-specific circuit/flash mode analysis.

| GPIO | ESP8266 function | Board risk |
|---:|---|---|
| 6 | SD_CLK | flash/SDIO clock |
| 7 | SD_DATA0/SPI MISO | flash/SDIO |
| 8 | SD_DATA1/SPI MOSI | flash/SDIO |
| 9 | SD_DATA2/SPI HD | flash/SDIO, often not safely usable |
| 10 | SD_DATA3/SPI WP | flash/SDIO, often not safely usable |
| 11 | SD_CMD/SPI CS0 | flash/SDIO command |

## Peripheral conflicts

- GPIO2 is shared by I2C SDA, UART1 TX, I2S WS and the onboard LED; these uses conflict electrically or by alternate function.
- GPIO4/D2 and GPIO5/D1 are the project-selected software-I2C pins.
- GPIO12–GPIO15 are HSPI pins and overlap with D6–D8 mappings.
- GPIO1/GPIO3 are UART0 TX/RX and should not be repurposed casually; they also participate in boot printing behavior.
- GPIO9/GPIO10 are not ordinary D-label application pins.
- GPIO16 cannot trigger the general GPIO interrupt and belongs to the RTC module.

## ADC

- A0/ADC_EX maps to chip TOUT/pin 6 and is schematically divided by R13 220 kΩ and R14 100 kΩ on the legacy NodeMCU sheet.
- Nominal ideal divider ratio is 100 / 320 = 0.3125, suggesting 3.2 V at A0 maps to 1.0 V at TOUT.
- This is not a guaranteed input rating for the actual LoLin V3. The physical board/circuit must be verified before applying voltages.

## GPIO access layers

| Access layer | Count/identity | Availability and evidence |
|---|---|---|
| MCU GPIO signals | 17 ESP8266EX GPIOs: GPIO0–GPIO16 | C3: chip datasheet/Technical Reference; GPIO16 has RTC-related behavior |
| General chip GPIO | GPIO0–GPIO15 | C3: general GPIO module, interrupt-capable; still subject to boot and alternate-function restrictions |
| Module-accessible pins | ESP-12E module pinout | C3/C5: chip/module reference and actual module marking needed to confirm the installed module |
| Development-board headers | D0–D10 and A0 | C4: Arduino `nodemcuv2` variant aliases; D-label mapping is not chip-level electrical validation |
| Onboard-board functions | GPIO2/D4 blue LED physically verified; GPIO16/D0 in old schematic conflict | GPIO2/D4 is C1 on the tested board; GPIO16 LED is C5 for LoLin V3-specific wiring |
| Boot-strapping pins | GPIO0/D3, GPIO2/D4, GPIO15/D8 | C2/C3 for documented state requirements, but exact LoLin V3 pull resistors need C2 or C1 |
| Flash-reserved pins | GPIO6–GPIO11 | C3: flash/SDIO multiplexing; not ordinary exposed application GPIO |

The module text `ESP8266MOD` is C1 evidence of the observed labeling. The exact ESP-12E/ESP-12F pin-compatible module revision remains C5 until confirmed by official module markings/documentation.

Do not infer that all 17 MCU GPIO signals are exposed as board headers or that every exposed header pin is safe for unrestricted output.

## Unverified pins

- Exact on-board pull-up/down components and resistor values
- GPIO current source/sink limits as implemented on this board
- External protection circuitry on header pins
- USB-serial DTR/RTS auto-reset circuit
- VDD5V/VDD3V3 access behavior
- ADC divider values fitted on the actual board
- Exact flash/SDIO pin exposure

### Evidence for D-label mappings

- D0–D10 alias mapping: C4, derived from the Arduino ESP8266 `nodemcuv2` variant (`variants/nodemcu/pins_arduino.h`), cross-checked with ESP8266 datasheet pin tables.
- D4/GPIO2 onboard LED polarity: C1 for the physically tested LoLin V3 board.
- D2/GPIO4 and D1/GPIO5 software I2C: C4 from project source and C3 for documented software-I2C capability; pin load and sensor behavior require C1/C2 validation.
- D3/GPIO0 boot/flash mode: C3 chip behavior plus C2 for only an exact matching board reset/strap circuit.
- D8/GPIO15 boot LOW requirement: C3 and C2 if the matching LoLin schematic confirms the fitted pull resistor.
- D5–D8 HSPI mapping: C3 official datasheet; board header names are C4 from the Arduino variant.
- D9/D10 UART0 RX/TX: C3 official datasheet; board header exposure is C4/C2 depending on matching board documentation.

## Reusable GPIO driver

The project provides a hardware-independent `gpio::GpioPin` and an ESP8266-specific `gpio::Esp8266GpioAdapter`.

- Supports input and output directions.
- Supports active-high and active-low logical levels.
- Supports digital read/write and deterministic output toggle.
- Rejects GPIO6–GPIO11 as flash/SDIO-reserved pins.
- Rejects GPIO0 and GPIO15 boot straps unless boot-pin use is explicitly enabled.
- GPIO2/D4 is allowed for the onboard LED demo because active-low output is initialized to the inactive/boot-safe logical state.
- GPIO16 is allowed for output/input but the ESP8266 general GPIO interrupt limitation still applies.

The onboard LED demo uses GPIO2/D4 with active-low logic: logical Low produces the inactive physical HIGH state (LED OFF), and logical High produces the active physical LOW state (LED ON).

Evidence: GPIO2/D4 onboard LED polarity is C1. ESP8266 GPIO and boot restrictions are C3; Arduino board aliases are C4.

## Reusable GPIO driver implementation

- C4: `include/gpio_types.h`, `include/gpio_adapter.h`, `include/gpio_driver.h`, `src/gpio_driver.cpp` and `src/esp8266_gpio_adapter.cpp` implement the project GPIO abstraction and ESP8266 adapter.
- C4: the demonstration in `src/gpio_demo.cpp` uses GPIO2/D4 through `gpio::GpioPin` and `LedBlinker`; it does not call Arduino `digitalWrite()` directly from the application layer.
- C1: GPIO2/D4 onboard LED polarity remains LOW = ON and HIGH = OFF only for the tested board.
- C3: GPIO6–GPIO11 remain flash/SDIO-reserved, while GPIO0/GPIO2/GPIO15 remain boot-sensitive.
- C4: the separate `platformio_gpio_demo.ini` config provides an isolated build environment without changing `platformio.ini`.
