# Workspace navigation geometry

PR: https://github.com/OpenHands/OpenHands/pull/20344

2026-12-05. AI-generated verification report on Engel Nyst's behalf.

Working baseline: `ee9f3e1d1de282cba00570b971176062d39cf137` (prerequisite #20336). After: `850e4e6b604e78fbecd956e4632ef011797c64fb`. Current unrepaired main `1abf5908ce42999f761258d5c1694b37483a2373` cannot build because release #20244 deleted runtime defaults; see #20335 and the separate repair [proof](../pr-20336/README.md). Both sides here have that identical repair applied, so the comparison isolates this lint migration. The four lint candidates are independent of one another and combine cleanly via merge-tree.

## Observed results

Published before/after measurement JSON matches exactly. The project header retains the 100% + 0.625rem extension, -10px left margin and its existing padding. The coordinator header's status SVG retains its fixed 3.5px margin and 24x24 dimensions at desktop, phone and 260x700. The existing status menu opens and closes through its real button. Project and coordinator routes use a disposable idle project, not a model-generated fixture.

The [labelled Before / After film](before-after.mp4) combines actual `control-openhands` screenshots and brief real UI recordings with a quiet generated ambience tone. All retained screenshots were inspected before publication. Desktop 1440x1000, phone 390x844 and narrow 260x700 are covered. Layout captures use Paper; the color-token change additionally measures every offered theme and captures Neutral and Light+.

Focused tests: **104 passed**, including the existing arbitrary-value adoption probes and the compiled/scoped library CSS contract suite. Full lint, typecheck and source formatting pass with **0 errors / 121 warnings**, versus 123 on the repaired baseline. Both production app builds pass during launch. No dependency, API/state, theme palette or verification-skill changes are included.

## Reproduce and limits

Use Node 24, the committed lock (`npm ci --ignore-scripts`), `npm run make-i18n`, `arbitrary-values-lint.test.ts`, `vite-config.test.ts` and the affected existing feature suites. Launch each exact source revision through its read-only `verify-openhands` CLI, run `doctor`, then `onboard --skip`. Agent Server **1.66.0**, Canvas **1.49.0** and automation **1.39.0** are the retained pins. Real Google Chrome is used with isolated state and ports.

Arrange a default loopback LLM profile and a disposable project via the ordinary API, with an idle coordinator and a local fixture folder; no initial message or model execution is used. Enable Projects through its experimental setting. Open the project and coordinator routes.

At phone and narrow sizes, open the real navigation drawer to inspect the project header. Read the status SVG margin and open/close its actual menu; do not inject layout or menu state.

Cloud, embedded hosts, other providers and model execution are not claimed as live-tested. These classes preserve the exact CSS declarations across those callers; the shipped scoped library CSS is exercised by the existing build contract. Projects use an ordinary credential-free profile pointing at unused loopback port 9 and remain idle. No paid model calls, real provider resources, secret-bearing state or raw conversation exports are published.
