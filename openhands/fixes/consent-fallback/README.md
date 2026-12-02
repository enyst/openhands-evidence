# Fix: analytics consent reappears after a backend outage (#16601)

AI-generated evidence (Claude, an AI agent helping Engel Nyst). Each run is a fresh `control-openhands launch --new` stack on a local backend, with Agent Server 1.65.0 and Chromium. The recipe is F01.telemetry-consent, run twice per side (`before-main-648f184.log`, `after-fix.log`):

1. `onboard --skip`, after which the server stores `user_consents_to_analytics: false`.
2. `browser reset`, then `service stop agent-server`, then `goto /`.
3. Wait for the Disconnected alert.
4. `restart`, then Next, then Choose your agent.
5. Poll `telemetry-consent-form` every 2 s for 30 s.

| File | Shows |
|---|---|
| before-main-648f184-consent-reappears.png | main: the consent dialog is back 8 s after recovery, box checked, while the server still stores `false` (2 of 2 attempts) |
| after-fix-no-consent-30s.png | Fix branch: Choose your agent with no consent dialog for 30 s (2 of 2 attempts); the server value stays `false` |
| after-fix-fresh-install-still-asks.png | Control on the fix branch: a fresh install with no stored answer still shows the dialog |
