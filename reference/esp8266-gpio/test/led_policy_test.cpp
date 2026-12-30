#include <cassert>

#include "led_policy.h"

int main() {
    using caeea::LogicalLevel;

    assert(caeea::kOnboardLedGpio == 2);
    assert(caeea::logicalToPhysical(LogicalLevel::Off));
    assert(!caeea::logicalToPhysical(LogicalLevel::On));
    assert(caeea::physicalToLogical(true) == LogicalLevel::Off);
    assert(caeea::physicalToLogical(false) == LogicalLevel::On);

    return 0;
}
