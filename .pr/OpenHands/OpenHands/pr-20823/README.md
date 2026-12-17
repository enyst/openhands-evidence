# Agent-friendly linting: PR #20823

AI-generated verification report on Engel Nyst's behalf.

PR: https://github.com/OpenHands/OpenHands/pull/20823
Issue: https://github.com/OpenHands/OpenHands/issues/20820
Source: `bd6d556b6f8886ee856d952f614e96b1ce23e491`
Baseline: `600819f5ebcd99d6bdc63421817b6f2c40c36981`
Date: 2026-12-17

## Policy

A selector marker used by one diff row is globally exempt from unknown-class checks. Scope that permission to its owner and remove the unnecessary animation-hook exemption.

```diff
- conversation-overview-diffs-git-action: allowed across src
+ conversation-overview-diffs-git-action: allowed only in its owning row
- environment-switch-overlay: global allowance
+ environment-switch-overlay: recognized from project CSS
```

The :has() selector and animation CSS remain unchanged. New sibling/route files reject the marker at error severity; its real owner still accepts it.

## Verification

190 focused tests pass. Full npm run lint passes: 24 existing warnings, zero errors, including typecheck/query checks/oxlint/ESLint/formatting. npm 11.12.1 replayed current main's committed lock with npm ci --ignore-scripts; no version or lock changes.

The real ESLint stdin probe exits 0 on baseline and 1 on head. Its filename, source and results are in verification.json, with actual before-cli.log and after-cli.log. Effective rules were compared across all 1,671 tracked source TS/TSX files; no non-target rule changes or severity downgrades. All new code paths remain error severity.

Current GitHub CI and bot review are separate live gates, not inferred from these local checks.

## Tooling-only evidence

No product TS/TSX, CSS, backend, dependency, lock or workflow changes. No running-UI change is claimed; the authoritative new behavior is the actual lint diagnostic. The new guard cases fail on baseline. This branch is independent from the shared-recipe CSS migration.

Log files preserve actual output with temporary checkout paths normalized and trailing whitespace removed.

## Combined proposals

All three final branches merge cleanly in a private local worktree at `14edf702ed403f8b7dac3aa2a2e633b10fed9423`. The combined tree passes 194 guard/CSS tests across five files and full lint with 24 existing warnings, zero errors. This verification does not merge an upstream PR.
