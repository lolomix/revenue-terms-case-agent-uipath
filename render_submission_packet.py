#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse


BASE = Path(__file__).resolve().parent
OUT_DIR = BASE / "final_submission_packets"
DEVPOST_ANSWERS = BASE / "DEVPOST_ANSWERS.md"

REQUIRED_FIELDS = {
    "project_title": "project title",
    "team_name": "team or builder name",
    "submitter_name": "real submitter name",
    "submitter_email": "submitter email",
    "challenge_track": "challenge track",
    "repository_url": "public GitHub repository URL",
    "project_url": "UiPath project/demo URL",
    "demo_video_url": "public demo video URL",
    "presentation_deck_file_or_url": "presentation deck file or URL",
    "uipath_workspace_or_tenant": "UiPath Automation Cloud workspace/tenant",
    "maestro_case_name": "Maestro case name",
    "api_workflow_name": "UiPath API workflow name",
    "hosted_audit_api_url": "hosted audit API URL",
    "case_stages_created": "yes/no implementation proof",
    "routing_rules_tested": "yes/no implementation proof",
    "human_tasks_created": "yes/no implementation proof",
    "audit_api_mapping_tested": "yes/no implementation proof",
    "final_case_summary_tested": "yes/no implementation proof",
    "labs_access_confirmed": "yes/no UiPath Labs access confirmation",
    "registration_confirmed": "yes/no registration confirmation",
    "eligibility_confirmed": "yes/no eligibility confirmation",
    "open_source_confirmed": "yes/no open-source confirmation",
    "video_shows_maestro_case": "yes/no demo coverage",
    "video_shows_audit_api_call": "yes/no demo coverage",
    "video_shows_routing": "yes/no demo coverage",
    "video_shows_human_tasks": "yes/no demo coverage",
    "video_shows_final_summary": "yes/no demo coverage",
    "license": "open-source license",
}

URL_FIELDS = {"repository_url", "project_url", "demo_video_url", "hosted_audit_api_url"}
YES_FIELDS = {
    "case_stages_created",
    "routing_rules_tested",
    "human_tasks_created",
    "audit_api_mapping_tested",
    "final_case_summary_tested",
    "labs_access_confirmed",
    "registration_confirmed",
    "eligibility_confirmed",
    "open_source_confirmed",
    "video_shows_maestro_case",
    "video_shows_audit_api_call",
    "video_shows_routing",
    "video_shows_human_tasks",
    "video_shows_final_summary",
}
ALLOWED_TRACKS = {"UiPath Maestro Case"}
PLACEHOLDER_MARKERS = (
    "your ",
    "todo",
    "tbd",
    "{{",
    "}}",
    "example.com",
    "you@example",
    "your_",
    "uipath_project",
    "demo_video",
    "hosted_audit",
    "api_workflow_name",
    "automation_cloud_workspace",
    "team or builder",
    "real full",
)


def load_profile(path: Path) -> dict[str, str]:
    if not path.exists():
        raise FileNotFoundError(f"{path} not found")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("submission profile must contain a JSON object")
    return {str(key): str(value).strip() for key, value in data.items()}


