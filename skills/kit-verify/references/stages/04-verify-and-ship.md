# Stage 04: Verify & Ship

**Test & publish.** Independently verify the built app on desktop and mobile, check speed, readability, accessibility, security, and SEO/AEO, fix any blockers via the `fix & refine` loop, sync docs, and publish small, clear updates.

Stage 04 has two sub-commands:
- **`/kit:verify`** (04a — Independent Verification & QA, report only)
- **`/kit:ship`** (04b — Doc Sync, Release Checklist & Publish)

## Inputs

- `.shipkit/state.json`
- `docs/01-spec/spec.md`, `architecture.md`, `tickets.md`
- `docs/02-design/design-system.md`, `ux-spec.md`
- `git diff` since last release / sprint start

## Recommended skills (load if installed)

| Purpose | Skills |
|---|---|
| Independent code, bloat & bug review | `code-review`, `ponytail-review`, `ponytail-debt`, `ponytail-audit`, `diagnosing-bugs`, `triage` |
| Browser & UI stress testing | `webapp-testing`, `break-ui` (report-only) |
| Speed & frontend optimization | `core-web-vitals`, `performance`, `frontend-optimization` |
| Accessibility & copy polish | `antislop-human`, `humanizer` |
| Security audit | `owasp-security`, `security-best-practices` |
| Search & AI-answer readiness | `seo-aeo-best-practices` |
| Docs, handoff & retro | `readme-gen`, `handoff`, `retro` |

---

## Part 04a: Independent Verification (`/kit:verify`)

**Rule:** Never verify your own code in the same builder context. Dispatch fresh-context subagents (or start a clean session, ideally on a different model family). Verifiers **report only** — they never edit production code.

### 1. Functional, Code & Security QA (`agents/independent-verifier.md`)

Check and record evidence for every item in `docs/04-verify/qa-report.md`:
- Every acceptance check in `docs/01-spec/spec.md` and `tickets.md` (PASS/FAIL with command output or file:line).
- `code-review` across the diff (standards + spec alignment).
- Anti-bloat & debt check (`ponytail-review` + `ponytail-debt`): flag dead code, reinvented stdlib, speculative abstractions, and list any `shortcut:` comments introduced in the diff.
- Security check (`owasp-security` / `security-best-practices`): auth/authorization, input validation, no exposed secrets, safe dependency changes.
- Doc drift check: compare actual code against `spec.md`, `architecture.md`, and `README.md`.

### 2. Design, Responsive & Performance QA (`agents/design-verifier.md` — full mode / UI projects)

Test in a real browser (`webapp-testing`) or mobile simulator and record evidence in `docs/04-verify/design-qa.md`:
- Layout and visual hierarchy at **360px** (mobile), **768px** (tablet), and **1280px** (desktop) with screenshots saved under `docs/04-verify/screenshots/`.
- Loading, empty, error, and focus states verified interactively.
- WCAG 2.2 AA: contrast, keyboard-only navigation, visible focus rings, form labels, reduced motion.
- Worst-case data stress checks (`break-ui`, report-only): long strings, zero items, huge counts, missing fields, emoji/non-Latin text.
- Speed & readability: Core Web Vitals (LCP, CLS, INP), asset sizes, font loading, readable line lengths.
- SEO / AEO metadata, Open Graph, canonical URLs, semantic headings (`seo-aeo-best-practices`, when `web` track is public-facing).

### 3. The `fix & refine` loop

- If **any blocker** is reported in `qa-report.md` or `design-qa.md`:
  1. Set `"4": "failed"` and `"currentStage": 3` in `.shipkit/state.json`.
  2. Return to Stage 03 (`/kit:build`), diagnose root causes (`diagnosing-bugs`), fix in small clean commits, and re-run `/kit:verify`.
- Repeat until **zero open blockers** remain.

---

## Part 04b: Ship (`/kit:ship`)

Run only after `/kit:verify` passes with zero blockers (or user explicitly waives remaining non-blockers).

1. **Sync docs (`/kit:sync`):** Update any out-of-sync technical docs and record `lastSyncCommit` in `.shipkit/state.json`.
2. **Release artifacts:**
   - Update `docs/CHANGELOG.md` with clear, user-facing release notes.
   - Update `README.md` if setup, commands, or screenshots changed (`readme-gen`).
   - Complete `docs/04-verify/release-checklist.md` (env vars, migrations, rollback plan, monitoring/smoke test URL).
3. **Small, clear commits:** Review `git status` and `git diff` to ensure commits are clean and free of debug logs or secrets.
4. **Explicit approval before publishing:** Ask the user before pushing to `main`, tagging a release, deploying to production, or submitting to app stores.
5. **Post-ship smoke test & retro:** Verify the live deployment on desktop and mobile; optionally run `retro` or write a `handoff`.

## Outputs

- `docs/04-verify/qa-report.md`
- `docs/04-verify/design-qa.md` *(full mode / UI projects)*
- `docs/04-verify/release-checklist.md`
- `docs/04-verify/screenshots/` *(optional)*
- Updated `docs/CHANGELOG.md` and `README.md`

## Lite mode differences

- Combines functional + desktop/mobile visual checks into a single `docs/04-verify/qa-report.md`.
- Uses a short checklist in `qa-report.md` instead of a separate `release-checklist.md`.

## Gate 04

Stage 04 passes only when ALL of the following are true:

- [ ] Independent verifier verdict is `PASS` with **0 open blockers**.
- [ ] App is tested on desktop and mobile viewports (or simulator/device for mobile).
- [ ] Performance, readability, and WCAG 2.2 AA contrast checks pass.
- [ ] Docs and `CHANGELOG.md` match what was built.
- [ ] User approves the final release / publish action.

Record `"4": "passed"` and update `"lastSyncCommit"` in `.shipkit/state.json`.
