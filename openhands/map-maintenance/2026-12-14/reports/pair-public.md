# Verification ledger — run pair-public

Revision `1975ef9ee9213bb8dc09ee4e372c1d5972a16cfc`, public mode, Agent Server 1.69.0, base http://127.0.0.1:18830.

Checks: 5 — pass 4, fail 0, blocked 1, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F01 | 1 | 0 | 1 | 0 | 0 | 0 |
| F25 | 3 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F01 | control-openhands login against $OH_VERIFY_LAN_URL | login on the LAN origin's own storage → login always does goto / (baseUrl); no --stay; typed on LAN with browser fill --value-file private/session-key instead | blocked | harness gap: login has no --stay/LAN option |  |
| F01 |  | typed session key gets into the app → LAN: Host Name 'QA Public' + key -> api-key-entry-screen hidden, root-layout; loopback: browser reset, onboard --skip, api-key-entry-screen count 1, login -> via api-key-entry-screen, backend-selector count 1. Also control-openhands login on a fresh profile -> via onboarding backend step. | pass |  | `evidence/F01/key-screen-loopback.png` `evidence/F01/typed-key-in-app-phone.png` |
| F25.pair-redeem |  | new device lands in app without typing a key; secret removed from URL → GET /pair 200, POST /mars/pair 200, URL http://lan.openhands.test:18830/ (no #); onboarding opens at Choose your agent with 3 steps (backend step skipped, no onboarding-backend-api-key, no api-key-entry-screen); localStorage gains openhands-backends/openhands-active-backend; after onboard --skip --stay /conversations shows root-layout + backend-selector, GET /api/settings 200 | pass |  | `evidence/F25.pair-redeem/new-device-landed.png` `evidence/F25.pair-redeem/new-device-in-app.png` `evidence/F25.add-device/public-qr.png` |
| F25.pair-redeem | Same link again in a fresh profile (browser reset, goto <link>) - onboarding backend step | refused; onboarding-backend-pairing-failed note → POST /mars/pair 400, POST /mars/rpc/getAuthState 401; sessionStorage openhands-pairing-failed; onboarding 'Add a backend' (4 steps) shows onboarding-backend-pairing-failed: 'That link was already used or has expired. Make a new one on a device that's already in, or enter the key.' above Host Name (Local) / Host (http://lan.openhands.test:18830) / API Key; Next disabled | pass |  | `evidence/F25.pair-redeem/reused-link-onboarding.png` `evidence/F25.pair-redeem/reused-link-key-screen.png` |
| F25.pair-redeem | Guessed link: browser tab new $OH_VERIFY_LAN_URL/ then goto $OH_VERIFY_LAN_URL/pair#garbage (onboarding skipped, no key) - API key screen | refused; api-key-entry-pairing-failed note; manual entry still works → plain new tab first: api-key-entry-screen, pairing-failed count 0 (note is per tab); after /pair#garbage: URL / , POST /mars/pair 400, api-key-entry-pairing-failed same text; Host Name empty, Host http://lan.openhands.test:18830, Connect disabled; phone insideViewport true, no overflow | pass |  | `evidence/F25.pair-redeem/guessed-link-key-screen.png` `evidence/F25.pair-redeem/guessed-link-key-screen-phone.png` |
