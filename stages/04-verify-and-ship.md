# Stage 04: Verify & Ship

**Test & publish.** Independently verify the built app on desktop and mobile, check speed, readability, accessibility, security, and SEO/AEO, fix any blockers via the `fix & refine` loop, sync docs, and publish small, clear updates.

Stage 04 has two sub-commands:
- **`/kit:verify`** (04a — Independent Verification & QA, report only)
- **`/kit:ship`** (04b — Doc Sync, Release Checklist & Publish)

## Inputs

- `.shipkit/state.json`
- `docs/01-spec/spec.md`, `architecture.md`, `tickets.md`
- `docs/02-design/design-system.md`, `ux-spec.md`
- `git diff <baseCommit> HEAD`, using `baseCommit` from `.shipkit/state.json`

## Recommended skills (load if installed)

Candidates, not a checklist: each verifier loads at most 3, counting stage and track skills together.

| Purpose | Skills |
|---|---|
| Independent code, bloat & bug review | `ponytail-review`, `ponytail-debt`, `ponytail-audit`, `diagnosing-bugs` |
| Browser & UI stress testing | `webapp-testing`, `break-ui` (report-only) |
| Speed & frontend optimization | `core-web-vitals`, `performance`, `frontend-optimization` |
| Accessibility & copy polish | `antislop-human`, `humanizer` |
| Security audit | `owasp-security`, `security-best-practices` |
| Search & AI-answer readiness | `seo-aeo-best-practices` |
| Docs | `readme-gen` |
| **Manual-only:** suggest to the user, never load | `handoff`, `retro` |

---

## Part 04a: Independent Verification (`/kit:verify`)

**Rule:** Never verify your own code in the same builder context. Dispatch fresh-context subagents (or start a clean session, ideally on a different model family). Verifiers **report only** — they never edit production code.

### 0. Fix the review range

1. Confirm Gate 03 is `passed` or `waived`. If not, stop and return to `/kit:build`.
2. Run `git status`. If any code is uncommitted or untracked, stop and get it committed first: verifiers review commits, so they would miss it.
3. Read `baseCommit` from `.shipkit/state.json` and note the current HEAD. If `baseCommit` is blank, the repository had no commits at setup: use git's empty tree, `4b825dc642cb6eb9a060e54bf8d69288fbee4904`, so the diff covers every file. If the field is missing or its commit no longer exists, ask the user for the starting commit and record it.
4. Put both SHAs in every verifier brief and compare with `git diff <baseCommit> <HEAD SHA>` (a space, not `..`). If the diff is empty, stop and find out why; an empty diff is never a `PASS`.
5. Complete the briefs with what the verifiers cannot find themselves: the Stage 04 checks of each active track (except items marked **Release**, which belong to `/kit:ship`), the target sizes from `docs/02-design/`, and, with GitHub Issues, the acceptance checks of this cycle's issues.
6. If the user asks to check less than the full range (one screen, one ticket, or a smaller range), it is a **partial check**: give the result in chat only. Do not replace the QA reports, set `verifiedCommit`, or change any gate.

**Target sizes.** Web: 360px, 768px, and 1280px. Native app: the device sizes in `tracks/mobile-expo.md`; web-only checks (desktop width, Core Web Vitals, SEO/AEO) are `N/A`. The sizes recorded in the design docs win.

**Verdict rules** (both reports):

- **Blocker:** an acceptance criterion fails; typecheck, lint, tests, or build fail; a core flow is broken or loses data; a secret is exposed or an auth/access check is missing; or a UI screen is unusable at a target size, by keyboard or screen reader, or because of failing WCAG 2.2 AA contrast, or lacks a required loading, empty, or error state. Everything else is `Major` or `Minor`.
- **`PASS`:** 0 blockers and every required check was actually run.
- **`FAIL`:** 1 or more blockers.
- **`INCOMPLETE`:** 0 blockers, but a required check is `NOT CHECKED`. This does not pass Gate 04. Run the missing check, or have the user explicitly waive it and log the waiver in `docs/DECISIONS.md`.
- Mark a check `N/A` only when it cannot apply to the project (for example, UI checks for an API), never because a tool was missing.

