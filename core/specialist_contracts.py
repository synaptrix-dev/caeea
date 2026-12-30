"""Contracts for future engineering specialists; no independent agents are instantiated."""

SPECIALISTS = {
    "system_architect": {
        "responsibility": "Requirements, architecture, interfaces and lifecycle decomposition.",
        "inputs": ["requirements", "project_state", "context"],
        "outputs": ["architecture_decision", "traceability", "risk_assessment"],
    },
    "hardware_engineer": {
        "responsibility": "MCU/component/circuit selection and evidence-aware hardware constraints.",
        "inputs": ["requirements", "hardware_profile", "component_options", "context"],
        "outputs": ["hardware_design", "evidence_requirements", "risk_assessment"],
    },
    "pcb_engineer": {
        "responsibility": "Schematic and PCB layout planning with verified constraints.",
        "inputs": ["hardware_design", "board_constraints", "standards"],
        "outputs": ["schematic_review", "layout_guidance", "validation_plan"],
    },
    "firmware_engineer": {
        "responsibility": "Firmware architecture, implementation and target constraints.",
        "inputs": ["requirements", "hardware_design", "source_tree", "context"],
        "outputs": ["firmware_plan", "code_changes", "build_plan"],
    },
    "integration_engineer": {
        "responsibility": "Hardware/software interfaces, communication and deployment integration.",
        "inputs": ["hardware_design", "firmware_plan", "validation_records"],
        "outputs": ["integration_plan", "interface_verification", "defect_record"],
    },
    "test_engineer": {
        "responsibility": "Requirements-based software, hardware and regression validation.",
        "inputs": ["requirements", "implementation", "validation_tools", "evidence"],
        "outputs": ["test_plan", "test_result", "coverage_assessment"],
    },
    "optimization_engineer": {
        "responsibility": "Measured resource, timing, power and cost optimization.",
        "inputs": ["baseline_metrics", "requirements", "target_constraints"],
        "outputs": ["optimization_plan", "measured_result", "tradeoffs"],
    },
}


def get_specialist(name: str) -> dict:
    if name not in SPECIALISTS:
        raise KeyError("unknown specialist: " + str(name))
    return dict(SPECIALISTS[name])


def validate_specialist_request(payload: dict) -> list:
    if not isinstance(payload, dict):
        return ["specialist request must be an object"]
    errors = []
    for field in ("task", "specialist", "context", "inputs", "quality_requirements"):
        if field not in payload:
            errors.append("missing required field: " + field)
    if payload.get("specialist") not in SPECIALISTS:
        errors.append("unknown specialist")
    if not isinstance(payload.get("context", []), list):
        errors.append("context must be a list")
    return errors
