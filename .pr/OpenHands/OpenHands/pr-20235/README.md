# MCP logo inset

PR: https://github.com/OpenHands/OpenHands/pull/20235

Date: 2026-12-02. AI-generated verification report on Engel Nyst's behalf.

Baseline: `2b2e57ec8ce5d1196e5c355fd136f19e7e09a9a3`. After: `56f25b03d71899eaca2bc7c839bd75ddcbec6572`. Both exact revisions were built and launched separately with the repository's read-only `verify-openhands` CLI, real Google Chrome and real Local Agent Server **1.64.1**, selected with the documented `--sdk-version` override. This exceeds Canvas's minimum 1.63.1; the default pin is 1.65.0. All screenshots use the Paper theme.

## Observed results

Desktop 1440x1000, phone 390x844, short phone 390x600: before and after measurement JSON matches exactly. The real MCP catalog loaded its remote Linear image; its 38px content box retained 8.35938px padding, the browser's rounded 22%, at every captured viewport. The full catalog is shown on desktop and Linear is filtered on phone. Bundled SVG, tinted-mask and fallback branches remain unchanged and retain their existing unit coverage. No MCP server was installed and no credentials were supplied. This is not a test of provider authentication or MCP execution.

[Before / After video](before-after.mp4) contains actual desktop recordings, labels and a quiet generated ambience tone. Screenshots cover all three viewport sizes.

Focused tests: **74 passed**. Compiled-library CSS and ESLint ownership are exercised by existing functional-contract suites. Full local lint and formatting passed with zero errors and **133 warnings** (134 on baseline); final contract relocation was rechecked with the focused suites. Both production app builds passed. The two independent branches combine cleanly via merge-tree.

## Reproduce and limits

Use the committed lockfile (`npm ci --ignore-scripts`), `npm run make-i18n`, and the focused `arbitrary-values-lint.test.ts` / `vite-config.test.ts` suites plus mcp-logo-badge.test.tsx and mcp-logo-stack-badge.test.tsx. Launch each revision with `control-openhands launch --new --sdk-version 1.64.1`, run `doctor`, then `onboard --skip`. Use `browser viewport` for the stated sizes. Open `/mcp`, wait for `img[alt="Linear logo"]` to load, and inspect its computed padding and parent client width. Capture the full catalog, then filter the `Search MCP servers` field to Linear for narrow viewports.

Cloud, ACP model execution, other themes and an embedded host were not exercised. These changes only name exact CSS values; no API, dependency, color or state behavior changed. The library stylesheet is covered by the compiled/scoped CSS test.

No private run state or credentials are published.
