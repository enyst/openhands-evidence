# Verification ledger — run 2026-12-01T0908-2c2c4f

Revision `9aa6c2c3643b27ba617797cef9a51527dcef4330`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18810.

Checks: 2 — pass 2, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 2 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.markdown-file-preview | Conversation > agent-created qa_notes.md preview card > hover > Copy, desktop 1440 | hover-revealed Copy copies the full raw Markdown; label flips to Copied for 2 s (#18664) → button hidden at rest; hover shows 'Copy to clipboard'; click -> 'Copied to clipboard' [disabled], check icon; clipboard '# QA Notes\n\n- first' (= file bytes); back to enabled 'Copy to clipboard' after 2 s; hidden again off-hover | pass | model litellm_proxy/deepseek-v4-flash via eval proxy; also desktop-rest.png, desktop-hover.png | `evidence/F06.markdown-file-preview/desktop-copied.png` |
| F06.markdown-file-preview | same card, phone 390x844 | Copy reachable inside the viewport, copies raw Markdown → button at x=341 w=25 inside viewport; click -> Copied to clipboard; clipboard '# QA Notes\n\n- first'; chat-interface no horizontal overflow | pass |  | `evidence/F06.markdown-file-preview/phone-copied.png` |
