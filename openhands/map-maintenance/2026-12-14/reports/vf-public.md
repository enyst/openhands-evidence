# Verification ledger — run vf-public

Revision `d90a147bba5ee52171b9f40fbc606a2136b0a339`, public mode, Agent Server 1.69.0, base http://127.0.0.1:18810.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 3 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.pair-redeem | New device opens pairing link (LAN, keyless bridge run) | GET /pair 200, POST /mars/pair 200, URL / without fragment, onboarding at Choose your agent, app loads /api/settings 200 with no key typed → as expected | pass |  | `evidence/F25.pair-redeem/new-device-landed.png` |
| F25.pair-redeem | Reused link on fresh device | POST /mars/pair 400; onboarding Add a backend shows onboarding-backend-pairing-failed → as expected, exact text | pass |  | `evidence/F25.pair-redeem/used-link-onboarding-failed.png` |
| F25.pair-redeem | /pair#garbage after skipping onboarding | POST /mars/pair 400; api-key-entry-pairing-failed same text; new tab has none; typing key connects → as expected; sessionStorage openhands-pairing-failed=1; new tab key screen count 0 note; typed key -> backend-selector | pass |  | `evidence/F25.pair-redeem/garbage-key-screen-failed.png` |
