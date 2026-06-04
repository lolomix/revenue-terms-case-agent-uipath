# UiPath AgentHack Final External Actions

Target: UiPath AgentHack, `UiPath Maestro Case` track.

Conservative deadline: June 29, 2026 at 11:45 PM EDT.

The Devpost overview displays June 29, 2026 at 11:45 PM PDT, while the official rules list June 29, 2026 at 11:45 PM EDT. Use the earlier EDT cutoff.

## 1. Register And Request Access

1. Join the Devpost challenge: https://uipath-agenthack.devpost.com/
2. Request UiPath Labs access from the challenge page.
3. Confirm the Automation Cloud workspace/tenant name.

Do not mark the submission ready until access is real.

## 2. Build The UiPath Case

Create Maestro Case:

```text
Revenue Terms Review
```

Stages:

- Intake
- Audit
- Business Review
- Legal/Finance Review
- Final Decision

Required proof:

- case stages are visible,
- routing rules are tested,
- human tasks are visible,
- final summary is generated.

## 3. Connect The Audit Service

Use the public repo:

```text
https://github.com/lolomix/revenue-terms-case-agent-uipath
```

Connect UiPath API Workflow to a hosted or local-recorded audit endpoint. The demo must show the audit call and mapping of:

- risk score,
- findings,
- priority questions,
- fallback positions,
- final summary.

## 4. Record Video And Deck

Video maximum: 5 minutes.

Use:

```text
uipath_agenthack_submission/VIDEO_SCRIPT_5_MIN.md
uipath_agenthack_submission/DECK_OUTLINE.md
```

The video must show:

- Maestro Case,
- API Workflow or audit call,
- routing rules,
- human tasks,
- final case summary.

## 5. Validate Final Profile

Use the cockpit:

```text
uipath_agenthack_submission/submission_cockpit.html
```

Then save the generated JSON as:

```text
uipath_agenthack_submission/submission_profile.json
```

Run:

```bash
python3 uipath_agenthack_submission/verify_uipath_readiness.py
python3 uipath_agenthack_submission/render_submission_packet.py
```

If either command exits with code `2`, do not submit yet.

## 6. Submit Devpost

Only submit after:

- Devpost registration is confirmed,
- UiPath Labs/Automation Cloud proof exists,
- Maestro Case workflow is built,
- audit API mapping is tested,
- deck is attached or linked,
- public video URL is ready,
- renderer creates the final packet.

Do not claim winner status until official confirmation exists.
