<div align="center">

# ShipKit

**A simple 4-stage workflow kit for AI coding agents: Plan, Design, Build, and Verify.**

Works globally with **Antigravity**, **OpenCode**, **Claude Code**, **Codex CLI**, and **Gemini CLI**.

[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-black.svg)](WORKFLOW.md)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Commands](#commands) · [Scenarios & Example Prompts](#scenarios--example-prompts) · [Modes & Tracks](#modes--tracks) · [Install Details](#install-details)

</div>

---

## Why ShipKit?

When you prompt an AI coding tool directly, it tends to jump straight into writing code, guess your requirements, skip mobile layouts and empty/error states, and grade its own work.

ShipKit fixes that by giving your AI agent a clear, repeatable process based on the 4-stage workflow at [shanshan.dev/workflow/](https://www.shanshan.dev/workflow/):

1. **Ask before writing.** In Spec and Design, the AI interviews you one question at a time instead of guessing.
2. **Pause at gates.** It will not write code before you approve the spec, and it will not ship while bugs remain.
3. **Built-in loops.** Need to clean up the UI mid-build? Run `/kit:polish`. Verification found a bug? Loop back to `/kit:build` and fix it.
4. **Fresh eyes for QA.** Separate verifier subagents check the finished code and UI without ever editing it.
5. **Works with your existing skills.** If you already have skills installed (TDD, Playwright, OWASP, Expo, Figma, anti-slop UI, etc.), ShipKit loads them automatically at the right stage. If you don't, every stage still works on its own.

---

## Quick Start

### 1. Install globally (once per machine)

**Windows (PowerShell):**
```powershell
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python scripts/build.py
.\install.ps1
```

**macOS / Linux:**
```bash
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python3 scripts/build.py
python3 scripts/install.py --target all
```

*(Requires Python 3.11+ only — no `npm` or third-party packages needed.)*

### 2. Start in any project

Open your coding agent inside a project folder and run:

```text
/kit:setup      # Answer 5 quick questions (mode, tracks, chat style)
/kit:run        # Run the whole workflow, pausing at interviews and approvals
```

Or run one step at a time whenever you want — for example `/kit:research` to investigate an API first, or `/kit:spec` to plan a new feature.

---

## How It Works

```mermaid
flowchart LR
    R["Optional: Research<br/>/kit:research"] -.-> S1
    S1["01 Spec Planning<br/>Plan before coding"] --> S2["02 Design<br/>Shape the layout"]
    S2 --> S3["03 Build & Iterate<br/>Build & refine"]
    S3 -- "polish UI (/kit:polish)" --> S2
    S3 --> S4["04 Verify & Ship<br/>Test & publish"]
    S4 -- "fix & refine" --> S3
```

### The 4 Stages

| Stage | Command | What happens | Stops for approval when... |
|---|---|---|---|
| **01 Spec Planning** | `/kit:spec` | Interviews you, clarifies goal, users, scope, non-goals, and splits work into small tickets. | You approve `spec.md` and the ticket list. |
| **02 Design** | `/kit:design` | Shapes layout, colors, typography, mobile/desktop breakpoints (`360px` / `768px` / `1280px`), and loading/empty/error states. | You approve `design-system.md` and `ux-spec.md`. |
| **03 Build & Iterate** | `/kit:build` | Builds one small ticket at a time with tests, real UI states, and clean diffs. | Typecheck, lint, tests, and local build all pass. |
| **04 Verify & Ship** | `/kit:verify`<br>`/kit:ship` | Fresh verifier agents test acceptance checks, desktop/mobile UI, speed, accessibility, and security. Once blockers hit `0`, `/kit:ship` syncs docs and prepares your release. | Zero blockers remain and you approve publishing. |

### The 2 Feedback Loops

- **`polish UI` (`/kit:polish`):** Jump from Build back to Design to tighten spacing, typography, copy, animations, or mobile layout without adding new features.
- **`fix & refine`:** If `/kit:verify` finds any blockers, ShipKit routes back to `/kit:build` with exact file/line evidence, fixes them, and re-verifies before shipping.

---

## Commands

### Main workflow

| Command | Skill name | What it does |
|---|---|---|
| `/kit:setup` | `kit-setup` | Sets up `.shipkit/state.json` and `docs/DECISIONS.md` in a project |
| `/kit:run` | `kit-run` | Runs Stages 01–04 in order, pausing at every interview and gate |
| `/kit:research` | `kit-research` | Sends background researcher agent(s) to check official docs, APIs, competitors, or UX patterns |
| `/kit:spec` | `kit-spec` | **Stage 01:** Interview → `spec.md`, `architecture.md`, `tickets.md` |
| `/kit:design` | `kit-design` | **Stage 02:** Interview → `design-system.md`, `ux-spec.md` |
| `/kit:build` | `kit-build` | **Stage 03:** Implement one ticket slice (or fix QA blockers) with tests |
| `/kit:polish` | `kit-polish` | **Loop:** Clean up UI spacing, states, copy, and motion without changing scope |
| `/kit:verify` | `kit-verify` | **Stage 04a:** Fresh-context functional + UI/browser QA (report only) |
| `/kit:ship` | `kit-ship` | **Stage 04b:** Sync docs, update `CHANGELOG.md` and `release-checklist.md`, prepare release |

### Everyday helpers

| Command | Skill name | What it does |
|---|---|---|
| `/kit:status` | `kit-status` | Shows where you are: current stage, gates, active tracks, and open blockers |
| `/kit:next` | `kit-next` | Tells you the exact missing item needed to pass the current gate |
| `/kit:amend` | `kit-amend` | Logs a scope or design change *before* coding and updates affected docs |
| `/kit:sync` | `kit-sync` | Brings your docs back in line with code after fast iteration |

*(In tools without slash commands, just ask the agent to use the skill name, e.g. `"Use kit-spec for this feature"`.)*

---

## Scenarios & Example Prompts

Copy and adapt these prompts for the situation you are in.

### Scenario 1: New fullstack web or mobile app (`full` mode)

You have an app idea with real users, a database, and multiple screens. You want research, a solid spec, a clean mobile/desktop design, small tested builds, and independent QA before launching.

```text
# 1. Initialize once (pick: full, web + backend, local tracker, focus/adhd/caveman)
/kit:setup

# 2. Optional: check APIs, limits, or competitors in the background first
/kit:research Compare Supabase RLS patterns and rate-limiting options for shareable links.

# 3. Stage 01 — Plan before coding (live interview -> spec.md, architecture.md, tickets.md)
/kit:spec Build a bookmark and code-snippet manager with shareable collections.

# 4. Stage 02 — Shape layout, tokens, 360/768/1280px views, and loading/empty/error states
/kit:design

# 5. Stage 03 — Build one ticket at a time (start a fresh chat per ticket to save tokens)
/kit:build T-01
/kit:build T-02

# 6. Loop — Polish spacing, states, copy, or mobile layout mid-build
/kit:polish Refine the collection cards, mobile navbar, and empty states.

# 7. Stage 04a — Fresh-context verification (functional, security, bloat, desktop/mobile UI)
/kit:verify

# 8. If /kit:verify reports blockers, fix them and verify again:
/kit:build Fix the blockers listed in docs/04-verify/qa-report.md and design-qa.md.
/kit:verify

# 9. Stage 04b — Sync docs, update CHANGELOG.md, review release checklist, publish
/kit:ship v1.0.0
```

---

### Scenario 2: Quick landing page or portfolio (`lite` mode)

You want a clean 1–5 page site without heavy architecture docs.

```text
# 1. Pick lite mode, web track, focus or caveman chat style
/kit:setup

# 2. Run the whole lifecycle in one guided flow (still pauses at every interview & gate)
/kit:run Build a personal portfolio site with projects, an about section, and a contact form.
```

---

### Scenario 3: Adding a feature to an existing repo (and changing scope mid-way)

You already have a working codebase and want to add a feature cleanly without breaking existing code or letting docs go stale.

```text
# 1. Plan the feature (reads existing code first so it won't ask what the repo already answers)
/kit:spec Add dark mode with system-preference detection and a header toggle.

# 2. Build the ticket slice
/kit:build T-01

# 3. Changed your mind mid-build? Log the change BEFORE coding it:
/kit:amend Also persist the chosen theme per logged-in user in the profile table.

# 4. Verify diff against spec, security, and UI states, then ship
/kit:verify
/kit:ship
```

---

### Scenario 4: Coming back to a project in a fresh chat

You closed your terminal yesterday (or cleared context between tickets) and want the AI to pick up cleanly without re-explaining everything.

```text
/kit:status     # Shows current stage, passed/pending gates, and any open blockers
/kit:next       # Tells you the exact missing item and single next command to run
/kit:sync       # Optional: updates docs if you made quick manual edits outside ShipKit
```

---

## Modes & Tracks

### Pick a mode during `/kit:setup`

| Mode | Best for | What changes |
|---|---|---|
| **`full`** *(default)* | Web apps, Expo/React Native apps, fullstack projects | Loads full stage guides, active stack tracks, `architecture.md`, and both functional + design verifiers. |
| **`lite`** | Landing pages, portfolios, quick prototypes | Runs the entire workflow from [`WORKFLOW.md`](WORKFLOW.md) alone with shorter interviews and fewer files. |

### Chat styles & lean coding

- **Chat style (`chatStyle` in `.shipkit/state.json`):** Pick one per project — `focus` *(light built-in default)*, `adhd` *(loads `i-have-adhd` for action-first numbered steps)*, `caveman` *(loads `caveman` for ultra-low-token terse replies)*, or `standard`. Written files in `docs/` are always complete and formal.
- **Lean code by default:** Stage 03 (`kit-build`) and Stage 04a (`kit-verify`) wire in `ponytail`, `ponytail-review`, and `ponytail-debt` (with a built-in YAGNI / stdlib-first fallback) to keep diffs small and surface `shortcut:` deferrals before shipping.

### Optional stack tracks

Turn on only what your project uses:

- **`web`** ([`tracks/web.md`](tracks/web.md)) — Responsive breakpoints, Core Web Vitals, accessibility, SEO/AEO, browser checks.
- **`mobile`** ([`tracks/mobile-expo.md`](tracks/mobile-expo.md)) — Expo / React Native HIG feel, Reanimated motion, gestures, safe areas.
- **`figma`** ([`tracks/figma.md`](tracks/figma.md)) — Figma MCP design-to-code, Figma Variables, Code Connect.
- **`backend`** ([`tracks/backend-db.md`](tracks/backend-db.md)) — API contracts, Postgres/Supabase migrations & RLS, OWASP security.

### Built-in subagents

ShipKit includes **7 role-specific subagents** in [`agents/`](agents/README.md):

- **`kit-researcher`** — Background researcher for primary docs, APIs, competitors, and unknowns.
- **`kit-spec-writer`** — Writes specs, architecture docs, and tickets (no production code).
- **`kit-design-engineer`** — Writes design systems/UX specs and runs `/kit:polish`.
- **`kit-sprint-builder`** — Builds one ticket slice at a time with tests.
- **`kit-independent-verifier`** — Checks acceptance criteria, code quality, security, and doc sync (**read-only**).
- **`kit-design-verifier`** — Tests desktop/mobile screens, UI states, contrast, and speed (**read-only**).
- **`kit-release-shipper`** — Syncs docs, updates changelog, and walks through the release checklist.

---

## What Files ShipKit Creates in Your Project

Folders are created only when a stage needs them:

```text
your-project/
├── .shipkit/
│   └── state.json          # Tracks current stage, gates, mode, and active tracks
├── progress.md             # Running log of completed tickets and checks
└── docs/
    ├── DECISIONS.md        # Append-only log of choices so the AI never asks twice
    ├── CHANGELOG.md
    ├── 01-spec/            # research-brief.md, competitors.md, spec.md, architecture.md, tickets.md
    ├── 02-design/          # design-system.md, ux-spec.md
    ├── 03-build/           # sprint-logs/
    └── 04-verify/          # qa-report.md, design-qa.md, release-checklist.md, screenshots/
```

---

## Install Details

`scripts/install.py` installs ShipKit globally without touching any of your other skills:

| Target | Where it installs | Used by |
|---|---|---|
| `agents` | `~/.agents/skills/kit-*` | Antigravity, OpenCode, Codex CLI, any Agent Skills client |
| `antigravity` | `~/.gemini/config/plugins/shipkit/` | Antigravity always-on rules + subagents (`--target all` avoids duplicate skills by reading them from `~/.agents/skills/`; `--target antigravity` installs a standalone copy with `skills/`) |
| `claude` | `~/.claude/commands/kit/` & `~/.claude/agents/` | Claude Code (installed automatically when `~/.claude` exists) |
| `opencode` | `~/.config/opencode/skills/kit-*` | Optional (OpenCode already reads `~/.agents/skills/`) |

Useful commands:
```bash
python scripts/install.py --dry-run            # Preview what will be installed
python scripts/install.py --target antigravity # Install one target only
python scripts/install.py --uninstall          # Cleanly remove only ShipKit files
```

### Other install methods
- **Claude Code marketplace:** `claude plugin marketplace add shanshan-3/shipkit` → `claude plugin install kit@shipkit`
- **Gemini CLI extension:** `gemini extensions install https://github.com/shanshan-3/shipkit`
- **Agent Skills CLI:** `npx skills add shanshan-3/shipkit`

---

## Editing ShipKit Itself

Source files live in [`WORKFLOW.md`](WORKFLOW.md), [`stages/`](stages/README.md), [`tracks/`](tracks/README.md), [`agents/`](agents/README.md), [`guides/`](guides/SKILLS-MAP.md), and [`templates/`](templates/README.md). After editing any source file, rebuild, check, and reinstall:

```bash
python scripts/build.py
python scripts/check.py
python scripts/install.py --target all
```

---

## License

[MIT](LICENSE) © 2026 Christian Orzales
