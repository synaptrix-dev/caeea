# ESP8266 Digital Input Driver Review

## Scope

The reusable digital input implementation is hardware-independent except for the ESP8266 adapter's pin/pull configuration.

Files:

- `include/digital_input.h`
- `src/digital_input.cpp`
- `src/input_demo.cpp`
- `test/digital_input_test.cpp`
- `platformio_input_demo.ini`

Existing LED and GPIO implementations are preserved.

## Selected button pin

The input demo uses D1/GPIO5.

- C4: GPIO5 is exposed as D1 in the Arduino `nodemcuv2` variant.
- C3: GPIO5 is not GPIO0, GPIO2 or GPIO15 and is not GPIO6–GPIO11.
- C4/C5: GPIO5 is used as I2C SCL in existing project sources, so this demo must not run simultaneously with an I2C peripheral on the same pin.
- C5: Exact pull resistor/current/voltage behavior and the external button wiring were not tested.

The demo uses active-low logic with internal pull-up. The external switch should connect D1/GPIO5 to GND when pressed.

## Implementation

`DigitalInput` uses the existing `GpioPin` abstraction to read logical levels. The ESP8266 adapter remains responsible for `pinMode()` and pull configuration.

The debouncer:

- Samples through `GpioPin::read()` in `update()`.
- Tracks a candidate raw logical level and candidate start time.
- Commits a stable level after the debounce interval.
- Uses unsigned 32-bit subtraction for rollover-safe elapsed-time calculations.
- Emits only `Pressed` and `Released` stable transitions.
- Tracks press start time and supports `pressedDuration()`.
- Uses no heap allocation, dynamic containers or interrupts.
- Uses zero debounce interval as immediate candidate commit.

Active-low logic is supplied by `GpioPin`: physical LOW becomes logical HIGH (pressed). Active-high logic maps physical HIGH to logical HIGH.

## Pull configuration

The GPIO configuration now includes `Pull::None` or `Pull::PullUp`. The ESP8266 adapter maps `PullUp` to `INPUT_PULLUP` and `None` to `INPUT`.

This supports the ESP8266 internal pull capability without claiming exact board pull-resistor values or external pull electrical ratings.

## Host testing

The host suites cover:

- Active-low and active-high inputs.
- Contact bounce sequences.
- Short and long press durations.
- Stable press/release events.
- Zero debounce interval.
- 32-bit timer rollover.
- Repeated updates with no duplicate events.
- Invalid read/configuration and uninitialized state behavior.
- Invalid/reserved/boot-sensitive GPIO policy in the GPIO suite.

Commands:

- GPIO suite: `g++ -std=c++11 -Wall -Wextra -Werror -Iinclude src/gpio_driver.cpp src/esp8266_gpio_policy.cpp test/gpio_driver_test.cpp -o /tmp/gpio_driver_test`
- Digital-input suite: `g++ -std=c++11 -Wall -Wextra -Werror -Iinclude src/gpio_driver.cpp src/digital_input.cpp test/digital_input_test.cpp -o /tmp/digital_input_test`

Both suites passed.

## PlatformIO build results

- `led_blink`: RAM 28120/81920 bytes (34.3%); Flash 261639/1044464 bytes (25.1%).
- `gpio_demo`: RAM 28144/81920 bytes (34.4%); Flash 262479/1044464 bytes (25.1%).
- `input_demo`: RAM 28172/81920 bytes (34.4%); Flash 262819/1044464 bytes (25.2%).

Relative to `gpio_demo`, `input_demo` uses +28 bytes RAM and +340 bytes Flash.

No C++ compiler diagnostics were reported. The framework image converter emitted existing Python `SyntaxWarning`s for `\s` strings in the installed framework tool.

## Physical validation status

The input demo was not uploaded or button-tested during this implementation. D1/GPIO5 and the external pull/button wiring remain to be physically verified. The onboard blue LED and GPIO2/D4 behavior remain C1 only from the prior upload test.

## Unresolved assumptions

- Exact external button wiring and switch polarity.
- Effect of D1/GPIO5 I2C alternate use or external bus loading.
- Actual internal pull-up resistance and input threshold margins.
- Electrical noise and contact-bounce duration of the actual button.
- Exact board pin exposure and PCB revision.
