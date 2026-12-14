# Evidence for OpenHands/OpenHands#20711

Live control-openhands run, 2026-12-14. Canvas built from #20702's branch, Agent Server 1.69.0 from the OpenHands/software-agent-sdk#7553 checkout, deepseek-flash, Paper theme.

- `profile-ask-user.png`: default agent profile, Tools set to Choose tools, `ask_user` on (F06.decision-card).
- `asked.png`: the decision card before answering.
- `answered.png`: the card after tapping alpha.txt, after reload.
- `answered-phone.png`: the same at phone width.
- `f30-experimental-five-switches.png`: Settings > Experimental with the five switches and no Decision cards (F30.open).

## Review fixes (verify branch commit 016f354), live run 2026-12-14

Same setup: Canvas from #20702's branch, Agent Server 1.69.0 from the software-agent-sdk#7553 checkout, deepseek-flash, Paper theme. Ledger: [`review-fixes/evidence-report.md`](review-fixes/evidence-report.md) (7 pass, 0 fail).

- F06.decision-card, repeatable setup: three runs of the recipe as written (`review-fixes/f06-run{1,2,3}.log` show every command and result).
  - run 1 and run 2 back to back, each starting from Standard tools (`profile.tools` null), each picking `ask_user`, answering, and restoring `profile.tools` to null. Run 1's model left out `recommended`, so that card has no Recommended label (`f06-asked-run1.png`); run 2 has it (`f06-asked-run2.png`).
  - run 3 starting with `ask_user` already picked: the switch read `true`, nothing was clicked, Save was disabled so the recipe left with Back, and `profile.tools` was identical before and after (`f06-asked-run3.png`).
  - `f06-answered-run*.png` / `f06-answered-phone-run*.png`: the answered card after reload, desktop and phone.
- Switches read by key (`experimental-switch-<key>` `checked` after a reload), not by `--pick body.N`:
  - `f30-open.png` (F30.open), `f30-toggle-on-after-reload.png` (F30.toggle, `PATCH 200 /api/settings/experimental/conversation_reactions`).
  - `f33-gate-on.png` and `f33-gate-off-apps.png` (F33.gate on and off).
  - `f17-marketplace-nav-phone-back.png` (F17.marketplace-nav; the switch read `true`, so no click).
