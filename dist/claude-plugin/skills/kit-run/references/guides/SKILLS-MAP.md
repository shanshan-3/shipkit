# Skills Map

ShipKit wires your installed third-party and personal skills directly into each stage, feedback loop, and track.

**Rule:** Every listed skill is **recommended, never required**. If a skill is installed in your tool (`~/.agents/skills/` or plugin skills), it is a candidate: load at most 3 per task, picking the ones the task clearly needs and never two that cover the same ground. Each `kit-*` skill names its own **Start with** picks. The `antislop-*` skills also pull in the large `antislop` core, so pick them only when that is the exact problem. If a skill is missing, follow the stage or track Markdown procedure — it is complete on its own.

**ShipKit wins:** use a skill for its know-how. Where it conflicts with ShipKit on questions, document paths, commits, approvals, or verifier edits, follow ShipKit.

## By stage and feedback loop

| Stage / Loop | Core skills | Track & specialized skills |
|---|---|---|
| **Research** (`/kit:research`) | `research` | `kit-researcher` background subagents (Technical/API, Product/Competitors, UX/Platform) |
| **01 Spec Planning** (`/kit:spec`) | `grilling` *(one question at a time)*, `research` | `domain-modeling`, `codebase-design`, `api-design-principles`, `supabase-postgres-best-practices`, `prototype`, `html-wireframe`, `figma-spec`, `figma-generate-diagram` |
| **02 Design** (`/kit:design`) | `design-system`, `ui-ux-principles-and-standards`, `antislop`, `antislop-ui`, `antislop-layoutmobile`, `antislop-human`, `antislop-copywriting` | **Web:** `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `ui-styling`, `pick-ui-library`, `apple-design`, `emil-design-eng`, `impeccable`, `motion-design`, `html-prototype`<br>**Mobile:** `appllama-app-design-skill`, `mobile-native`, `animate-expo`, `react-navigation`<br>**Figma:** `figma-generate-library`, `figma-generate-design`, `figma-use`, `figma-use-motion`, `figma-3d-transforms`<br>**Brand:** `design`, `ip-as-logo` |
| **03 Build & Iterate** (`/kit:build`) | `tdd` *(test boundaries come from the ticket)*, `karpathy-guidelines`, `ponytail`, `antislop-code`, `setup-pre-commit` | `migrate-to-shoehorn`, `react-native-best-practices`, `mobile-native`, `supabase-postgres-best-practices`, `figma-design-to-code`, `figma-implement-motion`, `figma-code-connect` |
| **Loop: `polish UI`** (`/kit:polish`) | `impeccable` *(small refinements; ask before its download)*, `emil-design-eng`, `antislop-ui`, `break-ui`, `humanizer` | `find-animation-opportunities`, `improve-animations`, `apple-design`, `mobile-native`, `animate-expo`, `antislop-copywriting` |
| **04a Verify** (`/kit:verify`) | `ponytail-review`, `ponytail-debt`, `webapp-testing`, `break-ui` *(report-only)*, `owasp-security`, `security-best-practices`, `antislop-human` | `ponytail-audit`, `core-web-vitals`, `performance`, `frontend-optimization`, `seo-aeo-best-practices` |
| **Loop: `fix & refine`** | `diagnosing-bugs`, `tdd` | `karpathy-guidelines` |
| **04b Ship** (`/kit:ship`) | `readme-gen`, `humanizer` | `wizard` (for human-only infra/deploy steps) |

## Skills ShipKit does not load

| Group | Skills | What to do |
|---|---|---|
| **Manual-only** (`disable-model-invocation: true`) | `wayfinder`, `to-tickets`, `grill-me`, `grill-with-docs`, `to-questionnaire`, `triage`, `setup-ts-deep-modules`, `improve-codebase-architecture`, `handoff`, `retro`, `i-have-adhd` | The agent may suggest one; only you can start it, by typing its name. |
| **Replaced by a ShipKit step** | `to-spec` (`/kit:spec`), `implement` and `implement-spec` (`/kit:build`), `code-review` (`/kit:verify`) | Use the ShipKit command. These skills bring their own process, which skips ShipKit's gates or document paths. |

## Meta & communication skills

| Purpose | Skills |
|---|---|
| Focus / ADHD-friendly pacing (`chatStyle: "adhd"`) | Built in; `i-have-adhd` and `loop-me` are manual-only |
| Terse low-token chat (`chatStyle: "caveman"`) | `caveman`, `caveman-compress` |
| Anti-bloat & YAGNI code discipline | `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt` |
| Skill & prompt authoring | `skill-creator` *(manual-only)*, `writing-for-agents` |
| Learning & explanations | `teach`, `wait-what` *(both manual-only)* |
