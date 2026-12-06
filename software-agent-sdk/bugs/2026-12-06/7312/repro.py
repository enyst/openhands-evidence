"""#7312: apply_patch `Delete File` on a symlink deletes the target."""
import tempfile
from pathlib import Path
from openhands.tools.apply_patch.definition import ApplyPatchAction, ApplyPatchExecutor

with tempfile.TemporaryDirectory() as tmp:
    ws = Path(tmp)
    (ws / "AGENTS.md").write_text("project rules\n")
    (ws / "CLAUDE.md").symlink_to("AGENTS.md")
    obs = ApplyPatchExecutor(workspace_root=tmp)(
        ApplyPatchAction(patch="*** Begin Patch\n*** Delete File: CLAUDE.md\n*** End Patch"))
    print("tool result:", obs.text)
    print("AGENTS.md exists:", (ws / "AGENTS.md").exists(), "(expected True)")
    print("CLAUDE.md is a symlink:", (ws / "CLAUDE.md").is_symlink(), "(expected False)")
    print("REPRODUCED:", not (ws / "AGENTS.md").exists())
