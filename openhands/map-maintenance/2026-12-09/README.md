# OpenHands feature-map maintenance, 2026-12-09 (delta pass)

Repository OpenHands/OpenHands, BASE af1a8ea8047e2ca137cdd6e058e6fae33ba3996e → TARGET 930e9feec643ab95868c8ebc5ac8abd2c5bf0f75.
Local Agent Server 1.67.0, automation 1.39.1, Chromium (Playwright), Paper theme, `control-openhands` from the
verify-openhands skill. Every run was a fresh `launch --new`; all runs are stopped.

- `reports/`: `control-openhands evidence report` for each run. Workers drove the affected families
  (agents, settings, shell, convo, plus no-LLM runs); independent agents re-ran every edited family (reverify-*).
- `screenshots/`: live results of changed rows, named `<feature ID>-<what>.png`.

Bug and fix evidence from the same pass is under `openhands/bugs/2026-12-09/` and `openhands/fixes/`.

AI-generated on Engel Nyst's behalf.
