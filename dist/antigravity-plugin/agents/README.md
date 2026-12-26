# ShipKit Subagents

Seven specialized subagents using portable YAML frontmatter (`name`, `description`, `tools`), usable in Claude Code, Gemini CLI, OpenCode, and Antigravity (`define_subagent` / `invoke_subagent`).

## Roster

| Agent | Stage | Purpose | Edits Production Code? |
|---|---|---|---|
| [researcher.md](researcher.md) | Research / Stage 01 | Background primary-source technical/API, competitor & UX researcher (parallelizable) | No (docs only) |
| [spec-writer.md](spec-writer.md) | 01 Spec Planning | Interviews, writes `spec.md`, `architecture.md`, `tickets.md` | No (docs only) |
| [design-engineer.md](design-engineer.md) | 02 Design & `polish UI` | Writes `design-system.md` / `ux-spec.md`, runs UI polish passes | Docs / UI only |
| [sprint-builder.md](sprint-builder.md) | 03 Build & Iterate | Implements one ticket or vertical slice with tests | Yes |
| [independent-verifier.md](independent-verifier.md) | 04 Verify (`verify`) | Fresh-context functional, code, security & doc-sync QA | **No (report only)** |
| [design-verifier.md](design-verifier.md) | 04 Verify (`verify`) | Fresh-context responsive, a11y, CWV, state & stress-check QA | **No (report only)** |
| [release-shipper.md](release-shipper.md) | 04 Ship (`ship`) | Doc sync, `CHANGELOG.md`, `README.md`, release checklist | Docs / Release |

## Dispatch rules

1. **Zero assumed context:** Every subagent starts fresh. Use [`templates/root/SUBAGENT-BRIEFS.md`](https://github.com/shanshan-3/shipkit/blob/main/templates/root/SUBAGENT-BRIEFS.md) to pass exact file paths, skills to load, scope, and acceptance checks.
2. **Never self-verify:** `independent-verifier` and `design-verifier` must never share a conversation with `sprint-builder`.
3. **Report-only verifiers:** Verifiers write QA reports under `docs/04-verify/` and never edit code or commit fixes.
