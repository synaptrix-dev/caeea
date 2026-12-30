#ifndef CAEEA_LED_POLICY_H
#define CAEEA_LED_POLICY_H

#include <stdint.h>

namespace caeea {

static const uint8_t kOnboardLedGpio = 2;

enum class LogicalLevel : uint8_t {
    Off = 0,
    On = 1,
};

inline LogicalLevel physicalToLogical(bool physicalHigh) {
    // This target has an active-low onboard LED.
    return physicalHigh ? LogicalLevel::Off : LogicalLevel::On;
}

inline bool logicalToPhysical(LogicalLevel level) {
    // Logical On drives GPIO LOW; Logical Off drives GPIO HIGH.
    return level == LogicalLevel::Off;
}

}  // namespace caeea

#endif
