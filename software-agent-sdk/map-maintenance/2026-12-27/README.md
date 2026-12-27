# software-agent-sdk map maintenance, 2026-12-27

Daily delta pass over both feature maps (verify-agent-server, verify-sdk).
BASE `a0ff958f9174` (both maps), TARGET `4e5990987e4d` (main). Checkout under test: `fec7848` (the map branch merged with TARGET).

## PR-intent ledger

| PR | Intent | Families driven | Result |
|---|---|---|---|
| #7560 refactor(sdk): move condensation out of Agent into the conversation | documented (refactor; direct `agent.step()` no longer condenses, noted in the PR) | agent-server F05, F08, F09, F10, F37, F39, F40; SDK S01, S03, S04, S06, S07, S08, S09, S10, S11, S12, S13, S17, S20 | no regression; consumer-visible behavior of `run()`/REST unchanged; direct `agent.step()` change proven and mapped |

Open bug issues opened since BASE, re-triaged: #7776 (seam: server returns `paths`, SDK client drops them; not a regression; fix PR #7777 open) and #7778 (combined usage names the first LLM; introduced by #7108; fix PR #7779 open).

## Files

- `agent-server-report.md`, `sdk-report.md`: rendered reports over every run of the pass (local paths are from the run machine).
- `agent-server/F10.condense-auto*.json`: new bullet `F10.condense-auto`, pass (first run and independent re-run), with its saved condensation and no-condenser error events.
- `agent-server/F10.condense-auto-adhoc-{target,base}.log`: the same recipe on TARGET and on BASE (a0ff958): same result on both, so REST behavior is unchanged by #7560.
- `agent-server/F25.sdk-load-skills-xfail-7776*.json`: `F25.sdk-load-skills`, now `known bug #7776`, xfail with predicate `value.trigger eq null` (first run and independent re-run).
- `sdk/S01.direct-step*.log`: new S01 bullet "A direct `agent.step()` does not condense", pass (two runs). The same program on BASE gives the opposite results (`direct_emitted ["Condensation"]`, `step_emitted ["CondensationRequest"]`), so the bullet tracks the #7560 change.
- `ui/F05.context-window-meter-*.png`: Agent Canvas (OpenHands main 85ee922) on this checkout's Agent Server: Compact context (POST /condense) records CondensationRequest + Condensation, and a follow-up message after the compaction runs to `finished` and answers from the summarized history.
