<div align="center">

# ShipKit

**A simple 4-step workflow that helps AI coding tools plan, design, build, and double-check your project before you launch.**

Works with **Antigravity**, **OpenCode**, **Claude Code**, **Codex CLI**, and **Gemini CLI**.

[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-black.svg)](WORKFLOW.md)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Commands](#commands) · [Scenarios & Example Prompts](#scenarios--example-prompts) · [Options & Helpers](#options--helpers) · [Install Details](#install-details)

</div>

---

## What is ShipKit?

Normally, if you ask an AI coding assistant to "build an app," it jumps straight into writing code. It guesses what you want, forgets how the app should look on a phone, skips error messages, and grades its own work.

ShipKit slows the AI down just enough to do things in the right order, based on the 4-step process at [shanshan.dev/workflow/](https://www.shanshan.dev/workflow/):

1. **It asks questions first.** Before writing any plan or design, the AI asks you one simple question at a time and suggests a default answer.
2. **It waits for your okay.** It will not write code until you approve the plan, and it will not publish while problems are still open.
3. **It expects polish and fixes.** If the screen looks rough while building, you can pause and polish it. If testing finds a bug, it loops back to fix it cleanly.
4. **It uses a fresh reviewer.** A separate AI helper checks the finished work like a second pair of eyes and writes a report without changing your code.
5. **It works with or without extra skills.** If you already have other AI skills installed (testing, security, mobile, Figma, design), ShipKit uses them automatically. If not, ShipKit works completely on its own.

---

## Quick Start

### Step 1: Install ShipKit once on your computer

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

*(Only requires Python 3.11 or newer — no extra packages to install.)*

### Step 2: Use it inside any project folder

Open your AI coding tool in your project folder and type:

```text
/kit:setup      # Answer 5 quick questions about your project
/kit:run        # Walk through all 4 steps, pausing for your approval at each one
```

You can also run a single step anytime — like `/kit:research` to look up facts first, or `/kit:spec` to plan a new feature.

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

### The 4 Steps

| Step | Command | What the AI does | Pauses for your okay when... |
|---|---|---|---|
| **1. Plan** | `/kit:spec` | Asks questions about your goal, users, what to include, and what to leave out, then breaks the work into small tasks. | You approve the written plan and task list. |
| **2. Design** | `/kit:design` | Plans the layout, colors, text sizes, how screens adapt from phone to laptop, and what users see when a screen is loading, empty, or hits an error. | You approve the design guide and screen plan. |
| **3. Build** | `/kit:build` | Builds one small task at a time, writes checks to prove it works, and keeps changes short and easy to review. | All checks pass and the app runs cleanly on your computer. |
| **4. Check & Launch** | `/kit:verify`<br>`/kit:ship` | A fresh AI reviewer checks the finished app on phone and desktop sizes for bugs, speed, readability, and security. Once nothing is blocking launch, `/kit:ship` updates your docs and prepares the release. | Zero major issues remain and you approve publishing. |

### The 2 Built-in Loops

- **Polish the look (`/kit:polish`):** Pause during building to improve spacing, wording, animations, or mobile layout — without adding new features.
- **Fix and re-check:** If `/kit:verify` finds any problems, ShipKit sends the exact list back to `/kit:build`, fixes them, and checks again before launch.

---

## Commands

### Main steps

| Command | Skill name | Plain-English meaning |
|---|---|---|
| `/kit:setup` | `kit-setup` | Sets up ShipKit in your project with 5 quick questions |
| `/kit:run` | `kit-run` | Walks through all 4 steps in order, stopping for your input and approval |
| `/kit:research` | `kit-research` | Sends a background helper to check official docs, competitors, or limits and cite every source |
| `/kit:spec` | `kit-spec` | **Step 1:** Interview you and write the project plan and task list |
| `/kit:design` | `kit-design` | **Step 2:** Interview you and plan colors, typography, mobile/desktop layout, and screen states |
| `/kit:build` | `kit-build` | **Step 3:** Build one task at a time (or fix issues found during testing) |
| `/kit:polish` | `kit-polish` | **Loop:** Clean up how the app looks and feels without changing what it does |
| `/kit:verify` | `kit-verify` | **Step 4a:** Have fresh AI reviewers inspect code, security, speed, and phone/desktop screens |
| `/kit:ship` | `kit-ship` | **Step 4b:** Update release notes, run the launch checklist, and ask before going live |

### Helpful shortcuts anytime

| Command | Skill name | Plain-English meaning |
|---|---|---|
| `/kit:status` | `kit-status` | Shows where your project stands, which approvals passed, and any open issues |
| `/kit:next` | `kit-next` | Tells you the exact next thing needed to move forward |
| `/kit:amend` | `kit-amend` | Records a change of mind *before* coding so your plan never falls behind |
| `/kit:sync` | `kit-sync` | Updates your project notes to match changes you already made in code |

*(If your AI tool does not use `/` commands, just say the skill name in plain English — for example, `"Use kit-spec to plan this feature"`.)*

---

## Scenarios & Example Prompts

Copy any of these prompts and swap in your own idea.

### Scenario 1: Building a new web or mobile app (`full` mode)

You have a full app idea with accounts, saved data, and multiple screens. You want research, a clear plan, clean phone/desktop design, small steps, and a thorough check before launching.

```text
# 1. Set up the project (choose: full mode, your stack, and your favorite chat style)
/kit:setup

# 2. Optional: look up options, limits, or competitors before planning
/kit:research Compare database security and link-sharing limits for our bookmark app.

# 3. Step 1 — Plan before coding
/kit:spec Build a bookmark and code-snippet manager where users can share collections.

# 4. Step 2 — Plan the look, phone/desktop layout, and loading/empty/error screens
/kit:design

# 5. Step 3 — Build one task at a time (starting a fresh chat per task saves tokens)
/kit:build T-01
/kit:build T-02

# 6. Polish the interface once you can see it on screen
/kit:polish Clean up the collection cards, mobile menu, and empty states.

# 7. Step 4a — Have fresh AI reviewers test the app and write a report
/kit:verify

# 8. If the report lists any blockers, fix them and check again:
/kit:build Fix the blockers listed in docs/04-verify/qa-report.md and design-qa.md.
/kit:verify

# 9. Step 4b — Update docs, review the launch checklist, and publish
/kit:ship v1.0.0
```

---

### Scenario 2: Building a simple portfolio or landing page (`lite` mode)

You want a clean 1–5 page website without extra technical paperwork.

```text
# 1. Choose lite mode and the web option
/kit:setup

# 2. Run the whole flow in one guided session (it still asks questions and waits for approval)
/kit:run Build a personal portfolio website with projects, an about page, and a contact form.
```

---

### Scenario 3: Adding a feature to an app you already have

You already have a working project and want to add something new — and then tweak your mind halfway through — without making a mess.

```text
# 1. Plan the new feature (the AI reads your existing code first so it won't ask obvious questions)
/kit:spec Add dark mode that matches the user's device and includes a toggle in the header.

# 2. Build the task
/kit:build T-01

# 3. Changed your mind mid-build? Record the update before coding it:
/kit:amend Also save the user's theme choice to their account so it stays across devices.

# 4. Check everything and ship
/kit:verify
/kit:ship
```

---

### Scenario 4: Coming back to your project tomorrow

You closed your laptop or started a brand-new chat and want the AI to pick up right where you left off.

```text
/kit:status     # Quick summary of where the project stands
/kit:next       # Exact next step to move forward
/kit:sync       # Optional: update your notes if you made quick edits by hand
```

---

## Options & Helpers

### Two sizes: `full` vs `lite`

| Mode | Best for | What it feels like |
|---|---|---|
| **`full`** *(default)* | Full web apps, iPhone/Android apps, apps with logins or databases | Full planning, separate design and technical notes, and two independent AI reviewers. |
| **`lite`** | Landing pages, portfolios, small experiments | Shorter interviews, fewer files, everything guided by [`WORKFLOW.md`](WORKFLOW.md). |

### Four chat styles (pick one during `/kit:setup`)

ShipKit lets you choose how the AI talks to you in chat — while always keeping saved project documents complete and well-written:

- **`focus`** *(default)* — Short answers, one question at a time, clear progress updates.
- **`adhd`** — Leads every reply with one concrete next step, numbered checklists, and realistic time estimates (uses `i-have-adhd` if installed).
- **`caveman`** — Ultra-short, zero-filler replies that save tokens while keeping every fact accurate (uses `caveman` if installed).
- **`standard`** — Normal, everyday writing.

### Optional focus areas ("tracks")

Turn on only the parts that match what you are building:

- **Web** ([`tracks/web.md`](tracks/web.md)) — Fast loading, readable and accessible layouts, search-friendly pages, real-browser testing.
- **Mobile** ([`tracks/mobile-expo.md`](tracks/mobile-expo.md)) — Native iPhone/Android feel, smooth touch gestures, screen-edge safety.
- **Figma** ([`tracks/figma.md`](tracks/figma.md)) — Keeps Figma designs and live code synced together.
- **Backend & Data** ([`tracks/backend-db.md`](tracks/backend-db.md)) — Safe database changes, privacy rules, and security checks.

### Lean code by default

During Build and Verify, ShipKit keeps code simple: it skips features nobody asked for, reuses what already exists instead of adding extra libraries, and flags any temporary shortcuts (`shortcut:`) before launch (using `ponytail` skills automatically if installed).

### 7 built-in AI helpers (subagents)

Each helper in [`agents/`](agents/README.md) has one clear job so they stay focused:

- **Researcher** (`kit-researcher`) — Checks official docs, competitors, and open questions in the background.
- **Spec Writer** (`kit-spec-writer`) — Writes the plan and task list without touching code.
- **Design Engineer** (`kit-design-engineer`) — Plans colors, layouts, and screen states, and runs UI polish passes.
- **Builder** (`kit-sprint-builder`) — Builds one task at a time with checks.
- **Code Reviewer** (`kit-independent-verifier`) — Checks that finished code matches the plan, stays simple, and is secure (**read-only**).
- **Design Reviewer** (`kit-design-verifier`) — Checks finished screens on phone, tablet, and desktop for glitches, contrast, and speed (**read-only**).
- **Release Helper** (`kit-release-shipper`) — Updates docs and changelog, and walks through the launch checklist.

---

## Files ShipKit Creates in Your Project

Folders appear only when you reach that step:

```text
your-project/
├── .shipkit/
│   └── state.json          # Remembers your current step, approvals, and settings
├── progress.md             # Simple log of what has been built so far
└── docs/
    ├── DECISIONS.md        # Running log of your choices so the AI never asks twice
    ├── CHANGELOG.md        # User-friendly release notes
    ├── 01-spec/            # Research notes, plan, technical notes, and task list
    ├── 02-design/          # Colors, fonts, layout rules, and screen states
    ├── 03-build/           # Build logs
    └── 04-verify/          # Review reports, screenshots, and launch checklist
```

---

## Install Details

The installer puts ShipKit in the shared folders your AI tools already read — without touching any of your other skills or project files:

| Target | Installed to | Used by |
|---|---|---|
| `agents` | `~/.agents/skills/kit-*` | Antigravity, OpenCode, Codex CLI, and other Agent Skills tools |
| `antigravity` | `~/.gemini/config/plugins/shipkit/` | Antigravity always-on rules and helpers (`--target all` avoids duplicate skills by reading them from `~/.agents/skills/`; `--target antigravity` installs a standalone copy with skills included) |
| `claude` | `~/.claude/commands/kit/` & `~/.claude/agents/` | Claude Code (added automatically if Claude Code is on your PC) |
| `opencode` | `~/.config/opencode/skills/kit-*` | Optional (OpenCode already reads `~/.agents/skills/`) |

Handy installer options:
```bash
python scripts/install.py --dry-run            # See what will be copied without changing anything
python scripts/install.py --target antigravity # Install for one tool only
python scripts/install.py --uninstall          # Cleanly remove only ShipKit files
```

### Other ways to install
- **Claude Code marketplace:** `claude plugin marketplace add shanshan-3/shipkit` → `claude plugin install kit@shipkit`
- **Gemini CLI extension:** `gemini extensions install https://github.com/shanshan-3/shipkit`
- **Agent Skills CLI:** `npx skills add shanshan-3/shipkit`

---

## Customizing ShipKit

All editable files live in [`WORKFLOW.md`](WORKFLOW.md), [`stages/`](stages/README.md), [`tracks/`](tracks/README.md), [`agents/`](agents/README.md), [`guides/`](guides/SKILLS-MAP.md), and [`templates/`](templates/README.md). If you edit any of them, run these three commands to rebuild, check, and update your computer:

```bash
python scripts/build.py
python scripts/check.py
python scripts/install.py --target all
```

---

## License

[MIT](LICENSE) © 2026 Christian Orzales
