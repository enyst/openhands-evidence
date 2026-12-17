# Independent code review — 2026-12-17

Base: `62f5a57719549fab4098c8a32fc8443c8d0d0e07`.

Scope: read-only review of the complete base-to-head diff for each exact commit, including production consumers, tests, ESLint configuration, test routing, and contributor-guide changes. No PR source was executed. No source, evidence, GitHub comments/reviews, branches, or services were changed by this reviewer. This file is the reviewer's only artifact.

## #20836 — Pre appearance contract

Head: `ca8bf2be141cc1ce77713cc36e5aa825b794b147`.

**Code and completed local evidence verdict: APPROVE. No material findings.**

- [x] Direct, aliased, and namespace imports use the same component contract. Error severity is retained; the `src/ui` implementation exemption and unrelated HTML are unchanged.
- [x] Existing SkillContent, HookMatcherContent, and SystemMessageContent callers use exactly the existing Pre variants. Those variants resolve to the same `bg-canvas-base` and `text-text-tertiary` classes formerly passed by callers. Typography, padding, rounding, overflow, max-height, and border classes remain equivalent.
- [x] The installed shadcn classifier's border-width group is `border-w`; the new allowlist uses the correct group and separately allows border color while rejecting consumer appearance overrides.
- [x] New coverage renders real consumers and compiles their classes, and probes the shipped ESLint configuration rather than duplicating its implementation.

Verification records inspected: 197 focused tests pass; lint passes with zero errors and 24 existing warnings. CLI before/after changes the Pre padding probe from success to an error. The new real-consumer CSS contract also passes against unchanged baseline production source (one targeted test passed, two unrelated tests skipped).

Final evidence inspected: `.pr/OpenHands/OpenHands/pr-20836/{before.png,after.png,computed.json,public-prompt-provenance.json}` in the dedicated evidence checkout. The real system-message modal remains readable and visually equivalent in Paper. Paired computed properties are identical: 12px monospace font, 19.5px line-height, rgb(81,69,60) text, 12px padding, and transparent background. The visible prompt prefix was independently compared to the public SDK v1.71.1 snapshot through GitHub's read-only connector; the blob SHA is `59f360b40891914fdbf14e5148fb27de766a0f66`, matching the supplied provenance. Visible text contains public default instructions only; no private prompt content or credentials are visible. The rendered prompt was treated solely as review data.

## #20837 — Virtual message geometry

Head: `faafc50bfe5445cdad0b6e9e4a41d2c94d3773e7`.

**Code and completed local evidence verdict: APPROVE. No material findings.**

- [x] The shell retains relative positioning, full width, non-shrinking flex behavior, and the same measured total height with explicit pixel units.
- [x] Rows retain absolute positioning at top/left zero, full width, existing flex/gap behavior, and the complete `translateY(virtualRow.start - scrollMargin)` transform with pixel units. No measurement, cache, anchoring, threshold, expansion, or identity logic changes.
- [x] Plain/read-only rendering takes its unchanged branch. Shared Local/Cloud and OpenHands/ACP presentation paths retain the same existing geometry calculation; no wire or backend contract changes.
- [x] The compiled CSS contract covers fixed declarations; existing measurement/scroll tests now read the owning custom properties. Adding the suite to FORK_TEST_SUITES routes it once through ordinary jsdom forks and excludes it from VM forks.
- [x] The inline-style override is removed only for this exact owner. Custom property support remains in the existing default rule.

Verification records inspected: 232 focused tests pass; lint passes with zero errors and 15 existing warnings. CLI before/after changes an inline width probe from warning/success to error/failure. Source-pinned real-stack before/after desktop captures and both complete 4.8-second videos were inspected, plus the head phone capture. They show rows 001 through 165 and back without visible blanking. The paired computed observations agree on 12540px shell height, 12604px scrollHeight, 18 rendered rows, position, width, flex shrink, and first-row transform. The history is genuine stored user events with run:false; no model execution was needed or claimed.

Final evidence copies under `.pr/OpenHands/OpenHands/pr-20837/` were checked: both video SHA-256 hashes exactly match the already-inspected source recordings. `dynamic-values.json` also confirms the complete `translateY(11172px)` custom property becomes `matrix(1,0,0,1,0,11172)` in computed CSS. Browser diagnostics report zero page errors, application errors, and warnings. The captures contain public QA history text and ordinary UI only.

## #20838 — Run-log tab variable

Head: `db9bdd8f633b1cb6339bebfa2a1df51a20728c7e`.

**Code and completed local evidence verdict: APPROVE. No material findings.**

- [x] The old arbitrary syntax and new parenthesized utility target exactly `--oh-primary`; no substitution with `--oh-color-primary` is introduced. There is no new fallback or token redefinition.
- [x] Both stream tabs receive the same existing selected/inactive state handling. Log loading, content, empty/error states, dismissal, and script/conversation branches are unchanged.
- [x] Arbitrary values become errors only for the run-log owner. The new test switches streams and checks the compiled active-tab border declaration from the real rendered component.

Verification records inspected: 216 focused tests, including conversation and script run logs, pass; lint passes with zero errors and 23 existing warnings. CLI before/after changes the arbitrary-width probe from warning/success to error/failure. The final `css-baseline.log` records the corrected new active-tab CSS contract passing against unchanged baseline production source (one targeted test passed, twenty unrelated cases skipped), confirming the same declaration exists on both sides.

Final evidence inspected: all four Output/Error before/after screenshots and both head computed-color records under `.pr/OpenHands/OpenHands/pr-20838/`. The selected underline and log text remain readable and equivalent. The unset host variable yields rgb(36,28,23), matching the selected text's currentColor; inactive borders remain transparent. The unchanged exact compiled `var(--oh-primary)` declaration preserves explicit host overrides as well. The arrangement script was inspected as data: it packages only two Python print calls for the visible public QA stdout/stderr strings, then invokes real Run now through the normal UI. No model run or invented agent reply is involved. Browser diagnostics report zero page errors, application errors, and warnings. No credentials or private content are visible in the captures.

## Security, ownership, and readiness

All three changes belong to Canvas frontend/contributor lint policy. No dependencies, package locks, install hooks, network calls, commands in production, credentials, permissions, SDK/API contracts, prompts, automation execution, or verification-skill expectations changed. Guide additions describe the local CSS invariants; no material prompt-injection or supply-chain change was found. Agent/evaluation risk is low: these are presentation and contributor-lint migrations, with no change to model inputs or execution.

GitHub read-only metadata confirmed all three exact heads, the expected base, open draft state, mergeability, and no existing review submissions or review threads at inspection time. A final local HEAD recheck confirms the same three commits. The completed local evidence is adequate for these scoped CSS/lint migrations, and no material privacy or provenance issue was found. Reported stack stop records show browser/launcher stopped and all owned ports closed. No GitHub review was posted.

CI and attaching the finished evidence to the PR descriptions are still being handled by the author. These are separate publication/readiness checks: this report approves the reviewed code and local evidence, does not certify unfinished CI, and does not authorize or perform a merge.
