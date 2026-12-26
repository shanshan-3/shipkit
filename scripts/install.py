#!/usr/bin/env python3
"""Global multi-tool installer for ShipKit.

Installs ShipKit globally across coding tools on this machine without touching
any other installed skills or project docs.

Targets:
  - agents      -> ~/.agents/skills/kit-*             (universal Agent Skills: Codex, OpenCode, Antigravity, etc.)
  - antigravity -> ~/.gemini/config/plugins/shipkit/  (Antigravity native plugin: plugin.json + rules + skills + agents)
  - claude      -> ~/.claude/commands/kit/ & ~/.claude/agents/kit-*.md
  - opencode    -> ~/.config/opencode/skills/kit-*    (optional; OpenCode also discovers ~/.agents/skills/)
  - all         -> agents + antigravity + detected claude (default)

Usage:
    python scripts/install.py --dry-run
    python scripts/install.py --target all
    python scripts/install.py --target antigravity
    python scripts/install.py --uninstall

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
MANIFEST_PATH = HOME / ".shipkit-install-manifest.json"


def ensure_built() -> None:
    if not (ROOT / "skills").exists() or not (ROOT / "dist" / "antigravity-plugin").exists():
        raise SystemExit(
            "Generated files missing. Run `python scripts/build.py` first."
        )


def load_manifest() -> dict:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {"installed_paths": []}


def save_manifest(paths: list[str], dry_run: bool) -> None:
    if dry_run:
        return
    data = {"kit": "shipkit", "installed_paths": sorted(set(paths))}
    MANIFEST_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def copy_dir(src: Path, dest: Path, dry_run: bool, recorded: list[str]) -> None:
    print(f"  [dir]  {dest}")
    recorded.append(str(dest))
    if dry_run:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Sync in-place so live file watchers (e.g., Antigravity plugin watcher on Windows)
    # do not fail with PermissionError on rmtree.
    shutil.copytree(src, dest, dirs_exist_ok=True)
    expected = {p.relative_to(src) for p in src.rglob("*")}
    for existing in sorted(dest.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if existing.relative_to(dest) not in expected:
            try:
                if existing.is_dir():
                    existing.rmdir()
                else:
                    existing.unlink()
            except OSError:
                pass


def copy_file(src: Path, dest: Path, dry_run: bool, recorded: list[str]) -> None:
    print(f"  [file] {dest}")
    recorded.append(str(dest))
    if dry_run:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def install_agents(dry_run: bool, recorded: list[str]) -> None:
    print("Target: agents (~/.agents/skills/)")
    base = HOME / ".agents" / "skills"
    for skill_dir in sorted((ROOT / "skills").glob("kit-*")):
        copy_dir(skill_dir, base / skill_dir.name, dry_run, recorded)


def install_antigravity(
    dry_run: bool, recorded: list[str], include_skills: bool = True
) -> None:
    mode = "full plugin" if include_skills else "rules + agents (skills via ~/.agents/skills/)"
    print(f"Target: antigravity (~/.gemini/config/plugins/shipkit/ — {mode})")
    src = ROOT / "dist" / "antigravity-plugin"
    dest = HOME / ".gemini" / "config" / "plugins" / "shipkit"
    if include_skills:
        copy_dir(src, dest, dry_run, recorded)
        return

    recorded.append(str(dest))
    ignored: list[str] = []
    copy_file(src / "plugin.json", dest / "plugin.json", dry_run, ignored)
    copy_dir(src / "rules", dest / "rules", dry_run, ignored)
    copy_dir(src / "agents", dest / "agents", dry_run, ignored)

    dup_skills = dest / "skills"
    if dup_skills.exists():
        print(f"  [rm]   {dup_skills} (deduplicated; loaded from ~/.agents/skills/)")
        if not dry_run:
            safe_remove_dir(dup_skills)


def install_claude(dry_run: bool, recorded: list[str], explicit: bool) -> None:
    claude_dir = HOME / ".claude"
    if not explicit and not claude_dir.exists() and not (HOME / ".claude.json").exists():
        print("Target: claude (skipped — ~/.claude not detected)")
        return
    print("Target: claude (~/.claude/commands/kit/ & ~/.claude/agents/)")
    cmd_dest = claude_dir / "commands" / "kit"
    for cmd_file in sorted((ROOT / "commands").glob("*.md")):
        copy_file(cmd_file, cmd_dest / cmd_file.name, dry_run, recorded)
    agent_dest = claude_dir / "agents"
    for agent_file in sorted((ROOT / "agents").glob("*.md")):
        if agent_file.name == "README.md":
            continue
        copy_file(agent_file, agent_dest / f"kit-{agent_file.name}", dry_run, recorded)


def install_opencode(dry_run: bool, recorded: list[str], explicit: bool) -> None:
    oc_dir = HOME / ".config" / "opencode"
    if not explicit and not oc_dir.exists():
        print("Target: opencode (skipped — ~/.config/opencode not detected)")
        return
    if not explicit:
        print(
            "Target: opencode (detected — OpenCode already discovers ~/.agents/skills/; "
            "pass --target opencode to also mirror into ~/.config/opencode/skills/)"
        )
        return
    print("Target: opencode (~/.config/opencode/skills/)")
    base = oc_dir / "skills"
    for skill_dir in sorted((ROOT / "skills").glob("kit-*")):
        copy_dir(skill_dir, base / skill_dir.name, dry_run, recorded)


def safe_remove_dir(path: Path) -> None:
    """Remove directory contents deepest-first, tolerating transient Windows watcher locks."""
    for item in sorted(path.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        try:
            if item.is_dir():
                item.rmdir()
            else:
                item.unlink()
        except OSError:
            pass
    try:
        path.rmdir()
    except OSError:
        pass


def prune_empty_dir(path: Path) -> None:
    try:
        if path.exists() and path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    except OSError:
        pass


def uninstall(dry_run: bool) -> int:
    if not MANIFEST_PATH.exists():
        print("No ShipKit install manifest found. Nothing to remove.")
        return 0
    data = load_manifest()
    paths = sorted(
        set(data.get("installed_paths", [])),
        key=lambda raw: len(Path(raw).parts),
        reverse=True,
    )
    print(f"{'[DRY RUN] ' if dry_run else ''}Removing {len(paths)} ShipKit path(s):")
    for raw in paths:
        p = Path(raw)
        if not p.exists():
            continue
        print(f"  [rm] {p}")
        if not dry_run:
            if p.is_dir():
                safe_remove_dir(p)
            else:
                try:
                    p.unlink()
                except OSError:
                    pass
    if not dry_run:
        prune_empty_dir(HOME / ".claude" / "commands" / "kit")
        if MANIFEST_PATH.exists():
            MANIFEST_PATH.unlink()
    print("Uninstall complete.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Install ShipKit globally across AI coding tools.")
    parser.add_argument(
        "--target",
        choices=["all", "agents", "antigravity", "claude", "opencode"],
        default="all",
        help="Install target (default: all)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview install/uninstall actions without modifying files",
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Remove previously installed ShipKit files",
    )
    args = parser.parse_args()

    if args.uninstall:
        return uninstall(args.dry_run)

    ensure_built()
    if args.target == "all":
        recorded: list[str] = []
    else:
        manifest = load_manifest()
        recorded = list(manifest.get("installed_paths", []))

    if args.dry_run:
        print("[DRY RUN] No files will be modified.\n")

    if args.target in ("all", "agents"):
        install_agents(args.dry_run, recorded)
    if args.target in ("all", "antigravity"):
        install_antigravity(
            args.dry_run, recorded, include_skills=(args.target == "antigravity")
        )
    if args.target in ("all", "claude"):
        install_claude(args.dry_run, recorded, explicit=(args.target == "claude"))
    if args.target in ("all", "opencode"):
        install_opencode(args.dry_run, recorded, explicit=(args.target == "opencode"))

    save_manifest(recorded, args.dry_run)
    print(
        "\nDone."
        if not args.dry_run
        else "\nDry run complete. Re-run without --dry-run to install."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
