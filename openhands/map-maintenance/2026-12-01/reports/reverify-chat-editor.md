# Verification ledger — run 2026-12-01T0927-ea468a

Revision `526a458c820c3fad46385246204d0a94e69ed02f`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18810.

Checks: 9 — pass 8, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 5 | 1 | 0 | 0 | 0 | 0 |
| F26 | 2 | 0 | 0 | 0 | 0 | 0 |
| F27 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.markdown-file-preview | conversation qa_notes.md, desktop, count testid=event-group | count 'testid=event-group' is 1 (Initialized session only) → count 2: 'Initialized session' and a trailing 'Thinking' group (DeepSeek v4 flash reasoning before DONE); file row itself is ungrouped as stated | fail | map drift, model-dependent; not a product defect | `evidence/F06.markdown-file-preview/event-groups-desktop.png` |
| F06.markdown-file-preview | conversation qa_notes.md, desktop 1440x1000 | preview text 'QA Notes first qa_notes.md View'; View opens Files tab (count 0->1, viewer 'QA Notes first'); copy button hidden at rest, 'Copy to clipboard' on hover, click -> 'Copied to clipboard' [disabled] with check icon, clipboard = file content, reverts after 2 s → all as expected; clipboard '# QA Notes\n- first' equals file bytes (model wrote no blank line, so the recipe's literal '# QA Notes\n\n- first' did not match); revert wait succeeded ~2.5 s after click | pass |  | `evidence/F06.markdown-file-preview/copied.png` |
| F06.markdown-file-preview | conversation qa_notes.md, phone 390x844 | same copy behavior; button bbox insideViewport; same clipboard → hidden '' at rest, hover 'Copy to clipboard', click 'Copied to clipboard' [disabled], clipboard '# QA Notes\n- first', revert wait ok; bbox insideViewport true, no pageHorizontalOverflow | pass |  | `evidence/F06.markdown-file-preview/copied-phone.png` |
| F06.markdown-rendering | dummy-profile conversation, 8,000-row user message, desktop 1440x1000 | about 1 to 3.5 s reload to last row, longest task about 1.3 to 1.5 s; no Known failure #19929 → 3 reloads: 3.03 / 2.93 / 2.54 s to tr nth=8000 (CLI-timed), longest task 1348 / 1497 / 1380 ms; paste CLI TimeoutError at 120 s but f8000 landed (count 1); send 3.7 s (recipe says about 10 s); file 112,042 B (recipe says about 119 KB) | pass |  | `evidence/F06.markdown-rendering/table8k-desktop.png` |
| F06.markdown-rendering | same, phone 390x844 | reload reaches last row as fast; chat-interface insideViewport, no pageHorizontalOverflow → 3.49 / 3.63 s, longest task 1682 / 1651 ms (slightly above desktop and above the 1.3-1.5 s band); insideViewport true, pageHorizontalOverflow false | pass |  | `evidence/F06.markdown-rendering/table8k-phone.png` |
| F06.markdown-rendering | dummy-profile conversation, 2,000-row user message, desktop | about 1.5 to 2 s, longest task about 0.4 s; 4x rows costs 3-4x longest task → 1.61 / 1.62 / 1.51 s, longest task 443 / 557 / 411 ms; 8k/2k longest-task ratio ~3.1 (medians 1380/443) | pass |  | `evidence/F06.markdown-rendering/table2k-desktop.png` |
| F26.lan-http-origin | F26 Gotcha (/vscode/ proxy), loopback page http://127.0.0.1:18810, stand-in on ports.vscode 19811 | fetch and WS upgrade reach stand-in with X-Forwarded-Host 127.0.0.1:18810, Proto http, Port 18810, upgrade Origin = page origin; WS closes 1006 → fetch 200; WS close 1006; request xfh 127.0.0.1:18810 xfp http xfport 18810; upgrade origin http://127.0.0.1:18810 same headers | pass | no F26 ID owns the VS Code Gotcha; filed under lan-http-origin. Screenshot: vscode-loopback-page.png | `evidence/F26.lan-http-origin/vscode-standin-headers.jsonl` |
| F26.lan-http-origin | F26 Gotcha (/vscode/ proxy), LAN page $OH_VERIFY_LAN_URL http://lan.openhands.test:18810 | X-Forwarded-Host lan.openhands.test:18810, Proto http, Port 18810, upgrade Origin = LAN origin; WS 1006 → fetch 200; WS 1006; xfh lan.openhands.test:18810 xfp http xfport 18810; upgrade origin http://lan.openhands.test:18810. LAN page showed the onboarding modal (chat-input absent), so 'loaded run page' = app shell; stand-in stopped by PID 1339 | pass |  | `evidence/F26.vscode/lan-page.png` |
| F27.usage-unpriced | source check only: src/utils/conversation-metrics.ts buildUsageBreakdown, usage-panel.tsx, cost-section.tsx | Gotcha #20179: same model_name priced+unpriced IDs fold into one priced row; cost-unpriced-note dropped, only estimate note; different model names show the note → buildUsageBreakdown keys by model_name and sums cost+tokens -> one entry with cost>0; hasUnpricedModel = breakdown.some(isUnpricedUsage) is false and total cost>0 so isUnpriced false -> no cost-unpriced-note; cost-estimate-note shown when !isAcp (for ACP neither note). Different names -> separate 0-cost entry -> note. Issue #20179 open. | pass | not driven live (no unpriced producer) | `evidence/F27.usage-unpriced/source-20179.txt` |
