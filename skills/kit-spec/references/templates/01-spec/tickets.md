# Implementation Tickets

Small, ordered vertical slices derived from `docs/01-spec/spec.md`. Each ticket fits one focused build pass.

- **Issue Tracker Mode:** `local` *(or link to GitHub Milestone / Wayfinder Map)*
- **Status values:** `todo` or `done`. `/kit:build` marks a ticket `done` when its acceptance checks pass; `/kit:amend` sets it back to `todo` if the ticket changes.
- **IDs:** never reused. A new cycle continues from the last number.

| ID | Slice | Dependencies | Status | Acceptance Checks |
|---|---|---|---|---|
| T-01 | `<Setup / scaffolding>` | None | `todo` | App boots; typecheck, lint, test scripts pass |
| T-02 | `<Core feature slice 1>` | T-01 | `todo` | AC-01 passes; loading/empty/error states implemented; tests pass |
| T-03 | `<Core feature slice 2>` | T-02 | `todo` | AC-02 passes; responsive at 360px and 1280px; tests pass |

---

## Ticket Details

### T-01 — `<Title>`
- **Goal:** `<one sentence>`
- **Files expected:** `<paths>`
- **Acceptance checks:**
  - [ ] `<check 1>`
  - [ ] `<check 2>`
