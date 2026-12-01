# UI check, daily map pass 2026-12-01

AI-generated on Engel Nyst's behalf. Agent Canvas (OpenHands/OpenHands main@9aa6c2c3643b) launched with
`control-openhands launch --new --sdk-path <software-agent-sdk at 7b954a3e> --build always`; doctor: agent-server 1.65.0 (local checkout), default pin 1.65.0.
Model: eval LiteLLM proxy (openai/deepseek-v4-flash).

| File | Canvas feature | Agent Server change | Shows |
|---|---|---|---|
| F06.confirmation-mode--condense-before.png | F06.confirmation-mode | #7161 | Confirmation mode on; `echo qa-condense-pending` awaits "Do you want to continue with this action?" |
| F27.usage-compact--compact-while-pending.png | F27.usage-compact | #7161 | After "Compact context" (POST /condense 200, Condensation recorded): the action is still pending, no observation |
| F27.usage-compact--approved-after-compact.png | F27.usage-compact | #7161 | After Continue: the command ran once and the agent replied |
| F15.verification-page--corrupt-shows-default-off.png | F15.verification-page | #6435 | settings.json truncated (GET /api/settings 409); stored confirmation_mode true, page shows Confirmation Mode OFF with no error (OpenHands/OpenHands#19959) |
| F15.confirmation-mode-save--corrupt-save.png | F15.confirmation-mode-save | #6435 | Save refused with the server's 409 toast |
| F09.settings-409--corrupt-settings-verification.png, -agents.png, -llm.png, -home.png | F09 | #6435 | Settings pages, Agent page ("Failed to load profiles"), Home ("Select a model", red backend dot) while settings.json is unreadable |
| F25.backend-selector--corrupt-backend-disconnected.png | F25.backend-selector | #6435 | Local backend shown Disconnected (red) because the health probe uses GET /api/settings, now 409 |
| F05.send--corrupt-send.png | F05.send | #6435 | Send refused, draft kept |
| F03.home--restored-home.png, F13.list--restored-agents.png, F15.verification-page--restored-verification.png | F03/F13/F15 | #6435 | After restoring settings.json: connected, profiles listed, settings readable |
| F05.stop-resume--stop-during-start.png | F05.stop-resume | #6849 | Stop clicked 103 ms after send: paused, InterruptEvent, no reply (inconclusive for the startup race: Canvas Stop calls /interrupt) |
