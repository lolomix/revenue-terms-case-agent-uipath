# UiPath AgentHack Submission Bundle

Project: Revenue Terms Case Agent

Target hackathon: UiPath AgentHack 2026.

Official page: https://uipath-agenthack.devpost.com/

Conservative deadline: June 29, 2026 at 11:45 PM EDT.

Note: the Devpost overview displays June 29, 2026 at 11:45 PM PDT, while the official rules list June 29, 2026 at 11:45 PM EDT. Submit before the earlier EDT cutoff.

Recommended track: UiPath Maestro Case.

## Why This Fits UiPath

Revenue Terms Case Agent turns pre-signature contract review into a governed UiPath Maestro Case workflow with dynamic routing, API-based audit logic, human review tasks, and final decision summaries.

## Recommended Track

Track 1: UiPath Maestro Case.

Reason: contract review is dynamic and exception-heavy. A SOW may require business review, legal review, finance review, or no escalation depending on risk score and clause type. That matches case orchestration better than a rigid BPMN-only process.

## Bundle Contents

- `DEVPOST_ANSWERS.md`: copy-ready project page answers.
- `ARCHITECTURE.md`: UiPath workflow and integration architecture.
- `VIDEO_SCRIPT_5_MIN.md`: max 5-minute demo script.
- `DECK_OUTLINE.md`: presentation deck outline.
- `BUILD_CHECKLIST.md`: implementation checklist once UiPath Labs access exists.
- `submission_cockpit.html`: local final-profile builder for Devpost proof values.
- `verify_uipath_readiness.py`: readiness verifier that refuses final submit until real UiPath/video/deck proof exists.
- `FINAL_EXTERNAL_ACTIONS.md`: exact external registration, UiPath, video, deck, validation, and Devpost steps.
- `MANIFEST.json`: bundle metadata and source mapping.
- `src/revenue_terms_case_agent/`: local executable case-routing demo.
- `tests/`: unit tests for routing and summary behavior.
- `architecture_diagram.md`: root architecture diagram for reviewers.
- `LICENSE`: MIT license.

## Local Demo

```bash
python3 -m unittest discover -s tests
PYTHONPATH=src python3 -m revenue_terms_case_agent.cli samples/redacted_sow.md --output generated/local_case.json
```

Expected demo shape:

```text
risk_score=100
route=business_legal_finance_review
review_tasks=3
```

## External Actions Required

1. Register on Devpost.
2. Request UiPath Labs access.
3. Build a Maestro Case flow in UiPath Automation Cloud.
4. Connect the audit API or local case-routing logic to the UiPath case workflow.
5. Record a 5-minute demo showing the UiPath flow running.
6. Run `python3 uipath_agenthack_submission/verify_uipath_readiness.py`.
7. Submit on Devpost before June 29, 2026 at 11:45 PM PDT.
