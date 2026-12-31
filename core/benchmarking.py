"""Aggregate provider usage and outcome metrics without inventing costs."""


def summarize_model_runs(runs: list) -> dict:
    if not isinstance(runs, list):
        raise ValueError("runs must be a list")
    input_tokens = 0
    output_tokens = 0
    input_observed = False
    output_observed = False
    estimated_cost = 0.0
    measured_cost = 0.0
    estimated_cost_observed = False
    measured_cost_observed = False
    calls = 0
    correction_cycles = 0
    accepted_outcomes = 0
    providers = {}

    for run in runs:
        if not isinstance(run, dict):
            continue
        response = run.get("response", run)
        if not isinstance(response, dict):
            continue
        calls += 1
        provider = response.get("provider", "unknown")
        providers[provider] = providers.get(provider, 0) + 1
        usage = response.get("usage") or {}
        if usage.get("provider_reported"):
            if isinstance(usage.get("input_tokens"), int):
                input_tokens += usage["input_tokens"]
                input_observed = True
            if isinstance(usage.get("output_tokens"), int):
                output_tokens += usage["output_tokens"]
                output_observed = True
            if isinstance(usage.get("estimated_cost"), (int, float)):
                estimated_cost += usage["estimated_cost"]
                estimated_cost_observed = True
            if isinstance(usage.get("measured_cost"), (int, float)):
                measured_cost += usage["measured_cost"]
                measured_cost_observed = True
        correction_cycles += int(run.get("correction_cycles", 0) or 0)
        if run.get("engineering_acceptance") == "accepted":
            accepted_outcomes += 1

    return {
        "model_calls": calls,
        "providers": providers,
        "input_tokens": input_tokens if input_observed else None,
        "output_tokens": output_tokens if output_observed else None,
        "estimated_cost": estimated_cost if estimated_cost_observed else None,
        "measured_cost": measured_cost if measured_cost_observed else None,
        "correction_cycles": correction_cycles,
        "accepted_outcomes": accepted_outcomes,
        "cost_per_accepted_outcome": (
            measured_cost / accepted_outcomes if measured_cost_observed and accepted_outcomes else None
        ),
        "cost_basis": "provider_reported_only",
    }


def compare_execution_modes(single_specialist_runs: list, multi_specialist_runs: list) -> dict:
    single = summarize_model_runs(single_specialist_runs)
    multi = summarize_model_runs(multi_specialist_runs)

    def delta(field):
        left = single.get(field)
        right = multi.get(field)
        return right - left if isinstance(left, (int, float)) and isinstance(right, (int, float)) else None

    return {
        "single_specialist": single,
        "multi_specialist": multi,
        "multi_minus_single": {
            "model_calls": delta("model_calls"),
            "input_tokens": delta("input_tokens"),
            "output_tokens": delta("output_tokens"),
            "estimated_cost": delta("estimated_cost"),
            "measured_cost": delta("measured_cost"),
            "correction_cycles": delta("correction_cycles"),
            "accepted_outcomes": delta("accepted_outcomes"),
        },
    }
