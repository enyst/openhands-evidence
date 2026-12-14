# Project usage on the coordinator's Usage tab — live run, 2026-12-14

Experimental Canvas (enyst/openhands-experimental, branch claude/project-thread-6x4lwm)
against the experimental Agent Server (enyst/openhands-agent-server, same branch),
launched with `control-openhands launch --sdk-path`, DeepSeek (`deepseek/deepseek-flash`), paper theme.

1. Project just created, no workers yet: project card shows the coordinator only.
2. The coordinator started three real workers; two were auto-resolved. Rows add up:
   $0.0036 + $0.0033 + $0.0030 + $0.0024 = $0.0123.
3. A worker's own Usage tab is unchanged.
4. Archived project: Canvas disables the right panel for archived conversations (pre-existing),
   so the tab can't be opened; the route still counts every member
   (`usage-response-after-archive.json`, same $0.0123 total).
5. Projects switched off: the coordinator's Usage tab is the plain one ("Token Usage").
