# Stages

ShipKit moves a project from idea to release through **four gated stages** with **two explicit feedback loops** (`polish UI` and `fix & refine`).

In **full mode** (default), the agent loads [`WORKFLOW.md`](../WORKFLOW.md) plus the current stage file and any active tracks in [`tracks/`](../tracks/README.md). In **lite mode**, the agent loads `WORKFLOW.md` only; each stage file notes what lite mode simplifies.

## Index

| # | Stage | Command | Gate | File |
|---|---|---|---|---|
| 01 | Spec Planning | `/kit:spec` | User approves goal, users, scope, non-goals, acceptance criteria | [01-spec-planning.md](01-spec-planning.md) |
| 02 | Design | `/kit:design` | User approves layout, desktop + mobile behavior, all UI states, WCAG 2.2 AA | [02-design.md](02-design.md) |
| 03 | Build & Iterate | `/kit:build` | Typecheck, lint, tests pass; app runs; small reviewable diffs | [03-build-and-iterate.md](03-build-and-iterate.md) |
| 04 | Verify & Ship | `/kit:verify`, `/kit:ship` | Zero open blockers from independent verifiers; docs synced | [04-verify-and-ship.md](04-verify-and-ship.md) |

## Feedback Loops

- **`polish UI` (`/kit:polish`)**: Jumps from Stage 03 back to Stage 02 refinement checks to polish layout, typography, motion, states, and copy without expanding scope.
- **`fix & refine`**: Triggered when Stage 04 (`verify`) finds blockers; routes back to Stage 03 with exact evidence and re-runs verification until clean.
