# Map maintenance 2026-12-06 (main@f168c45)

Daily delta pass over the verify-agent-server and verify-sdk maps. TARGET
`f168c45ca764ef476b5ada7b5fd5a78b98574daf`. Agent-server BASE `f57204b8`, SDK BASE
`514d7349` (neither moved: the model-backed half of step 2 is still blocked).

**Environment.** No `DEEPSEEK_API_KEY`. The eval LiteLLM proxy answered 503
"no available server" for the whole pass (`proxy-log.txt`, polled every 90 s
from 08:22 UTC). No Docker daemon, and no code-server at `/openhands/.code-server`.

## Files

- `agent-server-report.md`: `control-agent-server evidence report` over every run of the pass.
  F34's 37 fail rows come from its Preconditions failing in `llm preset deepseek`
  (`agent-server/F34.preconditions-proxy-503.json`: validation got
  `LLMServiceUnavailableError ... no available server`). They are environment-blocked, not product results.
  F25's `conversation-activation` and `invoke-skill` fail for the same reason (they need a model).
- `agent-server/F13.scoped-idle-eviction.map-run.json`: the bullet #5850 changed, from a fresh `map run --file F13`. It passes (exit 0):
  the running scoped command survives an eviction pass and its final output reports -15 after the stop.
- `agent-server/F34.workspace-binary-download/`: the bullet #5762 changed, driven by hand on a fresh run.
  The F34 Preconditions ran with only `llm preset deepseek` skipped, because this bullet makes no model call. `transcript.txt` shows
  `{"blob":[255,0,128,254,65],"file_size":5}`, so it passes. The pass is recorded in that run's ledger. The report's latest row for this ID
  still shows the map-run fail caused by the Preconditions.
- `agent-server/F15.diff-commit/`: the new known-bug bullet for #7322, from a fresh `map run --file F15 --only F15.diff-commit`
  (Preconditions with `llm preset` skipped for this run only). The existing bullet passes, and the new one is xfail on the marked line:
  `file-to-dir.json` shows `modified` = `tree <sha>:src/util.py\n\nintro`.
- `sdk-report.md`: `sdk-map report` over S08, S18 and S19 (`sdk-map run --file`) plus the edited bullets of S10, S13 and S14.
  S08 bullets 20 and 21, S18 bullet 8 and S19 bullet 12 are live, and failed on the proxy outage (`sdk/S08`, `sdk/S18`, `sdk/S19` transcripts).
  S08 bullets 3 and 18 fail as their Known failure notes say (#6643, #7260).
- `sdk/edit-S10/S10-hooks-03.log`: new bullet for #7302. It fails as documented: `blocked_id_is_message_id` false, `hooks_after_message` false,
  `run_error` "TestLLM: no more scripted responses", `blocked_after_run` 1.
- `sdk/edit-S13/S13-security-confirmation-05.log`: new bullet for #7338. `unmasked` is `a=ovlB b=9zz` (expected `a= b=`).
  Bullet 04 is the existing #7002 known failure.
- `sdk/edit-S14/S14-core-tools-02.log`: new bullet for #7312. apply_patch reports `Done!`, then `cat QA_AGENTS.md` gives "No such file or directory".

Bug reproductions (key-free scripts and their output) are in `../../bugs/2026-12-06/<issue>/`.
