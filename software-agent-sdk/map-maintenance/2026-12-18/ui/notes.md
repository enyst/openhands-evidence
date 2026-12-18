# UI check, 2026-12-18

Agent Canvas: OpenHands main@2ffc889 (1.55.0), launched with
`control-openhands launch --new --sdk-path <software-agent-sdk at 4193e04> --build always`
(Agent Server 1.73.1; Canvas pins 1.73.1). Baseline run: `--sdk-path <worktree at c42917b>` (Agent Server 1.72.0).
`control-openhands doctor` ok on both.

## F30.open / F30.toggle (Agent Server #7635, factory_dashboards)

- `ui-F30-factory-dashboards-switch.png`: Settings > Experimental lists six server features; the new
  **Factory dashboards** switch ("Shows a factory's Overview: cards with the run totals of its automations.
  Needs Factories to be on.") sits after Factories, off.
- `ui-F30-factory-dashboards-on.png`: after clicking it, `GET /api/settings/experimental` reports
  `factory_dashboards` enabled `true`; after reload the switch is still on. It was turned off again afterwards.
- Canvas has no Overview page yet: OpenHands/OpenHands#20798 (page) and #20853 (gate) are open PRs.
  The server does not enforce "Needs Factories"; the switch saves on its own.

## F06.error-events, ACP credentials (Agent Server #7117; Canvas known bug OpenHands/OpenHands#20357)

Codex ACP profile with no credentials, set active; prompt `QA credential check, no tools`.

- `ui-F06-acp-credentials-target-1.73.1.png` (TARGET): the run stores exactly one `ConversationErrorEvent`
  (`ACPAuthRequired`, source agent). The banner reads "Authentication required / [-32000] Authentication required"
  with **Update credentials**; `browser count 'testid=error-message-banner-reauth'` = 1 and clicking it opens
  `/settings/agents`.
- `ui-F06-acp-credentials-base-1.72.0.png` (BASE): two events, `ACPAuthRequired` (agent) then a generic
  `RequestError` (environment). The banner shows only "Authentication required" with Copy and Close;
  reauth count = 0. This is #20357's symptom, which #7117 removes.
