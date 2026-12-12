# Inbox for every conversation: verify-agent-server evidence

- Upstream: OpenHands/software-agent-sdk issue #7496, branch `claude/project-thread-w3a28f`, commit `a420371`
  (the runs used that tree uncommitted on top of main `f6d5bcd`, which is why the server reports `build_git_sha` f6d5bcd).
- Date: 2026-12-12. Real agent server launched by `control-agent-server`, model DeepSeek (`deepseek-flash`), the judge on the `resolution_judge` profile made from it.

| Family | Result | Files |
| --- | --- | --- |
| F42 Inbox (new) | 10 of 10 bullets pass | [F42/](F42/), [ledger](F42/ledger.jsonl) |
| F36 Projects (regression, same subscriber) | 43 of 43 bullets pass | [ledger](F36/ledger.jsonl) |

Rerun: `control-agent-server map run --file F42 --fresh --record` from the SDK checkout with `DEEPSEEK_API_KEY` set.

AI-generated on Engel Nyst's behalf (Claude Code).
