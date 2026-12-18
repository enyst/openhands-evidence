# PR #20891 genuine setup streaming evidence

Baseline `7eb3c2b833966dd0c5032196379f40b03c039b49` on delegated18800; current `1ce218e6f2eef52aff4aad03507b28691812e811` on own18850. SDK1.73.1, official control-openhands, explicit Google Chrome, Paper1440x1000. Current doctor verifies served revision1ce and exact build inputs. No source, tests, verification skills, fixture files, dependencies or GitHub changes.

## Result

The real **post-tool character animation** and its streaming ring/glow were observed on both revisions. This is the product's character-by-character form presentation after a genuine model-generated tool ActionEvent, not provider token streaming. No synthetic events, DOM/storage injection, API interception, fake responses, or altered product timers.

Both active Name fields compute exactly the same ring/glow:

`rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgb(255, 255, 255) 0px 0px 0px 2px, oklab(0.822037 -0.0214523 0.112672 / 0.8) 0px 0px 0px 4px, rgba(213, 199, 107, 0.24) 0px 0px 24px 0px`

Ring color on both: `oklab(82.2037% -.0214523 .112672/.8)`. Active field boxes both x912,y889,w476,h64. Baseline class used the original arbitrary ring/glow; current class uses `ring-automation-streaming/80` and `shadow-automation-streaming`. The read-only DOM sampler collected36 active snapshots over832ms on baseline and42 over979ms on current, including evolving Name values and genuine `data-streaming-active=true`. Paint values are byte-for-byte equal. Duration varies with the actual returned field values and observation sampling; no timing-equality claim.

Inspected raw official recording frames (no image editing):

- Baseline: `/tmp/agentic-lint-dec18-streaming-idle/baseline-genuine-name-stream-00080.jpg` and `...00085.jpg`, showing partial name text and active ring/glow.
- Current: `current-genuine-name-stream.jpg`, raw official frame00055, showing partial name and matching ring/glow.
- Official full recordings retained as `baseline-official-recording.mp4` in the baseline folder and `current-official-recording.mp4` here; recording.json points to the original official artifacts/frames. Bounded captures53.1s and38.9s. One prompt per revision; phone/dark repeats were deliberately not funded merely to fill a matrix.

## Canonical arrangement and hard-bound proof

Each conversation was created **idle, with no initial_message**, through canonical POST `/api/conversations`. Direct `agent.kind=Agent`, tools[], default FinishTool only, no MCP/context/condenser/critic/hooks/plugins/router. Actual exported `buildAutomationFormUpdateClientTool()` supplied the sole client tool; the function was imported read-only from each revision with Node type stripping. No copied/reconstructed schema. Canonical tags `automationsetup:draft` caused Canvas to naturally mount its blank setup form at `/conversations/<id>`. No in-memory/sessionStorage handoff was injected.

Actual create responses verified `agent.tools=[automation_form_update]`, `client_tools=[automation_form_update]`, default `[FinishTool]`, idle and no last user message; no Canvas UI/child launch/secret/terminal/file/network tools. Both persisted max_iterations2/max_budget_per_run0.02 and approved AppProxy `openhands/deepseek-v4.1-flash` at `https://llm-proxy.app.all-hands.dev`, max_output_tokens256. API key came only from the narrowly authorized Keychain lookup, in a0600 request file immediately unlinked. Safe idle proof and natural idle screenshots were saved before sending. Baseline idle events count0.

Canonical tag restore is supported by ConversationMain132–157 (tag or handoff, blank draft fallback). AutomationSetupPanel1191–1224 initializes the normal form session on mount. Genuine form ActionEvents reach handleAutomationFormUpdateAction and its normal subscriber1227–1278, which animates the applied agent fields. Read-only sampler only reads markers, values, computed styles and geometry; its own interval does not change application state or timing.

## Actual one-prompt outcomes

The same approved prompt was delivered once per build:

`Use automation_form_update exactly once to set only name to QA streaming highlight and prompt to Reply exactly QA_STREAM_READY; no tools. Do not change other fields or create, save, or run anything. Then finish.`

Baseline delivery: actual composer. Model first emitted an invalid form call without required `fields`; SDK rejected it locally. Second call was a valid form update with only `{name:"QA streaming highlight",prompt:"Reply exactly QA_STREAM_READY"}`. ClientToolObservation acknowledged dispatch, the form really animated/read back those values, then **MaxIterationsReached(2)** stopped the run. There was no FinishAction and no other tool. This proves baseline rendering, not flawless model obedience or finished setup. Actual receipts in baseline `actual-tool-receipts.json`, bounds/usage in `final-stats.json`.

Current delivery: **canonical SendMessageRequest API**, not composer. The fresh stack's composer was disabled by its missing saved default LLM profile even though this direct conversation had its own valid credentials/config; doctor healthy and app errors0. The approved supported API fallback sent the identical prompt with `run:true` while the real setup UI remained mounted. One valid `automation_form_update` set only the requested name and harmless prompt `Reply exactly QA_STREAM_READY; no tools.`, then one `finish` action. Statusfinished. No other action. The harmless prompt wording differs from baseline; actual active Name target and paint match. `send-receipt.json`, `actual-tool-receipts.json`, `final-stats.json` preserve receipts.

Two model calls per build; aggregate completion tokens399 baseline and278 current (each configured output cap256). AppProxy reports accumulated cost0; this is provider reporting, not a claim that execution was free. Two-iteration and per-call output limits supplied the hard bounds. No Save draft/Create Automation/Test/Run action was taken; no automation was saved or dispatched.

## Cleanup and related evidence scope

Baseline owned conversation6601d922-b05b-4a04-a6bd-73a969db5286 deleted; Home restored, original Paper theme retained, browser stopped, root services/private state preserved and healthy. No baseline profile was created/changed for this direct-agent proof.

Current owned conversation0537467c-fedc-474b-b75f-5b0eead70c4f deleted; own18850 stack stopped and private state/keys purged after preserving proof (`cleanup.json`). No saved current profile was created/changed.

This completes genuine streaming-render evidence at1ce. Other-owner capture SHAs remain explicit: ready halo/loading full earlier comparison was5ff vs7eb; current-head smoke and real pending hatch comparison was0c75 vs7eb in `/tmp/agentic-lint-dec18-activity-current/REPORT.md`. Their images must not be relabeled as1ce captures. Root separately owns compiled-rule equivalence and publication. This report does not claim a fresh full theme/viewport matrix for all four owners at1ce.
