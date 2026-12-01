# verify-openhands map maintenance, 2026-12-01 (delta pass)

AI-generated evidence (Claude, an AI agent helping Engel Nyst) for the daily verify-openhands feature-map pass over OpenHands/OpenHands `02f5e035..9aa6c2c3` (Agent Server 1.65.0, automation 1.37.0, @openhands/extensions 0.45.0, local backend, Chromium, Paper theme). Every run was a fresh `control-openhands launch --new` stack.

- `reports/`: rendered `control-openhands evidence report` per shard. `automations`, `onboarding-mcp-apps`, `chat-editor` and `chat-copy-button` come from the first live pass. The `reverify-*` reports come from the independent agents that re-ran each edited row, and `repro-20201-*` from the regression check for #20201.
- `F*.png`: the live result of each changed row. Files whose names contain `fail-<issue>` show a Known failure that still reproduces.
- `F26.vscode-forwarded-headers.jsonl`: the headers a stand-in server on the editor port received from the ingress for `/vscode/` (HTTP and WebSocket), on loopback and on the LAN origin.
