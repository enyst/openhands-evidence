# Sidebar geometry

PR: https://github.com/OpenHands/OpenHands/pull/20247

Date: 2026-12-03. AI-generated verification report on Engel Nyst's behalf.

Baseline: `e021e0f36147447d31e5e5d03f90afc4ba85810b`. After: `36988552fa441c7265ded4e6c714ac3415597efb`. Both revisions were built and launched separately through the repository's read-only `verify-openhands` CLI, real Google Chrome and Local Agent Server **1.66.0**. All screenshots use the Paper theme. The sidebar after revision also incorporates the independent merged MCP inset PR #20235; its geometry is unrelated to these captures.

## Observed results

Desktop 1440x1000, phone 390x844 and narrow 260x700: the published before/after measurement JSON matches exactly. Desktop conversation header and backend footer remain 299px wide inside 289px content, including the 10px extension and -10px left margin. The collapsed backend picker retains its -4px bottom offset and 272px width. The mobile drawer is 300px at 390px viewport width and 221px (85vw) at 260px. The narrower drawer's rows remain 220px inside 210px content.

[Before / After film](before-after.mp4) combines labelled real screenshots and brief actual desktop UI recordings, with a quiet generated ambience tone. The visual appearance is deliberately preserved: the change names CSS contracts and promotes their owning files to arbitrary-value lint errors.

Focused tests: **143 passed**. Existing lint probes and compiled/scoped library CSS tests exercise the new contracts. Full local lint, typecheck and formatting pass with **0 errors and 125 warnings**. Baseline had 130 warnings; this batch removes four, and the merged MCP change removes one more. Both production app builds passed during launch. The sidebar merge from main additionally passed all 71 contract-suite tests.

## Reproduce and limits

Install the committed lockfile with `npm ci --ignore-scripts`, run `npm run make-i18n`, then the arbitrary-values-lint and vite-config suites plus sidebar and conversation-panel-actions suites. Launch each revision with `control-openhands launch --new`, run `doctor`, then `onboard --skip`. Use `fixture folder --name qa-conversation-summary-long-workspace-name` and `api POST /api/conversations --write` to arrange an empty local conversation with no initial message, no tools and a model pointing at unused loopback port 9. No model messages are sent. Fixture creation is arrangement, not proof of sending through the composer or successful model execution. An earlier disposable initial-message attempt failed against loopback; it was removed before the published captures.

Open the conversation route, then expand/collapse the sidebar, hover the collapsed backend selector, and open the mobile navigation drawer at each narrow width. Read computed styles via read-only `browser eval`; compare the JSON supplied here. No CSS, DOM state, routes, model replies or API responses were injected. The LLM-not-configured banner behind the targets is expected; no credentials or external model calls are needed for these layout checks.

Cloud, ACP execution, other themes and an embedded host were not exercised. Narrow tooltip checks use pointer hover at those viewport sizes and do not claim touchscreen behavior. No dependencies, API behavior, color tokens or state ownership changed. No run state, keys or raw conversation export is published.
