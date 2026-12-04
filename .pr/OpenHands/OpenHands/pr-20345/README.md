# Coordinator foreground

PR: https://github.com/OpenHands/OpenHands/pull/20345

2026-12-05. AI-generated verification report on Engel Nyst's behalf.

Working baseline: `ee9f3e1d1de282cba00570b971176062d39cf137` (prerequisite #20336). After: `1137e0fef6bbba24d29c49bd4d6ea2e40943742f`. Current unrepaired main `1abf5908ce42999f761258d5c1694b37483a2373` cannot build because release #20244 deleted runtime defaults; see #20335 and the separate repair [proof](../pr-20336/README.md). Both sides here have that identical repair applied, so the comparison isolates this lint migration. The four lint candidates are independent of one another and combine cleanly via merge-tree.

Prerequisite #20336 is now merged at `9328e1a1476feee45e69563a23e3b97d24eebdc6`. Its full Git tree is identical to the launched working baseline. Current lint head: `7431cda46ba88456718c25486ac1422c53d79860`; its full Git tree `8a6bc2805512be8155014701c4d02ce8d46d5ef4` is identical to the captured/tested after head above. The only change is merge ancestry, and the duplicate repair files are absent from this PR's three-dot diff. See [exact verification](current-head-verification.json).

## Observed results

Published before/after measurement JSON matches exactly. The project coordinator button's computed foreground, background and opacity match exactly in all six themes actually offered by the UI: OpenHands-DeepSea, OpenHands-Neutral, OpenHands-Neo, Light+, Solarized Light and Paper. Selection uses the real settings dropdown and inventory. The new text-on-accent utility resolves to the same --oh-accent-foreground variable as the former bracketed class; no palette or contrast adjustment is claimed.

The [labelled Before / After film](before-after.mp4) combines actual `control-openhands` screenshots and brief real UI recordings with a quiet generated ambience tone. All retained screenshots were inspected before publication. Desktop 1440x1000 and phone 390x844 are covered. Layout captures use Paper; the color-token change additionally measures every offered theme and captures Neutral and Light+.

Focused tests: **84 passed**, including the existing arbitrary-value adoption probes and the compiled/scoped library CSS contract suite. Full lint, typecheck and source formatting pass with **0 errors / 122 warnings**, versus 123 on the repaired baseline. Both production app builds pass during launch. No dependency, API/state, theme palette or verification-skill changes are included.

## Reproduce and limits

Use Node 24, the committed lock (`npm ci --ignore-scripts`), `npm run make-i18n`, `arbitrary-values-lint.test.ts`, `vite-config.test.ts` and the affected existing feature suites. Launch each exact source revision through its read-only `verify-openhands` CLI, run `doctor`, then `onboard --skip`. Agent Server **1.66.0**, Canvas **1.49.0** and automation **1.39.0** are the retained pins. Real Google Chrome is used with isolated state and ports.

Arrange a default loopback LLM profile and a disposable project via the ordinary API, with an idle coordinator and a local fixture folder; no initial message or model execution is used. Enable Projects through its experimental setting. Open the project and coordinator routes.

Use the real Settings > Color theme dropdown, read its live option inventory, select each option and revisit the project page to inspect the coordinator link. No CSS or theme variables are injected.

Cloud, embedded hosts, other providers and model execution are not claimed as live-tested. These classes preserve the exact CSS declarations across those callers; the shipped scoped library CSS is exercised by the existing build contract. Projects use an ordinary credential-free profile pointing at unused loopback port 9 and remain idle. No paid model calls, real provider resources, secret-bearing state or raw conversation exports are published.
