# refactor(lint): remove the unreachable exit warning modal

AI-generated verification report on Engel Nyst's behalf, 2026-12-17.

PR: https://github.com/OpenHands/OpenHands/pull/20847 · Issue: https://github.com/OpenHands/OpenHands/issues/20844

Baseline: `c4c494a0bbb8472da8a44802b2c454f6c502dedc`. Reviewed head: `3051a2337ddb6df0866692b540361758b01ca960`.
Current status: **nonfunctional source/evidence approved; await CI and metadata validation**.

## Code and lint checks

- 241 focused tests pass. Full lint passes with zero errors and 13
  existing warnings, including typecheck, query checks, oxlint, ESLint and
  source formatting. Commands and raw output are included.
- Real formatted ESLint stdin probe exits 0 on baseline and 1 on this head.
- Effective policy audit: 1,671 tracked baseline source TS/TSX paths; exactly
  one target rule configuration changes, no non-target changes or severity
  downgrades. For the retired file this includes the default policy a future
  reintroduced owner would receive.
- Fresh npm 11.12.1 installation replays the committed lock. No dependency or
  lock changes are part of these PRs. Main's existing dependency updates are
  preserved.
- The independent code review found no material correctness, security,
  supply-chain or prompt-injection issue; limitations remain explicit below.

## Nonfunctional removal and reachability proof

The baseline `ConversationPanel` initializes the exit-warning state to false.
There is no opening writer: its only setter uses are two callbacks setting it
false inside the gated JSX. `ExitConversationModal` has only that source import
and no public library export. Removing that import, false-only state, gated
JSX and unreferenced file cannot change a reachable user interaction.

`reachability.log` records actual baseline/head source searches. Existing
conversation-panel action and local launcher tests exercise the normal actions.
CI also runs the application and library builds. The independent reviewer
accepted the nonfunctional evidence rationale: no head screenshot of an
unreachable modal is required.

![Baseline context only: ordinary New Chat navigation](baseline.png)

This real Canvas baseline context was captured after following the normal New
Chat link; the route is `/conversations` and no dialog is open. It is not a
visual before/after comparison, nor a demonstration of the removed modal.

## Runtime and limits

Baseline captures use real Agent Canvas and Agent Server 1.71.1 in an isolated
stack with Google Chrome and Paper theme. Credential material, raw profile
configuration and raw conversation exports are excluded. Screenshots contain
only reviewed public QA fixture text and ordinary UI.

The baseline's stop command encountered ENOSPC while saving its run record;
actual post-stop TCP observations confirmed all five owned ports closed.
Other stacks, personal Chrome sessions and WhatsApp/Smolpaws were untouched.
No verification maps, drivers, expected results or fixtures were edited.
Disk space is a local verification blocker, not a product bug or a reason to
weaken tests. CI history remains intact; missing head captures are not passes.
