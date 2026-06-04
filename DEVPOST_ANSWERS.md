# Devpost Answers: Revenue Terms Case Agent

## Project Title

Revenue Terms Case Agent

## Elevator Pitch

An enterprise case-management agent that audits redacted SOWs and service agreements for revenue-risk terms, opens the right business/legal/finance review tasks, and keeps humans in control before signature.

## Track

UiPath Maestro Case.

## What It Does

Revenue Terms Case Agent turns contract review into a governed enterprise case workflow.

1. A user submits a redacted SOW, MSA, order form, proposal, or implementation agreement.
2. The case flow calls a Revenue Terms audit service through an HTTP API or tool-call layer.
3. The audit returns a risk score, clause-level findings, source excerpts, priority questions, and fallback positions for human review.
4. UiPath Maestro routes the case:
   - low risk: normal approval,
   - medium risk: business owner review,
   - high risk: legal and finance review before signature.
5. The final case record stores decisions, fallback positions, and reusable clause-playbook notes for future deals.

This is business-risk review, not legal advice. Counsel approves final contract language.

## Business Problem

Implementation firms, RevOps teams, MSPs, ERP/CRM consultancies, and professional-services teams frequently lose margin or delay cash because risky SOW/MSA language is caught too late. Examples include payment after subjective acceptance, vague customer dependencies, unlimited included work, weak renewal terms, broad credits/refunds, short termination windows, and unresolved security/data obligations.

Most contract AI demos summarize documents. This workflow does something operational: it creates the right enterprise case, assigns the right reviewers, and forces the right decisions before signature.

## How It Uses UiPath

- UiPath Maestro Case: orchestrates the contract review case through dynamic stages and human checkpoints.
- UiPath Automation Cloud: runs the solution as the required orchestration layer.
- API Workflow or robot activity: calls the Revenue Terms audit endpoint.
- Human tasks: business/legal/finance review gates.
- Optional Agent Builder or external coded agent: explains findings, asks follow-up questions, and summarizes final decisions.

## Agents Involved

- Intake Agent: validates document type, deal context, owner, and urgency.
- Revenue Terms Audit Agent: calls the audit tool and returns risk score/findings.
- Triage Agent: maps risk score and finding types to review route.
- Fallback Agent: proposes fallback positions for payment, acceptance, change-order, renewal, credit/refund, termination, and security terms for human review.
- Case Summary Agent: writes final decision summary and reusable playbook notes.

## Human In The Loop

Humans approve the business decision. The workflow escalates high-risk findings to business, legal, and finance owners. The agent suggests fallback positions but does not approve final language.

## Why It Is Creative

The product is not a chatbot and not generic contract summarization. It combines structured risk detection with enterprise case orchestration. The novelty is using UiPath as the control plane for pre-signature revenue-risk governance: agents find risks, but Maestro controls the case and the human decision points.

## Impact

One bad acceptance/payment/change-order clause can delay or erase more than the cost of a whole implementation sprint. This workflow helps teams catch those issues earlier, shorten escalation loops, and build a reusable clause playbook.

## Built With

- Python
- Revenue Terms audit service
- Local case-routing demo
- HTTP Agent API
- MCP-style JSON-RPC tool
- UiPath Maestro Case
- UiPath Automation Cloud

## Repository

Use the public GitHub repository:

```text
https://github.com/lolomix/revenue-terms-case-agent-uipath
```

## Demo Video

Max length: 5 minutes.

Use `VIDEO_SCRIPT_5_MIN.md`.
