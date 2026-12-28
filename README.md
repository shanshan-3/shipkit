# ShipKit

A 4-step workflow kit that keeps AI coding assistants focused — from planning and design to clean builds and fresh-eyes verification.

---

## Why I built this

Left on their own, AI coding tools love to jump straight into code. They guess what you meant, skip phone layouts and error screens, add features nobody asked for, and happily approve their own work.

ShipKit puts a calm, repeatable routine in front of your coding agent:

- **Plan before touching code.** The AI interviews you one question at a time and waits for your go-ahead.
- **Design for real people.** Every screen accounts for phones, tablets, desktops, and loading/empty/error states before building.
- **Build in small, lean steps.** One task at a time, kept simple and easy for a human to review.
- **Verify with fresh eyes.** Separate read-only AI reviewers inspect the finished work and write a clear report without editing your files.
- **Use your own skills — or none at all.** ShipKit works completely standalone with zero extra skills installed, and automatically picks up any skills you already have.

---

## The 4-Step Loop

```mermaid
flowchart LR
    R["Optional: /kit:research"] -.-> S1
    S1["01 Plan<br/>/kit:spec"] --> S2["02 Design<br/>/kit:design"]
    S2 --> S3["03 Build<br/>/kit:build"]
    S3 -- "polish UI (/kit:polish)" --> S2
    S3 --> S4["04 Verify & Ship<br/>/kit:verify -> /kit:ship"]
    S4 -- "fix & refine" --> S3
```

### `01` Plan before coding (`/kit:spec`)
Figure out the goal, who will use it, what matters for v1, and what to leave out. The AI reads your existing codebase first (if you have one), asks one question at a time, writes the plan and task list, and **stops until you approve**.

*(Need to check official docs, API limits, or competitors first? Run `/kit:research` to send a background researcher that cites every source and lists unknowns honestly.)*

### `02` Shape the layout (`/kit:design`)
Decide the look, colors, text sizes, phone-to-desktop behavior, and what users see when a screen is loading, empty, or hits an error. Stops for your approval before feature UI code is written.

### `03` Build & iterate (`/kit:build`)
Implement one small task at a time with automated checks and lean code (no speculative extras). Whenever the interface feels rough on screen, jump into the **`polish UI` loop (`/kit:polish`)** to tighten spacing, copy, states, or animations without changing scope.

### `04` Verify & ship (`/kit:verify`, then `/kit:ship`)
Two fresh-context reviewers — one for code/security/bloat and one for real-browser desktop/mobile UI — inspect what was built and write a report. If anything blocks launch, the **`fix & refine` loop** routes back to `/kit:build` until blockers hit zero. Once clean, `/kit:ship` syncs your docs, updates your changelog, walks through the launch checklist, and waits for your approval before publishing.

---

## Get Started in 2 Minutes

### 1. Install globally (once per machine)

Only Python 3.11+ is required — no `npm` or third-party dependencies.

```powershell
# Windows (PowerShell)
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python scripts/build.py
.\install.ps1
```

```bash
# macOS / Linux
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python3 scripts/build.py
python3 scripts/install.py --target all
```

<details>
<summary>Other install options (Claude Code, Gemini CLI, npx skills, uninstall)</summary>

- **Claude Code marketplace:** `claude plugin marketplace add shanshan-3/shipkit` then `claude plugin install kit@shipkit`
- **Gemini CLI extension:** `gemini extensions install https://github.com/shanshan-3/shipkit`
- **Agent Skills CLI:** `npx skills add shanshan-3/shipkit`
- **Preview install without changing files:** `python scripts/install.py --dry-run`
- **Install one target only:** `python scripts/install.py --target antigravity` *(or `agents`, `claude`, `opencode`)*
- **Cleanly remove ShipKit:** `python scripts/install.py --uninstall` *(add `--target claude` to remove it from one tool only)*

</details>

### 2. Initialize any project

Open your AI coding tool inside a project folder and type:

```text
/kit:setup
```

Answer 5 short questions (size, project type, stack focus, task tracking, and chat style). ShipKit creates `.shipkit/state.json` and `docs/DECISIONS.md` without touching your existing code.

---

