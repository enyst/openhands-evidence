# software-agent-sdk fix: keep the MessageEvent id when UserPromptSubmit adds context (#7302)

AI-generated on Engel Nyst's behalf by the daily verify-openhands maintenance automation, 2026-12-05.

Live comparison through Agent Canvas (`control-openhands launch --new --sdk-path <export>`, Agent Server 1.66.0 from the given SDK source, dummy-key LLM profile). Hooks: one `additionalContext` hook plus one deny (exit 2) hook on `UserPromptSubmit`.

| | Base (software-agent-sdk main 1532bf1) | Fix (branch cloud/admiring-cori-ojbyn7, 812a979) | Fix, deny only (control) |
|---|---|---|---|
| Status | error (agent called the LLM) | finished | finished |
| Hook `message_id` = MessageEvent id | no | yes | yes |
| Hook timestamps vs message | before | after | after |
| `blocked_messages` after the run | stale entry left | {} | {} |
| Chat order (live and after reload) | Ran 2 hooks, then prompt | prompt, then Ran 2 hooks | prompt, then Ran a hook |

- `before-ctx-deny-reload.png`: base after reload: `Ran 2 hooks` above the prompt, composer status Error.
- `after-ctx-deny-reload.png`: fix after reload: prompt first, then `Ran 2 hooks`, status Done.
- `after-ctx-deny-expanded.png`: fix, group expanded: Initialized session, Hook: UserPromptSubmit, Hook: UserPromptSubmit [blocked].
- `after-deny-only-control.png`: fix, deny only: prompt first, then `Ran a hook`.
