# Feature-map maintenance, 2026-12-24 (daily delta pass)

This is an AI-generated record of a pass run on behalf of Engel Nyst (@enyst). The repository is OpenHands/software-agent-sdk and TARGET is main@124beb3f214c2f249559138079352b855e1ee330.

- Agent-server map (verify-agent-server): BASE 030faaab061e94cdffc3e9bd3d501580eb1ca156..TARGET (11 commits). `map owners` listed 34 families, and every one was replayed in full on fresh runs.
- SDK map (verify-sdk): BASE 63e73d8d4e7512a898eae1ade6e19fb66251e717..TARGET (24 commits; the last pass left S01/S04/S05/S07/S10 undriven). `sdk-map owners` listed 17 families, and every one was replayed in full, with the live blocks (DeepSeek).
- An independent agent re-ran each edited family live.

## Files

- `agent-server-report.md`: `control-agent-server evidence report --runs <89 TARGET runs>`. Every attempt on TARGET is listed. The fail rows there were all superseded by a later pass or xfail on the current map text: recipe fixes (F09 mid-run, F18 seven switches, F32 log wrapping, F36 summaries/mention/card-skip), the #7761 known-bug marking (F34), or a timing re-run (F04.title-nonblocking, F34.event-stream-reconnect). The two xpass rows are F40.goal-abandoned-branch before its #6907 marking was removed.
- `sdk-report.md`: `sdk-map report --runs <51 TARGET out dirs>`. The fail rows are the map's documented `Known failure` notes (open issues), and the observed values match each note. S05.error-classification and S11.definition-factory each failed once on timing and passed on re-run.
- `agent-server/<ID>.json`: the latest map-run transcript of each new or changed agent-server bullet on TARGET.
- `sdk/<ID>.log`: the verifier's transcript of each new or changed SDK bullet on TARGET.
- `base/`: the same new bullets driven on BASE, to show which behaviour is new or fixed in range:
  - `F04-new-base.json`, `F33-new-base.json`: message_id ignored, `run_active` absent, `send_message(message_id=)` is a TypeError, and a REST-only confirmation wait never ends.
  - `F08-new-base.json`: no `run_active`.
  - `F11-new-base.json`: `/goal` under confirmation answers 200, and a pause does not interrupt the round.
  - `F09-midrun-base.json`: the old mid-run recipe fails on BASE too, so it is a recipe race, not a regression.
  - `F30-mi-base.json`: a gateway turn ignores message_id.
  - `F36-steer-base.json`: steering a running worker behaves the same on BASE, as designed.
  - `F40-gab-base.json`: map-run on BASE stops at `F40.flag-gates`, because the user_input route is new. The goal-abandoned-branch check driven by hand on BASE ends `interrupted` with `verdict: null`.
  - `base-*.log`, `base-*.json` (SDK): each new SDK bullet's program on 63e73d8.
- `ui/`: the Agent Canvas check (Canvas main d013c64):
  - Run on this checkout (`target-*`), and on the pinned Agent Server 1.73.1 (`pinned-1.73.1-*`).
  - `F06.decision-card`: with TARGET, the card answer is saved as `UserInputAnswerEvent`, so the card shows no check and reads "Answered in chat" after reload. On 1.73.1 it shows the check and "Answered". This is a cross-repo dependency covered by OpenHands/OpenHands#20753.
  - `F30.open`: the Experimental page lists **Queue messages** (`message_queue`, #7691).
  - `F05.queued-message-*`: "Send when it finishes" queues a message and sends it after the turn.

## PR-intent ledger (BASE..TARGET)

| PR | Kind | Maps | Intent | Runtime result |
|---|---|---|---|---|
| #7723 | TS client: custom fetch, per-call cancel, typed 429, terminal status, event tail | F34 (+ every family's TS client) | documented | new F34 bullets pass; abort during GET-with-body setup is ignored, filed as #7761 (fix #7762) |
| #7597 | decision cards answered with the input request schema | F40, F36, S16, S04 | documented | F40.cancel and F36.card-skip pass; S16.user-input-schema passes; Canvas follow-up OpenHands/OpenHands#20753 |
| #7732 | recover missed remote approval notifications | F04, F08, F33 | documented | F04.get-run-active, F08.waiting-run-active, F33.confirmation-no-socket pass; BASE fails |
| #7703 | bounded local completion check in run_goal | S04, S01, S10, F11, F40 | documented | S04.goal-check and S04.goal-guards pass; F11.goal-confirmation-on and F11.goal-pause-run pass; also fixes #6907 (F40/S04) and #7302 (S10) |
| #7691 | `message_queue` experimental switch | F18 | documented | F18.experimental-switch recipe updated to seven switches; Canvas shows the switch |
| #7744 | ACP -32603 for an unlisted model → 400 | F09, S21 | documented | F09.acp-model-live-unknown passes; new S21.model-switch-refusal passes; BASE fails |
| #7746 | sender-chosen message_id | F06, F04, F33, F30, S04, S19 | documented | new bullets pass; BASE ignores the id |
| #7694 | tool batch results kept together around a user message | S05 | documented | new S05.batch-user-input passes; BASE splits the batch |
| #7700 | resumed tool call sent with its result after navigate | S01 | documented | new S01.resume-after-navigate passes; BASE fails |
| #4334 | ACP close() mid-prompt | S21 | documented | S21.close-mid-prompt passes |
| #7712 | goal status on ConversationState | F11 | documented | F11.goal-snapshot passes |
| #7729 | claude-agent-acp 0.119.2 | F23, S21 | documented | live handshake passes |
| #7618 | test only | – | – | – |
| #7735, #7736, #7737, #7696–#7699, #7678, #7679, #7695 | dependency bumps | – | – | no behaviour change seen in the families replayed |
| #7742, #7682 | previous map PRs | – | – | – |
