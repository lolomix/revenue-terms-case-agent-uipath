# 5-Minute Demo Script

## 0:00-0:30 — Problem

Implementation teams can lose revenue before work even starts. A SOW may say payment is due after customer acceptance, include vague customer dependencies, promise unlimited support, or allow termination on short notice. These terms delay cash and create unpaid work.

## 0:30-1:15 — Solution

Revenue Terms Case Agent uses UiPath Maestro Case to orchestrate pre-signature review. The agent audits the contract, scores revenue risk, proposes fallback positions, and routes the case to the right humans before signature.

## 1:15-2:15 — Intake + Audit

Show:

1. A new Maestro Case.
2. Redacted contract text or sample SOW.
3. Case fields: contract type, deal value band, business owner, signature deadline.
4. API Workflow calling the Revenue Terms audit endpoint.

Explain that the tool returns:

- risk score,
- clause-level findings,
- excerpts,
- priority questions,
- fallback positions,
- sales/ops checklist.

## 2:15-3:15 — Dynamic Case Routing

Show routing:

- score under 35: normal approval,
- score 35-69: business review,
- score 70+: business + legal + finance.

Use the sample high-risk agreement. Show payment delay, renewal loss, scope creep, credits, and data/security findings.

## 3:15-4:15 — Human In The Loop

Show human tasks:

- business owner approves payment fallback,
- legal reviews final language,
- finance approves credit/refund cap,
- final case summary captures decisions.

Emphasize that the agent suggests fallback positions but humans approve final decisions.

## 4:15-5:00 — Impact + Architecture

Close with architecture:

```text
UiPath Maestro Case -> API Workflow -> Revenue Terms audit service -> findings -> human tasks -> clause playbook
```

Business impact:

- fewer late escalations,
- faster sales/legal review,
- reusable fallback playbook,
- clearer revenue-risk governance.

Final line:

This is not another chatbot. It is an enterprise case workflow that turns contract risk into governed action.
