#!/usr/bin/env python3
"""Validate ShipKit repository integrity.

Checks:
  1. Generated artifacts (skills/, commands/, dist/) are fresh.
  2. All JSON manifests parse cleanly.
  3. All SKILL.md and agent definition files have valid frontmatter (name, description),
     and every agent may load skills.
  4. All relative Markdown links resolve to existing files.
  5. No machine-specific local home paths or secrets leak into repository files.
  6. The kit version is the same in every manifest.

Standard library only.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
# Strict YAML parsers reject or cut short an unquoted value that contains ": " or " #".
NEEDS_QUOTES = re.compile(r"""^[\w-]+: +(?!["'\[{>|]).*(?:: | #)""", re.M)
BANNED_PATTERNS = [
    (re.compile(r"\bC:[\\/]+Users[\\/]", re.I), "Windows local user path"),
    (re.compile(r"/Users/[A-Za-z0-9._-]+/"), "macOS local user path"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "GitHub fine-grained access token"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key"),
    (
        re.compile(r"\bsk-(?:ant|proj|svcacct|admin)-[A-Za-z0-9_-]{20,}"),
        "API secret key",
    ),
    (re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"), "AWS access key ID"),
]


def check_freshness(errors: list[str]) -> None:
    res = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build.py"), "--check"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        errors.append(res.stderr.strip() or "build.py --check failed")


def check_json_manifests(errors: list[str]) -> None:
    manifests = [
        ROOT / "templates" / "root" / "state.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "marketplace.json",
        ROOT / "gemini-extension.json",
        ROOT / "dist" / "antigravity-plugin" / "plugin.json",
        ROOT / "dist" / "claude-plugin" / ".claude-plugin" / "plugin.json",
    ]
    for path in manifests:
        if not path.exists():
            errors.append(f"Missing JSON manifest: {path.relative_to(ROOT)}")
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")


def check_versions(errors: list[str]) -> None:
    """Plugin users only get an update when the version changes, so keep every manifest in step."""
    try:
        versions = {
            ".claude-plugin/plugin.json": json.loads(
                (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
            )["version"],
            ".claude-plugin/marketplace.json": json.loads(
                (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
            )["metadata"]["version"],
            "gemini-extension.json": json.loads(
                (ROOT / "gemini-extension.json").read_text(encoding="utf-8")
            )["version"],
        }
    except (OSError, KeyError, json.JSONDecodeError) as exc:
        errors.append(f"Could not read manifest versions: {exc!r}")
        return
    if len(set(versions.values())) != 1:
        found = ", ".join(f"{path} {version}" for path, version in versions.items())
        errors.append(f"Manifest versions differ: {found}")


def check_toml_commands(errors: list[str]) -> None:
    toml_files = sorted((ROOT / "commands" / "kit").glob("*.toml"))
    if not toml_files:
        errors.append("No Gemini CLI command TOML files found in commands/kit/.")
        return
    for path in toml_files:
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            errors.append(f"Invalid TOML in {path.relative_to(ROOT)}: {exc}")
            continue
        for key in ("description", "prompt"):
            if key not in data:
                errors.append(f"Missing '{key}' in {path.relative_to(ROOT)}")


def check_frontmatter(errors: list[str]) -> None:
    skill_files = sorted((ROOT / "skills").glob("kit-*/SKILL.md"))
    agent_files = [
        p for p in sorted((ROOT / "agents").glob("*.md")) if p.name != "README.md"
    ]
    files = skill_files + agent_files
    if not files:
        errors.append("No skill or agent markdown files found.")
        return
    for path in files:
        text = path.read_text(encoding="utf-8")
        m = FRONTMATTER.match(text)
        if not m:
            errors.append(f"Missing YAML frontmatter: {path.relative_to(ROOT)}")
            continue
        fm = m.group(1)
        for key in ("name:", "description:"):
            if key not in fm:
                errors.append(
                    f"Missing '{key}' in frontmatter: {path.relative_to(ROOT)}"
                )
        if NEEDS_QUOTES.search(fm):
            errors.append(
                f"Frontmatter value with ': ' or ' #' needs quotes: {path.relative_to(ROOT)}"
            )
        if path in agent_files and not re.search(r"^tools:.*\bSkill\b", fm, re.M):
            errors.append(
                f"Without 'Skill' in tools, this agent cannot load skills: {path.relative_to(ROOT)}"
            )
        if path in skill_files:
            desc_match = re.search(r'^description:\s*"(.*)"$', fm, re.M)
            if desc_match:
                desc = desc_match.group(1)
                if "<" in desc or ">" in desc:
                    errors.append(
                        f"Angle brackets in SKILL.md description: {path.relative_to(ROOT)}"
                    )
                if len(desc) > 1024:
                    errors.append(
                        f"SKILL.md description exceeds 1024 chars: {path.relative_to(ROOT)}"
                    )
            for ref in re.findall(r"`(references/[^`]+)`", text):
                if not (path.parent / ref).exists():
                    errors.append(
                        f"Missing bundled reference '{ref}' in {path.relative_to(ROOT)}"
                    )


def check_links(errors: list[str]) -> None:
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        # Strip fenced code blocks so template placeholders aren't checked as links
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for target in MD_LINK.findall(stripped):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part, _, _ = target.partition("#")
            if not path_part or "<" in path_part or ">" in path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken link in {md.relative_to(ROOT)}: {target}"
                )


def check_hygiene(errors: list[str]) -> None:
    skip_dirs = {".git", "__pycache__"}
    for path in ROOT.rglob("*"):
        if path.is_dir() or any(part in skip_dirs for part in path.parts):
            continue
        if path.name == "check.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for regex, label in BANNED_PATTERNS:
            if regex.search(text):
                errors.append(f"Banned {label} found in {path.relative_to(ROOT)}")


def main() -> int:
    errors: list[str] = []
    check_freshness(errors)
    check_json_manifests(errors)
    check_versions(errors)
    check_toml_commands(errors)
    check_frontmatter(errors)
    check_links(errors)
    check_hygiene(errors)

    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("All ShipKit integrity checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
