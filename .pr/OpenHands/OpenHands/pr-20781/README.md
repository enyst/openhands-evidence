# refactor(lint): check arbitrary values in shared class recipes

[20781](https://github.com/OpenHands/OpenHands/pull/20781) · [Proposal #20778](https://github.com/OpenHands/OpenHands/issues/20778) · verified 16 December 2026.

Source: `0db64c2472ddf805d5dbdd7073a02967fb11a188`. Upstream main base: `20ea01a7c7a6468770f6035ee283cd558b3d164d`. npm 11.12.1, committed package lock, @shadcn/lint 0.2.5. This report covers contributor lint enforcement, executable probes and owning guidance. Product source, CSS, dependencies, APIs, workflows and verification tools do not change.

## Policy

Bare exported recipe strings can hide arbitrary dimensions, colors and CSS properties from ordinary class-site collection. Audited shared recipe modules now check those strings at their definition.

```diff
- audited shared recipes: arbitrary literals can escape collection
+ audited shared recipes: off-token values fail at error severity
```

The scan covers nine current `src/utils/*-classes.ts` modules and new modules following that convention. Two exact existing-debt modules remain outside this additional scan: extension-module-card-classes (dark pill overlay) and settings-like-page-layout-classes (stable scrollbar gutters). Their ordinary class-site rule remains error; named values and supported state/container-selector variants pass.

## Observed verification

| Check | Result |
| --- | --- |
| New probes on baseline | Intended failures; see [red.log](red.log) |
| Lint guard suite on source head | 176 passed / four files; [guards.log](guards.log) |
| Full lint/typecheck/query-return/oxlint/source-format checks | Pass; 24 existing warnings, zero errors; [lint.log](lint.log) |
| Actual ESLint CLI stdin probe | Baseline exit 0 → source-head exit 1, intended diagnostic |
| Effective config audit | All 1,675 tracked source TS/TSX paths; 9 target-rule option changes, zero non-target rule changes, zero severity downgrades |
| Combined tree | All three commits cherry-pick cleanly; 186 guards / four files and full lint pass (24 warnings, zero errors) at `60838026e3fdbf6468388bbd3177509354e7b2ff` |

### CLI before and after

Run `node node_modules/eslint/bin/eslint.js --stdin --stdin-filename src/utils/new-recipe-classes.ts` and supply:

```tsx
export const recipe = "w-[137px]";
```

[Baseline output](before-cli.log) · [Head output](after-cli.log). These are actual command outputs; local worktree prefixes are normalized. The source probe is not written into product files.

### Reproduce the checks

Check out the source head, use the repository’s pinned npm and committed lock, then:

```sh
npm ci --ignore-scripts
npm run make-i18n
npx vitest run __tests__/scripts/arbitrary-values-lint.test.ts __tests__/scripts/inline-styles-lint.test.ts __tests__/scripts/raw-colors-lint.test.ts __tests__/scripts/restyle-lint.test.ts
npm run lint
```

The four files include static-class checks consolidated into `restyle-lint.test.ts`. The original local command also selected the historical static-classes filename filter; it collects no additional file. The effective-config audit enumerates `git ls-files src/` TS/TSX paths and compares `ESLint.calculateConfigForFile` at the base and head. [verification.json](verification.json) records source hashes, scope counts and the CLI probe.

## Limits and review context

Full GitHub CI is checked separately on the pushed head; local guard/lint results do not claim that every CI workflow has passed. These changes do not alter the rendered Canvas, so real ESLint diagnostics and contract probes are the relevant current evidence. No new UI capture, LLM request, screenshot or video was created. Any earlier Canvas image reused in the PR is labeled historical context.

The independent PRs are [20779](https://github.com/OpenHands/OpenHands/pull/20779), [20780](https://github.com/OpenHands/OpenHands/pull/20780), [20781](https://github.com/OpenHands/OpenHands/pull/20781); no merge is authorized by this batch. The known six source arbitrary-value warning owners, four source inline-style warning owners and measured/runtime API boundaries are preserved. For the recipe-value collector, two exact existing-debt helper modules remain outside its added broad scan, with their ordinary class-site rule still error. These are explicit follow-up migrations, not completed CSS conversions.

AI-generated verification on Engel Nyst’s behalf.