## Playbooks & Example Prompts

Pick the scenario closest to what you're doing and adapt the prompts.

### Playbook A — Building a new web or mobile app (`full` mode)

```text
# 1. Initialize once (pick: full mode, your stack tracks, and chat style)
/kit:setup

# 2. Optional: research docs, limits, or competitors in the background first
/kit:research Compare database security and link-sharing limits for our bookmark app.

# 3. Step 01 — Interview + plan + task list
/kit:spec Build a bookmark and code-snippet manager where users can share collections.

# 4. Step 02 — Colors, typography, phone/desktop layout, and loading/empty/error states
/kit:design

# 5. Step 03 — Build one task at a time (start a fresh chat per task to keep context light)
/kit:build T-01
/kit:build T-02

# 6. Polish the interface once you can see it running
/kit:polish Clean up the collection cards, mobile menu, and empty states.

# 7. Step 04a — Fresh-eyes code, security, and browser/UI check (report only)
/kit:verify

# 8. If blockers are found, fix them and verify again:
/kit:build Fix the blockers listed in docs/04-verify/qa-report.md and design-qa.md.
/kit:verify

# 9. Step 04b — Sync docs, update changelog, review launch checklist, and publish
/kit:ship v1.0.0
```

### Playbook B — Quick portfolio or landing page (`lite` mode)

```text
# 1. Choose lite mode and the web track
/kit:setup

# 2. Walk through everything in one guided flow (still pauses at every interview & approval)
/kit:run Build a personal portfolio site with projects, an about page, and a contact form.
```

### Playbook C — Adding a feature to an existing project (already in progress)

```text
# 1. Initialize without disturbing your existing code
/kit:setup

# 2. Feed in your existing notes or idea — the AI inspects your repo before asking questions
/kit:spec Add dark mode matching the user's device with a header toggle.

# 3. Plan how it looks (or ask to waive this step if nothing visual changes)
/kit:design

# 4. Build the task
/kit:build T-01

# 5. Changed your mind mid-way? Log the change BEFORE coding it:
/kit:amend Also save the theme choice to the user's profile so it stays synced across devices.

# 6. Build the ticket that change added (verify stays locked until you do)
/kit:build

# 7. Verify and release
/kit:verify
/kit:ship
```

### Playbook D — Picking up where you left off in a fresh chat

```text
/kit:status     # Quick summary of current step, approvals, and open blockers
/kit:next       # Exact missing item and single next command to run
/kit:sync       # Bring docs back in line if you made quick edits outside ShipKit
```

---

## Commands

If your tool doesn't support `/kit:*` slash commands, just name the skill directly (for example, `"Use kit-spec for this feature"`).

### Main steps

| Command | Skill | Purpose |
|---|---|---|
| `/kit:setup` | `kit-setup` | Sets up ShipKit in your project with 5 quick questions |
| `/kit:run` | `kit-run` | Walks through all 4 steps in order, stopping for your input and approval |
| `/kit:research` | `kit-research` | Sends a background helper to check official docs, competitors, or limits with cited sources |
| `/kit:spec` | `kit-spec` | **Step 01:** Interviews you and writes the plan, technical notes, and task list |
| `/kit:design` | `kit-design` | **Step 02:** Plans colors, typography, phone/desktop layout, and loading/empty/error states |
| `/kit:build` | `kit-build` | **Step 03:** Builds one task at a time (or fixes issues found during testing) |
| `/kit:polish` | `kit-polish` | **Loop:** Cleans up spacing, states, copy, and animations without changing what the app does |
| `/kit:verify` | `kit-verify` | **Step 04a:** Fresh AI reviewers inspect code, security, speed, and phone/desktop screens (report only) |
| `/kit:ship` | `kit-ship` | **Step 04b:** Syncs docs, updates release notes and launch checklist, and asks before publishing |

### Helpful shortcuts anytime

| Command | Skill | Purpose |
|---|---|---|
| `/kit:status` | `kit-status` | Shows where your project stands, which approvals passed, and any open issues |
| `/kit:next` | `kit-next` | Tells you the exact next thing needed to move forward |
| `/kit:amend` | `kit-amend` | Records a change of mind *before* coding so your plan stays accurate |
| `/kit:sync` | `kit-sync` | Updates your project notes to match changes you already made in code |

