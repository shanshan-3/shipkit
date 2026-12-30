# ShipKit

ShipKit makes your AI coding assistant work in 4 clear steps: **plan, design, build, then check and publish**. It stops and asks for your OK before moving on.

You describe what you want in plain words. You don't need to know how to write a plan or a design document; the AI asks you questions and writes them for you.

**New here?** Go to [Get started](#get-started), then try [your first project](#your-first-project).

---

## Why I built this

Left on their own, AI coding tools love to jump straight into code. They guess what you meant, forget phone layouts and error screens, add features nobody asked for, and approve their own work.

ShipKit gives the AI a routine to follow:

- **It plans before it codes.** It asks you one question at a time and waits for your approval.
- **It designs for real people.** Phones, tablets, computers, and loading, empty, and error screens are planned before building.
- **It builds in small steps.** One task at a time, so you can follow what changed.
- **It checks with fresh eyes.** A separate AI helper that didn't write the code reviews it and reports problems.
- **It works on its own.** You don't need any extra skills. If you already have some, ShipKit can use them.

---

## How it works

```mermaid
flowchart LR
    S1["Step 1: Plan<br/>/kit:spec"] --> S2["Step 2: Design<br/>/kit:design"]
    S2 --> S3["Step 3: Build<br/>/kit:build"]
    S3 --> S4["Step 4: Check and publish<br/>/kit:verify, then /kit:ship"]
    S3 -- "looks rough? /kit:polish" --> S3
    S4 -- "problems found? fix them" --> S3
```

| Step | What the AI does | What you do |
|---|---|---|
| **1. Plan** (`/kit:spec`) | Asks about your idea, then writes the plan and a task list | Answer the questions and approve the plan |
| **2. Design** (`/kit:design`) | Plans the colors, text, layout, and what each screen shows while loading, when empty, or after an error | Approve the design |
| **3. Build** (`/kit:build`) | Builds one task at a time and tests it | Look at the result, and use `/kit:polish` if something looks rough |
| **4. Check and publish** (`/kit:verify`, `/kit:ship`) | Reviews the code, security, and screens, then prepares the release | Decide what to do about any problems, and approve publishing |

Nothing is published until you say yes.

---

## Get started

### What you need

| You need | How to check |
|---|---|
| An AI coding tool, such as Claude Code, Antigravity, OpenCode, or Codex | You can open it and chat with it |
| [Git](https://git-scm.com/downloads) | Type `git --version` in a terminal |
| [Python 3.11 or newer](https://www.python.org/downloads/) | Type `python --version` in a terminal (`python3 --version` on macOS or Linux) |

A **terminal** is the app where you type commands: PowerShell on Windows, Terminal on macOS and Linux.

### 1. Install ShipKit (once per computer)

Type these in your **terminal**, one line at a time.

**Windows**

```powershell
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python scripts/install.py
```

**macOS or Linux**

```bash
git clone https://github.com/shanshan-3/shipkit.git
cd shipkit
python3 scripts/install.py
```

The installer adds ShipKit to the tools it supports and leaves your other skills alone. When it finishes, **close your AI tool and open it again** so it finds ShipKit.

> **Using Gemini CLI?** Google replaced it with Antigravity CLI in June 2026 for free and Google One users, so use Antigravity if that's you. If Gemini CLI still works for you, install the extension instead: `gemini extensions install https://github.com/shanshan-3/shipkit`

### 2. Set up your project (once per project)

Open your project folder in your AI tool. An empty folder is fine. Then type the setup command in the **AI chat**, not in the terminal. Each tool writes it a little differently:

| Your tool | Type this |
|---|---|
| Claude Code, Gemini CLI | `/kit:setup` |
| Antigravity, OpenCode | `/kit-setup` |
| Codex | `$kit-setup` |
| Any other tool | `Use kit-setup` |

This works for every command, so `/kit:spec` becomes `/kit-spec` in Antigravity. **The rest of this page uses the Claude Code form.**

The AI asks 5 short questions. Not sure about an answer? Pick the recommended one. Setup adds a few ShipKit files and doesn't change your existing code. It may add lines to `.gitignore` so files with passwords or keys stay out of Git.

---

## Your first project

Start with something small, like a personal website. Type these in the AI chat, **one at a time**, and wait for each to finish:

| # | Type this | What happens |
|---|---|---|
| 1 | `/kit:setup` | Choose `lite` when it asks for the size |
| 2 | `/kit:run Build a personal website with my projects, an about page, and a contact form.` | The AI takes you through all 4 steps, stopping for your answers and approval |

If you get lost, type `/kit:next`. It tells you exactly what to do next.

---

## More examples

Change the words after each command to match your own project.

### Build a full web or mobile app

| # | Type this | What happens |
|---|---|---|
| 1 | `/kit:setup` | Choose `full` when it asks for the size |
| 2 | `/kit:spec Build a bookmark manager where users can share collections.` | Asks questions, then writes the plan and task list |
| 3 | `/kit:design` | Plans how every screen looks |
| 4 | `/kit:build T-01` | Builds the first task. Repeat with `T-02`, `T-03`, and so on |
| 5 | `/kit:polish Clean up the cards and the mobile menu.` | Optional: improves how it looks |
| 6 | `/kit:verify` | Checks everything and writes a report |
| 7 | `/kit:build Fix the blockers in the report.` | Only if problems were found. Then run `/kit:verify` again |
| 8 | `/kit:ship v1.0.0` | Prepares the release and asks before publishing |

**Tip:** start a new chat for each task. It keeps the AI focused and uses fewer tokens.

### Add a feature to a project you already have

| # | Type this | What happens |
|---|---|---|
| 1 | `/kit:setup` | Adds ShipKit without changing your code |
| 2 | `/kit:spec Add dark mode with a switch in the header.` | Reads your project first, then asks questions |
| 3 | `/kit:design` | Plans how it looks. If nothing visual changes, ask to skip this step |
| 4 | `/kit:build T-01` | Builds the task |
| 5 | `/kit:verify`, then `/kit:ship` | Checks it, then publishes with your OK |

**Changed your mind halfway?** Tell ShipKit before it codes: `/kit:amend Also save the theme to the user's profile.` Then run `/kit:build` again.

### Come back to a project later

| Type this | What happens |
|---|---|
| `/kit:status` | Shows where the project stands |
| `/kit:next` | Tells you the next thing to do |
| `/kit:sync` | Updates the project documents if you changed code without ShipKit |

---

## All commands

### Main steps

| Command | Skill name | What it does |
|---|---|---|
| `/kit:setup` | `kit-setup` | Sets up ShipKit in your project with 5 short questions |
| `/kit:run` | `kit-run` | Goes through all 4 steps in order, stopping for your answers and approval |
| `/kit:research` | `kit-research` | Optional, before planning: looks up official docs, competitors, or limits, and lists its sources |
| `/kit:spec` | `kit-spec` | **Step 1:** Asks about your idea and writes the plan and task list |
| `/kit:design` | `kit-design` | **Step 2:** Plans colors, text, layout, and every screen state |
| `/kit:build` | `kit-build` | **Step 3:** Builds one task at a time, or fixes problems found by the check |
| `/kit:polish` | `kit-polish` | Improves how the app looks and feels without changing what it does |
| `/kit:verify` | `kit-verify` | **Step 4, check:** Reviews code, security, and screens. It reports problems but doesn't fix them |
| `/kit:ship` | `kit-ship` | **Step 4, publish:** Updates the documents, goes through the launch checklist, and asks before publishing |

### Use these anytime

| Command | Skill name | What it does |
|---|---|---|
| `/kit:next` | `kit-next` | Tells you the next thing to do |
| `/kit:status` | `kit-status` | Shows the current step, your approvals, and open problems |
| `/kit:amend` | `kit-amend` | Records a change of plan before it gets coded |
| `/kit:sync` | `kit-sync` | Updates the project documents to match the code |

---

## Words you may see

| Word | What it means |
|---|---|
| **Spec** | The plan: what you're building, for whom, and what's left out |
| **Ticket** | One small task from the plan, such as `T-01` |
| **Gate** | A stop at the end of a step. The AI can't go on until the step is done, and you approve the plan, the design, and publishing yourself |
| **Blocker** | A serious problem to fix before publishing |
| **Waive** | To skip a check or a problem on purpose. Only you can decide this |
| **Commit** | A saved point in your project's history. ShipKit saves each finished task on your computer and doesn't upload it without your OK |
| **Skill** | A set of instructions that teaches an AI tool how to do something. ShipKit is made of 13 skills |
| **Tokens** | The units AI tools use to measure usage. Fewer tokens means lower cost |

---

## Choose your settings

You pick these during `/kit:setup`. To change them later, run it again; your progress is kept.

**Project size**

| Size | Best for |
|---|---|
| `lite` | Simple websites with 1–5 pages. Fewer questions, fewer documents, one reviewer |
| `full` | Real apps with accounts, data, or many screens. More planning, and two reviewers if it has screens |

**Chat style** — how the AI talks to you

| Style | What it's like |
|---|---|
| `focus` *(recommended)* | Short answers, one question at a time |
| `adhd` | Starts with one clear action, then numbered steps and time estimates |
| `caveman` | Very short replies that use fewer tokens. Works best with the `caveman` skill installed |
| `standard` | Normal writing |

**Project type extras** — turn on only what you use: [Web](tracks/web.md), [Mobile](tracks/mobile-expo.md), [Figma](tracks/figma.md), or [Backend and data](tracks/backend-db.md).

---

## Common problems

| Problem | Try this |
|---|---|
| `python` is not found | On macOS or Linux, use `python3`. On Windows, install Python again and tick **Add python.exe to PATH** |
| `git` is not found | Install [Git](https://git-scm.com/downloads), then open a new terminal |
| `/kit:setup` does nothing | Check [how your tool writes it](#2-set-up-your-project-once-per-project), then close and reopen the tool. If it still doesn't work, type `Use kit-setup` |
| The AI refuses to go to the next step | An earlier step isn't finished. Type `/kit:next` to see what's missing |
| You want the newest version | In the `shipkit` folder, run `git pull`, then run the install command again |
| You want to remove ShipKit | In the `shipkit` folder, run `python scripts/install.py --uninstall` |

Still stuck? [Open an issue](https://github.com/shanshan-3/shipkit/issues) and say which AI tool you use and what you typed.

---

## For advanced users

You don't need this part to use ShipKit.

<details>
<summary>Other ways to install</summary>

Use one method per tool, so ShipKit isn't installed twice.

- **Claude Code plugin:** `claude plugin marketplace add shanshan-3/shipkit`, then `claude plugin install kit@shipkit`
- **Agent Skills CLI:** `npx skills add shanshan-3/shipkit`
- **See what would be installed, without changing anything:** `python scripts/install.py --dry-run`
- **Install for one tool only:** `python scripts/install.py --target claude` *(or `agents`, `antigravity`, `opencode`)*
- **Remove from one tool only:** `python scripts/install.py --uninstall --target claude`
- **PowerShell shortcut (Windows):** `.\install.ps1` runs the same installer, with `-Target`, `-DryRun`, or `-Uninstall`

</details>

<details>
<summary>Files ShipKit creates in your project</summary>

Folders appear only when you reach that step:

```text
your-project/
├── .shipkit/state.json     # Current step, approvals, and settings
├── progress.md             # Log of finished tasks and checks
├── builds/                 # Mobile apps: your dev and full app files (not saved in Git)
└── docs/
    ├── DECISIONS.md        # Your decisions, so the AI doesn't ask twice
    ├── CHANGELOG.md        # Release notes
    ├── archive/            # Plans and reports from finished releases
    ├── 01-spec/            # Research, plan, technical notes, task list
    ├── 02-design/          # Colors, fonts, layout rules, screen states
    ├── 03-build/           # Build logs
    └── 04-verify/          # Review reports, screenshots, launch checklist
```

</details>

<details>
<summary>Where the installer puts files on your computer</summary>

`scripts/install.py` lists everything it installs in `~/.shipkit-install-manifest.json` and never touches your other skills:

| Target | Location | Purpose |
|---|---|---|
| `agents` | `~/.agents/skills/kit-*` | All 13 skills (shared by Antigravity, OpenCode, Codex, and other Agent Skills tools) |
| `antigravity` | `~/.gemini/config/plugins/shipkit/` | Always-on Antigravity rules and helpers (`--target all` avoids duplicate skills by reading them from `~/.agents/skills/`; `--target antigravity` installs a standalone bundle with skills) |
| `claude` | `~/.claude/skills/kit-*`, `~/.claude/commands/kit/`, and `~/.claude/agents/` | Claude Code skills, slash commands, and subagents (installed if Claude Code is found). The skills are hidden from the `/` menu, so each step appears once, as `/kit:...` |
| `opencode` | `~/.config/opencode/commands/kit-*.md` | OpenCode commands (installed if OpenCode is found). The skills come from `~/.agents/skills/`; `--target opencode` also adds a separate copy in `~/.config/opencode/skills/` |

</details>

<details>
<summary>How ShipKit uses your other skills, helpers, and tokens</summary>

- **Your skills:** ShipKit loads at most 3 of your installed skills per task. If a skill disagrees with ShipKit about questions, file locations, commits, or who may edit code, ShipKit's rule applies. See the [skills map](guides/SKILLS-MAP.md).
- **Helpers:** 7 specialized subagents do research, planning, design, building, checking, and release work. The two reviewers only write reports. See [`agents/`](agents/README.md).
- **Simple code:** ShipKit reuses existing code before adding packages, and lists any temporary `shortcut:` comments before release.
- **Lower cost:** use a cheaper model for `/kit:status`, `/kit:sync`, and `/kit:ship`. See the [models guide](guides/MODELS.md).
- **Chat styles in detail:** see [Communication Styles](guides/COMMUNICATION.md).

</details>

<details>
<summary>Editing or forking ShipKit</summary>

Edit the source files: [`WORKFLOW.md`](WORKFLOW.md), [`stages/`](stages/README.md), [`tracks/`](tracks/README.md), [`agents/`](agents/README.md), [`guides/`](guides/SKILLS-MAP.md), or [`templates/`](templates/README.md). Don't edit `skills/`, `commands/`, or `dist/`; they are generated. Then rebuild, check, and install:

```bash
python scripts/build.py
python scripts/check.py
python scripts/install.py
```

</details>

---

[MIT License](LICENSE) © 2026 Christian Orzales
