"""Named M10 workflow configurations and provider-neutral benchmark records."""

WORKFLOW_CONFIGURATIONS = {
    "A": {
        "name": "single_firmware_specialist",
        "specialists": ["firmware_engineer"],
        "independent_qa": False,
    },
    "B": {
        "name": "hardware_and_firmware",
        "specialists": ["hardware_engineer", "firmware_engineer"],
        "independent_qa": False,
    },
    "C": {
        "name": "hardware_firmware_independent_qa",
        "specialists": ["hardware_engineer", "firmware_engineer", "test_engineer"],
        "independent_qa": True,
    },
}


def benchmark_result(config_id: str, calls: int = 0, tokens: dict = None,
                     correction_cycles: int = 0, verification: dict = None,
                     accepted_outcomes: int = 0) -> dict:
    if config_id not in WORKFLOW_CONFIGURATIONS:
        raise ValueError("unknown benchmark configuration")
    tokens = dict(tokens or {})
    verification = dict(verification or {})
    return {
        "configuration": config_id,
        "workflow": dict(WORKFLOW_CONFIGURATIONS[config_id]),
        "model_calls": calls,
        "input_tokens": tokens.get("input_tokens"),
        "output_tokens": tokens.get("output_tokens"),
        "correction_cycles": correction_cycles,
        "verification": verification,
        "accepted_outcomes": accepted_outcomes,
        "measured_cost": None,
        "estimated_cost": None,
        "cost_basis": "provider_reported_or_unknown",
    }
