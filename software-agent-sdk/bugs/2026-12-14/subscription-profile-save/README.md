# Subscription profile with an invalid model ID saves (201) but cannot be read back (400)

Found by the daily feature-map pass on 2026-12-14 (agent-server family F24).

- `repro.sh [CHECKOUT] [NAME]`: launches a fresh Agent Server with `control-agent-server`, stores a fake ChatGPT login
  (placeholder tokens, no real account), saves three `auth_type: "subscription"` profiles, reads each back, lists them.
- `target-1/`, `target-2/`: main@512d977, two fresh runs. `anthropic/claude-qa-f24` and `codex qa preview` save with 201,
  GET answers 400 "Failed to load profile ...: Expected a non-empty OpenAI model ID without spaces or slashes", the list still shows them.
- `base/`: main@e23ef9f (before #7491). Same save 201 / GET 400 (old message "not supported for subscription access"); the valid custom ID fails too there.
- `fix/`: the fix branch. Both bad IDs: POST 422 "Cannot save profile ...", GET 404, not listed; the valid custom ID saves and reads back.
