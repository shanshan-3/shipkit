<div align="center">

# ShipKit

**A personal, multi-tool AI agent kit of skills, commands, subagents, and templates built around a 4-stage gated workflow.**

Works globally across **Antigravity**, **OpenCode**, **Claude Code**, **Codex CLI**, **Gemini CLI**, and any agent supporting Agent Skills.

[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-black.svg)](WORKFLOW.md)

[Workflow](#the-workflow) · [Commands](#commands--skills) · [Subagents](#subagents) · [Install Globally](#install-globally) · [Project Layout](#project-layout)

</div>

---

## What is ShipKit?

ShipKit combines gated agent lifecycle discipline with the pragmatic **4-stage AI workflow** from [shanshan.dev/workflow/](https://www.shanshan.dev/workflow/):

- **Skills wired to every stage** — Automatically loads your installed skills (spec/grilling, anti-slop UI, Figma MCP, Expo/RN, TDD, OWASP security, Core Web Vitals, SEO/AEO) when present, with complete standalone instructions when not.
- **Interview before writing** — Spec Planning and Design start with a live, one-decision-at-a-time interview. No documents written on guesses.
- **Real stage gates** — No production code before Gate 01 passes; no shipping while independent verification reports blockers.
- **Two explicit feedback loops** — **`polish UI`** (`Build & Iterate` → `Design`) and **`fix & refine`** (`Verify & Ship` → `Build & Iterate`).
- **Independent verification** — Dedicated fresh-context `kit-independent-verifier` and `kit-design-verifier` subagents check built code and never edit it.
- **Lite & Full modes** — Run lightweight sites in `lite` mode (`WORKFLOW.md` only) or full web/mobile/fullstack apps in `full` mode (all stages, tracks, and subagents).

---

## The Workflow

```mermaid
flowchart LR
    S1["01 Spec Planning<br/>Plan before coding"] --> S2["02 Design<br/>Shape the layout"]
    S2 --> S3["03 Build & Iterate<br/>Build & refine"]
    S3 -- "polish UI" --> S2
    S3 --> S4["04 Verify & Ship<br/>Test & publish"]
    S4 -- "fix & refine" --> S3
```

| # | Stage | Command | Produces | Gate |
|---|---|---|---|---|
| 01 | [Spec Planning](stages/01-spec-planning.md) | `/kit:spec` | `spec.md`, `architecture.md`, `tickets.md`, `DECISIONS.md` | User approves goal, users, scope, non-goals, acceptance criteria |
| 02 | [Design](stages/02-design.md) | `/kit:design` | `design-system.md`, `ux-spec.md` | User approves layout, 360/768/1280px responsiveness, loading/empty/error states, WCAG 2.2 AA |
| 03 | [Build & Iterate](stages/03-build-and-iterate.md) | `/kit:build` | Tested code in small diffs, `progress.md`, sprint logs | Typecheck, lint, tests pass; app runs cleanly |
| 04 | [Verify & Ship](stages/04-verify-and-ship.md) | `/kit:verify`, `/kit:ship` | `qa-report.md`, `design-qa.md`, `release-checklist.md`, `CHANGELOG.md` | Zero open blockers from independent verifiers; docs synced |

### Active Tracks

Turn tracks on per project in `.shipkit/state.json`:

- **Web** ([`tracks/web.md`](tracks/web.md)) — Responsive web, Core Web Vitals, accessibility, SEO/AEO, real-browser QA.
- **Mobile (Expo / RN)** ([`tracks/mobile-expo.md`](tracks/mobile-expo.md)) — Native HIG feel, Reanimated motion, gestures, safe areas, simulator QA.
- **Figma** ([`tracks/figma.md`](tracks/figma.md)) — Bidirectional Figma MCP design-to-code, variable libraries, Code Connect.
- **Backend & DB** ([`tracks/backend-db.md`](tracks/backend-db.md)) — API contracts, Postgres/Supabase migrations & RLS, OWASP security.

---

## Commands & Skills

| Command | Portable Skill | Purpose |
|---|---|---|
| `/kit:setup` | `kit-setup` | One-time project setup: mode (`full`/`lite`), project type, tracks, tracker (`local`/`github`), chat style (`focus`/`caveman`/`standard`) |
| `/kit:run` | `kit-run` | Run stages 01 → 04 in order, pausing at interviews and gates |
| `/kit:research` | `kit-research` | Background primary-source technical/API, competitor & UX discovery research (`kit-researcher`) |
| `/kit:spec` | `kit-spec` | Stage 01: Spec Planning |
| `/kit:design` | `kit-design` | Stage 02: Design |
| `/kit:build` | `kit-build` | Stage 03: Build & Iterate |
| `/kit:polish` | `kit-polish` | Feedback loop: `polish UI` (Stage 03 → Stage 02) |
| `/kit:verify` | `kit-verify` | Stage 04a: Independent Verification & QA (fresh context, report only) |
| `/kit:ship` | `kit-ship` | Stage 04b: Sync docs, release checklist, changelog, publish |
| `/kit:amend` | `kit-amend` | Log a scope/design change before coding and update affected docs |
| `/kit:sync` | `kit-sync` | Reconcile docs with what was built |
| `/kit:status` | `kit-status` | Current stage, gates, tracks, and blockers |
| `/kit:next` | `kit-next` | Exact next action required to pass the current gate |

---

## Subagents

Seven portable subagents in [`agents/`](agents/README.md):

- **`kit-researcher`** — Fresh-context background researcher blending primary-source technical/API investigation with competitor & UX discovery (parallelizable, docs only).
- **`kit-spec-writer`** — Stage 01 spec, architecture, and ticket writer (docs only).
- **`kit-design-engineer`** — Stage 02 design system / UX spec & `polish UI` specialist.
- **`kit-sprint-builder`** — Stage 03 focused vertical-slice builder with tests.
- **`kit-independent-verifier`** — Stage 04a fresh-context functional, code-review & OWASP security verifier (**report only**).
- **`kit-design-verifier`** — Stage 04a fresh-context desktop/mobile browser, a11y, Core Web Vitals & worst-case stress verifier (**report only**).
- **`kit-release-shipper`** — Stage 04b doc sync, changelog, and release engineer.

---

## Install Globally

Clone this repository and run the global installer (Python 3 standard library only, zero external dependencies):

### Windows (PowerShell)
```powershell
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python scripts/build.py
.\install.ps1              # or: python scripts/install.py --target all
```

### macOS / Linux
```bash
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python3 scripts/build.py
python3 scripts/install.py --target all
```

### What `scripts/install.py` installs

| Target | Installed Location | Tools Served |
|---|---|---|
| `agents` | `~/.agents/skills/kit-*` | Codex CLI, OpenCode, Antigravity, universal Agent Skills clients |
| `antigravity` | `~/.gemini/config/plugins/shipkit/` | Antigravity CLI / IDE (`plugin.json` + `rules/AGENTS.md` + `agents/`; `--target all` loads skills from `~/.agents/skills/` to avoid duplicates, while `--target antigravity` installs the standalone bundle with `skills/`) |
| `claude` | `~/.claude/commands/kit/` & `~/.claude/agents/kit-*.md` | Claude Code (auto-detected if `~/.claude` exists) |
| `opencode` | `~/.config/opencode/skills/kit-*` | OpenCode (optional; OpenCode also reads `~/.agents/skills/`) |

Useful installer flags:
```bash
python scripts/install.py --dry-run            # preview without modifying files
python scripts/install.py --target antigravity # install one specific target
python scripts/install.py --uninstall          # cleanly remove only ShipKit files
```

### Other install paths

- **Claude Code marketplace:** `claude plugin marketplace add shanshan-3/shipkit` → `claude plugin install kit@shipkit`
- **Gemini CLI extension:** `gemini extensions install https://github.com/shanshan-3/shipkit`
- **Agent Skills CLI:** `npx skills add shanshan-3/shipkit`

---

## Project Layout

Inside any project initialized with `/kit:setup`:

```text
your-project/
├── .shipkit/
│   └── state.json
├── progress.md
└── docs/
    ├── DECISIONS.md
    ├── CHANGELOG.md
    ├── 01-spec/        spec.md, architecture.md, tickets.md
    ├── 02-design/      design-system.md, ux-spec.md
    ├── 03-build/       sprint-logs/
    └── 04-verify/      qa-report.md, design-qa.md, release-checklist.md, screenshots/
```

---

## Repository Structure

| Path | Contents |
|---|---|
| [`WORKFLOW.md`](WORKFLOW.md) | Complete workflow in one file (Lite Mode) |
| [`stages/`](stages/README.md) | Detailed procedures and gates for Stages 01–04 |
| [`tracks/`](tracks/README.md) | Web, Mobile (Expo/RN), Figma, and Backend & DB tracks |
| [`agents/`](agents/README.md) | Seven portable subagents |
| [`guides/`](guides/SKILLS-MAP.md) | Skills map, communication styles, and model guidance |
| [`templates/`](templates/README.md) | Ready-to-use templates mirroring project `docs/` |
| [`scripts/`](scripts/build.py) | `build.py`, `check.py`, and `install.py` (Python stdlib only) |
| `skills/`, `commands/`, `dist/` | Generated multi-tool artifacts |

---

## License

[MIT](LICENSE) © 2026 Christian Orzales
