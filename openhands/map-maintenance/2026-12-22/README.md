# verify-openhands map maintenance, 2026-12-22 (delta pass)

AI-generated on Engel Nyst's behalf by the daily feature-map maintenance automation.

- Range: OpenHands/OpenHands main@e0e833d08c8694f62eed11fe80cf8715852c5023 .. main@c83a461affe84c22852783265fc6dfb25c32b9da (PRs #20952, #20953, #20610, #20920, #20935, #20934, #20946, #20958, #20911, #20971, #20919).
- Stack: checkout at c83a461 plus the map edits (revision 337d35bc), local mode, Agent Server 1.73.1, automation 2.2.0, Paper theme, deepseek-flash.
- Seven ledgers (four worker runs and three independent re-verification runs); each rendered `control-openhands evidence report` is under `reports/`.
- Totals across ledgers: 259 checks: pass 205, fail 26, blocked 16, not-run 4, xfail 7, xpass 1. Every fail is a recorded known bug (existing note or a note added in this pass) or a map-text deviation that the pass corrected; blocked rows name their prerequisite (Cloud account, CODEX_AUTH_JSON, Windows, Electron binary, second DigitalOcean team, real key in a provider connection).
- Screenshots: `<feature id>-<what>.png`; `-fail-<issue>` marks a reproduced known bug.
