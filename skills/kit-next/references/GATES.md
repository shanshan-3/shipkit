# Gate Checklists

Generated from `stages/`. Read only the section for the current stage.

## Gate 01

Stage 01 passes only when ALL of the following are true:

- [ ] Goal, target users, core scope, and explicit non-goals are written and unambiguous.
- [ ] Every feature has concrete, testable acceptance criteria.
- [ ] Every ticket is small enough for one focused build slice.
- [ ] Key decisions are recorded in `docs/DECISIONS.md`.
- [ ] The user explicitly approves the spec (or waives Gate 01).

Record `"1": "passed"` (or `"waived"`) and advance `"currentStage"` to `2` in `.shipkit/state.json` (or to `3` if Gate 02 is still `passed` or `waived` after an amend).

**Lite mode:**

- Skips `docs/01-spec/architecture.md` unless explicitly needed.
- Keeps the interview to 4–6 targeted questions.
- Puts tickets in a short `tickets.md`, or in a `## Tickets` table at the end of `spec.md` with the same columns (ID, Slice, Dependencies, Status, Acceptance Checks). Use one place, never both.

## Gate 02

Stage 02 passes only when ALL of the following are true:

- [ ] Color, typography, and spacing tokens are defined and pass WCAG 2.2 AA contrast.
- [ ] Layouts are explicitly specified for every target size with no horizontal overflow (web: 360px, 768px, and 1280px; native app: the phone sizes, and tablet if supported, recorded in the design docs).
- [ ] Loading, empty, and error states are defined for every key view.
- [ ] The user explicitly approves the design (or waives Gate 02).

Record `"2": "passed"` (or `"waived"`) and advance `"currentStage": 3` in `.shipkit/state.json`.

**Lite mode:**

- Combines tokens and key screen states into a concise `docs/02-design/design-system.md`.
- Skips separate `ux-spec.md` if the app has 3 or fewer screens (still documents loading/empty/error states).

## Gate 03

Stage 03 passes only when ALL of the following are true:

- [ ] All planned tickets for the current sprint/release are implemented and marked `done`.
- [ ] No blocker from the last QA reports is open: each one is listed under `## Fixed Blockers` in `progress.md` or waived in `docs/DECISIONS.md`.
- [ ] Typecheck, lint, and automated tests pass with real command output.
- [ ] The app builds and runs locally without runtime errors (mobile track: one full build, made after all tickets pass, is installed and tested).
- [ ] Every UI screen implements its loading, empty, and error states.
- [ ] `progress.md` is updated.
- [ ] All code changes are committed (`git status` shows no uncommitted or untracked code).

Record `"3": "passed"` and advance `"currentStage": 4` in `.shipkit/state.json`.

**Lite mode:**

- If there is no `tickets.md`, tickets are in the `## Tickets` table of `docs/01-spec/spec.md`. Read and update them there.
- Updates `progress.md` directly; skips separate `docs/03-build/sprint-logs/` files unless the project spans multiple sprints.

## Gate 04

Stage 04 passes only when ALL of the following are true:

- [ ] Every verifier verdict is `PASS`, or each blocker and `NOT CHECKED` item was explicitly waived and logged in `docs/DECISIONS.md`.
- [ ] `verifiedCommit` covers the code being shipped.
- [ ] App is tested at every target size (web: mobile, tablet, and desktop; native app: simulator or device).
- [ ] Performance, readability, and WCAG 2.2 AA contrast checks pass.
- [ ] Docs and `CHANGELOG.md` match what was built.
- [ ] User approves the final release / publish action.

Record `"4": "passed"` and update `"lastSyncCommit"` in `.shipkit/state.json` before publishing.

**Lite mode:**

- `independent-verifier` runs both the functional and the browser checks and records them in a single `docs/04-verify/qa-report.md`. The browser checks are still required: if no browser is available, the verdict is `INCOMPLETE`.
- Uses the short release checklist at the end of `qa-report.md` instead of a separate `release-checklist.md`. `/kit:ship` fills it in.
