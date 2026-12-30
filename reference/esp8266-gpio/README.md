# ESP8266 GPIO Reference Project

This is an isolated Milestone 05 demonstration project. It is not the historical firmware project.

## Target

- Board ID: `nodemcuv2`
- Framework: Arduino ESP8266
- Onboard LED: GPIO2 / D4 on the tested LoLin V3 board
- Logic: active-low; HIGH is LED off, LOW is LED on
- Initial state: logical off / physical high

## Evidence boundaries

- C1 LED behavior applies only to the specific board previously tested.
- The exact PCB revision and module part remain C5 until inspected.
- GPIO2 is boot-sensitive; keeping its initial physical level high avoids a low boot strap.
- GPIO6-GPIO11 are flash/SDIO reserved and are not used.
- GPIO0 and GPIO15 are not used.
- No actual upload or hardware observation is claimed by source, build or host-test evidence.

## Build

```sh
.venv/bin/platformio run -d reference/esp8266-gpio
```

## Host unit test

```sh
g++ -std=c++11 -Wall -Wextra -Werror -Iinclude test/led_policy_test.cpp -o /tmp/caeea_led_policy_test
/tmp/caeea_led_policy_test
```

## Static analysis

```sh
cppcheck --enable=warning,style,performance,portability --error-exitcode=1 reference/esp8266-gpio/include reference/esp8266-gpio/src reference/esp8266-gpio/test
```

## Physical validation

Hardware upload is not performed by the build or test commands. Create and confirm a physical-intake record through the CAEEA CLI only after a human observes the actual board.