def looks_like_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def looks_like_email(value: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", value))


def validate_profile(profile: dict[str, str]) -> list[str]:
    errors: list[str] = []
    for field, description in REQUIRED_FIELDS.items():
        value = profile.get(field, "").strip()
        if not value:
            errors.append(f"missing {field}: {description}")
            continue
        folded = value.casefold()
        if any(marker in folded for marker in PLACEHOLDER_MARKERS):
            errors.append(f"{field} still looks like a placeholder")

    if profile.get("challenge_track") and profile["challenge_track"] not in ALLOWED_TRACKS:
        errors.append(f"challenge_track must be one of: {', '.join(sorted(ALLOWED_TRACKS))}")
    if profile.get("submitter_email") and not looks_like_email(profile["submitter_email"]):
        errors.append("submitter_email is not a valid email shape")
    for field in URL_FIELDS:
        value = profile.get(field, "")
        if value and not looks_like_url(value):
            errors.append(f"{field} must be an http(s) URL")
    repo = profile.get("repository_url", "")
    if repo and "github.com/lolomix/revenue-terms-case-agent-uipath" not in repo:
        errors.append("repository_url should use the public Revenue Terms Case Agent UiPath repo")
    for field in YES_FIELDS:
        if profile.get(field, "").casefold() != "yes":
            errors.append(f"{field} must be 'yes' before final submission")
    if profile.get("license", "").upper() not in {"MIT", "APACHE-2.0", "BSD-3-CLAUSE", "BSD-2-CLAUSE"}:
        errors.append("license should be a recognized open-source license for this submission")
    return errors


def section(markdown: str, title: str) -> str:
    pattern = re.compile(rf"^## {re.escape(title)}\n(?P<body>.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
    match = pattern.search(markdown)
    return match.group("body").strip() if match else ""


def build_packet(profile: dict[str, str]) -> str:
    answers = DEVPOST_ANSWERS.read_text(encoding="utf-8")
    sections = {
        "Elevator Pitch": section(answers, "Elevator Pitch"),
        "What It Does": section(answers, "What It Does"),
        "Business Problem": section(answers, "Business Problem"),
        "How It Uses UiPath": section(answers, "How It Uses UiPath"),
        "Agents Involved": section(answers, "Agents Involved"),
        "Human In The Loop": section(answers, "Human In The Loop"),
        "Why It Is Creative": section(answers, "Why It Is Creative"),
        "Impact": section(answers, "Impact"),
        "Built With": section(answers, "Built With"),
    }
    lines = [
        "# UiPath AgentHack Final Submission Packet",
        "",
        f"Generated UTC: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')}",
        "",
        "## Form Fields",
        "",
        f"- Project title: {profile['project_title']}",
        f"- Team/builder: {profile['team_name']}",
        f"- Submitter: {profile['submitter_name']} <{profile['submitter_email']}>",
        f"- Challenge track: {profile['challenge_track']}",
        f"- Repository URL: {profile['repository_url']}",
        f"- Project URL: {profile['project_url']}",
        f"- Demo video URL: {profile['demo_video_url']}",
        f"- Presentation deck: {profile['presentation_deck_file_or_url']}",
        f"- License: {profile['license']}",
        "",
        "## UiPath Implementation Proof",
        "",
        f"- Workspace/tenant: {profile['uipath_workspace_or_tenant']}",
        f"- Maestro case: {profile['maestro_case_name']}",
        f"- API workflow: {profile['api_workflow_name']}",
        f"- Hosted audit API: {profile['hosted_audit_api_url']}",
        "- Case stages created: yes",
        "- Routing rules tested: yes",
        "- Human tasks created: yes",
        "- Audit API mapping tested: yes",
        "- Final case summary tested: yes",
        "",
        "## Devpost Copy",
        "",
    ]
    for title, body in sections.items():
        lines.extend([f"### {title}", "", body, ""])
    lines.extend([
        "## Final Submit Checklist",
        "",
        "- Registered for UiPath AgentHack.",
        "- UiPath Labs/Automation Cloud access confirmed.",
        "- Maestro Case stages exist: Intake, Audit, Business Review, Legal/Finance Review, Final Decision.",
        "- API Workflow calls `/audit` and maps risk score, findings, priority questions, and fallback positions.",
        "- Human tasks for business, legal, finance, and escalation are visible in the demo.",
        "- Demo video shows Maestro Case, audit API call, routing, human tasks, and final summary.",
        "- Presentation deck is attached or linked.",
        "- Submission uses `https://github.com/lolomix/revenue-terms-case-agent-uipath`.",
        "- Business-risk-not-legal-advice boundary is visible.",
    ])
    return "\n".join(lines) + "\n"


def assert_no_unresolved_placeholders(text: str) -> None:
    unresolved = sorted(set(re.findall(r"YOUR_[A-Z0-9_]+|\{\{[^}]+\}\}|https://YOUR_[^\s]+|/home/ubuntu/[^\s]+", text)))
    if unresolved:
        raise ValueError(f"unresolved placeholders remain: {', '.join(unresolved)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render final UiPath AgentHack packet after validating Maestro/video/deck proof.")
    parser.add_argument("--profile", type=Path, default=BASE / "submission_profile.json")
    parser.add_argument("--stdout", action="store_true")
    args = parser.parse_args()
    try:
        profile = load_profile(args.profile)
        errors = validate_profile(profile)
        if errors:
            print("UiPath submission profile is not ready:", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            print("", file=sys.stderr)
            print("Copy uipath_agenthack_submission/submission_profile.example.json to uipath_agenthack_submission/submission_profile.json and fill real UiPath/video/deck values.", file=sys.stderr)
            return 2
        packet = build_packet(profile)
        assert_no_unresolved_placeholders(packet)
        if args.stdout:
            print(packet)
            return 0
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = OUT_DIR / f"uipath_agenthack_final_packet_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M')}.md"
        out.write_text(packet, encoding="utf-8")
        print(f"Wrote {out}")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
