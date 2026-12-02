# Conversation summary bounds

PR: https://github.com/OpenHands/OpenHands/pull/20248

Date: 2026-12-03. AI-generated verification report on Engel Nyst's behalf.

Baseline: `e021e0f36147447d31e5e5d03f90afc4ba85810b`. After: `a2c984794ba201c4936c96d1d74e2753111eb577`. Both revisions were built and launched separately through the repository's read-only `verify-openhands` CLI, real Google Chrome and Local Agent Server **1.66.0**. All screenshots use the Paper theme. The sidebar after revision also incorporates the independent merged MCP inset PR #20235; its geometry is unrelated to these captures.

## Observed results

Desktop 1440x1000, phone 390x844 and narrow 260x700: the published before/after measurement JSON matches exactly. The hover preview remains 280px on desktop and phone, and 234px (90vw) at 260px. The overview's long workspace value retains max-width:45%, hidden overflow and ellipsis. Its scroll width exceeds its visible width, proving actual truncation. The additional portalled overview hover-peek also retains the same truncation, captured with the files panel open. The overview column is intentionally desktop-only; mobile screenshots and measurements exercise the preview, not a nonexistent overview column.

[Before / After film](before-after.mp4) combines labelled real screenshots and brief actual desktop UI recordings, with a quiet generated ambience tone. The visual appearance is deliberately preserved: the change names CSS contracts and promotes their owning files to arbitrary-value lint errors.

Focused tests: **85 passed**. Existing lint probes and compiled/scoped library CSS tests exercise the new contracts. Full local lint, typecheck and formatting pass with **0 errors and 128 warnings**. Baseline had 130 warnings; this batch removes two. Both production app builds passed during launch. The sidebar merge from main additionally passed all 71 contract-suite tests.

## Reproduce and limits

Install the committed lockfile with `npm ci --ignore-scripts`, run `npm run make-i18n`, then the arbitrary-values-lint and vite-config suites plus conversation-card-preview and conversation-overview-panel suites. Launch each revision with `control-openhands launch --new`, run `doctor`, then `onboard --skip`. Use `fixture folder --name qa-conversation-summary-long-workspace-name` and `api POST /api/conversations --write` to arrange an empty local conversation with no initial message, no tools and a model pointing at unused loopback port 9. Set its canonical `workspace` tag to that fixture folder via the ordinary conversation PATCH API, so the real overview receives a long workspace label. Fixture creation is arrangement, not proof of sending through the composer or successful model execution. An earlier disposable initial-message attempt failed against loopback; it was removed before the published captures.

Open the conversation route, then use `browser tooltip testid=conversation-card` (the built-in move-away/re-enter recipe), let its animation settle, and toggle the overview on desktop. Read computed styles via read-only `browser eval`; compare the JSON supplied here. No CSS, DOM state, routes, model replies or API responses were injected. The LLM-not-configured banner behind the targets is expected; no credentials or external model calls are needed for these layout checks.

Cloud, ACP execution, other themes and an embedded host were not exercised. Narrow tooltip checks use pointer hover at those viewport sizes and do not claim touchscreen behavior. No dependencies, API behavior, color tokens or state ownership changed. No run state, keys or raw conversation export is published.
