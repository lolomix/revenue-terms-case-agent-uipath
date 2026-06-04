# Architecture: Revenue Terms Case Agent

## Core Flow

```text
User uploads/pastes redacted contract
  -> UiPath Maestro Case: Intake
  -> API Workflow calls Revenue Terms audit service
  -> Risk score + findings + agent brief returned
  -> Maestro Case routes review path
  -> Human tasks: business/legal/finance
  -> Final case summary + fallback playbook notes
```

## Local Tool Layer

Local implementation:

- Public repo: `https://github.com/lolomix/revenue-terms-case-agent-uipath`
- Local case runner: `src/revenue_terms_case_agent/case_workflow.py`
- CLI demo: `src/revenue_terms_case_agent/cli.py`
- Sample request document: `samples/redacted_sow.md`

## UiPath Case Data Model

Recommended case fields:

- `contract_text`
- `contract_type`
- `customer_name`
- `deal_value_band`
- `business_owner`
- `signature_deadline`
- `risk_score`
- `findings_json`
- `priority_questions`
- `fallback_positions`
- `review_route`
- `legal_decision`
- `finance_decision`
- `business_decision`
- `final_summary`

## Routing Logic

| Risk score | Route |
|---:|---|
| 0-34 | Normal approval |
| 35-69 | Business owner review |
| 70-100 | Business + legal + finance review |

Escalate regardless of total score if the finding includes:

- payment after acceptance,
- broad IP assignment/work-for-hire,
- uncapped refunds/service credits,
- termination for convenience,
- security/data blocker with audit rights or deletion obligations.

## Failure / Exception Handling

- Missing contract text: return to intake.
- API timeout: retry once, then open manual review task.
- Unsupported document: ask user to paste redacted text.
- High-risk finding with no owner: assign business owner before legal review.
- Conflicting reviewer decisions: escalate to executive approver.

## Production Notes

- Use redacted documents or approved templates.
- Do not treat results as legal advice.
- Store documents only in customer-approved systems.
- Keep final language approval with counsel.
