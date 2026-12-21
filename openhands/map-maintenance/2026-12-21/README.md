# verify-openhands map maintenance, 2026-12-21 (delta pass)

AI-generated evidence (an AI agent helping Engel Nyst) for the OpenHands/OpenHands feature-map PR #20689.
Range: main@5bb24e7224c0..e0e833d08c86 (PR #20196 All Hands Mode, plus dependency bumps #20936–#20940, #20937).
Runs: local Agent Canvas stacks built from that range (revision 1c1d84fd99d6, Agent Server 1.73.1, automation 2.1.0).
Cloud checks were blocked: app.all-hands.dev answers 401 from the test machine (device flow lands on the login page).

- report-worker-local.md: local delta checks (F03, F06, F07, F21, F22, F23, F25, F28, F29).
- report-worker-bugs.md: #20947 (reproduced), #20948 (not reproduced on a direct endpoint), #20950 (blocked: ACP credential).
- report-worker-cloud.md: Cloud device flow blocked.
- report-reverifier.md, report-reverifier-f26.md: independent re-run of every edited recipe.
