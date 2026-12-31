#!/usr/bin/env python3
"""Redacted, offline provider authorization preflight."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.env_config import load_local_environment
from core.provider_verification import provider_preflight


load_local_environment(ROOT)
print(json.dumps(provider_preflight(), indent=2))
