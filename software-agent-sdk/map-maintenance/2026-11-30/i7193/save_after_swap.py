"""A metadata save that fails after the extension folder changed.

Runs unchanged on `main` and on PR #5690. The failure is simulated by making
the next `InstallationMetadata.save_to_dir` raise ENOSPC once.

Usage: uv run python save_after_swap.py
"""

import json
import tempfile
from pathlib import Path
from unittest import mock

from pydantic import BaseModel

from openhands.sdk.extensions.installation import (
    InstallationInterface,
    InstallationManager,
    InstallationMetadata,
)


class Ext(BaseModel):
    name: str
    version: str
    description: str = "demo"


class Iface(InstallationInterface):
    @staticmethod
    def load_from_dir(extension_dir: Path) -> Ext:
        return Ext.model_validate_json((extension_dir / "extension.json").read_text())


def write_ext(directory: Path, version: str) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "extension.json").write_text(
        Ext(name="demo", version=version).model_dump_json()
    )


def new_manager() -> tuple[Path, InstallationManager]:
    tmp = Path(tempfile.mkdtemp())
    source = tmp / "src" / "demo"
    write_ext(source, "1.0.0")
    manager = InstallationManager(
        installation_dir=tmp / "installed", installation_interface=Iface()
    )
    return source, manager


def fail_next_save():
    real_save = InstallationMetadata.save_to_dir
    calls: list[int] = []

    def save(self, installed_dir):
        calls.append(1)
        if len(calls) == 1:
            raise OSError(28, "No space left on device")
        return real_save(self, installed_dir)

    return mock.patch.object(InstallationMetadata, "save_to_dir", save)


def recorded(manager: InstallationManager) -> dict:
    path = manager.installation_dir / ".installed.json"
    return json.loads(path.read_text())["extensions"] if path.exists() else {}


def leftovers(manager: InstallationManager) -> list[str]:
    return sorted(
        p.name
        for p in manager.installation_dir.iterdir()
        if p.name.startswith(".")
        and p.name not in (".installed.json", ".metadata.lock")
    )


# 1. update() of a disabled extension from 1.0.0 to 2.0.0
source, manager = new_manager()
manager.install(str(source))
manager.disable("demo")
write_ext(source, "2.0.0")
with fail_next_save():
    try:
        manager.update("demo")
    except OSError as e:
        print(f"1. update() raised: {e}")
entry = recorded(manager)["demo"]
print(
    f"   code on disk: {Iface.load_from_dir(manager.installation_dir / 'demo').version}"
    f" | metadata: {entry['version']} (enabled={entry['enabled']})"
    f" | copy of 1.0.0 left: {leftovers(manager) or 'none'}"
)

# 2. a fresh install
source, manager = new_manager()
with fail_next_save():
    try:
        manager.install(str(source))
    except OSError as e:
        print(f"2. install() raised: {e}")
print(
    f"   folder installed: {(manager.installation_dir / 'demo').is_dir()}"
    f" | tracked: {'demo' in recorded(manager)}"
)
info = {i.name: i for i in manager.list_installed()}["demo"]
print(
    f"   after list_installed(): source={info.source!r} (was {str(source)!r}),"
    f" enabled={info.enabled}"
)

# 3. uninstall()
source, manager = new_manager()
manager.install(str(source))
with fail_next_save():
    try:
        manager.uninstall("demo")
    except OSError as e:
        print(f"3. uninstall() raised: {e}")
print(
    f"   folder present: {(manager.installation_dir / 'demo').exists()}"
    f" | still in metadata: {'demo' in recorded(manager)}"
    f" | after list_installed(): {[i.name for i in manager.list_installed()]}"
)
