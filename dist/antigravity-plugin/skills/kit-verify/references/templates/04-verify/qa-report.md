# Independent QA Report

- **Date:** `YYYY-MM-DD`
- **Verifier:** `kit-independent-verifier` (fresh context)
- **Commit Range:** `<base>..HEAD`
- **Verdict:** `PASS` | `FAIL`
- **Open Blockers:** `0`

## 1. Acceptance Criteria Verification

| ID | Criterion | Result | Evidence (Command / File:Line) |
|---|---|---|---|
| AC-01 | `<criterion>` | PASS / FAIL / NOT CHECKED | `<evidence>` |

## 2. Automated Checks Run Independently

| Check | Command | Exit Code | Notes |
|---|---|---|---|
| Typecheck | `<cmd>` | `0` | — |
| Lint | `<cmd>` | `0` | — |
| Tests | `<cmd>` | `0` | — |
| Build | `<cmd>` | `0` | — |

## 3. Security & Doc Sync Review

- **Auth / Access Control / RLS:** PASS / FAIL / N/A — `<notes>`
- **Input Validation & Secrets:** PASS / FAIL — `<notes>`
- **Doc Sync (`spec.md`, `architecture.md`, `README.md`):** IN SYNC / DRIFT — `<notes>`

## 4. Findings

### Blockers (must fix via `fix & refine` loop before shipping)
- None.

### Major / Non-Blocking Notes
- None.
