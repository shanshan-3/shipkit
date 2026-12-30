# Templates

Every ShipKit document starts from a template in this directory. Folder names mirror the target project's `docs/` layout.

## Layout

| Template path | Target path in your project | Stage |
|---|---|---|
| `templates/root/state.json` | `.shipkit/state.json` | Setup |
| `templates/root/DECISIONS.md` | `docs/DECISIONS.md` | Setup / All |
| `templates/root/progress.md` | `progress.md` | Setup / Stage 03 |
| `templates/root/CHANGELOG.md` | `docs/CHANGELOG.md` | Stage 04b |
| `templates/root/AGENTS.md` | `AGENTS.md` (or merged into `GEMINI.md`) | Setup |
| `templates/root/SUBAGENT-BRIEFS.md` | Reference for dispatching subagents | All |
| `templates/01-spec/research-brief.md` | `docs/01-spec/research-brief.md` | Research / Stage 01 |
| `templates/01-spec/competitors.md` | `docs/01-spec/competitors.md` | Research / Stage 01 |
| `templates/01-spec/spec.md` | `docs/01-spec/spec.md` | Stage 01 |
| `templates/01-spec/architecture.md` | `docs/01-spec/architecture.md` | Stage 01 (full) |
| `templates/01-spec/tickets.md` | `docs/01-spec/tickets.md` | Stage 01 |
| `templates/02-design/design-system.md` | `docs/02-design/design-system.md` | Stage 02 |
| `templates/02-design/ux-spec.md` | `docs/02-design/ux-spec.md` | Stage 02 |
| `templates/03-build/sprint-log-template.md` | `docs/03-build/sprint-logs/sprint-NN.md` | Stage 03 |
| `templates/04-verify/qa-report.md` | `docs/04-verify/qa-report.md` | Stage 04a |
| `templates/04-verify/design-qa.md` | `docs/04-verify/design-qa.md` | Stage 04a (full) |
| `templates/04-verify/release-checklist.md` | `docs/04-verify/release-checklist.md` | Stage 04b |
