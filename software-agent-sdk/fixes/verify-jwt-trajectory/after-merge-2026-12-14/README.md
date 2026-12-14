# After merging main (2026-12-14)

AI-generated on behalf of Engel Nyst (@enyst). PR #7487 head 8945d52 (main merged in, own trajectory-sink dropped for main's `http-sink --trajectory`, F33/F34 keys moved onto `jwt key`), deepseek-flash, fresh runs:

- `runs/20261214-152218-79ec-map-f02/`: F02 31 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked
- `runs/20261214-152218-a6b4-map-f03/`: F03 32 pass, 0 fail, 1 xfail, 0 xpass, 0 blocked
- `runs/20261214-152218-9545-map-f16/`: F16 25 pass, 0 fail, 1 xfail, 0 xpass, 4 blocked
- `runs/20261214-152529-aa90-map-f29/`: F29 31 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked
- `runs/20261214-152655-421f-map-f30/`: F30 36 pass, 0 fail, 1 xfail, 0 xpass, 0 blocked
- `runs/20261214-153737-c918-map-f32/`: F32 36 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked
- `runs/20261214-152507-c91c-map-f33/`: F33-only 2 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked
- `runs/20261214-152556-3a2f-map-f34/`: F34-only 2 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked

`report.md` renders them. Scanned for every session/secret key, minted JWT, JWT private key and the DeepSeek key of these runs: none present.