**Waivers.** Only the user can waive a blocker or an unrun required check, one item at a time and never by implication. For each, log the item, the reason, and the reviewed commit in `docs/DECISIONS.md`. An "open" blocker is one that is neither fixed nor waived. Once nothing is open, set `verifiedCommit` to the reviewed HEAD, Gate 03 to `passed`, Gate 04 to `pending`, and `currentStage` to `4`; the verdict in the report stays as written. A waiver covers only that commit: after any code change, re-verify and ask again.

### 1. Functional, Code & Security QA (`agents/independent-verifier.md`)

Check and record evidence for every item in `docs/04-verify/qa-report.md`:
- Every acceptance check in `docs/01-spec/spec.md` and the tickets (`tickets.md`, `spec.md`, or GitHub Issues) (PASS/FAIL with command output or file:line).
- Code review across the diff (`ponytail-review`): bugs, data loss, behavior under real load, risky logic without a test, and breaches of the repo's documented coding standards. Rank findings as `Blocker`, `Major`, or `Minor`; a skill's own verdict never replaces the report's.
- Anti-bloat & debt check (`ponytail-review` + `ponytail-debt`): flag dead code, reinvented stdlib, speculative abstractions, and list any `shortcut:` comments introduced in the diff.
- Security check (`owasp-security` / `security-best-practices`): auth/authorization, input validation, no exposed secrets, safe dependency changes.
- Track checks: every Stage 04 item from the active track files that is not a screen check.
- Doc drift check: compare actual code against `spec.md`, `architecture.md`, and `README.md`.

### 2. Design, Responsive & Performance QA

**Who runs this:** in full mode with UI, `agents/design-verifier.md`. In lite mode with UI, `agents/independent-verifier.md` covers viewports, UI states, WCAG, and console errors, and records them in the UI section of `qa-report.md`. Skip only if the project has no UI.

Test in a real browser (`webapp-testing`) or mobile simulator and record evidence in `docs/04-verify/design-qa.md`:
- Layout and visual hierarchy at every **target size** with screenshots saved under `docs/04-verify/screenshots/`.
- Loading, empty, error, and focus states verified interactively.
- WCAG 2.2 AA: contrast, keyboard-only navigation, visible focus rings, form labels, reduced motion.
- Worst-case data stress checks (`break-ui`, report-only): long strings, zero items, huge counts, missing fields, emoji/non-Latin text. Enter them through the running local or test app (forms, URL parameters, or mocked responses in the browser script). Never add its fixtures or demo-data toggle to the code.
- Speed & readability: Core Web Vitals (LCP, CLS, INP), asset sizes, font loading, readable line lengths.
- Track checks: every screen-related Stage 04 item from the active track files.
- SEO / AEO metadata, Open Graph, canonical URLs, semantic headings (`seo-aeo-best-practices`, when `web` track is public-facing).

### 3. The `fix & refine` loop

- If **any blocker** is reported in `qa-report.md` or `design-qa.md`, recommend fixing it. Unless the user explicitly waives every blocker (see Waivers):
  1. Set `"4": "failed"`, `"3": "pending"`, `"currentStage": 3`, and clear `verifiedCommit` in `.shipkit/state.json`.
  2. Return to Stage 03 (`/kit:build`), diagnose root causes (`diagnosing-bugs`), fix in small clean commits, and re-run `/kit:verify`. The builder lists each fix under `## Fixed Blockers` in `progress.md`; clear that list when new reports are written.
  3. If the same blocker survives 3 fixes logged in `progress.md`, stop and ask the user whether to try another way, amend, or waive it.
- If a verdict is `INCOMPLETE`, leave Gate 04 `pending`, list each unchecked item, and either run it or ask the user to waive it.
- Repeat until **zero open blockers** remain.
- When every verdict is `PASS`, or every blocker and unchecked item is waived, confirm `git status` shows no code edits from the verifiers, then set `verifiedCommit` to the reviewed HEAD. If Gate 04 was already `passed` and no code changed since the last `verifiedCommit`, leave it `passed`: that release is still good.

