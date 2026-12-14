# switch_reasoning_effort with `null`: live request has no effort, but GET and restarts say `high`

- `repro-1/`: main@7968440, DeepSeek conversation. `POST .../switch_reasoning_effort {"effort": null}` returns 200, then `GET` reports `current_effort: high`, and again after `control-agent-server restart`.
- `stub-requests/`: an llm-stub records the requests of an `openai/o4-mini` conversation: `reasoning_effort` `low`, then absent after the `null` clear, then `xhigh`.
