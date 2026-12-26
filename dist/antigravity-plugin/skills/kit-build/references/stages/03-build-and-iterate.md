# Stage 03: Build & Iterate

**Build & refine.** Use AI to move fast through setup and repetitive code while reviewing and adjusting every change by hand so the codebase stays clean, tested, and reliable.

## Inputs

- `.shipkit/state.json`
- `docs/DECISIONS.md`
- `docs/01-spec/spec.md`, `architecture.md`, `tickets.md` (or GitHub Issues)
- `docs/02-design/design-system.md`, `ux-spec.md`
- `docs/04-verify/qa-report.md` and `design-qa.md` (when returning via the `fix & refine` loop)

## Recommended skills (load if installed)

| Purpose | Skills |
|---|---|
| Core implementation & lean code | `implement-spec`, `implement`, `tdd`, `karpathy-guidelines`, `ponytail`, `antislop-code`, `setup-pre-commit` |
| Deep modules & TypeScript testing | `setup-ts-deep-modules`, `improve-codebase-architecture`, `migrate-to-shoehorn` |
| Stack-specific build quality | `react-native-best-practices`, `mobile-native`, `supabase-postgres-best-practices` |
| Bug diagnosis (`fix & refine` loop) | `diagnosing-bugs`, `triage` |
| UI refinement (`polish UI` loop) | `impeccable`, `emil-design-eng`, `break-ui`, `find-animation-opportunities`, `improve-animations`, `antislop-ui`, `humanizer` |

## Procedure

### 1. Select the next slice

1. Read `.shipkit/state.json`, `progress.md`, and `docs/01-spec/tickets.md` (or open GitHub Issues).
2. If returning from Stage 04 via **`fix & refine`**, prioritize open blockers from `docs/04-verify/qa-report.md` and `design-qa.md` first.
3. Pick **one ticket or coherent vertical slice** at a time. Never try to build an entire app in one giant unreviewable pass.

### 2. Implement cleanly (small diffs, lean code, real states)

1. Follow `karpathy-guidelines` and `ponytail` (built-in fallback if not installed):
   - **YAGNI first:** skip unrequested options, config, or abstractions.
   - **Reuse before writing:** use existing repo helpers, then standard library/platform features, before adding a dependency.
   - **Smallest complete diff:** touch only files required by the current ticket; no unrelated refactors.
   - **Mark deferrals explicitly:** if taking a deliberate shortcut, leave a `shortcut:` comment naming its ceiling and upgrade trigger so Stage 04 (`ponytail-debt`) surfaces it.
2. Write unit/integration tests alongside the implementation (`tdd` for business logic, state machines, APIs, and bug fixes).
3. For interface work:
   - Use tokens from `docs/02-design/design-system.md` (no scattered magic values).
   - Implement **loading, empty, error, focus, and disabled** states from `ux-spec.md` on the first pass.
   - Check layout at mobile (`360px`) and desktop (`1280px`) as you build.
4. Keep comments clean (`antislop-code`): explain *why*, never narrate obvious syntax.

### 3. Self-check before pausing for review

Run the project's actual verification commands:
- Typecheck (e.g., `tsc --noEmit`)
- Lint / format check
- Unit / integration tests
- Local dev server or build check to confirm the app boots cleanly

Do NOT mark the sprint or feature as verified — Stage 04's independent verifier owns that verdict.

### 4. Log progress and trigger loops when needed

1. Update `progress.md` with what was completed, commands run, and next ticket.
2. Write or append to `docs/03-build/sprint-logs/sprint-NN.md`.
3. **Need UI polish?** Run `/kit:polish` (`polish UI` loop → Stage 02).
4. **Scope changed mid-build?** Run `/kit:amend` before coding the change so docs never silently drift.
5. **Ready for QA?** Advance to Stage 04 (`/kit:verify`).

## Dispatching a builder subagent (optional)

For well-scoped tickets, dispatch `agents/sprint-builder.md` with a complete brief naming:
- Files to read (`spec.md`, `architecture.md`, `design-system.md`, `DECISIONS.md`)
- Exact ticket ID and acceptance checks
- Skills to load
- Test/lint commands that must pass before reporting back

## Outputs

- Working, tested code in small reviewable commits/diffs
- Updated `progress.md`
- `docs/03-build/sprint-logs/sprint-NN.md`

## Lite mode differences

- Updates `progress.md` directly; skips separate `docs/03-build/sprint-logs/` files unless the project spans multiple sprints.

## Gate 03

Stage 03 passes only when ALL of the following are true:

- [ ] All planned tickets for the current sprint/release are implemented.
- [ ] Typecheck, lint, and automated tests pass with real command output.
- [ ] The app builds and runs locally without runtime errors.
- [ ] Every UI screen implements its loading, empty, and error states.
- [ ] `progress.md` is updated.

Record `"3": "passed"` and advance `"currentStage": 4` in `.shipkit/state.json`.
