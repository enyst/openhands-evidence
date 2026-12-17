# Agent-friendly linting: PR #20824

AI-generated verification report on Engel Nyst's behalf.

PR: https://github.com/OpenHands/OpenHands/pull/20824
Issue: https://github.com/OpenHands/OpenHands/issues/20821
Source: `3d5e94a18828fa17404106b79a6e666c110ef70e`
Baseline: `600819f5ebcd99d6bdc63421817b6f2c40c36981`
Date: 2026-12-17

## Policy

Two shared recipe modules are excluded from literal arbitrary-value scanning. Name their existing CSS values so every shared recipe receives the same definition-site guard.

```diff
- dark:bg-[rgba(255,255,255,0.04)]
+ dark:bg-extension-module-pill-overlay  # same dark-only RGBA
- [scrollbar-gutter:stable] in three scroll shells
+ settings-page-scroll-gutter           # same stable gutter
- skip two shared recipe modules
+ scan all shared recipe modules
```

The old and new compiled recipes preserve rgba(255,255,255,0.04), light/Paper surfaces, scrollbar-gutter:stable and caller background precedence. Supported data/container selectors continue to pass. The new native-loader CSS test uses the existing ordinary-fork suite routing.

## Verification

225 focused tests pass. Full npm run lint passes: 24 existing warnings, zero errors, including typecheck/query checks/oxlint/ESLint/formatting. npm 11.12.1 replayed current main's committed lock with npm ci --ignore-scripts; no version or lock changes.

The real ESLint stdin probe exits 0 on baseline and 1 on head. Its filename, source and results are in verification.json, with actual before-cli.log and after-cli.log. Effective rules were compared across all 1,671 tracked source TS/TSX files; no non-target rule changes or severity downgrades. All new code paths remain error severity.

Current GitHub CI and bot review are separate live gates, not inferred from these local checks.

## Real Canvas before and after

Independent real stacks used the same committed lock, bundled magic-test plugin, Agent Server 1.71.1 and Google Chrome. No mock backend or LLM calls. The normal UI installed the bundled plugin and chose Paper/OpenHands-Neutral through the Color Theme picker.

| Property | Before | After |
| --- | --- | --- |
| Paper pill background | rgb(248,240,225) | rgb(248,240,225) |
| Dark pill background | rgba(255,255,255,0.04) | rgba(255,255,255,0.04) |
| Phone plugin list width/x |390px/0|390px/0|
| Phone list height, all/empty |1551px/784px|1551px/784px|
| Phone gutter in both filter states |stable|stable|

The full serialized layout observations in before-layout.json and after-layout.json are exactly equal. The dark plugin screenshot and phone empty-result screenshot are each byte-identical across baseline/head. Paper screenshots have the same colors/layout; fixture source paths differ. The CSS tests compile actual imported recipes and verify all three gutter shells and cn background precedence. The same CSS contract tests also pass against the baseline recipes (css-before.log). The new lint cases fail against baseline and pass on the head.

The real UI sample covers plugins and settings; the aside-free shell is covered by the same compiled imported-recipe CSS contract, rather than a separate project UI capture. Local and Cloud, agent types, conversation modes and standalone/embedded consumers share these unchanged literal CSS values; no backend payload/state changes.

| State | Before | After |
| --- | --- | --- |
| Paper pills | ![Before Paper](before-paper-pills.png) | ![After Paper](after-paper-pills.png) |
| Dark pills | ![Before dark](before-dark-pills.png) | ![After dark](after-dark-pills.png) |
| Settings | ![Before settings](before-settings.png) | ![After settings](after-settings.png) |
| Phone, empty filter | ![Before phone](before-phone-empty.png) | ![After phone](after-phone-empty.png) |

Reproduce with control-openhands on baseline and head separately: launch --new; doctor; onboard --skip; browser goto /plugins; install the bundled magic-test plugin; browser goto /settings/app; choose Color Theme Paper then OpenHands-Neutral, returning to /plugins for the pill. For scroll geometry use browser viewport phone, fill the plugin search with zz-no-match, then clear it. Read computed scrollbar-gutter and element bounds. No verification map/driver/fixture modifications.

Log files preserve actual output with temporary checkout paths normalized and trailing whitespace removed.

## Combined proposals

All three final branches merge cleanly in a private local worktree at `14edf702ed403f8b7dac3aa2a2e633b10fed9423`. The combined tree passes 194 guard/CSS tests across five files and full lint with 24 existing warnings, zero errors. This verification does not merge an upstream PR.
