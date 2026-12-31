"""Independent evidence and requirement coverage checks for engineering claims."""

from pathlib import Path, PurePosixPath


def verify_claim_citations(claims: list, repository_root: Path) -> dict:
    if not isinstance(claims, list):
        raise ValueError("claims must be a list")
    root = Path(repository_root).resolve()
    results = []
    for index, claim in enumerate(claims):
        if not isinstance(claim, dict) or not isinstance(claim.get("claim"), str):
            results.append({"index": index, "status": "rejected", "reason": "claim must contain claim text"})
            continue
        citations = claim.get("citations")
        if not isinstance(citations, list) or not citations:
            results.append({"index": index, "claim": claim["claim"], "status": "rejected", "reason": "no evidence citations"})
            continue
        valid = []
        invalid = []
        for citation in citations:
            if not isinstance(citation, str):
                invalid.append(str(citation))
                continue
            relative = PurePosixPath(citation)
            if relative.is_absolute() or ".." in relative.parts:
                invalid.append(citation)
                continue
            target = (root / Path(*relative.parts)).resolve()
            if target.is_relative_to(root) and target.is_file():
                valid.append(citation)
            else:
                invalid.append(citation)
        status = "cited" if valid and not invalid else "rejected"
        results.append({
            "index": index,
            "claim": claim["claim"],
            "status": status,
            "valid_citations": valid,
            "invalid_citations": invalid,
            "note": "Citation existence is verified; technical truth still requires engineering review.",
        })
    return {
        "status": "passed" if results and all(item["status"] == "cited" for item in results) else "inconclusive",
        "claims": results,
        "technical_correctness": "not_automatically_verified",
    }


def verify_requirement_coverage(requirements: list, validations: list) -> dict:
    if not isinstance(requirements, list) or not isinstance(validations, list):
        raise ValueError("requirements and validations must be lists")
    passed_by_requirement = {}
    for record in validations:
        if not isinstance(record, dict) or record.get("status") != "passed":
            continue
        for requirement_id in record.get("requirement_ids", []):
            passed_by_requirement.setdefault(requirement_id, []).append(record.get("id"))

    coverage = []
    for requirement in requirements:
        requirement_id = requirement.get("id") if isinstance(requirement, dict) else None
        if not requirement_id:
            coverage.append({"requirement_id": None, "status": "rejected", "reason": "requirement record has no id"})
            continue
        validation_ids = passed_by_requirement.get(requirement_id, [])
        coverage.append({
            "requirement_id": requirement_id,
            "status": "covered" if validation_ids else "uncovered",
            "validation_ids": validation_ids,
            "reason": "matched passed validation records" if validation_ids else "no passed validation record references this requirement",
        })
    return {
        "status": "covered" if coverage and all(item["status"] == "covered" for item in coverage) else "incomplete",
        "requirements": coverage,
    }
