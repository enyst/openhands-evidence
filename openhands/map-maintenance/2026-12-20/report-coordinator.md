# Verification ledger — run 2026-12-20T0859-72996f

Revision `18857ac85f06c3901f345e810e735a4589dd272b`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 9 — pass 4, fail 1, blocked 1, not-run 0, xfail 3, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 0 | 0 | 0 | 0 | 1 | 0 |
| F06 | 4 | 1 | 1 | 0 | 1 | 0 |
| F31 | 0 | 0 | 0 | 0 | 1 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.error-events | known bug: acp-credentials |  →  | fail | setup: line 2 failed before the `# bug` line | `evidence/known-bugs/F06.error-events-acp-credentials-1797757437399-2.json` |
| F06.error-events | known-bug acp-credentials | ACPAuthRequired banner offers Update credentials → setup: no error within 120 s | blocked | Needs a Codex ACP profile with empty credentials set active (F13.acp-form, F13.set-active), not arranged on this run; not in this delta's scope |  |
| F05.llm-profile-picker | known bug: switch-before-first-run | /"profile:deepseek-pro":\{.*"prompt_tokens":[1-9]/ → {} | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.llm-profile-picker-switch-before-first-run-1797757580358-2.json` |
| F06.branch-from-here | known bug: finish-reply | 1 → 0 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F06.branch-from-here-finish-reply-1797757297987-2.json` |
| F31.overview-metric-card | known bug: two-cards | 1 → 0 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F31.overview-metric-card-two-cards-1797757766738-1.json` |
| F06.message-copy | Conversation > hover agent message (390 px) | Copy button right edge <= chat-scroll-container right edge → Copy x 349-374, container right 374 | pass |  | `evidence/F06.message-copy/phone-agent.png` |
| F06.message-copy | Conversation > hover user message (390 px) | Copy button inside container → Copy x 349-374, container right 374 | pass |  | `evidence/F06.message-copy/phone-user.png` |
| F06.message-copy | Conversation > hover agent/user message (767 px) | Copy button inside container → agent and user Copy x 726-751, container right 751 | pass |  | `evidence/F06.message-copy/w767-agent.png` |
| F06.message-copy | Conversation > hover agent message (768 / 1440 px) | unchanged overhang, inside container → 768: Copy 721-746 vs 752; 1440: 1223-1248 vs 1254 | pass |  | `evidence/F06.message-copy/desktop-agent.png` |
