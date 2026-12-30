# Track: Figma

Active when `tracks.figma` is `true` in `.shipkit/state.json`. Covers reading Figma designs into code and syncing code/design systems back into Figma via Figma MCP.

## Recommended skills (load if installed)

Candidates, not a checklist: load at most 3 in total, counting stage and track skills together.

- **Stage 01 (Spec):** `figma-spec`, `figma-generate-diagram`
- **Stage 02 (Design):** `figma-generate-library`, `figma-generate-design`, `figma-use`, `figma-use-motion`, `figma-3d-transforms`, `figma-create-new-file`
- **Stage 03 (Build & Polish):** `figma-design-to-code`, `figma-implement-motion`, `figma-code-connect`, `figma-code-workflows`
- **Stage 04 (Verify & Ship):** `figma-design-to-code` (visual diff against `get_screenshot`), `ponytail-review`

## Stage additions

### Stage 01 — Spec Planning
- Record Figma file URLs and node IDs in `docs/DECISIONS.md` and `docs/01-spec/spec.md`.
- Decide direction of truth: **Figma → Code**, **Code → Figma**, or **Bidirectional with Code Connect**.

### Stage 02 — Design
- When creating designs or component libraries in Figma, load `figma-use` + `figma-generate-library` / `figma-generate-design` so tokens map to Figma Variables instead of hardcoded colors/spacing.
- Keep Figma frame names aligned with `docs/02-design/ux-spec.md`.

### Stage 03 — Build & Iterate
- Before implementing any Figma frame in code, load `figma-design-to-code` and pull exact variables/screenshots via Figma MCP.
- When Figma nodes contain animations, load `figma-implement-motion` and verify motion specs before coding.
- Keep Code Connect mappings updated when components stabilize (`figma-code-connect`).

### Stage 04 — Verify & Ship
- Compare rendered screenshots against Figma frames for layout, typography, spacing, and token fidelity.
- If implementation intentionally diverged from Figma during iteration, ask the user before updating either Figma or `docs/02-design/`.
