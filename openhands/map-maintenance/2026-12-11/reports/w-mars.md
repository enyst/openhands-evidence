# Verification ledger — run 2026-12-11T0900-d51249

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18830.

Checks: 1 — pass 1, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.digitalocean-sign-in | Bridge run (--mars-web) with DigitalOcean stand-in + DO_OAUTH_CLIENT_ID=qa-dummy-client-id; Manage agents > Add another; Light+ theme; desktop and phone | #20554 fixed: Use a personal access token instead and the waiting panel's Cancel read the theme ink while hovered in Light+ (not white) → use-token: rgb(89,89,89) idle, rgb(31,31,31) hovered on rgb(243,243,243) modal; pending Cancel: rgb(89,89,89) idle, rgb(31,31,31) hovered; beginSignIn 200 and DO tab opened; phone: after tap use-token reads rgb(31,31,31), aria-expanded true, sign-in insideViewport true. Stand-in used for DigitalOcean. | pass |  | `evidence/F25.digitalocean-sign-in/use-token-hover-light-plus.png` `evidence/F25.digitalocean-sign-in/pending-cancel-hover-light-plus.png` `evidence/F25.digitalocean-sign-in/use-token-clicked-light-plus-phone.png` |
