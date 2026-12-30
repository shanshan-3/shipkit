"""End-to-end tests for scripts/install.py.

Each test runs the real installer in a subprocess whose home directory is a temporary
folder, so the tests never touch the ShipKit install on this machine.

Run: python -m unittest discover -s tests
"""

from __future__ import annotations

import filecmp
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ".shipkit-install-manifest.json"
DAMAGED = {
    "cut off": b'{"kit": "shipkit", "installed_paths": ["',
    "empty": b"",
    "not UTF-8": b"\xff\xfe\x00bad",
    "not an object": b"[]",
    "no path list": b'{"kit": "shipkit"}',
    "wrong path types": b'{"installed_paths": [1, null]}',
}


def differences(a: Path, b: Path) -> list[str]:
    """Relative paths that differ between two directory trees."""
    names = {p.relative_to(root) for root in (a, b) for p in root.rglob("*") if p.is_file()}
    return sorted(
        str(name)
        for name in names
        if not ((a / name).is_file() and (b / name).is_file())
        or not filecmp.cmp(a / name, b / name, shallow=False)
    )


class InstallerTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()

    # helpers ---------------------------------------------------------------

    def run_installer(self, *args: str, output_encoding: str = "utf-8") -> str:
        env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home)}
        env["PYTHONIOENCODING"] = output_encoding
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "install.py"), *args],
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        return output

    def add_tools(self) -> None:
        """Make Claude Code and OpenCode look installed."""
        (self.home / ".claude").mkdir()
        (self.home / ".config" / "opencode").mkdir(parents=True)

    def add_user_files(self) -> dict[Path, str]:
        """Files the user owns, in the same folders ShipKit writes to."""
        files = {
            self.home / ".agents/skills/my-skill/SKILL.md": "mine",
            self.home / ".agents/skills/kit-mine/SKILL.md": "also mine",
            self.home / ".claude/skills/kit-mine/SKILL.md": "claude skill",
            self.home / ".claude/commands/kit/custom.md": "custom command",
            self.home / ".claude/agents/kit-helper.md": "custom agent",
        }
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return files

    def assert_untouched(self, files: dict[Path, str]) -> None:
        for path, text in files.items():
            self.assertTrue(path.is_file(), f"user file was removed: {path}")
            self.assertEqual(path.read_text(encoding="utf-8"), text)

    def recorded(self) -> list[Path]:
        data = json.loads((self.home / MANIFEST).read_text(encoding="utf-8"))
        return [Path(raw) for raw in data["installed_paths"]]

    def all_files(self) -> set[Path]:
        return {p for p in self.home.rglob("*") if p.is_file()}

    # install ---------------------------------------------------------------

    def test_install_copies_every_target(self) -> None:
        self.add_tools()
        self.run_installer()
        claude, dist = self.home / ".claude", ROOT / "dist"
        for skill in (ROOT / "skills").glob("kit-*"):
            self.assertEqual(differences(skill, self.home / ".agents/skills" / skill.name), [])
            self.assertEqual(
                differences(dist / "claude-plugin/skills" / skill.name, claude / "skills" / skill.name), []
            )
        self.assertEqual(differences(dist / "claude-plugin/commands", claude / "commands/kit"), [])
        for agent in (dist / "claude-plugin/agents").glob("*.md"):
            self.assertTrue(filecmp.cmp(agent, claude / "agents" / f"kit-{agent.name}", shallow=False))
        self.assertEqual(
            differences(dist / "opencode/commands", self.home / ".config/opencode/commands"), []
        )
        plugin = self.home / ".gemini/config/plugins/shipkit"
        self.assertEqual(differences(dist / "antigravity-plugin/agents", plugin / "agents"), [])
        self.assertFalse((plugin / "skills").exists(), "skills would load twice in Antigravity")
        self.assertTrue(all(path.exists() for path in self.recorded()))

    def test_tools_that_are_not_installed_are_skipped(self) -> None:
        self.run_installer()
        self.assertFalse((self.home / ".claude").exists())
        self.assertFalse((self.home / ".config").exists())

    def test_dry_run_changes_nothing(self) -> None:
        self.add_tools()
        self.run_installer("--dry-run")
        self.assertEqual(self.all_files(), set())
        self.run_installer()
        before = self.all_files()
        self.run_installer("--uninstall", "--dry-run")
        self.assertEqual(self.all_files(), before)

    def test_unprintable_characters_do_not_stop_the_install(self) -> None:
        """A console that cannot show a character must not leave a half-finished install."""
        self.home = self.home / "\uae40\ubbfc\uc900"  # a Korean user name
        self.home.mkdir()
        self.run_installer(output_encoding="ascii")
        self.assertTrue(all(path.exists() for path in self.recorded()))
        self.run_installer("--uninstall", output_encoding="ascii")
        self.assertEqual(self.all_files(), set())

    def test_reinstall_removes_stale_and_retired_files(self) -> None:
        self.add_tools()
        self.run_installer()
        stale = self.home / ".claude/skills/kit-build/old-notes.md"
        stale.write_text("from an older version", encoding="utf-8")
        retired = self.home / ".claude/commands/kit/retired.md"
        retired.write_text("no longer shipped", encoding="utf-8")
        outside = self.home / "documents/kit-notes.md"
        outside.parent.mkdir()
        outside.write_text("not ShipKit's", encoding="utf-8")
        manifest = self.home / MANIFEST
        data = json.loads(manifest.read_text(encoding="utf-8"))
        data["installed_paths"] += [str(retired), str(outside)]
        manifest.write_text(json.dumps(data), encoding="utf-8")

        self.run_installer("--target", "agents")
        self.assertTrue(retired.exists(), "installing one target must not clean up another")
        self.run_installer()
        self.assertFalse(stale.exists())
        self.assertFalse(retired.exists())
        self.assertTrue(outside.exists(), "a path outside ShipKit's folders must never be removed")

    # uninstall -------------------------------------------------------------

    def test_uninstall_removes_only_shipkit(self) -> None:
        self.add_tools()
        files = self.add_user_files()
        self.run_installer()
        self.assert_untouched(files)
        self.run_installer("--uninstall")
        self.assert_untouched(files)
        self.assertEqual(self.all_files(), set(files))

    def test_uninstall_one_target_keeps_the_others(self) -> None:
        self.add_tools()
        self.run_installer()
        self.run_installer("--uninstall", "--target", "claude")
        self.assertFalse((self.home / ".claude/skills/kit-build").exists())
        self.assertTrue((self.home / ".agents/skills/kit-build/SKILL.md").exists())
        self.run_installer("--uninstall")
        self.assertEqual(self.all_files(), set())

    def test_uninstall_without_a_record_does_nothing(self) -> None:
        files = self.add_user_files()
        self.assertIn("Nothing to remove", self.run_installer("--uninstall"))
        self.assert_untouched(files)

    # damaged install record ------------------------------------------------

    def test_install_repairs_a_damaged_record(self) -> None:
        self.add_tools()
        files = self.add_user_files()
        self.run_installer()
        expected = self.recorded()
        for name, content in DAMAGED.items():
            with self.subTest(name):
                (self.home / MANIFEST).write_bytes(content)
                self.assertIn("damaged", self.run_installer("--target", "agents"))
                self.assertEqual(self.recorded(), expected, "other targets were forgotten")
        self.assert_untouched(files)

    def test_uninstall_works_with_a_damaged_record(self) -> None:
        self.add_tools()
        files = self.add_user_files()
        for name, content in DAMAGED.items():
            with self.subTest(name):
                self.run_installer()
                (self.home / MANIFEST).write_bytes(content)
                self.assertIn("damaged", self.run_installer("--uninstall"))
                self.assertEqual(self.all_files(), set(files))
        self.assert_untouched(files)

    def test_dry_run_leaves_a_damaged_record_alone(self) -> None:
        self.run_installer()
        for args in (["--dry-run"], ["--uninstall", "--dry-run"]):
            with self.subTest(args):
                (self.home / MANIFEST).write_bytes(DAMAGED["cut off"])
                self.run_installer(*args)
                self.assertEqual((self.home / MANIFEST).read_bytes(), DAMAGED["cut off"])


if __name__ == "__main__":
    unittest.main()
