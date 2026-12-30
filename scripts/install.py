#!/usr/bin/env python3
"""Global multi-tool installer for ShipKit.

Installs ShipKit globally across coding tools on this machine without touching
any other installed skills or project docs.

Targets:
  - agents      -> ~/.agents/skills/kit-*             (universal Agent Skills: Codex, OpenCode, Antigravity, etc.)
  - antigravity -> ~/.gemini/config/plugins/shipkit/  (Antigravity native plugin: plugin.json + rules + skills + agents)
  - claude      -> ~/.claude/skills/kit-*, ~/.claude/commands/kit/ & ~/.claude/agents/kit-*.md
                   (Claude Code does not read ~/.agents/skills/; its skills are hidden from
                   the / menu so each step is listed once, as /kit:<cmd>)
  - opencode    -> ~/.config/opencode/commands/kit-*.md, plus an optional copy of the skills in
                   ~/.config/opencode/skills/kit-* (OpenCode already discovers ~/.agents/skills/)
  - all         -> agents + antigravity + detected claude + detected opencode commands (default)

Usage:
    python scripts/install.py --dry-run
    python scripts/install.py --target all
    python scripts/install.py --target antigravity
    python scripts/install.py --uninstall                  (every target)
    python scripts/install.py --target claude --uninstall  (one target)

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
MANIFEST_PATH = HOME / ".shipkit-install-manifest.json"
OPENCODE_DIR = HOME / ".config" / "opencode"


def ensure_built() -> None:
    required = ("skills", "dist/antigravity-plugin", "dist/claude-plugin", "dist/opencode")
    if not all((ROOT / rel).exists() for rel in required):
        raise SystemExit(
            "Generated files missing. Run `python scripts/build.py` first."
        )


def find_installed_paths() -> list[str]:
    """List ShipKit's own files found on disk, matched by exact name so other kit-* files are left alone."""
    ensure_built()
    claude, claude_src = HOME / ".claude", ROOT / "dist" / "claude-plugin"
    opencode_src = ROOT / "dist" / "opencode" / "commands"
    skills = [path.name for path in (ROOT / "skills").glob("kit-*")]
    candidates = [HOME / ".gemini" / "config" / "plugins" / "shipkit"]
    for base in (HOME / ".agents", claude, OPENCODE_DIR):
        candidates += [base / "skills" / name for name in skills]
    candidates += [claude / "commands" / "kit" / p.name for p in (claude_src / "commands").glob("*.md")]
    candidates += [claude / "agents" / f"kit-{p.name}" for p in (claude_src / "agents").glob("*.md")]
    candidates += [OPENCODE_DIR / "commands" / p.name for p in opencode_src.glob("kit-*.md")]
    return [str(path) for path in candidates if path.exists()]


def load_installed_paths() -> list[str]:
    """Read the install record. If it is damaged, rebuild the list from what is on disk."""
    if not MANIFEST_PATH.exists():
        return []
    try:
        paths = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))["installed_paths"]
        if isinstance(paths, list) and all(isinstance(raw, str) for raw in paths):
            return paths
    except (ValueError, KeyError, TypeError):  # not UTF-8, not JSON, or not the expected shape
        pass
    print(f"[warn] {MANIFEST_PATH} is damaged; looking for ShipKit's files on disk instead.")
    return find_installed_paths()


def save_manifest(paths: list[str], dry_run: bool) -> None:
    if dry_run:
        return
    data = {"kit": "shipkit", "installed_paths": sorted(set(paths))}
    # Replace the file in one step, so an interrupted run cannot leave a half-written record.
    tmp = MANIFEST_PATH.with_name(MANIFEST_PATH.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, MANIFEST_PATH)


def owner_target(path: Path) -> str | None:
    """Return the install target a manifest path belongs to, or None if ShipKit never writes there."""
    claude = HOME / ".claude"
    if path == HOME / ".gemini" / "config" / "plugins" / "shipkit":
        return "antigravity"
    if path.name.startswith("kit-"):
        if path.parent == HOME / ".agents" / "skills":
            return "agents"
        if path.parent in (OPENCODE_DIR / "skills", OPENCODE_DIR / "commands"):
            return "opencode"
        if path.parent in (claude / "skills", claude / "agents"):
            return "claude"
    if path.parent == claude / "commands" / "kit" and path.suffix == ".md":
        return "claude"
    return None


def remove_path(path: Path) -> bool:
    """Remove an installed file or directory. Return True if it is gone afterwards."""
    if path.is_dir():
        safe_remove_dir(path)
    else:
        try:
            path.unlink(missing_ok=True)
        except OSError:
            pass
    return not path.exists()


