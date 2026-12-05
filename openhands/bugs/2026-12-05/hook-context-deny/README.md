# UserPromptSubmit additionalContext drops the message id (deny bypassed, hooks shown above the prompt)

AI-generated on Engel Nyst's behalf by the daily verify-openhands maintenance automation, 2026-12-05.

Agent Canvas main@4788dd6 (merged into the map-maintenance branch, served build 2b936d8ed400), Agent Server 1.66.0 (SDK 1.66.0, software-agent-sdk main 1532bf1), dummy-key LLM profile.

- `ctx-deny-live.png`: hooks.json with one `additionalContext` hook and one deny (exit 2) hook. The `Ran 2 hooks` group renders above the user prompt; the conversation went to `error` because the agent called the LLM despite the deny.
- `ctx-deny-after-reload.png`: the same conversation after reload, same order.
- `context-only-live.png`: only the `additionalContext` hook: `Ran a hook` above the prompt.
- `no-context-live.png`: control without `additionalContext`: the prompt comes first, then `Ran a hook`.