---

## Customizing How ShipKit Feels

- **Two sizes (`full` vs `lite`):** Use `full` (default) for real apps with multiple screens, data, and two independent verifiers. Use `lite` for simple 1–5 page sites, with shorter interviews, fewer documents, and one verifier.
- **Four chat styles (pick one per project):**
  - `focus` *(default)* — Short answers, one question at a time, clear progress markers.
  - `adhd` — Leads every turn with one concrete next action, numbered steps, and realistic time estimates (loads `i-have-adhd` if installed).
  - `caveman` — Ultra-short, zero-filler replies that cut output tokens while keeping every technical fact intact (loads `caveman` if installed).
  - `standard` — Normal prose.
  - *(Saved docs under `docs/` are always complete and clearly written, regardless of chat style.)*
- **Four optional tracks:** Turn on only what matches your build — [Web](tracks/web.md), [Mobile (Expo / RN)](tracks/mobile-expo.md), [Figma](tracks/figma.md), and [Backend & Data](tracks/backend-db.md).
- **Lean code by default:** Build and Verify keep changes small, reuse existing code before adding packages, and surface any temporary `shortcut:` deferrals before shipping (uses `ponytail` skills if installed, with a built-in fallback).
- **Light on tokens:** Each command reads only the files it needs and loads at most 3 of your installed skills. For the lowest use, start a fresh chat per task and pick a cheaper model for `/kit:status`, `/kit:sync`, and `/kit:ship` (see [models guide](guides/MODELS.md)).
- **7 specialized helpers:** Dedicated role prompts in [`agents/`](agents/README.md) (`kit-researcher`, `kit-spec-writer`, `kit-design-engineer`, `kit-sprint-builder`, read-only `kit-independent-verifier`, read-only `kit-design-verifier`, and `kit-release-shipper`).

---

## Under the Hood

<details>
<summary>Files ShipKit creates inside your project</summary>

Folders appear only when you reach that step:

```text
your-project/
├── .shipkit/state.json     # Current step, approvals, mode, tracks, chat style
├── progress.md             # Running log of completed tasks and checks
└── docs/
    ├── DECISIONS.md        # Append-only log of choices so the AI never asks twice
    ├── CHANGELOG.md        # Release notes
    ├── 01-spec/            # Research notes, plan, technical notes, task list
    ├── 02-design/          # Colors, fonts, layout rules, screen states
    ├── 03-build/           # Build logs
    └── 04-verify/          # Review reports, screenshots, launch checklist
```

</details>

<details>
<summary>Where the global installer places files</summary>

`scripts/install.py` tracks everything it installs in `~/.shipkit-install-manifest.json` and never touches your other skills:

| Target | Location | Purpose |
|---|---|---|
| `agents` | `~/.agents/skills/kit-*` | All 13 skills (shared globally by Antigravity, OpenCode, Codex, and other Agent Skills tools) |
| `antigravity` | `~/.gemini/config/plugins/shipkit/` | Always-on Antigravity rules + helpers (`--target all` avoids duplicate skills by reading them from `~/.agents/skills/`; `--target antigravity` installs a standalone bundle with skills) |
| `claude` | `~/.claude/skills/kit-*`, `~/.claude/commands/kit/` & `~/.claude/agents/` | Claude Code skills, slash commands, and subagents (auto-installed if `~/.claude` exists) |
| `opencode` | `~/.config/opencode/skills/kit-*` | Optional mirror (OpenCode already discovers `~/.agents/skills/`) |

</details>

<details>
<summary>Editing or forking ShipKit</summary>

Edit the source files in [`WORKFLOW.md`](WORKFLOW.md), [`stages/`](stages/README.md), [`tracks/`](tracks/README.md), [`agents/`](agents/README.md), [`guides/`](guides/SKILLS-MAP.md), or [`templates/`](templates/README.md), then regenerate and verify:

```bash
python scripts/build.py
python scripts/check.py
python scripts/install.py --target all
```

</details>

---

[MIT License](LICENSE) © 2026 Christian Orzales
