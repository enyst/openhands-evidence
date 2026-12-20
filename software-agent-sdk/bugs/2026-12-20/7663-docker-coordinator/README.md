# #7663: project coordinator starts host-local on a Docker-mode server

Reproduced without a Docker daemon on main@e677905b39d15d3a112caa5f046aa98a39c72a1a with `repro.sh` (control-agent-server).

- `plain-create.json`: `POST /api/conversations` → 502 `Could not create conversation container` (routed to the Docker runtime).
- `project-create.json`: `POST /api/projects` with a coordinator → 201.
- `coordinator-get.json`: the coordinator's workspace is a host `LocalWorkspace`.
- `coordinator-runtime.json`: `GET /api/conversations/{coordinator}/runtime` → `runtime_status: missing` (no runtime manifest).
- `project-create-workspace.json`: with `working_dir: /workspace` (Canvas's "A new folder") the create also answers 201 here, because this host runs as root and could create `/workspace`; on a non-root host it fails with `Permission denied`.
