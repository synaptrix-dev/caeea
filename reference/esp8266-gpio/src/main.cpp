#include <Arduino.h>

#include "led_policy.h"

void setup() {
    pinMode(caeea::kOnboardLedGpio, OUTPUT);
    digitalWrite(caeea::kOnboardLedGpio,
                 caeea::logicalToPhysical(caeea::LogicalLevel::Off) ? HIGH : LOW);
}

void loop() {
    static caeea::LogicalLevel level = caeea::LogicalLevel::Off;

    level = level == caeea::LogicalLevel::Off
                ? caeea::LogicalLevel::On
                : caeea::LogicalLevel::Off;

    bool physicalHigh = caeea::logicalToPhysical(level);
    digitalWrite(caeea::kOnboardLedGpio, physicalHigh ? HIGH : LOW);
    delay(500);
}
