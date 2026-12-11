# Verification ledger — run 2026-12-11T0921-b9580a

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18840.

Checks: 4 — pass 3, fail 0, blocked 1, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 3 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.digitalocean-sign-in | complete DigitalOcean OAuth | approval, code exchange, auto return, refresh, revocation → not driven | blocked | needs DigitalOcean account + registered OAuth app with loopback redirect |  |
| F25.digitalocean-sign-in | oauth offered/pending/return-url (stand-in run, DO_OAUTH_CLIENT_ID=qa-dummy-client-id) | Sign in with DigitalOcean + use-token (aria-expanded false), token count 0; beginSignIn 200, second tab, pending panel and PKCE href; return-url refusals; denied; 400 callback for unknown and cancelled attempt → all as recipe: href client_id/redirect_uri 127.0.0.1:18840/mars/oauth/callback, 4 scopes, state, 43-char challenge, S256; refusals texts exact; denied closes panel and re-offers; curl 400 'This sign-in is no longer open. Start again.' for bogus and aborted state; mars-credentials.json unchanged | pass |  | `evidence/F25.digitalocean-sign-in/oauth-offered-neutral.png` `evidence/F25.digitalocean-sign-in/oauth-pending-neutral.png` |
| F25.digitalocean-sign-in | hover colours Light+ desktop (stand-in run) | use-token and pending Cancel: rgb(89,89,89) idle, rgb(31,31,31) hovered on rgb(243,243,243) modal → use-token 89->31, sign-in-abort 89->31, modal bg rgb(243,243,243) | pass |  | `evidence/F25.digitalocean-sign-in/use-token-hover-light-plus.png` `evidence/F25.digitalocean-sign-in/pending-cancel-hover-light-plus.png` |
| F25.digitalocean-sign-in | phone Light+ (drawer -> Manage agents -> Add another) | clicked use-token keeps rgb(31,31,31) (harness pointer); sign-in screen insideViewport, no overflow → rgb(31,31,31); matchMedia('(hover: hover)') true in harness phone viewport; insideViewport true, overflow false | pass | real touch screen not testable; Tailwind 4 hover variant is gated by (hover: hover) | `evidence/F25.digitalocean-sign-in/use-token-tap-phone-light-plus.png` |
