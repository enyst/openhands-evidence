# Verification ledger — run 2026-12-11T0918-803e34

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18800.

Checks: 3 — pass 2, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F21 | 1 | 1 | 0 | 0 | 0 | 0 |
| F22 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F21.events-phone | Automate > Events, 255-char no-space name via Add form, desktop+390px | main scrollWidth==clientWidth; Delete dialog message fits → main 4137/790 desktop, 4153/380 phone; dialog p 3499/334 desktop, 3499/301 phone | fail |  | `evidence/F21.events-phone/long-name-desktop.png` `evidence/F21.events-phone/long-name-delete-phone.png` |
| F21.events-delete | Events Delete recipe re-driven in order; phone panel; failure+reload; load-error self-contained | 3 cards -> 2 -> 1 (QA own secret); panel insideViewport; retry after restart+reload; Retry lists re-registered hook → as expected; edit panel form 349/349, delete panel 349/349 at 390px; wrapped name 314/314 h72 | pass |  |  |
| F22.setup-agent-profile | Upload tarball Agent profile at 390px, Projects on | listbox Default + non-Projects profiles, inside viewport → first click left listbox closed; second click opened it: Default, default; insideViewport | pass |  |  |
