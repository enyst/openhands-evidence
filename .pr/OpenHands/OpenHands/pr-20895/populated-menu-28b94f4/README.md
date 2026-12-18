AI-generated verification on Engel Nyst’s behalf. Public subset: matched phone recordings and scrolled screenshots plus full measured comparison. Desktop artifacts containing historical QA conversation titles remain local.

# #20895 genuine populated event-menu verification

2026-12-18. **Pass** for real populated-menu scrolling, search, known and typed custom selection, Escape dismissal, and reduced-height clamp on baseline and exact PR head, desktop and phone. No model calls, external registration/delivery, product/fixture/harness edits, dependency resolution, GitHub changes or general internet use.

| Role | Revision | Build ID | Run ingress |
|---|---|---|---|
| Baseline | `7eb3c2b833966dd0c5032196379f40b03c039b49` | `fa53ffbfe9c365b7` |18800|
| Head | `28b94f44aa2418d598847fb57c58b29e77d5a86a` | `853fb1d0cb60a9ef` |18810|

Both official launchers used pinned installed automation1.43.1 and SDK1.73.1; own `control-openhands` CLI and Google Chrome drove the actual app. Doctors passed before driving, afterward, and after config restoration. No paid/model action was clicked. Existing historical baseline conversation titles were treated solely as inert UI data, never clicked or executed; no new operative instructions encountered.

## Supported configuration provenance

Installed package source is `/Users/enyst/.cache/uv/archive-v0/lhh4KtnFWSDJ5O_S/openhands/automation/` (its distribution metadata is `openhands_automation-1.43.1.dist-info`). In `config.py:628`, `AUTOMATION_WEBHOOK_SECRET` is a documented optional webhook signature secret; `webhook_secret` at819 uses ServiceSettings env prefix AUTOMATION_. In `capabilities_router.py:129`, builtin_sources() is included only when config.service.webhook_secret is nonempty. The actual catalog functions in `event_schemas/catalog.py` supply the event metadata. Public base URL is not the catalog gate.

Canvas `scripts/dev-with-automation.mjs:737` spawnService inherits launcher environment. Official verify `scripts/lib/launcher-env.mjs:11` replays saved run config; `control-openhands.mjs:989` spawnLauncher loads private/launcher-env.json. Accordingly only the released owned runs' private saved launcher configs temporarily received a freshly generated QA-only AUTOMATION_WEBHOOK_SECRET. Values were never printed or copied into evidence; private backups used0600. Official restart was the only source execution path. No catalog response, route, DOM, styles, or events were fabricated.

Genuine GET `/api/automation/v1/capabilities` then returned triggerKinds cron,event and built-in sources azure_devops,bitbucket_data_center,github,jira_dc. Their actual option counts were5,16,20,6; Canvas GitHub menu rendered those20 plus its real All events entry. Captured full responses are `settled/*-capabilities.json`. No webhook, source, automation or external registration was created, and no webhook was delivered.

## Actual UI proof

Each build used Paper at1440×1000 and390×844. Navigated New Automation, selected Event, opened Browse events. Phone form scrolled250px using the actual scroll container. Real menu scroll changed scrollTop0→350. Search release.published reduced21 options to the one real Release published option. Clicking it added release.published while retaining issue_comment.created. Escape closed the list without changing either selected key. Typing qa.catalog.only exposed the product's actual Use custom key option; clicking added that key, and Escape again closed without changing selection. Removed both temporary chips using their real Remove buttons, leaving the original issue_comment.created only. Nothing was saved or run.

| Geometry | Desktop | Phone |
|---|---|---|
| Trigger |x870.5,y286,421×36|x41,y317,297×36|
| Populated menu |x870.5,y326,421×288|x41,y357,297×288|
| Scroll content |1100px|1120px|
| Real menu scroll |0→350px|0→350px|
| Reduced viewport |1440×480|390×640|
| Reduced maxHeight/height |142px/142px|271px/271px|

Both retain a4px anchor gap. Computed overflowY auto, menu Paper background rgb(229,213,187), foreground rgb(36,28,23). All18 settled baseline/head projections are exactly equal across before/scroll/clamp/search/known selection/Escape/custom selection/Escape/restoration (`settled/comparison.json`). Page/app errors0 for both. The persistent help dock appears behind the populated menu; this comparison does not certify unrelated dock layout or external webhook delivery.

## Compact official recordings and screenshots

Each video is an unmodified official capture of the whole real interaction, about10sec,161–294KB. The four scrolled PNGs and representative early/later video frame contact sheets were visually inspected; no credentials/session URLs observed. Baseline desktop contains historical QA conversation titles in its sidebar; review that context before publishing it. Phone captures have no sidebar titles. Head has no conversation titles.

| View | Baseline | Head |
|---|---|---|
| Desktop video |`settled/baseline-desktop.mp4` (local only)|`settled/head-desktop.mp4` (local only)|
| Phone video |[MP4](baseline-phone.mp4)|[MP4](head-phone.mp4)|
| Desktop scrolled |`settled/baseline-desktop-scrolled.png` (local only)|`settled/head-desktop-scrolled.png` (local only)|
| Phone scrolled |[PNG](baseline-phone-scrolled.png)|[PNG](head-phone-scrolled.png)|

Use `settled/` for the final matched evidence. The first fast attempt in this directory detected an immediate viewport/React settling race (CLI viewport reported480 while immediate page innerHeight sometimes still1000), so its desktop clamp projections are explicitly superseded. No product regression is inferred from mismatched sampling. The repeat added350ms between official commands, made actual viewport observations match requested sizes, and all18 projections matched. Initial artifacts remain intact.

Reproduction: `settled/drive.py baseline|head setup`, then `drive`, then `cleanup`; generated secrets stay private. Exact CLI action receipts are in `settled/commands.jsonl`; doctor, capabilities, observation and recording receipts adjacent. `compare.py` only compares captured observations and extracts inspection frames, never drives or mutates the app. Video metadata in `settled/videos.json`.

## Restore and cleanup

Original setting presence/value restored after both passes; final real capabilities returned cron only and empty sources/options again. The initial baseline arrangement preserved the key's original presence/value (official ingress-helper pattern), restoring semantic JSON but not promising original whitespace; after root requested exact JSON backup, subsequent baseline/head arrangements retained full exact original JSON bytes privately at0600 and restored those bytes. Backups removed after restoration; fresh QA secret no longer present in either config. No other launcher setting changed.

Both restore-restart and restore-doctor commands passed. Baseline services remain alive with only its verification browser stopped, per root instruction. Head stopped with every owned port closed. Other runs/Smolpaws untouched. Analytics remained declined from earlier verified consent; no opt-in performed. This is live QA evidence, not the separate restricted merge review.
