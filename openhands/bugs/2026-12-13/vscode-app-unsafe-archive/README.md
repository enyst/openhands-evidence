# VS Code canvas app cannot be enabled: 409 "backend artifact contains an unsafe archive entry"

Found by the verify-openhands daily map pass (OpenHands/OpenHands main@720355c9), F20.registry-smoke, then reproduced twice on Agent Server 1.69.0 and twice on 1.68.0 by an independent agent.

- `target-1.69.0.png`: the trust dialog after **Enable trusted app** on Agent Server 1.69.0.
- `baseline-1.68.0.png`: the same on Agent Server 1.68.0.
- `code-server-4.145.2-symlinks.txt`: the 12 symlink entries (`tar -tvzf`) in the pinned code-server-4.145.2-linux-amd64.tar.gz that `_extract_archive` rejects.
