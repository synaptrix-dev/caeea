# ESP8266 GPIO Driver Engineering Review

## Scope

Reviewed files:

- `include/gpio_types.h`
- `include/gpio_adapter.h`
- `include/gpio_driver.h`
- `include/esp8266_gpio_adapter.h`
- `include/esp8266_gpio_policy.h`
- `src/gpio_driver.cpp`
- `src/esp8266_gpio_adapter.cpp`
- `src/esp8266_gpio_policy.cpp`
- `src/gpio_demo.cpp`
- `test/gpio_driver_test.cpp`
- `platformio_gpio_demo.ini`

The original `src/led_blink.cpp`, `src/led_blinker.cpp`, `include/led_blinker.h`, and `platformio.ini` were not modified.

## GPIO restrictions

- C3: ESP8266 GPIO0, GPIO2 and GPIO15 are boot-strapping pins.
- C3: GPIO6–GPIO11 are flash/SDIO-reserved.
- C3: GPIO16 belongs to the RTC-related GPIO interface and cannot trigger the general GPIO interrupt according to the ESP8266 Technical Reference.
- C1: GPIO2/D4 is the tested onboard active-low blue LED: LOW ON, HIGH OFF.
- C4: D-label aliases and the `nodemcuv2` PlatformIO variant mapping.

The ESP8266 adapter does not classify GPIO2 as unrestricted. Boot-pin use defaults to disabled. The onboard demo explicitly enables boot-pin use and requires a boot-safe initial GPIO2 state.

## Initialization safety

The ESP8266 adapter now validates the full configuration before hardware access. Output initialization uses:

1. Validate pin and boot state.
2. Set the Arduino `pinMode` to `OUTPUT`.
3. Write the converted initial physical level once.

This avoids the original sequence's `digitalWrite()` before `pinMode()`. GPIO2 active-low logical LOW converts to physical HIGH, keeping the LED OFF and the boot strap HIGH after initialization. GPIO0 requires physical HIGH and GPIO15 requires physical LOW for an explicitly permitted initial output configuration.

## Pin policy

- GPIO > 16: `InvalidPin`.
- GPIO6–GPIO11: `ReservedPin`, even with boot-pin opt-in.
- GPIO0/GPIO2/GPIO15: `BootStrapRestriction` unless explicitly permitted.
- Explicitly permitted GPIO0/GPIO2/GPIO15 outputs must use boot-safe initial physical levels.
- GPIO16: input/output configuration is accepted, but no general GPIO interrupt API is provided.

## State consistency

- `GpioPin` caches the logical output state.
- `initialize()` is repeatable and resets the cached state to the configured initial level after successful adapter initialization.
- `write()` updates the cached state only after successful hardware write.
- `toggle()` computes the target state without reading an output as input.
- Adapter/read/write failures update `GpioPin::status()` and prevent subsequent operations from proceeding with stale success state.

## Architecture

The adapter interface and virtual functions are justified for porting the logical GPIO API to another MCU and for fake-adapter host tests. No heap allocation is used by the GPIO classes or demo.

The abstraction is lightweight: one configuration object, one reference, one status and one cached output level in `GpioPin`. The adapter state is limited to one boot-pin opt-in flag.

Runtime virtual dispatch is the only significant abstraction cost. It is small for this simple GPIO API and is not expected to justify a template-only rewrite without a measured resource problem.

## Host validation

The expanded host test suite covers:

- Invalid GPIO numbers.
- GPIO6–GPIO11 reserved-pin rejection.
- GPIO0/GPIO2/GPIO15 boot restrictions.
- Explicit boot-pin opt-in.
- Unsafe boot-pin initial states.
- GPIO16 input/output acceptance.
- Repeated initialization.
- Active-high and active-low output behavior.
- Active-low input conversion.
- Invalid input-write/output-read operations.
- Configure, write and read adapter failures.

Host command:

`g++ -std=c++11 -Wall -Wextra -Werror -Iinclude src/gpio_driver.cpp src/esp8266_gpio_policy.cpp test/gpio_driver_test.cpp -o /tmp/gpio_driver_test`

The host suite passed.

## PlatformIO validation

- `led_blink`: success; RAM 28120/81920 bytes (34.3%); Flash 261639/1044464 bytes (25.1%).
- `gpio_demo`: success; RAM 28140/81920 bytes (34.4%); Flash 262443/1044464 bytes (25.1%).

Compared with `led_blink`, `gpio_demo` uses +20 bytes RAM and +804 bytes Flash. This includes the ESP8266 pin policy and virtual GPIO adapter.

No C++ compiler diagnostics were reported in the final builds. The framework's `elf2bin.py` emitted existing Python 3 `SyntaxWarning`s for `\s` strings in the installed framework tool, not C++ firmware warnings.

## Physical validation status

The physical blue onboard LED blink was confirmed by the user after uploading `gpio_demo.cpp`. This validates GPIO2/D4 output and active-low behavior on the tested board only. It is not evidence for GPIO0/GPIO15 boot circuits, GPIO16 interrupt behavior, ADC, I2C, UART, SPI, timers or DMA.

Per-function stack records were not retained in the final build directory, so runtime stack headroom and peak heap usage remain unmeasured.
