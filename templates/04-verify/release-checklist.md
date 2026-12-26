# Release Checklist

- **Version / Tag:** `<vX.Y.Z or release date>`
- **Target Environment:** `<production URL / App Store / npm / GitHub>`
- **Date:** `YYYY-MM-DD`

## Pre-Ship Verification

- [ ] `docs/04-verify/qa-report.md` verdict is `PASS` with `0` open blockers.
- [ ] `docs/04-verify/design-qa.md` verdict is `PASS` with `0` open blockers (if UI project).
- [ ] `/kit:sync` completed — `architecture.md`, `tickets.md`, `README.md` match the code.
- [ ] `docs/CHANGELOG.md` updated with clear release notes.
- [ ] `git status` is clean; no secrets, debug logs, or temporary files remain.

## Deployment & Rollback

- **Environment variables verified:** `<list variable names only — NEVER values>`
- **Database migrations (if any):** `<migration ID + backup confirmed>`
- **Rollback procedure:** `<exact revert/redeploy command or previous deployment ID>`

## Post-Ship Smoke Test

- [ ] Live site/app loads cleanly on desktop and mobile.
- [ ] Core user flow works end-to-end with zero console/server errors.
- [ ] `.shipkit/state.json` updated (`"4": "passed"`, `"lastSyncCommit"` recorded).
