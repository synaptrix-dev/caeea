#!/usr/bin/env python3
"""Redacted offline and explicitly requested live provider preflight."""

import argparse
import json
import os
import re
import sys
import time
from urllib.error import URLError
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.env_config import load_local_environment
from core.model_provider import ModelRequest, OpenAIResponsesProvider, ProviderFailure
from core.provider_verification import provider_preflight


def _failure_report(model: str, api_key_state: str, classification: str, duration: float = None) -> dict:
    http_match = re.fullmatch(r"http_([0-9]{3})", classification)
    return {
        "authorization": "not_verified",
        "api_key_state": api_key_state,
        "model": model,
        "provider_result": classification,
        "http_status": int(http_match.group(1)) if http_match else None,
        "request_id": None,
        "input_tokens": None,
        "output_tokens": None,
        "execution_duration_seconds": duration,
    }


def live_preflight() -> dict:
    api_key_state = "set" if os.environ.get("OPENAI_API_KEY") else "empty"
    model = os.environ.get("OPENAI_MODEL", "gpt-4.1-mini")
    if api_key_state == "empty":
        return _failure_report(model, api_key_state, "missing_credentials")

    try:
        provider = OpenAIResponsesProvider()
    except ValueError:
        return _failure_report(model, api_key_state, "missing_credentials")
    except Exception:
        return _failure_report(model, api_key_state, "provider_error")

    request = ModelRequest(
        task="Return a short JSON confirmation that this preflight request was received.",
        context=[],
        specialist="system_architect",
        timeout_seconds=20,
        metadata={"required_outputs": ["summary", "citations", "uncertainties"]},
    )
    started = time.monotonic()
    try:
        result = provider.complete(request, model_tier="standard")
    except ProviderFailure as error:
        code = str(error.code or "")
        if code not in {"timeout", "connection_error", "rate_limit_exceeded", "insufficient_quota"} \
                and not re.fullmatch(r"http_[0-9]{3}", code):
            code = "provider_failure"
        return _failure_report(model, api_key_state, code, round(time.monotonic() - started, 6))
    except TimeoutError:
        return _failure_report(model, api_key_state, "timeout", round(time.monotonic() - started, 6))
    except URLError as error:
        classification = "timeout" if isinstance(getattr(error, "reason", None), TimeoutError) else "connection_error"
        return _failure_report(model, api_key_state, classification, round(time.monotonic() - started, 6))
    except (ConnectionError, OSError):
        return _failure_report(model, api_key_state, "connection_error", round(time.monotonic() - started, 6))
    except Exception:
        return _failure_report(model, api_key_state, "provider_error", round(time.monotonic() - started, 6))

    if not isinstance(result, dict) or result.get("status") != "passed":
        return _failure_report(model, api_key_state, "provider_failure", round(time.monotonic() - started, 6))

    usage = result.get("usage")
    if not isinstance(usage, dict):
        usage = {}
    response_model = result.get("model")
    if not isinstance(response_model, str) or not response_model:
        response_model = getattr(provider, "model", model)
    request_id = result.get("request_id")
    duration = result.get("execution_time_seconds")
    if not isinstance(duration, (int, float)):
        duration = round(time.monotonic() - started, 6)
    return {
        "authorization": "verified",
        "api_key_state": api_key_state,
        "model": response_model,
        "provider_result": "success",
        "http_status": None,
        "request_id": request_id if isinstance(request_id, str) else None,
        "input_tokens": usage.get("input_tokens") if isinstance(usage.get("input_tokens"), int) else None,
        "output_tokens": usage.get("output_tokens") if isinstance(usage.get("output_tokens"), int) else None,
        "execution_duration_seconds": duration,
    }


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Check provider configuration without exposing credentials")
    parser.add_argument("--live", action="store_true", help="make one minimal live OpenAI request")
    arguments = parser.parse_args(argv)

    load_local_environment(ROOT)
    report = live_preflight() if arguments.live else provider_preflight()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
