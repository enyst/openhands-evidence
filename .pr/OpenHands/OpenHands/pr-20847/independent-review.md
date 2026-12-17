# Independent review of December 17 lint batch

Shared base: `c4c494a0bbb8472da8a44802b2c454f6c502dedc`.

Read-only review of the complete base-to-head changes, relevant production consumers, tests, lint configuration, project instructions, custom review guide, frontend guidance, linked issue acceptance criteria, PR metadata and inline review threads. Each remote head matched the requested SHA; all three PRs were draft, open and mergeable at inspection, with no inline review threads. Local tracked source was clean. Existing `node_modules` symlinks were untracked. No PR source was executed, tests rerun, source/evidence modified, GitHub comments/reviews posted, or branches pushed/merged.

## PR #20846 — budget width

Exact head: `f6c4569f65330ba34d70af7f3c63705dea3317c6`.

**Code verdict: APPROVE. No material code findings. Live-evidence readiness remains pending.**

- [x] The same `(currentCost / maxBudget) * 100` calculation feeds the same `Math.min(100, usagePercentage)` cap. Only the width declaration moves from inline CSS to `w-(--budget-progress-width)`; the numeric percentage stays on the fill's own inline custom property.
- [x] Uncapped actual spending and percentage text remain in unchanged `BudgetUsageText`. Error color still uses the strict `usagePercentage > 80` boundary.
- [x] `BudgetDisplay` still returns null for missing costs/caps or nonpositive caps. Its sole production caller, `CostSection`, continues to suppress the meter for unpriced token usage. `UsagePanel` supplies unchanged real metrics and cap through `useLiveConversationMetrics` and `useConversationMetrics`.
- [x] The owner's direct-inline-style warning exception is removed; shipped-config probes exercise error severity while allowing runtime custom properties.
- [x] The CSS contract compiles the actual rendered fill's classes, checking width and both sides of the color threshold (80% and 90%). Native Tailwind compilation moves this suite into ordinary forks; Vite excludes it from VM projects and includes it in forks exactly once. Existing shared-recipes native compilation is also already fork-routed.

The identical display component serves Local/Cloud and OpenHands/ACP metrics. Standard/planning/delegated selection remains owned by the unchanged metrics hook; standalone and embedded builds share this component and stylesheet. No new server requirement, API, persisted state, dependency, lockfile or verification-skill change.

Reviewed supplied records: 201 focused tests passed; full lint returned 0, with 13 warnings and 0 errors. Baseline red logs fail at the intended warning/error policy and missing custom-property/CSS contracts. These are author-produced test records, not an independent rerun.

Required evidence still pending: completed baseline/head real Canvas captures of a nonzero meter, with cost/cap provenance and readable width/text, plus the unpriced negative control. A genuine real-model run using supported SDK `input_cost_per_token` / `output_cost_per_token` configuration is acceptable for this CSS contract if both sides use the same explicitly documented operator-configured rates and real token usage. Describe its result as an SDK cost estimate using operator-configured test rates, never as provider billing. Configure the cap normally; do not inject metrics, SDK events or DOM state. The reported initial zero-rate AppProxy run is a useful negative control but cannot prove positive-meter rendering. Formal merge-ready review remains **COMMENT / evidence pending**, not an unconditional approval.

## PR #20847 — unreachable exit modal

Exact head: `3051a2337ddb6df0866692b540361758b01ca960`.

**Code verdict: APPROVE. No material code findings.**

- [x] Complete base-tree reference search found only `useState(false)`, the conditional modal render and two setters that both write `false`. There is no opening writer or exposed setter.
- [x] The deleted component's only source import was `ConversationPanel`. Public root/domain barrels do not export it, and package exports contain no wildcard deep-import entrypoint. Removing the component does not remove a public library symbol.
- [x] New-thread, close, navigation, stop, delete and archive paths retain their existing handlers and confirmation owners; only the false-only state/import/JSX and its unreachable component disappear.
- [x] The retired path loses its warning exception and a shipped-config probe verifies error severity for future reintroduction.
- [x] No replacement token, public UI/API or unrelated translation edit.

This is nonfunctional dead-code removal across standalone/embedded and Local/Cloud modes. It does not alter model behavior or conversation payloads. Runtime capture cannot demonstrate the unreachable modal itself; a normal-navigation smoke capture may supplement the source proof, but this removal does not need a fabricated before/after modal demonstration.

Reviewed supplied records: 241 focused tests passed (including conversation-panel actions and local new-conversation menu); full lint returned 0, with 13 warnings and 0 errors. The baseline guard probe fails at the intended warning/error boundary. No independent rerun. Parent is still collecting the batch's final evidence report; this code verdict does not claim that final report or current CI was reviewed.

## PR #20848 — corrective nudge spacing

Exact head: `797f8db9ec257828a19b52943941866b96afe750`.

**Code verdict: APPROVE. No material code findings. Live-evidence readiness remains pending.**

