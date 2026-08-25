from __future__ import annotations

import json
import re
import sys
from pathlib import Path

EXPECTED_KEYS = {
    "schema_version",
    "controller_repository",
    "approved_controller_sha",
    "approved_controller_ref",
    "approved_quality_run_id",
    "architecture_baseline",
    "target_repository",
    "reviewer_provider",
    "reviewer_model",
    "adjudicator_provider",
    "adjudicator_model",
}

FIXED_VALUES = {
    "schema_version": "1.0.0",
    "controller_repository": "smpfm4-2/aegis-ai-review-controller",
    "architecture_baseline": "5bed8ce8d3948e1cfff67054df454b1cadb3d3eb",
    "target_repository": "smpfm4/AEGIS-Personal-Digital-Health-Twin",
    "reviewer_provider": "kryxai",
    "reviewer_model": "claude-sonnet-4-6",
    "adjudicator_provider": "kryxai",
    "adjudicator_model": "claude-sonnet-4-6",
}

SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def validate(path: Path) -> None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError("approval manifest is not valid JSON") from exc

    if not isinstance(payload, dict):
        raise ValueError("approval manifest must be a JSON object")

    if set(payload) != EXPECTED_KEYS:
        raise ValueError("approval manifest keys do not match the frozen gate schema")

    for key, expected in FIXED_VALUES.items():
        if payload.get(key) != expected:
            raise ValueError(f"approval manifest has invalid fixed value: {key}")

    sha = payload.get("approved_controller_sha")
    if not isinstance(sha, str) or SHA_RE.fullmatch(sha) is None:
        raise ValueError("approved_controller_sha must be exactly 40 lowercase hex characters")

    expected_ref = f"gate-approved/{sha}"
    if payload.get("approved_controller_ref") != expected_ref:
        raise ValueError("approved_controller_ref must be derived from approved_controller_sha")

    run_id = payload.get("approved_quality_run_id")
    if not isinstance(run_id, int) or isinstance(run_id, bool) or run_id <= 0:
        raise ValueError("approved_quality_run_id must be a positive integer")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: validate_approval.py approved-controller.json", file=sys.stderr)
        return 2
    try:
        validate(Path(argv[1]))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("approval manifest valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
