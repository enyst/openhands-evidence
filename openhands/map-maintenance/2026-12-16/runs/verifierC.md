# Verification ledger — run 2026-12-16T0941-10210e

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18800.

Checks: 8 — pass 3, fail 4, blocked 1, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 0 | 1 | 0 | 0 | 0 | 0 |
| F17 | 3 | 3 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.phone | Home at phone 390 > Environment chip (workspace-mode-selector) | workspace-mode-selector-menu inside viewport → bbox x 162.86 w 256 -> right edge 418.9 > 390, insideViewport false (#20734 reproduces) | fail | verifierC spot-check of re-dated known failure #20734: confirmed | `evidence/F03.phone/environment-menu.png` |
| F17.enable-disable | /agents > New agent > MCP servers card > Installed toggle (server deleted behind loaded card), desktop x2 + phone x1 | exactly one error toast: MCP server 'qa_vc_toasts' was not found (F17 'One error per stale mutation') → PATCH /api/settings/mcp/qa_vc_toasts -> 404 (body detail: MCP server 'qa_vc_toasts' was not found); toasts --history [] (only the pre-existing 'Unsaved profile changes' status); toggle stays aria-checked=true (old state). Control: stale Delete in same card shows the toast once. | fail | verifierC independent repro. Also evidence/F17.enable-disable/verifierC-desktop-stale-toggle-a2.png, evidence/F17.enable-disable/verifierC-phone-stale-toggle-p1.png. Cause: agent-mcp-setup.tsx onToggleEnabled calls updateServer() without onError while useUpdateMcpServer sets meta.disableToast | `evidence/F17.enable-disable/verifierC-desktop-stale-toggle-a1.png` |
| F17.enable-disable | /agents > New agent > MCP servers card > Installed toggle with agent-server stopped (service stop agent-server), x2 | three PATCH 502 retries then exactly one toast 'An error occurred' (F17 Gotchas backend-loss) → 3x PATCH /api/settings/mcp/qa_vc_card 502 (0.5s, 1s apart); toasts --history []; toggle stays aria-checked=true | fail | verifierC independent repro; also evidence/F17.enable-disable/verifierC-backend-down-toggle-b2.png; restart + doctor ok after each | `evidence/F17.enable-disable/verifierC-backend-down-toggle-b1.png` |
| F17.library-catalog | /agents > New agent > MCP servers card > Library: Superhuman Mail card | logo failing to load shows fallback glyph → badge rgb(255,92,40) holds one img (cdn.simpleicons.org/superhuman/FFFFFF, HTTP 404, naturalWidth 0) with display:none and no svg -> empty orange square (#20703 reproduces). Card-level svg count is 1 (the + toggle) | fail | verifierC spot-check of re-dated known failure #20703: confirmed | `evidence/F17.library-catalog/superhuman-empty.png` |
| F17.enable-disable | /mcp standalone page toggle (src/routes/mcp.tsx handleToggleEnabled with onError) | stale toggle shows MCP server '<name>' was not found → /mcp redirects to /agents locally (browser goto /mcp -> /agents); only rendered on self-hosted Enterprise without enable_agent_profiles_page | blocked | comparison side verified by source only: mcp.tsx L~91 passes onError->displayErrorToast |  |
| F17.custom-add-remote | /agents > New agent > MCP servers card > Add custom (SHTTP, Bearer) | Test connection: Connected — 23 tool(s) available (server-everything 2.4.1); saved as http w/ masked bearer; agent echo works → Connected — 23 tool(s) available (npx cache server-everything 2.4.1, port 38517); card 'qa_shttp HTTP http://127.0.0.1:38517/mcp Not checked yet Test connection'; auth bearer **********; agent qa_shttp_echo -> Echo: qa-ping | pass | verifierC re-verify of 16->23 edit | `evidence/F17.custom-add-remote/test-connection-23.png` |
| F17.custom-add-remote | agent side: conversation b1d053c0 'Call the qa_shttp MCP server's echo tool…' | tool qa_shttp_echo, observation Echo: qa-ping (map wording) → ActionEvent tool_name 'echo' (not 'qa_shttp_echo'; Agent Server 1.71.1 exposes MCP tools unprefixed), observation '[Tool 'echo' executed.] Echo: qa-ping'. Corrects the 'qa_shttp_echo' wording in the earlier row's actual. | pass | verifierC: map wording correction suggested for F17.custom-add-remote agent check (not part of today's diff) |  |
| F17.marketplace-nav | Settings > Experimental > Marketplace switch; sidebar Customize, /customize, Ctrl+K Customize, aside/selector/phone Back | body.4 is marketplace; switch on -> all Customize entries land on /marketplace at desktop/tablet/phone; off -> /customize lands /apps → body.4.key=marketplace, body.4.enabled false->true->false; desktop/tablet/phone all landed /marketplace; aside text Customize/Marketplace/Plugins/Apps; tablet nav links Marketplace/Plugins/Apps; phone Back from /plugins -> /marketplace; restore -> /apps | pass | verifierC re-verify of body.6->body.4 edit | `evidence/F17.marketplace-nav/phone-back.png` |
