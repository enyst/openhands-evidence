# Agent-friendly linting: PR #20822

AI-generated verification report on Engel Nyst's behalf.

PR: https://github.com/OpenHands/OpenHands/pull/20822
Issue: https://github.com/OpenHands/OpenHands/issues/20819
Source: `01ed653545631384dc8922225fb94159b5480df3`
Baseline: `600819f5ebcd99d6bdc63421817b6f2c40c36981`
Date: 2026-12-17

## Policy

ContextMenu and HelpLink appearance is still outside no-restyle despite their existing variant APIs. This guards that boundary without changing runtime rendering.

```diff
- menu/help consumers can override primitive appearance
+ menu appearance uses variants; layout, overflow and row gaps stay public
+ help typography uses size; layout and text/suffix colors stay public
```

All 23 current import consumers lint unchanged. Aliased ContextMenu and namespace HelpLink imports are covered; internal primitive definitions keep their exemption. Typography and Pre remain outside this rollout.

## Verification

188 focused tests pass. Full npm run lint passes: 24 existing warnings, zero errors, including typecheck/query checks/oxlint/ESLint/formatting. npm 11.12.1 replayed current main's committed lock with npm ci --ignore-scripts; no version or lock changes.

The real ESLint stdin probe exits 0 on baseline and 1 on head. Its filename, source and results are in verification.json, with actual before-cli.log and after-cli.log. Effective rules were compared across all 1,671 tracked source TS/TSX files; no non-target rule changes or severity downgrades. All new code paths remain error severity.

Current GitHub CI and bot review are separate live gates, not inferred from these local checks.

## Tooling-only evidence

No product TS/TSX, CSS, backend, dependency, lock or workflow changes. No running-UI change is claimed; the authoritative new behavior is the actual lint diagnostic. The new guard cases fail on baseline. This branch is independent from the shared-recipe CSS migration.

Log files preserve actual output with temporary checkout paths normalized and trailing whitespace removed.

## Combined proposals

All three final branches merge cleanly in a private local worktree at `14edf702ed403f8b7dac3aa2a2e633b10fed9423`. The combined tree passes 194 guard/CSS tests across five files and full lint with 24 existing warnings, zero errors. This verification does not merge an upstream PR.
