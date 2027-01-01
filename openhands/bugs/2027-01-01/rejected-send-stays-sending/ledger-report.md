# Verification ledger — run 2027-01-01T0915-6f9060

Revision `ba7a227536bb400627a9e1d92a7ec10bf81e7684`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 2 — pass 0, fail 2, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F19 | 0 | 2 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F19.enabled-autoload | /launch?plugin_source=<run-owned dir with invalid .plugin/plugin.json> > trust > Start Conversation > composer 'hello' (dummy loopback model qa-dummy) | broken optional plugin skipped/reported; conversation initializes; first message persisted → banner 'Invalid JSON in …/.plugin/plugin.json: Illegal trailing comma before end of object: line 2 column 30 (char 31)' at send (09:16:31); bubble 'hello' + 'Sending...' for 150 s, then 'Failed to send' Retry Dismiss (09:19:01.662); events 0 throughout; status idle; after reload the message, banner and failed bubble are gone (empty 'Let's start building!' state) | fail | known SDK failure software-agent-sdk#5718 reproduced; UI side: ErrorFrame does not fail the pending bubble (150 s watchdog only) | `evidence/F19.enabled-autoload/d-after-send.png` |
| F19.enabled-autoload | same conversation, +200 s and after reload | failed send visible immediately when server rejects it; state survives reload → +60 s still 'Sending...'; +200 s 'Failed to send' Retry Dismiss; after reload nothing of the message remains, events 0 | fail | screens: evidence/F19.enabled-autoload/d-60s.png evidence/F19.enabled-autoload/d-after-reload.png | `evidence/F19.enabled-autoload/d-200s.png` |