---

## Part 04b: Ship (`/kit:ship`)

Run only after `/kit:verify` passes with zero blockers (or the user explicitly waives what remains).

**First, confirm the PASS is current.** Compare `verifiedCommit` with the working tree (`git diff --name-only <verifiedCommit>` plus untracked files in `git status`). Only ShipKit documents (`docs/`, `progress.md`, `.shipkit/`, `README.md`) may differ. If `verifiedCommit` is empty or anything else changed, re-run `/kit:verify`.

1. **Sync docs (`/kit:sync`):** Update any out-of-sync technical docs and record `lastSyncCommit` in `.shipkit/state.json`. If the user decides the code is wrong rather than the doc, stop: add a `todo` ticket for the fix, set Gate 03 to `pending` and `currentStage` to `3`, clear `verifiedCommit`, and return to `/kit:build`.
2. **Release artifacts:**
   - Update `docs/CHANGELOG.md` with clear, user-facing release notes.
   - Update `README.md` if setup, commands, or screenshots changed (`readme-gen`).
   - Complete `docs/04-verify/release-checklist.md` (env vars, migrations, rollback plan, monitoring/smoke test URL), plus the items marked **Release** in each active track file.
   - A version stored in the code was set in Stage 03. If it must change now, log the new one in `docs/DECISIONS.md`, set Gate 03 to `pending` and `currentStage` to `3`, clear `verifiedCommit`, and return to `/kit:build`.
3. **Small, clear commits:** Review `git status` and `git diff` to ensure commits are clean and free of debug logs or secrets. Then repeat the "PASS is current" check above, because syncing or release work may have touched code.
4. **Explicit approval before publishing:** Ask the user before pushing to `main`, tagging a release, deploying to production, or submitting to app stores. On approval, set Gate 04 to `passed`, commit only the release docs and state, confirm `git diff --name-only <verifiedCommit> HEAD` lists only ShipKit documents, then publish that commit. For a mobile store release, make the store build described in `tracks/mobile-expo.md` from the verified code and submit it.
5. **Post-ship smoke test & retro:** Once the release is live, note its version as published in `docs/DECISIONS.md`, so a later fix gets a new number. Then verify the live deployment on desktop and mobile. If publishing or this test fails, set Gate 04 to `failed`, follow the rollback plan, and find the cause:
   - **In the code:** also set Gate 03 to `pending` and `currentStage` to `3`, clear `verifiedCommit`, add a `todo` ticket with the failed check as its acceptance check, and return to `/kit:build`.
   - **Outside the code** (a missing environment variable, a rejected push, an outage): fix it with the user, publish the same commit again, and repeat the test. Set Gate 04 to `passed` once it passes.
   - When all is well, optionally suggest the manual-only `retro` or `handoff` skill to the user.

## Outputs

- `docs/04-verify/qa-report.md`
- `docs/04-verify/design-qa.md` *(full mode with UI)*
- `docs/04-verify/release-checklist.md`
- `docs/04-verify/screenshots/` *(optional)*
- Updated `docs/CHANGELOG.md` and `README.md`

## Lite mode differences

- `independent-verifier` runs both the functional and the browser checks and records them in a single `docs/04-verify/qa-report.md`. The browser checks are still required: if no browser is available, the verdict is `INCOMPLETE`.
- Uses the short release checklist at the end of `qa-report.md` instead of a separate `release-checklist.md`. `/kit:ship` fills it in.

## Gate 04

Stage 04 passes only when ALL of the following are true:

- [ ] Every verifier verdict is `PASS`, or each blocker and `NOT CHECKED` item was explicitly waived and logged in `docs/DECISIONS.md`.
- [ ] `verifiedCommit` covers the code being shipped.
- [ ] App is tested at every target size (web: mobile, tablet, and desktop; native app: simulator or device).
- [ ] Performance, readability, and WCAG 2.2 AA contrast checks pass.
- [ ] Docs and `CHANGELOG.md` match what was built.
- [ ] User approves the final release / publish action.

Record `"4": "passed"` and update `"lastSyncCommit"` in `.shipkit/state.json` before publishing.
