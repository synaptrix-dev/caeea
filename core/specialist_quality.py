"""Human-review rubric items for specialist recommendation quality."""

SPECIALIST_RUBRICS = {
    "system_architect": [
        "Requirements map to decisions and acceptance evidence.",
        "Interfaces, dependencies, and lifecycle boundaries are explicit.",
        "Risks and unresolved assumptions are identified.",
    ],
    "hardware_engineer": [
        "Component and GPIO pin claims cite applicable board or MCU evidence.",
        "Electrical limits, boot straps, and peripheral conflicts are addressed.",
        "Board identity and unverified assumptions are clearly bounded.",
    ],
    "pcb_engineer": [
        "Layout guidance is consistent with the accepted hardware design.",
        "Electrical, manufacturing, and clearance constraints are identified.",
        "Unverified schematic or board assumptions are called out.",
    ],
    "firmware_engineer": [
        "Framework, target, APIs, and pin assumptions match supplied project evidence.",
        "Implementation changes include deterministic build and host-test expectations.",
        "Concurrency, error handling, and resource constraints are addressed where relevant.",
    ],
    "integration_engineer": [
        "Hardware and firmware interface assumptions agree with prior recommendations.",
        "Deployment and communication failure modes have verification steps.",
        "Unresolved cross-domain risks are recorded.",
    ],
    "test_engineer": [
        "Each test maps to a requirement or an explicit exploratory purpose.",
        "Pass/fail criteria are observable and reproducible.",
        "Test level distinguishes host, build, runtime, and physical evidence.",
    ],
    "optimization_engineer": [
        "A baseline and measurement method are specified before claiming improvement.",
        "Resource, timing, power, and cost tradeoffs are quantified only when measured.",
        "Optimization does not violate requirements or target constraints.",
    ],
}