def merge_previous(previous: list[str], recorded: list[str], dry_run: bool) -> list[str]:
    """Carry forward paths of targets not installed in this run; remove retired paths of those that were."""
    current = set(recorded)
    installed_targets = {owner_target(Path(raw)) for raw in recorded}
    kept: list[str] = []
    for raw in previous:
        path = Path(raw)
        if raw in current or not path.exists():
            continue
        owner = owner_target(path)
        if owner is None or owner not in installed_targets:
            kept.append(raw)
            continue
        print(f"  [rm]   {path} (no longer part of ShipKit)")
        if not dry_run and not remove_path(path):
            print(f"  [warn] could not remove {path}; will retry next time")
            kept.append(raw)
    return recorded + kept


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
    print(f"Target: antigravity (~/.gemini/config/plugins/shipkit/, {mode})")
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
        print("Target: claude (skipped: ~/.claude not detected)")
        return
    print("Target: claude (~/.claude/skills/, ~/.claude/commands/kit/ & ~/.claude/agents/)")
    src = ROOT / "dist" / "claude-plugin"
    for skill_dir in sorted((src / "skills").glob("kit-*")):
        copy_dir(skill_dir, claude_dir / "skills" / skill_dir.name, dry_run, recorded)
    cmd_dest = claude_dir / "commands" / "kit"
    for cmd_file in sorted((src / "commands").glob("*.md")):
        copy_file(cmd_file, cmd_dest / cmd_file.name, dry_run, recorded)
    agent_dest = claude_dir / "agents"
    for agent_file in sorted((src / "agents").glob("*.md")):
        copy_file(agent_file, agent_dest / f"kit-{agent_file.name}", dry_run, recorded)


def install_opencode(
    dry_run: bool, recorded: list[str], explicit: bool, mirror_skills: bool
) -> None:
    if not explicit and not OPENCODE_DIR.exists():
        print("Target: opencode (skipped: ~/.config/opencode not detected)")
        return
    print("Target: opencode (~/.config/opencode/commands/)")
    for cmd_file in sorted((ROOT / "dist" / "opencode" / "commands").glob("kit-*.md")):
        copy_file(cmd_file, OPENCODE_DIR / "commands" / cmd_file.name, dry_run, recorded)
    if not mirror_skills:
        print("  Skills are loaded from ~/.agents/skills/ (--target opencode adds a separate copy)")
        return
    base = OPENCODE_DIR / "skills"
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


def uninstall(dry_run: bool, target: str = "all") -> int:
    if not MANIFEST_PATH.exists():
        print("No ShipKit install manifest found. Nothing to remove.")
        return 0
    selected: list[str] = []
    remaining: list[str] = []
    for raw in load_installed_paths():
        owner = owner_target(Path(raw))
        if owner is None:
            print(f"  [skip] {raw} (not a ShipKit install location)")
        elif target in ("all", owner):
            selected.append(raw)
        else:
            remaining.append(raw)
    selected.sort(key=lambda raw: len(Path(raw).parts), reverse=True)

    print(
        f"{'[DRY RUN] ' if dry_run else ''}Removing {len(selected)} ShipKit path(s) "
        f"(target: {target}):"
    )
    failed: list[str] = []
    for raw in selected:
        path = Path(raw)
        if not path.exists():
            continue
        print(f"  [rm] {path}")
        if not dry_run and not remove_path(path):
            failed.append(raw)
    if dry_run:
        print("Dry run complete. Nothing was removed.")
        return 0

    prune_empty_dir(HOME / ".claude" / "commands" / "kit")
    if remaining or failed:
        save_manifest(remaining + failed, dry_run)
    else:
        MANIFEST_PATH.unlink()
    if failed:
        print(f"Could not remove {len(failed)} path(s); run the uninstall again:", file=sys.stderr)
        for raw in failed:
            print(f"  - {raw}", file=sys.stderr)
        return 1
    print("Uninstall complete.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Install ShipKit globally across AI coding tools.")
    parser.add_argument(
        "--target",
        choices=["all", "agents", "antigravity", "claude", "opencode"],
        default="all",
        help="Target to install or uninstall (default: all)",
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

    # A path the console cannot show must not stop the installer halfway.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")

    if args.uninstall:
        return uninstall(args.dry_run, args.target)

    ensure_built()
    previous = load_installed_paths()
    recorded: list[str] = []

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
        explicit = args.target == "opencode"
        # Keep an existing copy of the skills up to date on later "all" installs.
        mirrored = any(Path(raw).parent == OPENCODE_DIR / "skills" for raw in previous)
        install_opencode(
            args.dry_run, recorded, explicit=explicit, mirror_skills=explicit or mirrored
        )

    save_manifest(merge_previous(previous, recorded, args.dry_run), args.dry_run)
    print(
        "\nDone."
        if not args.dry_run
        else "\nDry run complete. Re-run without --dry-run to install."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
