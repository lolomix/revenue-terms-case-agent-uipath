# UiPath Build Checklist

## Access

- [ ] Register for UiPath AgentHack on Devpost.
- [ ] Request UiPath Labs access.
- [ ] Confirm Automation Cloud workspace.

## Case Flow

- [ ] Create Maestro Case: `Revenue Terms Review`.
- [ ] Add stages: Intake, Audit, Business Review, Legal/Finance Review, Final Decision.
- [ ] Add case fields from `ARCHITECTURE.md`.
- [ ] Add routing conditions based on risk score and high-risk categories.

## Tool Integration

- [ ] Host or expose the Revenue Terms audit API.
- [ ] Create API Workflow call to the audit endpoint.
- [ ] Map JSON response to case fields.
- [ ] Attach findings and fallback positions to the case.

## Human Tasks

- [ ] Business owner review task.
- [ ] Legal review task.
- [ ] Finance review task.
- [ ] Executive escalation task for conflicting decisions.

## Submission Assets

- [ ] Public GitHub repo: `https://github.com/lolomix/revenue-terms-case-agent-uipath`.
- [ ] README explaining UiPath components.
- [ ] MIT license.
- [ ] 5-minute demo video.
- [ ] Presentation deck.
- [ ] Fill `submission_cockpit.html` with real UiPath/video/deck proof.
- [ ] Run `python3 uipath_agenthack_submission/verify_uipath_readiness.py`.
- [ ] Final submission profile rendered with `python3 uipath_agenthack_submission/render_submission_packet.py`.
- [ ] Devpost project page.
