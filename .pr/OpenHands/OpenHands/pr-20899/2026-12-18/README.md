AI-generated verification on Engel Nyst’s behalf. Public subset: four inspected desktop/phone five-chip before/after screenshots plus allfour matched-scenario metrics.

# PR20899: genuine live reaction-picker placement

AI-generated scoped live QA on behalf of Engel, 2026-12-18. **All four baseline/head placement scenarios match exactly; eight revision/scenario observations passed.** Real assistant messages and real user reaction events were used. This is live UI evidence, not a merge review.

| Revision | Exact SHA | Checkout | Served build inputs | Owned run/ingress |
|---|---|---|---|---|
| baseline | `0f6e4f00393054e0b942fd5273b8703787472948` | `/tmp/agentic-lint-dec18-reaction-baseline` | `9bdfef3942dd5c40` | `reaction-base-dec18`,18930 |
| head | `1e928894e977b316252cd543c32fd226774d1107` | `/tmp/agentic-lint-dec18-reaction-shift` | `8d64bf2d86ae61fa` | `reaction-head-dec18`,18920 |

Each build was launched with its own checkout's official `control-openhands launch --new`, exact SDK1.73.1, explicit Google Chrome, and default memory guard. Available memory before launch was9604MB. Baseline used `--build always`; head performed its required production build. npm11.12.1 was selected through its existing installed PATH. Initial/final doctors passed with served-source/build inputs matching the exact checkout; the sole warning was the unrelated default model profile lacking a key. The QA conversation has its separately bounded model configuration. No dependency installation or code/test/fixture/map changes occurred. Source SHAs were rechecked after shutdown; both checkouts have only their existing untracked `node_modules` symlink.

## Genuine model and tool-bound receipts

Exactly one real assistant response per revision was obtained, each `QA_REACTION_READY`, to the sole user message `Reply exactly QA_REACTION_READY. Do not use any tools.` The actual model was `openhands/deepseek-v4.1-flash` with base URL `https://llm-proxy.app.all-hands.dev`, selected from the explicitly authorized local profile. Only the narrowly authorized macOS Keychain service/account `openhands`/`OPENHANDS_LLM_API_KEY` supplied the usable credential. No other key/provider was used.

The direct backend request bypassed the Canvas conversation builder. Before submitting it, `pre-model-request-redacted.json` was written with tools=[], include_default_tools=[], client_tools=[], MCP={}, plugins=[], agent_definitions=[], tool_module_qualnames={}, no agent context/condenser/critic/hooks, autotitle=false, max_iterations=2, max_budget_per_run=0.02, and LLM max_output_tokens=64, num_retries=0, timeout60. Credential-bearing request files were private mode0600 and deleted immediately after submission. Captured validation responses redact credential fields and validation inputs. Local profile's encrypted key field was accidentally displayed during initial inspection; no plaintext Keychain value was printed and no key field is included in this report/screenshots or submitted payload receipts.

The live server's `/openapi.json` confirmed those actual supported bounds. It describes the budget as checked after each agent step, so **one step may overshoot0.02**; it is not an exact pre-request billing cap. Per-revision `pre-run-*.json` also prove the retained empty tools/default tools/client tools/MCP and model/base URL/token/iteration/budget settings. Actual SystemPromptEvent reports tools=[]; histories contain no ActionEvent and no extra user or assistant message. Both histories contain exactly five subsequent genuine user ReactionEvents from the UI clicks.

Head arrangement exposed a server behavior: although its initial message had run=false and the create response was idle, creation still started it asynchronously. No separate /run request was made. The exact bounded payload receipt predates POST, but server-retained confirmation reads followed creation and caught it running. Thus head does **not** claim a verified idle pause between create and model execution. Baseline was arranged without any initial message, all retained bounds and idle status were verified first, then the one prompt was sent through the supported SendMessage endpoint with run=true. Both finished normally with the expected real text. Two prior head creates were rejected422 for the generated decorated Agent discriminator and caused no model run; the actual server accepts kind=Agent.

`actual-stats.json` records3495 prompt tokens and8 completion tokens for each revision (baseline cache read3456). It reports accumulated_cost0 with no priced cost entries; this is **not proof of zero billing**. No extra model call, autonomous action, autotitling, model-generated fixture, or tools were used. All tools remained absent rather than relying solely on prompt wording.

