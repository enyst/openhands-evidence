"""#7322: historical git diff of a file replaced by a directory shows a tree listing."""
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi import FastAPI
from fastapi.testclient import TestClient
from openhands.agent_server.git_router import git_router
from openhands.sdk.git.git_commits import get_commit_file_diff

app = FastAPI()
app.include_router(git_router, prefix="/api")

with TemporaryDirectory() as workdir, TestClient(app) as client:
    repo = Path(workdir)
    def git(*args):
        return subprocess.check_output(["git", "-c", "user.name=T", "-c", "user.email=t@e.x",
            "-c", "commit.gpgsign=false", *args], cwd=repo, text=True).strip()
    git("init", "-q")
    guide = repo / "guide"
    guide.write_text("old text\n"); git("add", "guide"); git("commit", "-qm", "file")
    guide.unlink(); guide.mkdir(); (guide / "intro").write_text("intro text\n")
    git("add", "-A"); git("commit", "-qm", "directory")
    head = git("rev-parse", "HEAD")
    r = client.get("/api/git/diff", params={"path": str(guide), "commit": head})
    print("HTTP", r.status_code, r.json())
    print("get_commit_file_diff:", get_commit_file_diff(guide, head).model_dump())
    print("expected: {'original': 'old text', 'modified': ''}")
    # directory -> file
    git("rm", "-rq", "guide"); guide.write_text("file again\n"); git("add", "guide"); git("commit", "-qm", "file again")
    print("dir->file:", get_commit_file_diff(guide, git("rev-parse", "HEAD")).model_dump(), "expected original ''")
    print("REPRODUCED:", r.json().get("modified", "").startswith("tree "))
