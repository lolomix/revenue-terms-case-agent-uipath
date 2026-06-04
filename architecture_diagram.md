# Architecture Diagram

```text
Redacted contract intake
  |
  v
UiPath Maestro Case: Revenue Terms Review
  |
  +--> Stage 1: Intake
  |      - document type
  |      - customer/deal context
  |      - business owner
  |
  +--> Stage 2: Audit
  |      - UiPath API Workflow calls the Revenue Terms audit service
  |      - response maps risk_score, findings, excerpts, and recommended actions
  |
  +--> Stage 3: Dynamic Routing
  |      - normal approval
  |      - business owner review
  |      - business + legal + finance review
  |
  +--> Stage 4: Human Tasks
  |      - business fallback approval
  |      - finance payment/credit approval
  |      - legal final-language approval
  |
  v
Final case summary and reusable clause-playbook notes
```

UiPath is the orchestration and governance layer. The local Python demo in
`src/revenue_terms_case_agent/` mirrors the case-routing logic so reviewers can
understand the workflow before the Automation Cloud build is connected.
