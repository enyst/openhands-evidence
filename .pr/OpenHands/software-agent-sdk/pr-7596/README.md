# Evidence for OpenHands/software-agent-sdk#7596 (steer, queue, interrupt)

AI-generated on Engel's behalf. Source commit: OpenHands/software-agent-sdk@eef9965, 2026-12-15.

Live Agent Server run of this checkout with a real DeepSeek model (`deepseek-flash`), driven by
`control-agent-server` (verify-agent-server skill). Recipes `F06.send-queue` and `F06.send-interrupt`
in `.agents/skills/verify-agent-server/references/feature-map/F06-conversation-events.md`.

- `agent-server/F06.send-queue/`: queued POSTs, `GET` with two queued messages, DELETE (200, then 404),
  `send_now`, and the full event logs (`events*.json`, `send-now-events.json`).
- `agent-server/F06.send-interrupt/`: interrupt POST and the event log.
- `agent-server/ledger.jsonl`: pass rows from `map run --record`.

Files without a suffix are from the manual run; `-2` files are from the scripted map run.
