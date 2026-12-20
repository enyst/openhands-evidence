# Verification ledger — run 2026-12-20T0905-6a8d9a

Revision `18857ac85f06c3901f345e810e735a4589dd272b`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 7 — pass 4, fail 2, blocked 0, not-run 0, xfail 1, xpass 0. Families: 5.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F01 | 1 | 0 | 0 | 0 | 0 | 0 |
| F06 | 1 | 0 | 0 | 0 | 0 | 0 |
| F16 | 1 | 0 | 0 | 0 | 0 | 0 |
| F31 | 0 | 2 | 0 | 0 | 1 | 0 |
| smo | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-metric-card | bug run two-cards x2 (#20933) | both merged-prs and open-prs cards on Overview → xfail 2/2: failedLine 20 browser count testid=factory-card-open-prs = 0 (bug-shows 0); metric_cards.length assert = 2 held; switches toggled in attempt 1, skipped in 2 | fail | known bug #20933 reproduces (xfail) | `evidence/F31.overview-metric-card/two-cards.png` `evidence/F31.overview-metric-card/two-cards-2.png` |
| F31.overview-metric-card | Overview > Edit layout > Add cards | map bullet (bug state): Add Open PRs count 0 → count role=button[name="Add Open PRs"] = 0; From automations lists only sample cards; Cancel returns to Edit layout button | fail | matches known-bug text #20933 | `evidence/F31.overview-metric-card/edit-layout.png` |
| F31.overview-metric-card | known bug: two-cards | 1 → 0 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F31.overview-metric-card-two-cards-1797757631111-2.json` |
| F01.telemetry-consent | consent null + browser reset + goto / (posthog-js 1.458.9) | Help improve OpenHands dialog alone before onboarding → testids loading-spinner, telemetry-consent-form, confirm-telemetry-preferences; 1 dialog; 0 page errors; onboard --skip then answered (false) | pass | consent reset to null via api PATCH (arrange, per F01 Gotchas) since first onboard --skip had answered it | `evidence/smoke.deps/consent-fresh.png` |
| F06.message-copy | Conversation > hover message > Copy (phone/767/768/desktop) | Copy right edge <= chat-scroll-container right; 349-374 vs 374 @390; 726-751 vs 751 @767; 721-746 vs 752 @768 (10px overhang) → agent+user identical: 349-374/374 @390, 726-751/751 @767, 721-746/752 @768 (bubble right 736 => 10px overhang), desktop 1440: 1223-1248/1254 | pass |  | `evidence/F06.message-copy/hover-phone.png` `evidence/F06.message-copy/hover-768x1024.png` |
| F16.language | Settings > App > Language Deutsch then English (i18next 27.2.12 / http-backend 4.1.3) | UI text switches and persists after reload; restores → Save reads Änderungen speichern, after reload value Deutsch, html de ltr, api language de, sidebar/nav German; back: Save Changes, en ltr, api en; 0 page errors | pass |  | `evidence/F16.language/deutsch.png` `evidence/F16.language/english.png` |
| smoke.deps | /settings, /customize, open conversation (react-router 8.5.4) | /settings->/settings/app, /customize->/apps, conversation renders, 0 page errors → wait-url /settings/app ok, /apps ok, agent-message rendered, browser errors pageErrors 0 appErrors 0 | pass |  | `evidence/smoke.deps/conversation.png` |
