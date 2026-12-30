# Release Checklist

- **Version / Tag:** `<vX.Y.Z or release date>`
- **Target Environment:** `<production URL / App Store / npm / GitHub>`
- **Date:** `YYYY-MM-DD`

## Pre-Ship Verification

- [ ] No code changed since `verifiedCommit` (`<sha>`).
- [ ] `docs/04-verify/qa-report.md` verdict is `PASS`, or every blocker and unrun check is waived in `docs/DECISIONS.md`.
- [ ] `docs/04-verify/design-qa.md` verdict is `PASS`, or waived the same way (full mode with UI).
- [ ] `/kit:sync` completed — `architecture.md`, `tickets.md`, `README.md` match the code.
- [ ] `docs/CHANGELOG.md` updated with clear release notes.
- [ ] `git status` is clean; no secrets, debug logs, or temporary files remain.
- [ ] Version in the code matches the version above (set in Stage 03).
- [ ] Release items of each active track are done: `<items, e.g. icons, store signing, migration backup>`
- [ ] User approved publishing; `.shipkit/state.json` updated (`"4": "passed"`, `"lastSyncCommit"` recorded).

## Deployment & Rollback

- **Environment variables verified:** `<list variable names only — NEVER values>`
- **Database migrations (if any):** `<migration ID + backup confirmed>`
- **Rollback procedure:** `<exact revert/redeploy command or previous deployment ID>`

## Post-Ship Smoke Test

- [ ] Live site/app loads cleanly on desktop and mobile.
- [ ] Core user flow works end-to-end with zero console/server errors.
- [ ] If publishing or the smoke test failed: Gate 04 set to `failed`, the rollback procedure followed, and a ticket added if the cause is in the code.
