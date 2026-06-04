#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from render_submission_packet import validate_profile, load_profile, build_packet


BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
REQUIRED_LOCAL_FILES = [
    BASE / "README.md",
    BASE / "LICENSE",
    BASE / "DEVPOST_ANSWERS.md",
    BASE / "ARCHITECTURE.md",
    BASE / "architecture_diagram.md",
    BASE / "BUILD_CHECKLIST.md",
    BASE / "VIDEO_SCRIPT_5_MIN.md",
    BASE / "DECK_OUTLINE.md",
    BASE / "pyproject.toml",
    BASE / "render_submission_packet.py",
    BASE / "submission_profile.example.json",
    BASE / "src" / "revenue_terms_case_agent" / "case_workflow.py",
    BASE / "src" / "revenue_terms_case_agent" / "cli.py",
    BASE / "samples" / "redacted_sow.md",
    BASE / "tests" / "test_case_workflow.py",
]
REQUIRED_TOKENS = {
    BASE / "DEVPOST_ANSWERS.md": [
        "UiPath Maestro Case",
        "business-risk review, not legal advice",
        "https://github.com/lolomix/revenue-terms-case-agent-uipath",
    ],
    BASE / "ARCHITECTURE.md": [
        "UiPath Maestro Case",
        "API Workflow",
        "Human tasks",
        "risk_score",
    ],
    BASE / "README.md": [
        "Local Demo",
        "UiPath Maestro Case",
        "MIT license",
    ],
    BASE / "VIDEO_SCRIPT_5_MIN.md": [
        "Maestro Case",
        "API Workflow",
        "human tasks",
    ],
}
PUBLIC_URLS = {
    "repo": "https://github.com/lolomix/revenue-terms-case-agent-uipath",
}


def check_url(url: str, timeout: int = 15) -> tuple[bool, str]:
    try:
        req = Request(url, headers={"User-Agent": "revenue-readiness-check/1.0"})
        with urlopen(req, timeout=timeout) as response:
            return 200 <= response.status < 400, str(response.status)
    except URLError as exc:
        return False, str(exc)
    except TimeoutError as exc:
        return False, str(exc)


def run_renderer(profile_path: Path | None) -> tuple[bool, list[str]]:
    if not profile_path:
        return False, ["submission_profile.json missing; copy example and fill real UiPath/video/deck values"]
    try:
        profile = load_profile(profile_path)
        errors = validate_profile(profile)
        if errors:
            return False, errors
        packet = build_packet(profile)
        if "UiPath AgentHack Final Submission Packet" not in packet:
            return False, ["renderer did not produce final packet title"]
        return True, []
    except Exception as exc:
        return False, [str(exc)]


def verify(skip_url_checks: bool = False, profile: Path | None = None) -> dict[str, object]:
    checks: dict[str, object] = {
        "local_files": {},
        "content_tokens": {},
        "public_urls": {},
        "unit_tests": False,
        "local_demo": False,
        "example_profile_rejected": False,
        "final_profile_ready": False,
        "final_profile_errors": [],
    }
    failures: list[str] = []
    warnings: list[str] = []

    local_files = {}
    for path in REQUIRED_LOCAL_FILES:
        ok = path.exists()
        local_files[str(path.relative_to(ROOT))] = ok
        if not ok:
            failures.append(f"missing local file: {path.relative_to(ROOT)}")
    checks["local_files"] = local_files

    token_checks = {}
    for path, tokens in REQUIRED_TOKENS.items():
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        token_checks[str(path.relative_to(ROOT))] = {token: token in text for token in tokens}
        for token, ok in token_checks[str(path.relative_to(ROOT))].items():
            if not ok:
                failures.append(f"{path.relative_to(ROOT)} missing token: {token}")
    checks["content_tokens"] = token_checks

    if skip_url_checks:
        checks["public_urls"] = {name: "skipped" for name in PUBLIC_URLS}
    else:
        url_checks = {}
        for name, url in PUBLIC_URLS.items():
            ok, detail = check_url(url)
            url_checks[name] = {"ok": ok, "detail": detail, "url": url}
            if not ok:
                warnings.append(f"public URL not reachable: {name} {url} ({detail})")
        checks["public_urls"] = url_checks

    tests = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(BASE / "tests")],
        cwd=BASE,
        text=True,
        capture_output=True,
        env={"PYTHONPATH": str(BASE / "src")},
    )
    checks["unit_tests"] = tests.returncode == 0
    if tests.returncode != 0:
        failures.append("local unit tests failed")

    demo_out = BASE / "generated" / "local_case.json"
    demo = subprocess.run(
        [
            sys.executable,
            "-m",
            "revenue_terms_case_agent.cli",
            str(BASE / "samples" / "redacted_sow.md"),
            "--output",
            str(demo_out),
        ],
        cwd=BASE,
        text=True,
        capture_output=True,
        env={"PYTHONPATH": str(BASE / "src")},
    )
    checks["local_demo"] = demo.returncode == 0 and demo_out.exists()
    if not checks["local_demo"]:
        failures.append("local case demo failed")

    example = subprocess.run(
        [sys.executable, str(BASE / "render_submission_packet.py"), "--profile", str(BASE / "submission_profile.example.json")],
        text=True,
        capture_output=True,
    )
    checks["example_profile_rejected"] = example.returncode == 2
    if example.returncode != 2:
        failures.append("example profile should be rejected with code 2")

    profile_path = profile or (BASE / "submission_profile.json" if (BASE / "submission_profile.json").exists() else None)
    ready, errors = run_renderer(profile_path)
    checks["final_profile_ready"] = ready
    checks["final_profile_errors"] = errors
    if not ready:
        warnings.extend(errors)

    checks["ready_for_final_submit"] = not failures and ready
    checks["failures"] = failures
    checks["warnings"] = warnings
    return checks


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify UiPath AgentHack readiness without faking external UiPath/video proof.")
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--skip-url-checks", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    result = verify(skip_url_checks=args.skip_url_checks, profile=args.profile)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Ready for final submit: {str(result['ready_for_final_submit']).lower()}")
        for failure in result["failures"]:
            print(f"FAIL: {failure}")
        for warning in result["warnings"]:
            print(f"WARN: {warning}")
    return 0 if result["ready_for_final_submit"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
