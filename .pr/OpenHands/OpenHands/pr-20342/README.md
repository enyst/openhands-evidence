# Backend dialog heights

PR: https://github.com/OpenHands/OpenHands/pull/20342

2026-12-05. AI-generated verification report on Engel Nyst's behalf.

Working baseline: `ee9f3e1d1de282cba00570b971176062d39cf137` (prerequisite #20336). After: `348b76a89285e32facc34f641236af385174b74e`. Current unrepaired main `1abf5908ce42999f761258d5c1694b37483a2373` cannot build because release #20244 deleted runtime defaults; see #20335 and the separate repair [proof](../pr-20336/README.md). Both sides here have that identical repair applied, so the comparison isolates this lint migration. The four lint candidates are independent of one another and combine cleanly via merge-tree.

Prerequisite #20336 is now merged at `9328e1a1476feee45e69563a23e3b97d24eebdc6`. Its full Git tree is identical to the launched working baseline. Current lint head: `fa2586736024421149583abaa10c2ac4ad8d20f0`; its full Git tree `0c6dbad88558683213803f8aec5e23294e74f7eb` is identical to the captured/tested after head above. The only change is merge ancestry, and the duplicate repair files are absent from this PR's three-dot diff. See [exact verification](current-head-verification.json).

## Observed results

Published before/after measurement JSON matches exactly. The backend list retains a 70vh maximum (700px desktop and 590.8px phone), and the managed dialog retains an actual 80vh height (800px desktop and 675.1875px phone). The managed branch is reached through the actual provider connect/session/menu UI, backed by the repository's documented local DigitalOcean stand-in. This is a real Canvas and Agent Server flow with a local substitute for the external provider; it does not verify DigitalOcean's own service, billing, token scopes or real provisioning.

The [labelled Before / After film](before-after.mp4) combines actual `control-openhands` screenshots and brief real UI recordings with a quiet generated ambience tone. All retained screenshots were inspected before publication. Desktop 1440x1000 and phone 390x844 are covered. Layout captures use Paper; the color-token change additionally measures every offered theme and captures Neutral and Light+.

Focused tests: **111 passed**, including the existing arbitrary-value adoption probes and the compiled/scoped library CSS contract suite. Full lint, typecheck and source formatting pass with **0 errors / 121 warnings**, versus 123 on the repaired baseline. Both production app builds pass during launch. No dependency, API/state, theme palette or verification-skill changes are included.

## Reproduce and limits

Use Node 24, the committed lock (`npm ci --ignore-scripts`), `npm run make-i18n`, `arbitrary-values-lint.test.ts`, `vite-config.test.ts` and the affected existing feature suites. Launch each exact source revision through its read-only `verify-openhands` CLI, run `doctor`, then `onboard --skip`. Agent Server **1.66.0**, Canvas **1.49.0** and automation **1.39.0** are the retained pins. Real Google Chrome is used with isolated state and ports.

Open the backend selector, Manage backends, then capture its desktop and phone bounds. For Managed Agents, launch with --mars-web; start the repository digitalocean-standin fixture against that owned run, restart, sign in with its private dummy token, connect its ready session, dismiss the normal consent prompt, then open the agent menu > Manage agents. Read the actual modal height and max-height with browser eval. Stop only that fixture and run afterward.

Read computed values through read-only browser eval and capture actual controls at the stated viewport sizes. Keep desktop recording and resized static captures separate; an extra short-screen attempt had a stale in-flight height observation and is excluded from the published comparison.

Cloud, embedded hosts, other providers and model execution are not claimed as live-tested. These classes preserve the exact CSS declarations across those callers; the shipped scoped library CSS is exercised by the existing build contract. Projects use an ordinary credential-free profile pointing at unused loopback port 9 and remain idle. No paid model calls, real provider resources, secret-bearing state or raw conversation exports are published.
