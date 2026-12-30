# Stage 01: Spec Planning

**Plan before coding.** Write down the goal, who will use it, what features actually matter, and how you will know it works — before touching any production code.

## Inputs

- `.shipkit/state.json`
- `docs/DECISIONS.md` (if present)
- Existing repository files (if brownfield)
- User's problem statement, idea, or feature brief

## Recommended skills (load if installed)

| Purpose | Skills |
|---|---|
| Discovery & source-backed research | `research` |
| Live requirements interview | `grilling` (ask its questions one at a time, not in rounds) |
| Architecture & data modeling (full mode) | `domain-modeling`, `codebase-design`, `api-design-principles`, `supabase-postgres-best-practices` |
| Quick concept validation | `prototype`, `html-wireframe` |
| **Manual-only:** suggest to the user, never load | `wayfinder` (foggy, multi-session scope), `to-tickets` (GitHub Issues), `grill-me`, `grill-with-docs`, `to-questionnaire` |

These are candidates, not a checklist: load at most 3 that the task clearly needs. If none are installed, follow the procedure below directly.

## Procedure

### 1. Check context and size the discovery pass

1. Read `.shipkit/state.json` and `docs/DECISIONS.md`. If Gate 04 is already `passed`, start a new cycle: first move the finished cycle's `spec.md`, `tickets.md`, and everything in `docs/04-verify/` to `docs/archive/sprint-<currentSprint>/` (use the next free number if it is blank), and clear `## Fixed Blockers` in `progress.md`. Architecture, design docs, `DECISIONS.md`, and `CHANGELOG.md` stay and get updated. Continue ticket and acceptance criteria numbers from the last cycle; never reuse an ID. Then set all four gates to `pending` and `currentStage` to `1`. Set `baseCommit` to `verifiedCommit`, so code changed by hand since that review gets checked too (if it is blank, use the current HEAD). Then clear `verifiedCommit` and `currentSprint`. If Gate 01 is passed but the cycle has not shipped, recommend `/kit:amend` or finishing it first. If the user still wants a new cycle, reset the gates the same way but keep `baseCommit`, so unshipped code still gets reviewed. Do not archive: keep every ticket already built, with its acceptance criteria, and ask which unbuilt ones to keep.
2. If this is an existing codebase, inspect its structure, tech stack, and conventions first so you do not ask questions the code already answers.
3. If the idea is too large or foggy for one session, offer to chart a decision map first (the user can start `wayfinder`, a manual-only skill).
4. If key unknowns exist (APIs, libraries, competitors, platform limits), run `/kit:research` (`kit-research`) to dispatch one or more fresh-context background `kit-researcher` subagents across Technical/API, Product/Competitor, and UX lenses. Read the resulting `docs/01-spec/research-brief.md` (or `docs/01-spec/research/<slug>.md`) before interviewing, and mark unverified items as unknown.

### 2. Run the live spec interview

Conduct the interview live in chat — **one decision per question, one question at a time**, always proposing a recommended default. Cover:

1. **Goal & outcome:** What problem does this solve, and what does success look like?
2. **Target users:** Who uses it and in what context (desktop, mobile, offline, auth vs public)?
3. **Core scope (MVP):** What are the 3–5 features that genuinely matter for v1?
4. **Explicit non-goals:** What are we deliberately NOT building right now?
5. **Constraints & integrations:** Stack, hosting, deadlines, external APIs, data sensitivity.
6. **Technical decisions (full mode):** Data model, API boundaries, auth/permissions, key failure modes.

Close the interview by posting a crisp bullet summary of every agreed decision and asking the user to confirm before writing files.

### 3. Write the Stage 01 documents

Create `docs/01-spec/` from `templates/01-spec/`:

- **`docs/01-spec/spec.md`** — Goal, users, user flows, functional requirements, explicit non-goals, and concrete, testable acceptance criteria. Keep product intent separate from low-level implementation details.
- **`docs/01-spec/architecture.md`** *(full mode, or whenever non-trivial)* — System components, data model, API contracts, state management, and key technical trade-offs.
- **`docs/01-spec/tickets.md`** *(or GitHub Issues if `tracker: "github"`)* — Ordered, small vertical slices. Every ticket must fit a single focused build pass and include explicit acceptance checks. For GitHub, ask before creating the issues and list their numbers under `## Tickets` in `spec.md`, so later steps know which issues belong to this cycle.
- **`docs/DECISIONS.md`** — Append every decision made during the interview with date, choice, and short rationale.

### 4. Apply active tracks

- **Web (`tracks/web.md`):** Confirm target devices, SEO/AEO requirements, and performance budget.
- **Mobile (`tracks/mobile-expo.md`):** Confirm iOS/Android targets, navigation model, offline/device capabilities.
- **Figma (`tracks/figma.md`):** Record Figma file links and whether Figma is source of truth or output.
- **Backend (`tracks/backend-db.md`):** Record auth model, data ownership/RLS rules, and external APIs.

## Outputs

- `docs/01-spec/spec.md`
- `docs/01-spec/architecture.md` *(full mode)*
- `docs/01-spec/tickets.md` *(and/or linked GitHub Issues)*
- Updated `docs/DECISIONS.md`

## Lite mode differences

- Skips `docs/01-spec/architecture.md` unless explicitly needed.
- Keeps the interview to 4–6 targeted questions.
- Puts tickets in a short `tickets.md`, or in a `## Tickets` table at the end of `spec.md` with the same columns (ID, Slice, Dependencies, Status, Acceptance Checks). Use one place, never both.

## Gate 01

Stage 01 passes only when ALL of the following are true:

- [ ] Goal, target users, core scope, and explicit non-goals are written and unambiguous.
- [ ] Every feature has concrete, testable acceptance criteria.
- [ ] Every ticket is small enough for one focused build slice.
- [ ] Key decisions are recorded in `docs/DECISIONS.md`.
- [ ] The user explicitly approves the spec (or waives Gate 01).

Record `"1": "passed"` (or `"waived"`) and advance `"currentStage"` to `2` in `.shipkit/state.json` (or to `3` if Gate 02 is still `passed` or `waived` after an amend).
