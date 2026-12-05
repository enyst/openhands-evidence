# Map maintenance 2026-12-05 (verify-agent-server + verify-sdk)

AI-generated on Engel Nyst's (@enyst) behalf by the daily map-maintenance automation.

- Checkout: OpenHands/software-agent-sdk main@1532bf1ec19b85c368b13560b9fe15ec8dbf4a08 (TARGET). Map edits were re-run from the working tree (TARGET + map/harness edits).
- Ranges: agent-server map f57204b8..1532bf1e (baseline not moved since 11-30); SDK map 514d7349..1532bf1e.
- Machine: no DEEPSEEK_API_KEY; the eval LiteLLM proxy answered 503 "no available server" for the whole pass (checked 08:22 UTC onward), as on 12-04. Every model-backed recipe is blocked by that outage, not a product result. No Docker daemon. code-server 4.145.0 (the Dockerfile pin, sha256 verified) was installed at /openhands/.code-server for this pass, which unblocked the F16 VS Code recipes.
- `<scratch>` in the reports stands for the run machine's scratch directory.

Files:
- `agent-server-report.md`: `control-agent-server evidence report --runs` over F01 F03 F16 F17 F18 F25 F41 (map runs) and the F16 re-runs.
- `sdk-report.md`: `sdk-map report --runs` over S08, S18, S19.
- `agent-server/F16-map-run/`: F16 VS Code bullets on the full F16 replay (map copy without the `llm preset` line, which only `F16.agent-artifact` needs): `vscode-running`, `vscode-url-shape`, `vscode-folder-encoding` pass with a real code-server; `vscode-resource-empty-tkn` (#6803) and `docker-root-cookie` xfail.
- `agent-server/F16.vscode-ai-chat-off/`: the new bullet (#7262) on the edited map: map-run transcript, the `exec` output (`{"workbench":true,"chat_view":false,"chat_labels":[]}`) and the workbench screenshot.
- `ui/editor-before-7262.png` / `.json`: the same editor with the `openhands-settings` extension from c3ee97f (before #7262): Chat side bar ("Build with Agent"), chat buttons and a Copilot status item.
- `ui/editor-target.png` / `.json`: at TARGET: none of these. (The "Workspace does not exist" dialog comes from the global URL's relative `folder=workspace` on a host without that folder; the bullet now opens a real folder.)
- `ui/canvas-*.png`, `canvas-editor-aria.json`: Agent Canvas (OpenHands@4788dd6, `--sdk-path` TARGET): the drawer's VSCode button and the editor it opens through `/vscode/`, with no AI chat UI.
- `sdk/S18/`: S18 replay transcripts (scripted bullets pass; bullet 8 live, failed on the proxy outage and a port clash; Docker/Apptainer bullets blocked).
- `sdk/S08/`, `sdk/S19/`: the non-pass S08/S19 transcripts: S08 bullets 3 (#6643) and 18 (#7260) are known failures; S08 20, 21 and S19 12 are live and failed on the proxy outage.
