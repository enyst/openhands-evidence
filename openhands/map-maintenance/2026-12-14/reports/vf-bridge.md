# Verification ledger — run vf-bridge

Revision `d90a147bba5ee52171b9f40fbc606a2136b0a339`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18820.

Checks: 6 — pass 6, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 6 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.add-device | Backend selector > Add another device (loopback) | footer ends with Add another device; createPairingLink 200; loopback-only + Close; Escape closes → as expected | pass |  | `evidence/F25.add-device/loopback-only.png` |
| F25.add-device | Backend selector > Add another device (LAN http) | qr, link at page origin /pair#, Copy link instead, Works once. Expires in 5 minutes., plain-http warning; copy-failed selects link → as expected; link field focused, selection 0-80 of 80; dialog fits phone (insideViewport true) | pass |  | `evidence/F25.add-device/lan-dialog-redeemed.png` |
| F25.add-device | Add another device with clock +330s | This link has expired. + Make a new link sends createPairingLink → as expected (200) | pass |  | `evidence/F25.add-device/expired.png` |
| F25.add-device | Phone drawer > backend selector > Add another device | item in drawer, dialog fits → as expected | pass |  | `evidence/F25.add-device/phone-drawer-item.png` |
| F25.digitalocean-agents | DO stand-in: click digitalocean-session-sess_paused | GET, POST resume, GET, TUNNEL 101; active backend; mars-session-panel → calls.jsonl exactly that order; combobox standin-paused; mars-session-panel visible (stand-in, not DigitalOcean) | pass |  | `evidence/F25.digitalocean-agents/do-session-conversation.png` |
| F25.digitalocean-agents | DO stand-in session: LLM and conversation | guest agent_settings.tools null; Submit needs guest LLM; conversation via /mars/sessions/<id>/api 200, socket /mars/sessions/<id>/sockets, TUNNEL 101; telemetry consent 404; wait cannot poll → tools null; submit disabled with no guest profile, enabled after profile+activate; all /mars/sessions/sess_paused/api 200/201, no 401; ws /mars/sessions/sess_paused/sockets/session/<id>; 9 TUNNEL 101; consent POST 404 x4; conversation wait -> HTTP 404; reply pong (stand-in) | pass |  | `evidence/F25.digitalocean-agents/do-session-conversation.png` |
