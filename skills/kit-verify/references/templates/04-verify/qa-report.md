# Independent QA Report

- **Date:** `YYYY-MM-DD`
- **Verifier:** `kit-independent-verifier` (fresh context)
- **Commit Range:** `<baseCommit>` to `<reviewed HEAD SHA>`
- **Verdict:** `<PASS | FAIL | INCOMPLETE>`
- **Open Blockers:** `<count>`
- **Required Checks Not Run:** `<count>`

## 1. Acceptance Criteria Verification

| ID | Criterion | Result | Evidence (Command / File:Line) |
|---|---|---|---|
| AC-01 | `<criterion>` | PASS / FAIL / NOT CHECKED | `<evidence>` |

## 2. Automated Checks Run Independently

| Check | Command | Exit Code | Notes |
|---|---|---|---|
| Typecheck | `<cmd>` | `<exit code or NOT CHECKED>` | `<notes>` |
| Lint | `<cmd>` | `<exit code or NOT CHECKED>` | `<notes>` |
| Tests | `<cmd>` | `<exit code or NOT CHECKED>` | `<notes>` |
| Build | `<cmd>` | `<exit code or NOT CHECKED>` | `<notes>` |

## 3. Security & Doc Sync Review

- **Auth / Access Control / RLS:** PASS / FAIL / NOT CHECKED / N/A — `<notes>`
- **Input Validation & Secrets:** PASS / FAIL / NOT CHECKED — `<notes>`
- **Doc Sync (`spec.md`, `architecture.md`, `README.md`):** IN SYNC / DRIFT / NOT CHECKED — `<notes>`

## 4. Track Checks

One row for each track check in the brief. Write "None" if no track is active.

| Track | Check | Result | Evidence |
|---|---|---|---|
| `<track>` | `<check from the brief>` | PASS / FAIL / NOT CHECKED / N/A | `<evidence>` |

## 5. UI Checks (lite mode with UI)

In full mode, write "See `design-qa.md`". If the project has no UI, write "N/A". Otherwise every row is required. For a native app, replace the size rows with the target sizes from the brief.

| Check | Result | Evidence (Screenshot / Notes) |
|---|---|---|
| Mobile (`360px`) | PASS / FAIL / NOT CHECKED | `<screenshot>` |
| Tablet (`768px`) | PASS / FAIL / NOT CHECKED | `<screenshot>` |
| Desktop (`1280px`) | PASS / FAIL / NOT CHECKED | `<screenshot>` |
| Loading / empty / error states | PASS / FAIL / NOT CHECKED / N/A | `<notes>` |
| Keyboard navigation & WCAG 2.2 AA contrast | PASS / FAIL / NOT CHECKED | `<notes>` |
| Console errors | PASS / FAIL / NOT CHECKED | `<notes>` |

## 6. Findings

### Blockers (must fix via `fix & refine` loop before shipping)
- `<finding with evidence>` — or "None" after completing every check

### Not Checked (any required item here makes the verdict `INCOMPLETE`)
- `<check>` — `<why it could not run>` — or "None" after confirming every check ran

### Major / Non-Blocking Notes
- `<finding with evidence>` — or "None" after completing every check

## 7. Release Checklist (lite mode)

Leave this to `/kit:ship`. In full mode, write "See `release-checklist.md`".

- [ ] No code changed since `verifiedCommit` (`<sha>`).
- [ ] Docs and `docs/CHANGELOG.md` match the build.
- [ ] Environment variables set: `<names only, never values>`
- [ ] Rollback: `<how to undo this release>`
- [ ] User approved publishing.
- [ ] Live smoke test passed.