## Actual UI and computed geometry

Paper theme was selected through Settings > Application. Each real conversation was opened through `/conversations/<id>`. The picker was opened by its actual Add reaction button; Escape closed it. Then five distinct reactions (eyes,+1,white_check_mark,tada,thinking_face) were added through actual picker clicks, with real backend ReactionEvents. All six choices remain available in each open picker.

| Scenario | Placement | Picker x,y,width,height | Trigger x,y | Actual left/shift |
|---|---|---|---|---|
| Desktop1440×1000, no chips | beside |530,185,164,30|502,188|left28px; shift0px|
| Phone390×844, no chips | beside |44,217,164,30|16,220|left28px; shift0px|
| Desktop1440×1000, five chips | beside |740,185,164,30|712,188|left28px; shift0px|
| Phone390×844, five chips | above |202,186,164,30|226,220|left-24px; shift-24px|

The narrow five-chip picker ends at x366. Its actual clipping ancestor ends at374, so it preserves the8px right margin. Its bottom216 is4px above the trigger's top220. All six emoji buttons measure24×24 and remain within the picker, including the final heart at x337–361. No document horizontal overflow was observed. The first choice receives actual focus. Desktop remains beside with the intended28px offset.

`comparison.json` finds **zero differences across the full captured read-only computed geometry/state projections** in all four baseline/head pairs, including each emoji rectangle, clipping ancestor, placement, CSS variable/computed left, focus and overflow. The raw `chips` metric selector also includes the picker and its buttons because they share the `reaction-` prefix; the actual five chip IDs are the five exact `reaction-<emoji>` entries, distinct from `reaction-picker*`.

Eight inspected screenshots:

| Scenario | Baseline | Head |
|---|---|---|
| Desktop initial | `screenshots/base-desktop-initial.png` (local only) | `screenshots/head-desktop-initial.png` (local only) |
| Phone initial | `screenshots/base-phone-initial.png` (local only) | `screenshots/head-phone-initial.png` (local only) |
| Desktop five chips | [image](base-desktop-five-chips.png) | [image](head-desktop-five-chips.png) |
| Phone above/clamp | [image](base-phone-five-chips.png) | [image](head-phone-five-chips.png) |

All eight images and one failure screenshot were opened with `view_image` and visually inspected. They show only the bounded QA exchange, actual UI and reaction chips, with no visible credentials/private history. One orchestration typo waited for `reaction--eyes` after successfully adding eyes; its failure screenshot shows the genuine existing reaction. The selector was corrected and the remaining reactions added without toggling eyes again. This harness mistake is retained in command history and is not classified as a product failure. The evidence-report output is Markdown; the wrapper was corrected to accept that format during cleanup, without repeating ledger rows.

## Provenance, limits and cleanup

`head/` and `base/` contain timestamped exact official-CLI commands and results, sanitized submitted-payload receipts, actual configuration checks, events/status/token receipts, geometry JSON, error sweeps, doctors, source SHA/status and stop/purge reports. `qa.py`, `ui.py`, and `finish.py` only orchestrate the official CLI; browser eval reads actual DOM/styles/geometry. No alternate browser driver, fabricated DOM/style/event/storage, fake assistant message, intercepted response or verification fixture was used. Eight pass rows were appended to the owned evidence ledgers.

Both final UI error sweeps report pageErrors0/appErrors0/warnings0. Each owned browser/launcher was stopped with its own CLI and `--purge-private`; both stop reports confirm all ingress/server/automation/frontend/editor ports closed and private key/state purged, with evidence preserved. Root baseline18800 and all other agents' runs were untouched. No GitHub writes, commits, pushes, merges or context updates were performed. No new suspicious operative instructions were encountered or acted on.

This scope covers the changed placement utility on actual assistant-message reactions in Paper at desktop and phone, including the above/clamped path. It does not certify every theme, viewport, backend, agent or embedded host, nor the entire reaction feature. The existing missing-default-model banner remains visible; it was not hidden to alter geometry. Genuine model arrangement is a prerequisite, while the actual picker entry/selection/placement proof comes from UI actions. No external publication has occurred.
