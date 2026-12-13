# Fix: do not flag the name the form just saved as taken

Live on a stack built from branch `claude/fix-conversation-profile-name-flash` (main@720355c9 + fix, Agent Server 1.69.0).

- `flash-frame.png` / `observe-before.json`: before (main), the error flashes 190–577 ms after Add.
- `after-frame.png`: the same moment (0.4 s) of `after-fix.mp4` on the fix: the form has closed with "Added QA_flash_fix_1 to this conversation."
- `observe-after-1.json`, `observe-after-2.json`: two adds on the fix, the alert stays `<absent>` for the whole 3 s window.
- `after-fix-1.png`, `after-fix-2.png`: success messages.
- `taken-name-still-flagged.png`: typing the existing name again still shows the name-taken error and disables Add.