- [x] `mt-[5px]` becomes an owner-specific utility with exactly `margin-top: 5px`; no rem/spacing approximation or root-font dependency.
- [x] Note role, parsed text, 14px icon, hidden decorative semantics, layout and muted typography remain unchanged.
- [x] `EventMessage` still selects this component only through the unchanged environment-source/user-role corrective-nudge prefix gate; ordinary user messages containing that text remain ordinary chat messages. The change does not affect the SDK producer, prompts, tools or event contracts.
- [x] The compiled-CSS test extracts the actual rendered icon classes and verifies the matching rule emits `5px`. It runs in the preexisting native fork suite. The owner loses its arbitrary-value warning exemption; the shipped-config probe verifies error severity.
- [ ] Completed head capture and final provenance report for a genuine provider empty-turn nudge still pending at review time. Parent reports that the baseline produced two genuine SDK nudges from two empty AppProxy model turns; I have not independently inspected that final media/report.

The shared event renderer and stylesheet cover standalone/embedded and Local/Cloud modes when the SDK emits this nudge; ACP has no newly introduced path. The note renders text through React with no HTML injection. No dependency, lockfile, API, metrics mutation or verification map/driver changes.

Reviewed supplied records: 203 focused tests passed; full lint returned 0, with 13 warnings and 0 errors. The baseline policy probe fails as intended. No independent rerun. Formal merge-ready review remains **COMMENT / evidence pending** until genuine baseline/head note captures and provenance are available; no synthetic event or typed user-message substitution qualifies.

## Batch boundaries and risks

The exit/nudge guide first-paragraph edits are identical generalizations of the exact legacy backlog. Their inserted sections are in different locations, so neither branch depends on the other landing. Each branch independently removes only its own warning exception. No supply-chain changes, new network/security boundary, secret exposure, prompt construction, model selection, terminal or benchmark behavior changes were found. Evaluation risk is negligible because the changes preserve rendering or remove unreachable UI only.

Code approval is separate from pending production evidence and CI/merge readiness. No unconditional merge-ready review is implied for the batch, and no GitHub review was submitted.


## Follow-up readiness assessment (supersedes earlier pending-evidence notes where stated)

### #20847 — exact head 3051a2337ddb6df0866692b540361758b01ca960

**Code: APPROVE. After screenshot is not a material evidence requirement for this nonfunctional diff. Current merge readiness: COMMENT / CI and description-validator gates remain.**

The review guide permits nonvisual evidence for nonfunctional changes. Deleting the false-only branch and its sole unexported component changes no reachable product behavior. Source proof, 241 passing reachable-action/guard tests, full lint/typecheck and current-head builds can substantiate it. No fabricated before/after modal is appropriate, and no new after capture is independently required by this review.

I independently viewed the real screenshot referenced by `/tmp/agentic-lint-dec17c/exit-modal-before.json`. It shows the Canvas New Chat launcher at base c4c494a0bbb8472da8a44802b2c454f6c502dedc; the record reports zero dialogs. It is **BASELINE-ONLY context**, not head runtime proof, not a temporal interaction recording, and not the basis for proving unreachability. The source reference proof above supplies that basis.

Fresh read-only GitHub observations for this exact head:
- Docker run 50087303911 completed successfully.
- Windows test-and-build job 154423910605 completed successfully, including app build.
- CI run 50087303929 remained in progress: Ubuntu lint succeeded, tests were running, and app/library/package checks remained pending.
- PR Description Check run 50087303981 failed. Exact validator error: “This PR touches frontend code but the description has no screenshot or video. Add evidence from a running Canvas under `## Video/Screenshots`; for bug fixes, demonstrate failure before and success after the change.” This is a media-presence gate, not a HUMAN-note error.

Smallest correction: link the existing authentic screenshot with an explicit BASELINE-ONLY context caption and describe the nonfunctional source proof; rerun the trusted description validator and await current-head CI. This need not imply a head capture exists. Code remains APPROVE; no unconditional merge-ready approval while these checks are unresolved.

### #20846 — exact head f6c4569f65330ba34d70af7f3c63705dea3317c6

Keep draft. Parent reports the real AppProxy task completed with 3512 tokens, authenticated model metadata lists zero rates, and supported operator-defined SDK rates also still yielded zero cost. Thus there is no positive-meter proof. The earlier conclusion that supported operator pricing *could* be legitimate product configuration remains conditional; the attempted configuration has not produced a verifiable estimate. The real zero/unpriced run is a negative control and cannot establish the positive meter. No metrics, events or DOM were fabricated. Completed positive-cost baseline/head media remains pending.

### #20848 — exact head 797f8db9ec257828a19b52943941866b96afe750

Keep draft. I independently viewed the baseline screenshot referenced by `/tmp/agentic-lint-dec17c/nudge-before.json`: two corrective notes visibly follow the confined empty-response request. The record identifies the base SHA, real `openhands/deepseek-v4.1-flash` AppProxy model, tool-free run and two-iteration limit. Recorded computed geometry is role note, 5px icon top margin, 14px width/height and 16px root font. This is **BASELINE-ONLY** evidence and does not establish head CSS behavior or other root-font settings. Genuine head capture and final provenance remain pending.

### Environment limitation

Parent reports head launch blocked by disk exhaustion. Baseline shutdown encountered ENOSPC while saving its run record; parent reports subsequent TCP observations found all five owned ports closed. I did not start/stop services or independently recheck ports. This is neither a source-regression finding nor head-runtime proof. No source was executed or GitHub state changed during this follow-up.
