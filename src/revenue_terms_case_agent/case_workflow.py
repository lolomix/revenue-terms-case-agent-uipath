from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import json
import re
from typing import Iterable


@dataclass(frozen=True)
class Finding:
    risk_type: str
    label: str
    severity: int
    excerpt: str
    action: str
    matched_terms: list[str]


@dataclass(frozen=True)
class ReviewTask:
    owner_role: str
    task_name: str
    reason: str
    due_in_hours: int


@dataclass
class CaseRecord:
    case_id: str
    created_utc: str
    customer_name: str
    contract_type: str
    risk_score: int
    route: str
    findings: list[Finding]
    review_tasks: list[ReviewTask]
    final_summary: str
    ui_path_components: list[str] = field(default_factory=lambda: [
        "UiPath Maestro Case",
        "UiPath Automation Cloud",
        "UiPath API Workflow",
        "UiPath Human Tasks",
    ])

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


RULES = [
    {
        "risk_type": "payment_delay",
        "label": "Payment timing depends on delayed acceptance or long terms",
        "severity": 5,
        "terms": ["net 90", "after acceptance", "sole discretion", "internal stakeholders approve"],
        "action": "Route to finance and request objective acceptance plus shorter payment terms.",
    },
    {
        "risk_type": "scope_creep",
        "label": "Unbounded implementation or support work",
        "severity": 4,
        "terms": ["reasonable requests", "as requested", "included at no charge", "additional support"],
        "action": "Route to business owner and add change-order language, support hours, and out-of-scope rates.",
    },
    {
        "risk_type": "renewal_loss",
        "label": "Customer can exit too quickly",
        "severity": 4,
        "terms": ["terminate for convenience", "without cause", "30 days notice", "month-to-month"],
        "action": "Route to business owner and add renewal, notice, and transition protections.",
    },
    {
        "risk_type": "credit_exposure",
        "label": "Broad credits or refunds can erase earned fees",
        "severity": 3,
        "terms": ["service credits", "refund", "credits against future invoices"],
        "action": "Route to finance and cap credits to measurable SLA misses and monthly fees paid.",
    },
    {
        "risk_type": "data_security_blocker",
        "label": "Security or data terms need owner review",
        "severity": 3,
        "terms": ["personal data", "audit rights", "delete all data", "confidential information"],
        "action": "Route to legal/security and attach DPA, incident process, and subprocessor notes.",
    },
]


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def excerpt_for(text: str, term: str, window: int = 150) -> str:
    folded = text.casefold()
    index = folded.find(term.casefold())
    if index < 0:
        return normalize(text[: window * 2])
    start = max(0, index - window)
    end = min(len(text), index + len(term) + window)
    prefix = "..." if start else ""
    suffix = "..." if end < len(text) else ""
    return prefix + normalize(text[start:end]) + suffix


def audit_contract(text: str) -> list[Finding]:
    findings: list[Finding] = []
    folded = text.casefold()
    for rule in RULES:
        matched = [term for term in rule["terms"] if term.casefold() in folded]
        if not matched:
            continue
        findings.append(
            Finding(
                risk_type=str(rule["risk_type"]),
                label=str(rule["label"]),
                severity=int(rule["severity"]),
                excerpt=excerpt_for(text, matched[0]),
                action=str(rule["action"]),
                matched_terms=matched,
            )
        )
    return sorted(findings, key=lambda finding: (-finding.severity, finding.risk_type))


def risk_score(findings: Iterable[Finding]) -> int:
    score = sum(finding.severity * 12 for finding in findings)
    return min(100, score)


def route_for(score: int, findings: list[Finding]) -> str:
    severe_types = {finding.risk_type for finding in findings if finding.severity >= 4}
    if score >= 70 or {"payment_delay", "scope_creep", "renewal_loss"} & severe_types:
        return "business_legal_finance_review"
    if score >= 35:
        return "business_owner_review"
    return "normal_approval"


def tasks_for(route: str, findings: list[Finding]) -> list[ReviewTask]:
    if route == "normal_approval":
        return [
            ReviewTask(
                owner_role="Business owner",
                task_name="Confirm standard approval",
                reason="No high-risk review route was triggered.",
                due_in_hours=24,
            )
        ]

    tasks = [
        ReviewTask(
            owner_role="Business owner",
            task_name="Review commercial fallback positions",
            reason="Revenue-risk clauses need an owner decision before signature.",
            due_in_hours=12,
        )
    ]
    if any(finding.risk_type in {"payment_delay", "credit_exposure"} for finding in findings):
        tasks.append(
            ReviewTask(
                owner_role="Finance",
                task_name="Approve payment, credit, and cash-timing position",
                reason="The contract can delay or reduce collected fees.",
                due_in_hours=12,
            )
        )
    if route == "business_legal_finance_review" or any(
        finding.risk_type in {"data_security_blocker", "renewal_loss"} for finding in findings
    ):
        tasks.append(
            ReviewTask(
                owner_role="Legal",
                task_name="Approve final clause language",
                reason="The agent only prepares business-risk review; counsel owns final language.",
                due_in_hours=24,
            )
        )
    return tasks


def render_summary(case: CaseRecord) -> str:
    if not case.findings:
        return (
            f"Case {case.case_id} is routed to normal approval. "
            "No configured revenue-risk terms were detected in the redacted text."
        )
    top = case.findings[0]
    return (
        f"Case {case.case_id} for {case.customer_name} is routed to {case.route}. "
        f"Risk score is {case.risk_score}/100. Top finding: {top.label}. "
        f"Next move: {top.action}"
    )


def run_case(text: str, customer_name: str = "Redacted Customer", contract_type: str = "SOW") -> CaseRecord:
    findings = audit_contract(text)
    score = risk_score(findings)
    route = route_for(score, findings)
    case = CaseRecord(
        case_id=f"RTC-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}",
        created_utc=datetime.now(timezone.utc).isoformat(),
        customer_name=customer_name,
        contract_type=contract_type,
        risk_score=score,
        route=route,
        findings=findings,
        review_tasks=tasks_for(route, findings),
        final_summary="",
    )
    case.final_summary = render_summary(case)
    return case


def to_json(case: CaseRecord) -> str:
    return json.dumps(case.to_dict(), indent=2, sort_keys=True)
