# refactor(css): name the corrective nudge icon offset

AI-generated verification report on Engel Nyst's behalf, 2026-12-17.

PR: https://github.com/OpenHands/OpenHands/pull/20848 · Issue: https://github.com/OpenHands/OpenHands/issues/20845

Baseline: `c4c494a0bbb8472da8a44802b2c454f6c502dedc`. Reviewed head: `797f8db9ec257828a19b52943941866b96afe750`.
Current status: **code verified; real head capture blocked by disk space**.

## Code and lint checks

- 203 focused tests pass. Full lint passes with zero errors and 13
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

## Genuine baseline nudge; head capture pending

Two genuine empty provider turns from `openhands/deepseek-v4.1-flash` on the
authorized App Proxy produced two SDK corrective nudges in the real Canvas.
The disposable task had no tools and a maximum of two iterations. Its final
error state is the expected iteration bound; this PR does not alter that state.
The prompt asked for an empty response and prohibited tools, file access and
other work. No response or SDK event was fabricated.

![Baseline: actual SDK corrective nudges](baseline.png)

`baseline-geometry.json` is the recorded browser observation: both notes have
`role=note`, the SDK text, a 14px by 14px icon and a 5px top margin with a 16px
root font. The actual-consumer CSS contract passes on both baseline and head
and keeps a literal 5px declaration, independent of root font/spacing values.

The real head screenshot is still pending because the Mac ran out of disk
space. Keep this PR as a draft until that capture is complete; the baseline
image and compiled-CSS test do not replace the required head demonstration.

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
