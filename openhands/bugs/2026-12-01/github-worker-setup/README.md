# GitHub worker templates blocked on local setup (2026-12-01)

AI-generated evidence (Claude, an AI agent helping Engel Nyst) for an Agent Canvas regression found in the daily verify-openhands pass.

- TARGET main@9aa6c2c (Agent Server 1.65.0, automation 1.37.0, @openhands/extensions 0.45.0), local backend, Chromium, Paper theme.
- BASE ca145f4 (first parent of 0e16d1d / #20182, @openhands/extensions 0.44.0), same setup.
- Steps: `control-openhands launch --new`, `onboard --skip`, `browser goto /automations/new/github-pr-reviewer`, `browser enabled 'testid=setup-continue-button'`; and click `recommended-automation-card-github-issue-triage` on /automations/templates.

| File | Shows |
|---|---|
| target-9aa6c2c-pr-reviewer-before-you-start.png | TARGET: "Before you start" lists GitHub, Continue disabled |
| target-9aa6c2c-pr-reviewer-phone.png | TARGET at 390x844: same |
| target-9aa6c2c-issue-triage-card-responder-dialog.png | TARGET: the GitHub issue triage card opens "Choose how your responder should run" |
| base-ca145f4-pr-reviewer-form.png | BASE: the setup form opens directly, Continue enabled |
| base-ca145f4-issue-triage-card-form.png | BASE: the card opens the GitHub issue triage form directly |
