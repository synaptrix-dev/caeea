"""Deterministic task classification with explicit rules."""

from typing import Iterable

DOMAINS = {
    "requirements": ("requirement", "acceptance", "traceability"),
    "architecture": ("architecture", "system design", "interface"),
    "hardware": ("schematic", "gpio", "pin", "adc", "uart", "spi", "i2c", "component", "pcb", "voltage", "board"),
    "firmware": ("firmware", "platformio", "c++", "embedded c", "compile", "build", "driver"),
    "integration": ("integration", "upload", "communication", "serial"),
    "validation": ("test", "validation", "debug", "verify", "measure"),
    "optimization": ("memory", "flash", "ram", "latency", "power", "optimize"),
}

VALIDATION_BY_DOMAIN = {
    "requirements": ("source_review", "requirements_verification"),
    "architecture": ("source_review", "requirements_verification"),
    "hardware": ("source_review", "build", "physical_validation"),
    "firmware": ("host_test", "build", "static_analysis"),
    "integration": ("host_test", "runtime_test", "physical_validation"),
    "validation": ("build", "host_test", "runtime_test", "physical_validation"),
    "optimization": ("build", "measurement", "runtime_test"),
}


def classify_task(text: str) -> dict:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("task text must be a non-empty string")

    lowered = text.lower()
    matched_domains = []
    for domain, keywords in DOMAINS.items():
        if any(keyword in lowered for keyword in keywords):
            matched_domains.append(domain)

    if not matched_domains:
        matched_domains = ["architecture"]

    hardware_required = bool(set(matched_domains) & {"hardware", "firmware", "integration", "validation", "optimization"})

    risk = "R0"
    if any(word in lowered for word in ("unknown board", "safety", "destructive", "power supply", "high voltage", "actuator", "motor")):
        risk = "R3"
    elif hardware_required:
        risk = "R2"

    complexity = "L0"
    domain_count = len(matched_domains)
    if any(word in lowered for word in ("implement", "integrate", "debug", "develop", "redesign")):
        complexity = "L2"
    if domain_count >= 3 or risk == "R3":
        complexity = "L3"
    elif domain_count == 2:
        complexity = "L2"
    elif any(word in lowered for word in ("lookup", "summarize", "explain", "identify")):
        complexity = "L0"
    elif hardware_required:
        complexity = "L1"

    validation = []
    for domain in matched_domains:
        for item in VALIDATION_BY_DOMAIN[domain]:
            if item not in validation:
                validation.append(item)

    return {
        "domains": matched_domains,
        "complexity": complexity,
        "risk": risk,
        "hardware_knowledge_required": hardware_required,
        "validation_requirements": validation,
    }
