# PR #20891 current-head live evidence

Current head: `0c75f7ebe068f9233a68e2da1e70c777e79ec433`, worktree `agentic-lint-dec18-activity-recipes/odie`, own isolated stack 18850. Baseline hatch comparison: `7eb3c2b833966dd0c5032196379f40b03c039b49`, root-owned stack 18800 explicitly delegated for this check. SDK 1.73.1, automation 1.43.1, pinned npm 11.12.1, explicit Google Chrome. No source, tests, fixtures, maps, dependencies, git, or GitHub changes.

| Owner | Result | Live proof |
|---|---|---|
| Managed Agents ready halo | Current-head smoke pass | Official unmodified DigitalOcean stand-in, dummy token only; real Providers > DigitalOcean > expand standin-agent UI. Inspected Paper desktop/phone and dark desktop screenshots in `current/*standin-ready.png`. This is stand-in evidence, not live DigitalOcean. |
| Chat loading nine widths | Current-head smoke pass | No-message bare-profile conversation, actual sidebar navigation while own Agent Server paused, then resumed. Inspected Paper desktop/phone and dark desktop screenshots in `current/*loading.png`. No synthetic DOM/events/responses. |
| Pending Home sparkline hatch | Baseline/current match | Real enabled yearly fixture, UI pin and real Run now, backend PENDING receipts, briefly pause own/delegated automation service after creation, inspect visible pinned-card hatch, resume. `baseline/baseline-dark-pending-card.png` and `current/current-dark-pending-card.png`. |
| Setup streaming ring/glow | Blocked | Current setup exposes Get help with an unbounded generated initializer rather than a bounded prompt. Existing Canvas client ActionEvent handling prevents relying on server AlwaysConfirm to gate every client action. No Get help model call or fabricated streaming state. Prior report has detailed source trace. |

## Genuine pending proof and exact observations

Both captures use OpenHands-Neutral, 1440x1000. The pinned Home card is in view. Actual pending bar computed background on both revisions is exactly:

`repeating-linear-gradient(-45deg, rgb(151, 151, 151) 0px, rgb(151, 151, 151) 1.5px, rgb(64, 64, 64) 1.5px, rgb(64, 64, 64) 3px)`

Both pending bars are 4px wide and 11px high. Baseline and current screenshots were inspected; both show the genuine Pending row and striped bar. Card hover/border, fixture names and prior run count differ, so no whole-image pixel-identity claim is made. Current `pending-visible-css.json`, baseline `baseline-pending-css.json`; actual Run now observation recorded pending nodes appearing at 69ms on current. Baseline used the legacy gradient class selector; current used `.bg-automation-pending`.

Backend queued receipts:

- Current run `e9d9165a-be00-44aa-9cdb-e7bd252acdd3`, fixture `f09c591f-f391-4eeb-9b94-cb5adafd781e`, `runs-second.json`: PENDING, no conversation, no start time, budget 0.02.
- Baseline run `71972e10-8c35-4ecf-89c7-416a94f341a0`, fixture `616c3e0d-ee11-41da-8085-3a6bda285cfe`, `baseline-runs-pending.json`: same genuine pending preconditions.
- Both later FAILED locally while Configuring agent with HTTP 422 from their own `/api/conversations`; no conversation was created. `runs-final.json` and `baseline-runs-final.json` preserve terminal receipts. The first current exploratory dispatch also failed identically; its first screenshot was offscreen, so only the second, visible capture is used as PNG proof.

## No-provider negative prerequisite

These runs intentionally used a separate bare profile referencing the nonexistent LLM profile `qa-absent-no-provider-request`, with `model:null` on the automation. No approved AppProxy profile or credential was changed for this negative test. Both direct preflight create requests failed locally with `422`, code `unresolved_profile_references`, exact missing reference. Receipts: `negative-preflight.json`, `baseline-negative-preflight.json`.

Before that, the separate no-message backend-created preflight conversation resolved a real bare profile to `tools:[]`, `client_tools:[]`, `include_default_tools:[FinishTool]`, MCP `{}`, with max_iterations 2 and max_budget_per_run 0.02. `preflight-safe.json` preserves the safe projection (include_default_tools observed separately). The automation 1.43.1 installed `presets/prompt/sdk_main.py` profile branch uses StartConversationRequest without Canvas client tools. Agent Server 1.73.1 `launch.py` resolves the selected profile before constructing the agent. Its unresolved reference raises locally; it does not fall back to another LLM profile, environment key or global provider.

A successful model path was deliberately not executed: automation's profile runner does not pass max_iterations, and its normal dispatch endpoint accepts no precreated-conversation selector. The two-iteration requirement therefore could not be established for model execution. The authorized fallback negative-prerequisite run fails before a conversation or provider request exists. Every automation used timeout60s, budget0.02, enabled yearly cron `0 0 1 1 *`, UTC, and prompt `Reply exactly QA_PENDING_READY. Do not use tools or launch anything.` Zero model calls. This evidence proves queued rendering, not successful completion.

## Cleanup and scope

Current: all own services resumed; fixture unpinned/deleted after terminal failure, empty preflight conversation and both owned profiles deleted, own stand-in stopped, own stack stopped/all ports closed, private keys/state purged (`cleanup.json`). Six smoke PNGs and one pending card PNG retained in `current/`.

Baseline: own fixture unpinned/deleted after terminal failure and own profile deleted. Original Paper theme restored through settings, navigated Home, browser stopped. Root services/private state preserved and healthy (`baseline-restored-doctor.json`). No other QA records were edited. Baseline run was never stopped/purged.

Compact proof bundle contains eight inspected PNGs. Bounded real recordings remain in each run's evidence (paths in *recording*.json); the PNGs plus actual queued/terminal receipts and CSS projections establish this report. Streaming remains explicitly unverified; do not describe all four owners as live-verified.
